# Messages API and streaming (plus multilingual and embeddings)

> As of 2026-10-18. Source: platform.claude.com/docs (EN).

## 1. Messages API basics

`POST https://api.anthropic.com/v1/messages`, headers `x-api-key`, `anthropic-version: 2023-06-01`, `content-type: application/json` (+ `anthropic-beta: ...` for beta features). Python: `anthropic.Anthropic().messages.create(...)` (`client.beta.messages.create(..., betas=[...])` for betas).

### Request shape (core fields)
```json
{
  "model": "claude-sonnet-4-6",
  "max_tokens": 1024,
  "system": "string or list of text blocks (cache_control allowed)",
  "messages": [
    {"role": "user", "content": "Hello, Claude"},
    {"role": "assistant", "content": "Hello!"},
    {"role": "user", "content": [{"type": "text", "text": "..."},
                                 {"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": "..."}}]}
  ],
  "stream": false
}
```
- **Stateless**: send the full history every call. Earlier `assistant` turns may be synthetic (you wrote them).
- `content` is a string or a list of blocks (`text`, `image`, `document`, `tool_use`, `tool_result`, `thinking`, ...).
- **Images**: sources `base64`, `url`, `file` (Files API). Media types `image/jpeg`, `image/png`, `image/gif`, `image/webp`. ≤600 images/PDF pages per request on 1M-context models (100 on 200k models).
- **Sampling params**: `temperature`, `top_p`, `top_k` are **not supported on Claude 4.7+ models and Mythos Preview** — a non-default value → 400. Steer with prompting. (Still usable on Sonnet 4.6 / Haiku 4.5.)

### Roles
| Role | Where | Notes |
|---|---|---|
| top-level `system` | request field | Applies from turn 1. Not a message role by default. |
| `user` | `messages` | Human input, tool results, images, docs. |
| `assistant` | `messages` | Claude's prior output (send back verbatim, incl. thinking/tool_use blocks). |
| `system` (mid-conversation) | `messages`, after a user turn | Only on **Fable 5.1, Mythos 5.1, Fable 5, Mythos 5, Opus 5.5, Opus 4.8, Opus 5, Sonnet 5.5, Haiku 5.5**. Same authority as top-level `system`; appended so it doesn't invalidate the cached prefix. A content-bearing `system` message can't be first in `messages`. **Not on Sonnet 4.6 / Haiku 4.5.** |

### Response shape
```json
{
  "id": "msg_01XFDUDYJgAACzvnptvVoYEL",
  "type": "message",
  "role": "assistant",
  "content": [{"type": "text", "text": "Hi! ..."}],
  "model": "claude-opus-5-5",
  "stop_reason": "end_turn",
  "stop_sequence": null,
  "usage": {"input_tokens": 12, "output_tokens": 6}
}
```
- `stop_reason` values seen across these pages: `end_turn`, `max_tokens`, `stop_sequence`, `tool_use`, `refusal`, `model_context_window_exceeded`, `compaction` (compaction betas).
- `stop_reason: "refusal"` comes with a `stop_details` object naming the policy category — on every model.
- With caching, `usage` also has `cache_creation_input_tokens` / `cache_read_input_tokens`; with server tools, `usage.server_tool_use` (e.g. `{"web_search_requests": 1}`); with compaction betas, `usage.iterations`.

### Prefill (pre-writing the start of Claude's answer in a final `assistant` message)
- **Not supported on Claude 4.6 and later models and Mythos Preview → 400.** That includes Sonnet 4.6, Sonnet 5.5, Opus 5/5.5, Haiku 5.5.
- Still works on Claude 4.5 and earlier (e.g. Haiku 4.5, Sonnet 4.5). Classic trick: `{"role":"assistant","content":"The answer is ("}` + `max_tokens: 1`.
- Replacement: structured outputs (`output_config.format` json_schema) or system-prompt instructions.

---

## 2. Streaming (SSE)

Set `"stream": true`. Python SDK:
```python
with client.messages.stream(model="claude-sonnet-4-6", max_tokens=1024, messages=msgs) as stream:
    for text in stream.text_stream:
        ...                      # incremental text
    final = stream.get_final_message()   # accumulated Message, same as create()
```
- Use `stream.get_final_message()` even if you don't need increments when `max_tokens` is large — **the SDK requires streaming for big `max_tokens` to avoid HTTP timeouts** (e.g. 128k output). Async streams supported in Python.
- Each SSE event has `event: <name>` and JSON `data` whose `type` equals the name.

### Event order
1. `message_start` — `Message` with empty `content`, `stop_reason: null`, initial `usage` (`input_tokens`, cache fields, small `output_tokens`, e.g. 1–3). Also carries `diagnostics` (cache diagnostics) and, under `thinking-binding-controls-2026-08-01`, `input_transformations`.
2. Per content block: `content_block_start` (with `index`) → one or more `content_block_delta` → `content_block_stop`. `index` = position in final `content`.
3. One or more `message_delta` — top-level changes: `delta.stop_reason`, `delta.stop_sequence`, and `usage`. **Usage in `message_delta` is cumulative** (not an increment). With server tools it repeats `input_tokens`, cache fields and `server_tool_use`. Context-editing results (`context_management.applied_edits`) also arrive in the final `message_delta`.
4. `message_stop`.
- `ping` events can appear anywhere — ignore.
- **New event types may be added** (versioning policy) — ignore unknown types, don't crash.
- Server-side fallback: a `fallback` content block arrives as a start/stop pair with no deltas at each model boundary; the final `message_delta` re-carries `input_transformations`.

```text
event: message_start
data: {"type":"message_start","message":{"id":"msg_...","type":"message","role":"assistant","content":[],"model":"claude-opus-5-5","stop_reason":null,"stop_sequence":null,"usage":{"input_tokens":25,"output_tokens":1}}}
event: content_block_start
data: {"type":"content_block_start","index":0,"content_block":{"type":"text","text":""}}
event: ping
data: {"type":"ping"}
event: content_block_delta
data: {"type":"content_block_delta","index":0,"delta":{"type":"text_delta","text":"Hello"}}
event: content_block_stop
data: {"type":"content_block_stop","index":0}
event: message_delta
data: {"type":"message_delta","delta":{"stop_reason":"end_turn","stop_sequence":null},"usage":{"output_tokens":15}}
event: message_stop
data: {"type":"message_stop"}
```

### Delta types
| `delta.type` | Block | Notes |
|---|---|---|
| `text_delta` | `text` | `delta.text` |
| `input_json_delta` | `tool_use` / `server_tool_use` | `delta.partial_json` — partial JSON *strings*; concatenate and parse at `content_block_stop` (final `input` is an object). Models emit one complete key/value at a time, so pauses between events are normal. Per-tool `eager_input_streaming` = fine-grained tool streaming. |
| `thinking_delta` | `thinking` | `delta.thinking`. Block starts as `{"type":"thinking","thinking":"","signature":""}`. |
| `signature_delta` | `thinking` | Sent just before `content_block_stop`; keep it — needed when sending the block back. |
| `compaction_delta` | `compaction` | Threshold compaction: a single delta with the full summary. (On-demand compaction: block arrives whole in `content_block_start`, no deltas.) |

- Thinking `display: "omitted"` → block opens, one empty `thinking_delta`, one `signature_delta`, closes. `display: "summarized"` streams a condensed summary. `display: "updates"` (beta) streams only progress updates between tool calls.
- Server tools (web search): stream contains `server_tool_use` block (with `input_json_delta`s), then a `web_search_tool_result` block delivered whole in `content_block_start`, then text blocks (many, with citations).

### Errors mid-stream
- HTTP status is already 200; errors arrive as an SSE event:
```text
event: error
data: {"type": "error", "error": {"type": "overloaded_error", "message": "Overloaded"}}
```
  `overloaded_error` ≈ HTTP 529 in non-streaming mode. Treat as a failed/partial response.

### Recovery after an interrupted stream
- Capture everything received so far.
- **Claude 4.5 and earlier**: new request with the partial text as the start of an `assistant` message (prefill-continue).
- **Claude 4.6 and later (incl. Sonnet 4.6, Sonnet 5.5)**: prefill is rejected → add a **`user`** message containing the partial response plus an instruction, e.g. *"Your previous response was interrupted and ended with [previous_response]. Continue from where you left off."*
- Only text can be resumed; `tool_use` and `thinking` blocks can't be partially recovered — resume from the most recent text block.
- Prefer SDK accumulation/error handling over hand-rolled SSE parsing.

---

## 3. Multilingual support

Zero-shot CoT MMLU (human-translated), % of English score, both with extended thinking:

| Language | Sonnet 4.5 (deprecated) | Haiku 4.5 |
|---|---|---|
| Spanish | 98.2 | 96.4 |
| French | 97.5 | 95.7 |
| German | 97.0 | 94.3 |
| Arabic | 97.2 | 92.5 |
| Chinese (Simpl.) | 96.9 | 94.2 |
| Japanese / Korean | 96.8 / 96.7 | 93.5 / 93.3 |
| Hindi | 96.7 | 92.4 |
| Bengali | 95.4 | 90.4 |
| Swahili | 91.1 | 78.3 |
| Yoruba | 79.7 | 52.7 |
(Also Portuguese-BR 97.8/96.1, Italian 97.9/96.0, Indonesian 97.3/94.2.)

- **No data for Uzbek or Russian** in the docs; Claude handles "most world languages that use standard Unicode". Test your own languages.
- Pattern: the gap between bigger and smaller models **widens sharply for lower-resource languages** (Yoruba: −27 pts on Haiku 4.5 vs Sonnet 4.5; Swahili −13). Expect Uzbek (lower-resource) to suffer more on small models.
- Best practices: state the target language explicitly in the **system prompt** (not inferred from the user message); for runtime language choice interpolate it into the system prompt; for translation name both languages; ask for "idiomatic speech as if a native speaker"; **use native script, not transliteration**; mind cultural/regional context.

---

## 4. Embeddings

- **Anthropic has no embedding model.** The docs point to **Voyage AI (by MongoDB)** as one provider (and say to evaluate others).
- Current Voyage text models (all 32k context, default dim 1024, options 256/512/2048): `voyage-4-large` (best general + multilingual), `voyage-4` (balanced), `voyage-4-lite` (cheapest/fastest), `voyage-code-4`; `voyage-4-nano` open-weight (Apache 2.0, self-hosted, default 2048). Older: `voyage-3-large`, `voyage-3.5(-lite)`, `voyage-code-3`, `voyage-finance-2`, `voyage-law-2` (16k).
- Multimodal: `voyage-multimodal-3.5` (text+images+video) via `multimodal_embed()`. Contextualized chunks: `voyage-context-4` (120k with `enable_auto_chunking`, else 32k total) via `contextualized_embed()`. Rerankers: `rerank-3`, `rerank-3-lite` (32k) via `rerank()`.
- Access: MongoDB Atlas → "AI Model APIs" → model API key; `pip install -U voyageai` (≥ 0.3.7 for Atlas keys); HTTP `POST https://ai.mongodb.com/v1/embeddings` with `Authorization: Bearer $VOYAGE_API_KEY`, body `{"input": [...], "model": "voyage-4", "input_type": "document"}`. Also on AWS Marketplace.
- Always pass `input_type` (`"query"` / `"document"`) for retrieval. Vectors are unit-normalized → dot product = cosine. `output_dtype`: `float` (default), `int8`, `uint8`, `binary`, `ubinary` (4×/32× smaller). `output_dimension` for Matryoshka truncation (re-normalize if truncating stored vectors). Pricing: on MongoDB docs.

---

## Gotchas
- Prefill → 400 on every 4.6+ model; old prefill-based JSON tricks and stream-resume code must be rewritten.
- `temperature`/`top_p`/`top_k` → 400 on 4.7+ / 5.x models if non-default.
- `message_delta.usage` is cumulative — don't add it to `message_start` usage; take the last `message_delta` values for output tokens (input/cache tokens come from `message_start`, or from `message_delta` when it repeats them).
- `error` events come after a 200 — your SSE consumer must handle them and mark the turn failed.
- Unknown event types must be ignored.
- Tool-input JSON is only valid at `content_block_stop`.

## UzExam notes
- **Mentor SSE (`claude-sonnet-4-6`)**: prefill is unsupported → any "continue" retry after a broken stream must use a `user` "continue from …" message, not a partial `assistant` turn. `temperature` still works on 4.6, but not if the mentor is moved to Sonnet 5.5. Mid-conversation `system` messages are **not** available on Sonnet 4.6.
- **Billing a partial stream** (inv. 108, `meter_call`): input/cache tokens are known at `message_start`; output tokens = last cumulative `message_delta.usage.output_tokens` seen. If the stream ends in an `error` event or disconnect without a final `message_delta`, usage is unknown → don't record 0 (per AI-usage rule); estimate from streamed text or mark unknown.
- Handle `event: error` (`overloaded_error`) in `apps/mentor` SSE relay: surface the friendly fallback text and try the next provider within the 40 s budget.
- **Language**: content is uz/ru/en. Put the response language explicitly in the system prompt per request (user's UI language), keep Uzbek in its native Latin script with consistent apostrophes (o‘, g‘ — our `’`/U+2018 normalization rules apply) rather than ad-hoc transliteration. Low-resource languages degrade more on small models → prefer Sonnet-class over Haiku for Uzbek-facing generation/grading; benchmark Uzbek ourselves (docs have no Uzbek numbers).
- **Embeddings**: we don't need a provider today — dedup is `text_hash` + pg_trgm (inv. 4, no semantic dedup). If semantic search is ever added, `voyage-4`/`voyage-4-large` (multilingual) via Atlas keys is the Anthropic-suggested route; `voyage-4-nano` could be self-hosted.

## Sources
- https://platform.claude.com/docs/en/build-with-claude/working-with-messages
- https://platform.claude.com/docs/en/build-with-claude/streaming
- https://platform.claude.com/docs/en/build-with-claude/multilingual-support
- https://platform.claude.com/docs/en/build-with-claude/embeddings

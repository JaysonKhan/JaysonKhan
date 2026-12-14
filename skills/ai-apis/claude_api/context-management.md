# Context management: compaction, context editing, context windows, token counting, cache diagnostics

> As of 2026-11-17 (message threads added). Source: platform.claude.com/docs (EN).

## TL;DR

| Need | Feature | Beta header | Where it goes |
|---|---|---|---|
| Summarize history when *you* decide | On-demand compaction | `compact-2026-09-04` | top-level `compaction: {"type": "summarize"}` |
| API summarizes automatically past N input tokens | Threshold compaction | `compact-2026-01-12` | `context_management.edits: [{"type": "compact_20260112"}]` |
| Drop old tool results by rule | Tool-result clearing | `context-management-2025-06-27` | `context_management.edits: [{"type": "clear_tool_uses_20250919"}]` |
| Drop old thinking blocks by rule | Thinking clearing | `context-management-2025-06-27` | `context_management.edits: [{"type": "clear_thinking_20251015"}]` |
| Count tokens before sending | `POST /v1/messages/count_tokens` | none (GA) | same body as Messages |
| Why did my cache miss? | Cache diagnostics | none any more (GA; old `cache-diagnosis-2026-04-07` still accepted) | top-level `diagnostics: {"previous_message_id": ...}` |

- **Message threads (beta, 11-02, header `message-threads-2026-08-12`):** the API keeps the conversation server-side;
  first request sends everything plus `"thread": {"type": "create"}`, later ones send only new messages plus
  `{"type": "continue", "previous_message_id": "<id>"}` and omit `system`/`tools` (thread keeps them). Thread expires
  5 min after its last request, deleted ≤ 1 h after last use; **not ZDR-eligible**; top-level `cache_control` still
  works per turn. Smaller requests and steadier TTFT for long loops. Models: all current ones incl. Haiku 4.5, Sonnet
  4.5/4.6, Fable 5.2. Platforms: Claude API, Claude Platform on AWS, Google Cloud (Anthropic managed), Foundry.
  Source: https://platform.claude.com/docs/en/build-with-claude/message-threads
- Anthropic's recommendation order: **on-demand compaction** where available > threshold compaction > context editing (fine-grained) > SDK client-side compaction (deprecated).
- `compaction` (on-demand) and `context_management` **cannot be on the same request**. Threshold compaction (`compact_20260112`) can't run on a request that already carries a signed on-demand block.

---

## 1. Context windows

### Sizes

| Models | Context window | Max output (`max_tokens`) |
|---|---|---|
| Fable 5.1, Mythos 5.1, Fable 5, Mythos 5, Mythos Preview, Opus 5.5, Opus 5, Opus 4.8, Opus 4.7, Opus 4.6, Sonnet 5.5, Sonnet 5, **Sonnet 4.6**, Haiku 5.5 | **1M** (default, no beta header) | 128k |
| Everything else, incl. **Haiku 4.5**, Sonnet 4.5 (deprecated) | 200k | (model-specific) |

- 1M is billed at standard pricing — **except Haiku 5.5: prompts > 100,000 tokens cost more**.
- Per request: up to **600 images / PDF pages** (100 on 200k-context models). Request-size limits may hit before token limits.

### What counts toward the window
- System prompt, every message (tool results, images, documents), **tool definitions**, and the output of this turn **including thinking**.
- With caching, input = `input_tokens + cache_read_input_tokens + cache_creation_input_tokens` — all three count. Caching changes price, not occupancy.
- Thinking tokens are part of `max_tokens`, billed as output, count toward rate limits.

### Prior-turn thinking blocks (default behavior)
| Kept by default (count as input on later turns) | Auto-stripped when you pass them back |
|---|---|
| Opus 4.5+, **Sonnet 4.6+**, Haiku 5.5, all Fable/Mythos | Opus 4.1 and earlier, Sonnet 4.5 and earlier, **Haiku 4.5** and earlier |

- During a tool-use cycle you **must** send back the thinking block (unmodified, with `signature`) together with the `tool_result`. Modified thinking → error.
- Interleaved thinking: automatic on adaptive-thinking models; Opus 4.5 / Sonnet 4.5 / earlier Claude 4 need `interleaved-thinking-2025-05-14`; **Haiku 4.5 doesn't support it**.

### Context awareness (API-injected budget tags)
- Only **Sonnet 5, Sonnet 4.6, Sonnet 4.5, Haiku 4.5**. API injects `<budget:token_budget>N</budget:token_budget>` into the system prompt and `<system_warning>Token usage: X/N; R remaining</system_warning>` after each tool call (images included). Never send these yourself.
- Opus 4.7+, Sonnet 5.5, Fable/Mythos, Haiku 5.5 do **not** get them → use `output_config.task_budget` (beta) instead.

### Overflow behavior
- Input alone > window → 400 `invalid_request_error` ("prompt is too long"), all models.
- Claude 4.5+: input + `max_tokens` > window is **accepted**; if generation hits the wall → `stop_reason: "model_context_window_exceeded"`. Older models: validation error unless beta `model-context-window-exceeded-2025-08-26`.

---

## 2. Compaction — overview

Server writes a summary of older turns into a `compaction` content block; you carry that block forward instead of the old turns.

| | On-demand | Threshold | Your own summarizer |
|---|---|---|---|
| Who decides when | You (separate request) | API, when input ≥ trigger | You |
| What you send back | Returned block **first** in `messages`, summarized messages **removed** | Response appended as usual; API ignores everything **before** the block | Your summary message |
| Keep recent turns verbatim | Yes (keep-tail) | Only via `pause_after_compaction` + re-insert | Yes |
| Background / async | Yes | No (runs inside the request) | Yes |
| Kept turns keep thinking (preserved-thinking models) | Yes, under conditions | No — strip thinking on re-inserted turns | No |
| Header | `compact-2026-09-04` | `compact-2026-01-12` | — |

**Supported models (both kinds):** Fable 5.1, Mythos 5.1, Fable 5, Mythos 5, Mythos Preview, Opus 5.5, Opus 5, Opus 4.8, 4.7, 4.6, Sonnet 5.5, Sonnet 5, **Sonnet 4.6**, Haiku 5.5. **Not Haiku 4.5.**
Platforms: on-demand = Claude API, Claude Platform on AWS, Google Cloud, Microsoft Foundry (beta; **no Bedrock**). Threshold = same **plus Amazon Bedrock**; threshold is ZDR-eligible (excl. covered models).
Check support programmatically: Models API with the beta header → `capabilities.compaction`.

---

## 3. On-demand compaction (`compact-2026-09-04`)

### Request
```json
{ "model": "claude-opus-5-5", "max_tokens": 4096,
  "system": "...same as conversation...", "tools": [ ...same... ],
  "messages": [ ...conversation as it stands... ],
  "compaction": { "type": "summarize", "instructions": "optional, ≤16,384 chars, replaces default prompt" } }
```
- Response: `content` = a single `{"type":"compaction","content":"<summary text>","signature":"..."}`, `stop_reason: "compaction"`, no reply generated.
- Uses the request's model, `system`, `tools`, thinking settings and `max_tokens` (cap covers thinking too → allow several thousand). Summarizer reads tool defs, never runs a tool; response carries no thinking.
- **Rejected on a compaction request:** `stop_sequences`, `output_config.format` (structured output), `tool_choice` of type `any`/`tool`, `output_config.task_budget.remaining`, and a last assistant turn ending in an unanswered `tool_use`.
- Conversation must still fit the window — compact *before* you outgrow it.
- Streaming: block arrives whole — one `content_block_start` (complete block) then `content_block_stop`, **no deltas**; `ping`s possible.

### Continue from the summary (the swap)
- Replace the summarized messages with the returned assistant message; keep the block **byte-exact incl. `signature`**.
- Block must be first: as its own `assistant` message, or first content block of the first message (user or assistant). Two consecutive `assistant` messages after it are fine.
- Exactly **one** `compaction` block per request, on **every** later request, and the beta header on every request that carries it.
- Compact again: send `compaction` again on a history that starts with a block → new block summarizes old summary + rest; keep only the newest.
- **Silent mistakes (no error):** leaving summarized messages *after* the block (sent to Claude again), or dropping the block on a later request (Claude gets no summary).
- Python: use `client.beta.messages`. If you serialize yourself use `to_dict()` / `model_dump(exclude_none=True)` — plain `model_dump()` adds `citations: null`, `text: null` → 400 "Extra inputs are not permitted".

### When to compact
- Estimate next request = last `usage.input_tokens + output_tokens` (+ `cache_read_input_tokens + cache_creation_input_tokens` if caching), or call count_tokens. Compare to your own limit below the window.
- SDK tool runner: `compact_before_next_turn()` (Python) — runner must be created with the `compact-2026-09-04` beta; strips the rejected params automatically on SDK ≥ Python 1.8.0 / TS 0.128.0 / C# 12.50.0 / Go 1.75.0 / Java 2.65.0 (older versions → 400). Runner refuses if its `context_management` already has a compaction edit.

### Missing summary (HTTP 200, empty `content`) — check `stop_reason` first
| `stop_reason` | Cause | Action |
|---|---|---|
| `max_tokens` | Summary cut off | Retry with larger `max_tokens` |
| `model_context_window_exceeded` | No room for summarization prompt | Shorter `instructions` / fewer messages |
| `tool_use` | Model called a tool | Retry with instructions "do not call tools" |
| `refusal` | Declined (`stop_details` gives category) | Continue without summary |
| `end_turn` | No text | Continue without summary |
Still billed (reported in `usage.iterations`).

### Errors
| Error | Meaning |
|---|---|
| 529 `overloaded_error`, `error.details.error_code: compaction_unavailable` | Transient — retry |
| 400 `compaction_block_misplaced` | Summarized messages remain in front of the block |
| 400 `compaction_signature_invalid` / `compaction_content_mismatch` | Block edited |
| 400 `compaction_nothing_to_summarize` | Empty / no user-assistant content |
| 400 (no code) | >1 block; unanswered tool call; missing beta header (later requests show "compaction is not one of the expected content block types" — message doesn't mention the header) |

### Usage / billing
- Top-level `input_tokens`/`output_tokens` = **0**; real cost in `usage.iterations: [{"type":"compaction","input_tokens":..,"output_tokens":..}]`. Sum iterations. Re-sending a block later costs nothing extra (normal input tokens only).

### Interactions
- `cache_control` on the block puts a breakpoint after the summary.
- Mid-conversation `role:"system"` messages and per-message effort inside the summarized range are lost → restate in a system message right after the next new user turn.
- Images, documents, `container_upload`, fetched URLs inside summarized range are gone — re-upload if needed.
- count_tokens **ignores** the `compaction` parameter.

### Variants
- **Keep recent turns** (keep-tail): no parameter — you choose a cut point; send only older turns to compaction, then `[block, *kept_turns, new_user]`. Cut must not split a `tool_use`/`tool_result` pair. Kept turns go back at full length.
- **Background** (async): fire compaction on a copy, keep chatting on full history, then `history[:sent] = [block_msg]` (replace exactly the messages that were sent; later turns stay). Only one pending compaction at a time; two requests open = rate-limit usage; PHP SDK can't (sync only).
- **Preserved thinking in kept turns** stays valid only if: every compaction since the thinking was produced ran on a preserved-thinking model; kept turns directly follow summarized ones, unchanged, first kept message has a different role and isn't a system message; `system` and non-`defer_loading` `tools` unchanged. Violations surface on the *next* request: 400 by default, or dropped blocks reported in `input_transformations` (`reason: "prefix_binding_mismatch"`) if `thinking.block_binding.prefix_mismatch_behavior: "drop_block"` (needs beta `thinking-binding-controls-2026-08-01`). On Sonnet 5.5 / Haiku 5.5 `block_binding` works only with `thinking: {"type":"adaptive"}`. With `inline-tools-2026-09-15`, tool changes are recorded in the block's `tool_changes` field.

---

## 4. Threshold compaction (`compact-2026-01-12`)

```json
"context_management": { "edits": [ {
  "type": "compact_20260112",
  "trigger": { "type": "input_tokens", "value": 150000 },
  "pause_after_compaction": false,
  "instructions": null } ] }
```
| Param | Default | Notes |
|---|---|---|
| `type` | required | `"compact_20260112"` |
| `trigger` | `{"type":"input_tokens","value":150000}` | only `input_tokens`; **min 50,000** |
| `pause_after_compaction` | `false` | if true, returns `stop_reason: "compaction"` with only the block; you may insert messages then continue |
| `instructions` | `null` | **replaces** default prompt (default asks for `<summary></summary>`); on Claude 5.1+ custom instructions summarize visible conversation only (no earlier thinking) |

- Response: `compaction` block at the **start** of the assistant content, then normal text. Append the whole `content`; API ignores everything before the latest block (you may also drop them yourself).
- On Fable 5.1, Mythos 5.1, Opus 5.5, Sonnet 5.5, Haiku 5.5 thinking before the block is not carried forward. If you re-insert earlier turns after a block (pause pattern), **remove `thinking`/`redacted_thinking`** from them or use `prefix_mismatch_behavior: "drop_block"`, else 400.
- Streaming: `content_block_start` → **one** `compaction_delta` with full summary → `content_block_stop`.
- Caching: put `cache_control` on the end of the system prompt so compaction only writes the summary as a new cache entry; can also put `cache_control` on the block.
- Usage: with the beta on, **every** response has `usage.iterations` (`compaction` + `message` entries). Top-level fields exclude compaction → bill by summing iterations.
- Server tools: trigger checked at each sampling iteration → can compact several times per request.
- count_tokens applies existing blocks, never triggers new ones; returns `context_management.original_input_tokens`.
- Limitations: summarizer = same model (no cheaper model option). With `tools` defined the model may call a tool instead → block with `content: null`; fix with instructions "Do not call any tools … respond with text only".
- Budget pattern: `pause_after_compaction` + count compactions × trigger ≈ total tokens → inject "wrap up" user message.

---

## 5. Context editing (`context-management-2025-06-27`)

Server-side, applied before the prompt reaches Claude; your client keeps the full history (no sync needed). Available on all supported models. On Fable 5.1 / Opus 5.5 / Sonnet 5.5 / Haiku 5.5 server-side editing never invalidates thinking blocks (client-side edits can; accounts created ≥ 2026-08-31 get rejected replays unless you opt into dropping).

### `clear_tool_uses_20250919`
| Option | Default | Meaning |
|---|---|---|
| `trigger` | 100,000 input tokens | `{"type":"input_tokens"|"tool_uses","value":N}` |
| `keep` | 3 tool uses | `{"type":"tool_uses","value":N}` — most recent pairs kept |
| `clear_at_least` | none | `{"type":"input_tokens","value":N}` — skip clearing unless ≥ N freed (worth breaking cache?) |
| `exclude_tools` | none | names never cleared, e.g. `["web_search"]` |
| `clear_tool_inputs` | `false` | also clear the `tool_use` inputs |
Oldest cleared first; each result replaced by placeholder text. **Invalidates cache** at the cleared point → use `clear_at_least`.

### `clear_thinking_20251015`
- `keep`: `{"type":"thinking_turns","value":N}` (N>0) or `"all"`. Default: all turns on Opus 4.5+, Sonnet 4.6+, Haiku 5.5+, Fable/Mythos; last turn only on older Opus/Sonnet and Haiku ≤ 4.5. Set explicitly if code spans tiers.
- Keeping thinking preserves cache; clearing invalidates it at that point.
- When combined, **`clear_thinking_20251015` must be first** in `edits`.

### Response
```json
"context_management": { "applied_edits": [
  {"type":"clear_thinking_20251015","cleared_thinking_turns":3,"cleared_input_tokens":15000},
  {"type":"clear_tool_uses_20250919","cleared_tool_uses":8,"cleared_input_tokens":50000} ] }
```
Streaming: in the final `message_delta`. count_tokens with `context_management` → `input_tokens` (after) + `context_management.original_input_tokens` (before).
- Memory tool + context editing: Claude gets an automatic warning near the threshold to save info to memory first.

### SDK client-side compaction (deprecated)
- `compaction_control` on `tool_runner` (TS/Ruby only; **removed from Python SDK v1.0**). Options: `enabled`, `context_token_threshold` (100,000), `model`, `summary_prompt`. Miscounts with server tools (`cache_read_input_tokens` accumulates across internal calls, e.g. 63k real vs 334k computed). Use server-side compaction instead.

---

## 6. Token counting — `POST /v1/messages/count_tokens`

- **Free**; GA on all platforms (API, AWS, Bedrock, Google Cloud, Foundry); ZDR-eligible. Separate RPM limits, independent of message creation:

| Tier | RPM |
|---|---|
| Start | 5,000 |
| Build | 10,000 |
| Scale | 20,000 |

- Accepts the Messages body (model, system, messages, tools, thinking, images, PDFs). Response `{"input_tokens": N}` (+ `context_management.original_input_tokens` when editing/threshold compaction is set).
- **Rejects (`invalid_request_error`):** server tools (web search, web fetch, code execution, tool search — all except the advisor tool), MCP connector, `image`/`document` blocks with `url` or `file` source (send base64). Advisor tool: counts executor's first sampling call only.
- It's an **estimate**; may include system-added tokens you're not billed for. No prompt caching applied (`cache_control` allowed but ignored).
- Thinking: previous-turn thinking counts only on models that keep it; current assistant-turn thinking counts.
- **Tokenizer:** Claude 4.7+ models (and Fable/Mythos 5.x, Mythos Preview) use a newer tokenizer → **≈30% more tokens** for the same text. Always count with the target `model`; don't reuse counts from older models for cost/fit estimates.

---

## 7. Cache diagnostics (GA, Claude API only)

- Opt in by sending `"diagnostics": {"previous_message_id": null}` on turn 1, then `{"previous_message_id": "<previous response id>"}` on each later turn. Include it **every** turn (a fingerprint is stored only for requests that include it). Beta header `cache-diagnosis-2026-04-07` no longer needed. (Docs samples use `client.beta.messages`.)
- Response field `diagnostics` (streaming: on `message_start`):

| Value | Meaning |
|---|---|
| `null` | Not requested / first turn / compared and no divergence |
| `{"cache_miss_reason": null}` | Comparison still running — inconclusive |
| `{"cache_miss_reason": {"type": ..., "cache_missed_input_tokens": N}}` | First divergence |

| `type` | Fix |
|---|---|
| `model_changed` | Keep model constant (cache is per model) |
| `system_changed` | Make system byte-stable; move timestamps/IDs into first user message after breakpoint |
| `tools_changed` | Same tools, same order, deterministic schema JSON (sort keys) |
| `messages_changed` | History append-only; echo assistant content/tool results verbatim |
| `previous_message_not_found` | Previous request lacked `diagnostics`, other workspace, or expired |
| `unavailable` | Other prompt-affecting params differ (`tool_choice`, `thinking`, `context_management`, `output_config`, `output_format`, set of `anthropic-beta` headers) or divergence beyond comparison horizon |

- `cache_missed_input_tokens` is a byte-length-based magnitude estimate, not a billing number.
- Read with usage: `null` + low `cache_read_input_tokens` = cache entry expired (shorten gaps / 1-hour TTL); `*_changed` + low reads = your bug.
- Limits: not on Bedrock / Google Cloud; short fingerprint retention; same org+workspace (compare `anthropic-workspace-id` response header); best-effort, never fails the request. Stores only hashes + token estimates; ZDR-eligible.

---

## Gotchas (collected)
- Two different compaction headers/params: `compact-2026-09-04` + top-level `compaction` vs `compact-2026-01-12` + `context_management.edits[compact_20260112]`. Don't mix on one request.
- On-demand block goes **first** and replaces old turns; threshold block is **appended** and the API drops what's before it.
- Forgetting the beta header on later requests gives a confusing validation error.
- `model_dump()` of SDK blocks adds null fields → 400.
- Billing: with any compaction, top-level usage under-reports — sum `usage.iterations`.
- Threshold trigger min is 50k; on-demand has no threshold (your code decides).
- Tool-result clearing breaks the prompt cache; thinking clearing breaks it only where cleared.
- count_tokens fails if your request has `web_search`/`web_fetch` tools — strip them for counting.
- New tokenizer (+~30%) on 4.7+/5.x — old token budgets are wrong.

## UzExam notes
- **Mentor chat (`claude-sonnet-4-6`, SSE):** 1M window, keeps prior thinking by default, gets context-awareness tags. Both compaction kinds are supported on Sonnet 4.6 (Haiku 4.5 is **not**). Mentor dialogs are short, so compaction is optional; if we add it, on-demand with keep-tail (last 2–4 turns) is the natural fit. Sonnet 4.6 does **not** support mid-conversation `role:"system"` messages.
- **AI metering (`meter_call`):** if any compaction beta is on, record cost from the **sum of `usage.iterations`**, not top-level `input_tokens/output_tokens` (top-level is 0 on an on-demand compaction call). Compaction calls are paid provider attempts → must be metered before the call like any other.
- **Regen pipeline (`claude-sonnet-5-5`, ~35k calls/mo, fixed ~1.5k-token system prompt):** turn on `diagnostics` in a sample of calls to catch `system_changed`/`tools_changed` (e.g. non-deterministic JSON schema serialization of `output_config.format`) — the schema/`output_config` changing yields `unavailable`. Recount prompt sizes with the Sonnet 5.5 model id (new tokenizer ≈ +30% vs Sonnet 4.6/Haiku 4.5).
- **count_tokens** is free (separate 5k–20k RPM) → fine for pre-flight checks, but it errors on `web_search_20260209`/`web_fetch_20260209` tools; use the response `usage` for those research calls.
- Server tools (web search/fetch) inflate `cache_read_input_tokens` across internal sub-calls — don't use that number as "context size".

## Sources
- https://platform.claude.com/docs/en/build-with-claude/compaction
- https://platform.claude.com/docs/en/build-with-claude/compaction-on-demand
- https://platform.claude.com/docs/en/build-with-claude/compaction-threshold
- https://platform.claude.com/docs/en/build-with-claude/compaction-background
- https://platform.claude.com/docs/en/build-with-claude/compaction-keep-recent-turns
- https://platform.claude.com/docs/en/build-with-claude/compaction-thinking-blocks
- https://platform.claude.com/docs/en/build-with-claude/context-editing
- https://platform.claude.com/docs/en/build-with-claude/context-windows
- https://platform.claude.com/docs/en/build-with-claude/token-counting
- https://platform.claude.com/docs/en/build-with-claude/cache-diagnostics

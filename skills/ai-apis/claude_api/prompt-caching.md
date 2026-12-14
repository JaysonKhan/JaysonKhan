# Prompt caching

> As of 2026-11-17 (Fable 5.2 rows added; rules otherwise unchanged since 10-18). Source: platform.claude.com/docs (EN).

Prompt caching lets a request reuse the already-processed **prefix** of an earlier request. It is **opt-in**: there
is no implicit/automatic caching on the Claude API unless the request carries a `cache_control` marker (either the
top-level one or one on a block). A request without any `cache_control` always reports
`cache_read_input_tokens: 0` and `cache_creation_input_tokens: 0`.

## 1. How it works (mental model)

- The prefix is rendered in the fixed order **`tools` → `system` → `messages`**. The cache key is a cumulative
  cryptographic hash of everything up to and including the block that carries `cache_control`.
- **Writes happen only at a breakpoint.** A breakpoint writes exactly one entry (hash of the prefix ending at that
  block). No entries are written for earlier positions.
- **Reads look backward.** On each request the API hashes the prefix at your breakpoint; on a miss it walks back one
  block at a time (max **20 positions per breakpoint**, breakpoint included) looking for an entry that an *earlier
  request wrote*. It does **not** discover stable content on its own — only prior writes.
  - On the Claude API a run of consecutive `tool_use` blocks counts as one position; same for consecutive
    `tool_result` blocks.
- Hit requires a **100 % identical** prefix (text, images, tool JSON, thinking config, effort, format...).
- The cache entry becomes usable only **after the first response starts streaming**. Parallel requests fired at the
  same instant all miss and all write; send one first, then fan out.
- Max **4 breakpoints** per request (top-level automatic caching uses one of the 4 slots).
- Only cache type: `"ephemeral"`. TTL `5m` (default) or `1h`.
- Isolation: per **workspace** on Claude API, Claude Platform on AWS and Foundry; per organization on Bedrock / Vertex.
  Never shared across organizations. No manual cache clear.
- Caching never changes the output — the response is identical to an uncached one.
- Supported on **all active models**; ZDR-eligible (KV cache kept in memory only).

## 2. Two ways to enable

### Automatic caching (top-level)
```json
{ "model": "claude-sonnet-5-5", "max_tokens": 4096,
  "cache_control": {"type": "ephemeral"},            // or {"type":"ephemeral","ttl":"1h"}
  "system": "...", "messages": [...] }
```
The breakpoint is placed on the **last cacheable block** and moves forward as a conversation grows — ideal for
multi-turn chat. Edge cases: last block already has same-TTL `cache_control` → no-op; different TTL → 400; 4 explicit
breakpoints already used → 400; last block not eligible → walks back silently, may skip caching. Not supported on the
legacy Bedrock (Opus 4.6 and earlier) integration (400).

**Trap:** for a *fixed prefix + varying last message* workload (one-shot calls), automatic caching puts the breakpoint
on the varying user message → every call pays a cache **write** (1.25×) and never gets a read. Use an explicit
breakpoint on the last stable block instead.

### Explicit breakpoints (block-level)
```python
client.messages.create(
    model="claude-sonnet-5-5", max_tokens=16000,
    system=[{"type": "text", "text": FIXED_SYSTEM_PROMPT,
             "cache_control": {"type": "ephemeral"}}],     # breakpoint at END of the stable prefix
    messages=[{"role": "user", "content": per_item_prompt}],  # varies, after the breakpoint
)
```
Rule: put `cache_control` on the **last block whose prefix is identical across the requests that should share it**.
Use extra breakpoints when sections change at different rates (tools rarely, RAG context daily) or when a growing
conversation would push the breakpoint ≥ 20 blocks past the previous write.

## 3. Minimum cacheable prefix (tokens)

Below the minimum the request silently runs uncached (no error; both cache usage fields = 0).

| Model | Min tokens |
|---|---|
| Claude Fable 5.2, Mythos 5.2, Fable 5.1, Mythos 5.1, Fable 5, Mythos 5 | 512 |
| **Claude Opus 5.5**, **Claude Opus 5**, **Claude Sonnet 5.5**, Claude Haiku 5.5 | **512** |
| Claude Mythos Preview, Claude Opus 4.7 | 2,048 |
| Claude Opus 4.8, Claude Sonnet 5, **Claude Sonnet 4.6**, Sonnet 4.5, (retired Opus 4.1 / Opus 4 / Sonnet 4) | 1,024 |
| Claude Opus 4.6, Claude Opus 4.5 | 4,096 |
| **Claude Haiku 4.5** | **4,096** |
| Claude Haiku 3.5 (retired except Vertex) | 2,048 |

Applies on Claude API, Claude Platform on AWS, Google Cloud and Foundry; Bedrock documents its own minimums. If a
prompt is just under the minimum, padding the stable part (more examples/instructions) up to the threshold usually
pays off.

## 4. Pricing

Multipliers on the base input price: **5m write = 1.25×**, **1h write = 2×**, **read/refresh = 0.1×** — except
**0.05× on Opus 5.5 and Sonnet 5.5** (Sonnet 5.5 reads were cut from $0.20 to $0.10 on 2026-10-07) and **0.025× on Fable 5.2 / Mythos 5.2 / Fable 5.1 / Mythos 5.1**. Breakpoints themselves are free.
Multipliers stack with the Batch 50 % discount, long-context pricing (Haiku 5.5 >100k tier) and the `inference_geo`
1.1× data-residency multiplier. Cache hits are **not** deducted from ITPM rate limits.

| Model | Base in | 5m write | 1h write | Cache read | Output |
|---|---|---|---|---|---|
| Fable 5.2 / Mythos 5.2 (11-09) | $8 | $10 | $16 | $0.20 | $40 |
| Fable 5.1 / Mythos 5.1 | $10 | $12.50 | $20 | $0.25 | $50 |
| Fable 5 / Mythos 5 | $10 | $12.50 | $20 | $1.00 | $50 |
| **Opus 5.5** | $4 | $5 | $8 | **$0.20** | $20 |
| **Opus 5** / 4.8 / 4.7 / 4.6 / 4.5 | $5 | $6.25 | $10 | $0.50 | $25 |
| **Sonnet 5.5** | $2 | $2.50 | $4 | **$0.10** | $10 |
| Sonnet 5 | $2 | $2.50 | $4 | $0.20 | $10 |
| **Sonnet 4.6** / 4.5 | $3 | $3.75 | $6 | $0.30 | $15 |
| Haiku 5.5 (≤100k prompt) | $0.10 | $0.125 | $0.20 | $0.01 | $0.50 |
| Haiku 5.5 (>100k prompt) | $0.50 | $0.625 | $1 | $0.05 | $2.50 |
| **Haiku 4.5** | $1 | $1.25 | $2 | $0.10 | $5 |

(per MTok, Claude API list prices)

Break-even: with a 5m write costing +0.25× and a read saving 0.9×–0.95×, caching pays for itself as soon as the
prefix is read **once** within the TTL.

## 5. Reading the usage fields

`usage` (or `message_start.message.usage` when streaming):

- `cache_creation_input_tokens` — tokens written to cache in this request (split in
  `cache_creation.ephemeral_5m_input_tokens` / `ephemeral_1h_input_tokens`; the field equals their sum).
- `cache_read_input_tokens` — tokens served from cache.
- `input_tokens` — only the **uncached tokens after the last breakpoint** (NOT the total).
- Total prompt = `cache_read_input_tokens + cache_creation_input_tokens + input_tokens`.
- Both cache fields 0 → nothing cached (no marker, or below minimum).
- Server tools (e.g. web search) can produce `ephemeral_5m` writes you did not request — their results are cached
  automatically (see tool-use.md / server-tools.md).

## 6. What invalidates the cache

Hierarchy: a change at one level invalidates that level and everything after it.

| Change | tools | system | messages |
|---|---|---|---|
| Tool definitions (name/description/schema, order) | ✘ | ✘ | ✘ |
| Web-search or citations toggled on/off (alters system prompt) | ✓ | ✘ | ✘ |
| `speed` fast ↔ standard | ✓ | ✘ | ✘ |
| `tool_choice` | ✓ | ✓ | ✘ |
| Images added/removed anywhere | ✓ | ✓ | ✘ |
| Thinking config (mode/budget) | model-specific | model-specific | ✘ |
| Top-level `output_config.effort` value (explicit default == omitted) | model-specific | model-specific | ✘ |
| `output_config.format` (structured-output schema) — injects its own system prompt | — | ✘ (thread) | ✘ |
| Dropped thinking block (Fable 5.1, Opus 5.5, Sonnet 5.5, Haiku 5.5 replayed to a model that can't read it) | ✓ | ✓ | ✘ from that block |

Also: any byte change in the prefix (timestamps, UUIDs, user names in the system prompt), non-deterministic JSON key
order (`json.dumps` without `sort_keys`, Go/Swift maps), varying tool sets/order, switching model (caches are
model-scoped), different workspace / API key in another workspace, TTL expiry (TTL counts from the **start** of the
request that wrote/read the entry — long generations eat into the window).

Ways to change things **without** busting the prefix (newer models): mid-conversation `{"role":"system"}` messages
instead of editing top-level `system` (Opus 5.5/5/4.8, Fable 5/5.1, Mythos, Sonnet 5.5, Haiku 5.5 — not Sonnet 5);
per-message effort (beta `mid-conversation-output-config-2026-07-01`); adding tools via `tool_addition` blocks
(beta `inline-tools-2026-09-15`).

Thinking blocks: cannot carry `cache_control` themselves but are cached as part of prior assistant turns (and count
as input tokens when read). On Opus 4.5+, Sonnet 4.6+, Haiku 5.5 they are kept by default when a non-tool-result user
message arrives (cache stays valid); on older Opus/Sonnet and Haiku ≤ 4.5 they are stripped and the cache after them
is lost. Empty text blocks and sub-blocks (citations) can't be cached directly.

## 7. 1-hour TTL and mixed TTLs

- `"cache_control": {"type": "ephemeral", "ttl": "1h"}` — write costs 2× base. Available on Claude API, Bedrock (both
  integrations), Claude Platform on AWS, Vertex, Foundry.
- Use 1h when reuse gaps are 5–60 min (users who reply slowly, side-agents, **batches**), or to save ITPM headroom.
  If the prefix is hit more often than every 5 min, keep 5m — every hit refreshes it for free.
- Mixing: longer TTL entries must come **before** shorter ones. Billing positions: A = highest hit, B = highest 1h
  breakpoint after A, C = last breakpoint → reads for A, 1h writes for B−A, 5m writes for C−B.

## 8. Pre-warming

`max_tokens: 0` + explicit breakpoint on the shared prefix + placeholder user message (`"warmup"`): the API writes the
cache and returns immediately (`content: []`, `stop_reason: "max_tokens"`, 0 output tokens billed, normal write
charge). Use the same thinking/effort config as real traffic. Rejected with `stream: true`, `thinking.type:
"enabled"`, `output_config.format`, forced `tool_choice`, and inside Message Batches. Replaces the old
`max_tokens: 1` trick.

## 9. Caching + Message Batches

Supported and the discounts **stack** (e.g. Sonnet 5.5 batch cache read = $0.05/MTok). Hits are best-effort because
batch items run concurrently and out of order; typical hit rates **30–98 %**. Recommended: identical `cache_control`
blocks in every request; prefer the **1h TTL**; optionally submit one request with the shared prefix first (writes the
1h entry), then submit the rest once it finishes. See batch.md.

## 10. Troubleshooting checklist

1. Is there any `cache_control` at all? (No implicit caching.)
2. Is the breakpoint on the last *stable* block, not on the varying message?
3. Is the cached prefix ≥ the model minimum (512 / 1,024 / 2,048 / 4,096)?
4. Are tools, system text, images, `tool_choice`, thinking config, `effort`, `output_config.format`, `speed` and the
   model identical across calls? Deterministic JSON ordering?
5. Is the next request within TTL (counted from the start of the previous request)?
6. Are concurrent requests racing before the first response started?
7. Same workspace?
8. Use **cache diagnostics** (GA on the Claude API since 2026-09-23, no header): send `diagnostics:
   {"previous_message_id": null}` on the first turn and the previous response `id` afterwards — the API reports
   where consecutive prompts diverged (`model_changed`, `system_changed`, `tools_changed`, `messages_changed`...).
   See context-management.md.

## UzExam notes

- **Regen (`apps/content_import/ai_models.py::_chat_anthropic`) sends `system` as a plain string with no
  `cache_control` and no top-level `cache_control` → caching is simply never requested → 0 cache reads.** Fix: send
  `system=[{"type":"text","text":GEN_SYSTEM,"cache_control":{"type":"ephemeral"}}]` (explicit breakpoint on the
  system block; do *not* rely on top-level automatic caching here — it would put the breakpoint on the per-question
  user message and only buy 1.25× writes). Keep `effort`, `output_config.format` schema and model fixed within a run
  (they are part of the rendered prefix). Let the first worker's call start before fanning out the thread pool.
- Sizes: `GEN_SYSTEM` ≈ 3.9k chars (~1–1.5k tokens incl. structured-output prompt) → above Sonnet 5.5's 512 minimum.
  `SOLVE_SYSTEM` ≈ 0.7k chars (~200 tokens) is probably **below 512** → won't cache unless enlarged.
  `RESEARCH_SYSTEM` ≈ 1.4k chars — borderline; check `cache_creation_input_tokens` on the first call.
- Mentor chat on Sonnet 4.6 (min 1,024): `apps/mentor/llm.py` already marks the static block; growing conversations
  can additionally use top-level automatic caching for the history.
- Haiku 4.5 needs a **4,096-token** prefix to cache at all — short Haiku prompts never cache; Haiku 5.5 needs only 512.
- Our local price table `apps/content_import/ai_bench.py` lists Sonnet 5.5 cache read as $0.20/MTok; the docs say
  **$0.10** (0.05×). Fix before turning caching on, or metered cost will be overstated for reads.

## Sources
- https://platform.claude.com/docs/en/models/fable-5-2/overview
- https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- https://platform.claude.com/docs/en/about-claude/pricing
- https://platform.claude.com/docs/en/build-with-claude/batch-processing
- https://platform.claude.com/docs/en/build-with-claude/thinking (section "Thinking and prompt caching")
- https://platform.claude.com/docs/en/build-with-claude/effort
- https://platform.claude.com/docs/en/build-with-claude/structured-outputs (section "Prompt modification and token costs")

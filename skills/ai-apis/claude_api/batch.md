# Message Batches API

> As of 2026-11-17 (Fable 5.2 price added; limits, 29-day results, 300k-output list unchanged). Source: platform.claude.com/docs (EN).

Asynchronous bulk version of `POST /v1/messages`: submit up to 100,000 Messages requests in one batch, get every
token billed at **50 % of list price**. GA (no beta header). All active models supported.

## 1. Key numbers

| Item | Value |
|---|---|
| Discount | **50 %** on input, output and "special" tokens (cache multipliers apply on top) |
| Max requests per batch | 100,000 **or** 256 MB, whichever first (413 `request_too_large` above) |
| Typical completion | most batches **< 1 hour** |
| Hard window | expires at **24 h**; unfinished items → `expired` (not billed) |
| Result retention | **29 days** after `created_at` (then batch visible, results not downloadable) |
| Scope | per **workspace** (only that workspace's keys/console users see it) |
| Extended output | `output-300k-2026-03-24` beta → `max_tokens` up to 300,000 (batch only; Opus 5.5/5/4.8/4.7/4.6, Sonnet 5.5/5/4.6, Haiku 5.5; Claude API + Claude Platform on AWS only) |
| Messages API rate limits | **not affected** by batch usage (separate limits) |
| Platforms | Claude API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed, from 2026-10-22); **not** Bedrock, Google Cloud (Google managed) or Foundry |

Batch rate limits (shared across models):

| Tier | RPM (all batch endpoints) | Batch requests in processing queue | Requests per batch |
|---|---|---|---|
| Start | 1,000 | 200,000 | 100,000 |
| Build | 2,000 | 300,000 | 100,000 |
| Scale | 4,000 | 500,000 | 100,000 |

Batches may slightly overshoot the workspace spend limit because of concurrency; heavy demand can slow processing
(more `expired` items).

## 2. Batch prices (per MTok)

| Model | Batch input | Batch output | Batch cache read (input × read mult. × 0.5) |
|---|---|---|---|
| Fable 5.2 / Mythos 5.2 | $4 | $20 | $0.10 |
| Fable 5.1 / Mythos 5.1 | $5 | $25 | $0.125 |
| Fable 5 | $5 | $25 | $0.50 |
| **Opus 5.5** | $2 | $10 | $0.10 |
| **Opus 5** / 4.8 / 4.7 / 4.6 / 4.5 | $2.50 | $12.50 | $0.25 |
| **Sonnet 5.5** | $1 | $5 | **$0.05** |
| Sonnet 5 | $1 | $5 | $0.10 |
| **Sonnet 4.6** / 4.5 | $1.50 | $7.50 | $0.15 |
| Haiku 5.5 (≤100k / >100k prompt) | $0.05 / $0.25 | $0.25 / $1.25 | $0.005 / $0.025 |
| **Haiku 4.5** | $0.50 | $2.50 | $0.05 |

Batch 5m cache write = 1.25 × batch input (Sonnet 5.5: $1.25), 1h write = 2 × batch input (Sonnet 5.5: $2).
Code execution / web search per-use fees are listed separately (web search $10 per 1,000).

## 3. Endpoints & lifecycle

| Action | Endpoint | Python SDK |
|---|---|---|
| Create | `POST /v1/messages/batches` | `client.messages.batches.create(requests=[...])` |
| Retrieve status | `GET /v1/messages/batches/{id}` | `.retrieve(id)` |
| List | `GET /v1/messages/batches` | `.list(limit=...)` (auto-paginates) |
| Results (JSONL stream) | `GET /v1/messages/batches/{id}/results` (also `results_url`) | `.results(id)` |
| Cancel | `POST /v1/messages/batches/{id}/cancel` | `.cancel(id)` |
| Delete (after processing) | `DELETE /v1/messages/batches/{id}` | `.delete(id)` |

Request item: `{"custom_id": "...", "params": {<normal Messages params>}}`; `custom_id` must match
`^[a-zA-Z0-9_-]{1,64}$` and be unique in the batch.

```python
from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
from anthropic.types.messages.batch_create_params import Request

batch = client.messages.batches.create(requests=[
    Request(custom_id=f"q-{q.id}", params=MessageCreateParamsNonStreaming(
        model="claude-sonnet-5-5", max_tokens=16000,
        system=[{"type": "text", "text": GEN_SYSTEM,
                 "cache_control": {"type": "ephemeral", "ttl": "1h"}}],
        output_config={"effort": "medium", "format": {"type": "json_schema", "schema": SCHEMA}},
        messages=[{"role": "user", "content": prompt_for(q)}],
    )) for q in questions
])
# poll: client.messages.batches.retrieve(batch.id).processing_status  -> "in_progress" | "canceling" | "ended"
for r in client.messages.batches.results(batch.id):
    if r.result.type == "succeeded":
        msg = r.result.message            # full Message incl. usage, stop_reason
    # "errored" (not billed; invalid params or server error), "canceled", "expired" (not billed)
```

- `processing_status`: `in_progress` → `ended` (also `canceling`). `request_counts` gives
  processing/succeeded/errored/canceled/expired counts. Results are available when all items finished or after 24 h.
- Results come back in **arbitrary order** — always key by `custom_id`.
- `params` are validated **asynchronously**: a malformed item only shows up as `errored` when the whole batch ends.
  Dry-run one request shape on the synchronous API first.
- One failing item never affects the others. Batches cannot be edited; cancel and resubmit (cancel isn't instant).
- Stream results instead of downloading the whole file.
- **API version per item:** a batch created with `anthropic-version: 2026-10-21` (default of the SDK majors released
  2026-10-21, e.g. Python 2.0.0) applies that version's rules to every item — any `temperature`/`top_p`/`top_k`, a
  `document` block directly in an assistant turn, or `citations` on user-turn text makes that item fail. Our SDK 0.97.0
  still sends `2023-06-01`.
- **User profiles:** `anthropic-user-profile-id` on the create call applies to every item; creation only checks the
  id's format, so an id from another org yields a batch whose items all end `errored` (`invalid_request_error`).

## 4. What can / cannot be batched

Can: vision, PDFs, system prompts, multi-turn, tool use incl. **all server tools** (web search, web fetch, code
execution, MCP connector, advisor, tool search), thinking, structured outputs, most betas, mixed request types in one
batch.

Cannot (validation error / per-item `errored`): `stream: true`, `speed` (fast mode), `max_tokens: 0` (cache
pre-warm), and the server-side `fallbacks` parameter (refusal fallback). Forced `tool_choice` (`any`/`tool`) is a 400
on Sonnet 5.5 / Opus 5.5 / Fable 5.1 in batches too.

Refusals inside a batch arrive as `succeeded` with `stop_reason: "refusal"` + `stop_details`; collect them and resubmit
to a fallback model yourself.

Server-tool loops in batch run **more iterations per turn** before `pause_turn`; a `pause_turn` result means the turn
isn't finished — continue it in a follow-up request (batch or sync). The batch worker throttles `web_search` per org
automatically (large web-search batches just take longer).

## 5. Combining with prompt caching

- Supported; discounts stack (Sonnet 5.5 cached read in batch = $0.05/MTok, i.e. 2.5 % of the sync base price).
- Hits are **best-effort** (items run concurrently, any order): typical hit rate **30 %–98 %**.
- Put identical `cache_control` blocks in every request; keep a steady stream; maximize shared prefix.
- Prefer **`ttl: "1h"`** — batches often run 5–60 min. Most cost-effective pattern: submit a tiny batch (or one sync
  request) with the shared prefix + 1h breakpoint, wait for it to finish, then submit the bulk batch.
- `max_tokens: 0` pre-warm is not allowed inside a batch (use a normal sync request for warming).

## 6. When to use / not use

Use for non-interactive, latency-tolerant bulk work: evaluations, content generation/regeneration, moderation
sweeps, classification/tagging backfills, translations. Don't use for anything a user waits on, for strictly
sequential multi-step chains where step N+1 needs step N within seconds, or when you need fast mode / streaming.
Multi-step pipelines can still be batched **stage by stage** (batch all step-1 calls → batch all step-2 calls).

## UzExam notes

- Regen (`regen_questions`, ~35k calls/month on `claude-sonnet-5-5`, non-interactive) is a good fit: per question
  it runs generate → (optional web research → generate again) → blind solve. Restructure as stages:
  Stage 1 batch = all `gen` calls; Stage 2 = `research` for items that need it (web tools work in batch; handle
  `pause_turn`); Stage 3 = `gen2` for researched items; Stage 4 = `solve`. Each stage typically completes in < 1 h;
  worst case 24 h per stage.
- Expected saving: **−50 % on the whole regen bill** (input and output), plus caching on the fixed system prompt
  (≈ 60 % of regen input is the same ~1.5k-token prefix). See README for the arithmetic.
- Metering (`meter_call` before the HTTP call) must be adapted: record one reservation per batch item at submit time
  and reconcile from each result's `usage` (our `price_usage` currently returns `unknown` for `batch` metadata —
  it must learn the 0.5× rates).
- `custom_id`: use `q-<question_id>-<stage>`; results are unordered.

## Sources
- https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2
- https://platform.claude.com/docs/en/build-with-claude/batch-processing
- https://platform.claude.com/docs/en/about-claude/pricing
- https://platform.claude.com/docs/en/api/rate-limits (section "Message Batches API")
- https://platform.claude.com/docs/en/build-with-claude/prompt-caching (FAQ "Can I use prompt caching with the Batches API?")
- https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback (section "Refusals in Message Batches")
- https://platform.claude.com/docs/en/api/messages/batches (API reference)
- https://platform.claude.com/docs/en/api/migration-2026-10-21 (breaking changes apply per batch request; 2026-10-29)
- https://platform.claude.com/docs/en/manage-claude/user-profiles (profile header on batches; 2026-10-29)

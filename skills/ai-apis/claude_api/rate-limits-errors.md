# Rate limits, errors, service tiers, versioning, regions

> As of 2026-11-17 (rate-limit table re-read: Fable 5.2 row, higher RPM on 5.5-generation models, ramp limits; request size 128 MB). Source: platform.claude.com/docs (EN).

Base URL: `https://api.anthropic.com`. All limits are **per organization** (optionally narrowed per workspace).
There are two separate kinds: **spend limits** (monthly $) and **rate limits** (RPM / ITPM / OTPM).

---

## 1. Request headers & versioning

| Header | Value | Notes |
|---|---|---|
| `x-api-key` | Console API key | Legacy but still supported. |
| `Authorization` | `Bearer <api key or WIF access token>` | Required unless `x-api-key` is set. WIF token from `POST /v1/oauth/token`. SDK/CLI majors released 2026-10-21 send the API key here (not in `x-api-key`). |
| `anthropic-version` | `2023-06-01` or `2026-10-21` | **Required.** SDKs send it automatically — the version fixed by the SDK major (older majors `2023-06-01`, majors from 2026-10-21 `2026-10-21`). |
| `anthropic-user-profile-id` | `uprof_…` | Optional (GA 2026-10-20): attributes the request to an end customer's user profile; malformed or other-org id → 400. |
| `anthropic-beta` | comma-separated beta names | Optional; may also be repeated as several headers (Claude API reads all; **Google Cloud (Google managed) reads only the first one**). |
| `anthropic-workspace-id` | `wrkspc_...` | Required only with a multi-workspace key. |
| `content-type` | `application/json` | Required. |

**Versions:** `2023-01-01` (initial), `2023-06-01` (incremental SSE deltas, named SSE events, no `data: [DONE]`,
removed legacy `exception`/`truncated`; still works) and **`2026-10-21`** (released 2026-10-21; Anthropic recommends the
latest). `2026-10-21` changes: `temperature`/`top_p`/`top_k` removed (any value → 400 on every model); a `document`
block directly in an `assistant` message → 400; a non-empty `citations` array on a `text` block in a `user` message
(also inside `search_result`) → 400; Admin / Enterprise-Analytics responses drop renamed fields (`roles`, `group_id`,
RBAC role `name`, rate-limit `group_type`, API-key `workspace_id`, `actor.email`, `summaries`). It applies to Messages,
token counting and each request of a batch created with it. Available on the Claude API, Claude Platform on AWS, both
Google Cloud offerings (Google managed: `anthropic_version` in the body) and Foundry; on Bedrock only for Claude 4.7+.
Upgrade guide: `api/migration-2026-10-21`. Within a version Anthropic keeps
existing input/output params but **may**: add optional inputs, add output fields, change conditions for error types,
add new enum variants (e.g. new streaming event types, new `error.type` values). → Parse tolerantly; never
`match` exhaustively on `stop_reason` / event type / error type.

---

## 2. Usage tiers & spend caps

Tiers are assigned **automatically** from usage history + account standing — there is **no deposit-threshold table**
any more (the old "Tier 1–4 / $5–$400 deposit" scheme is gone from the docs). Ladder:

| Tier | Monthly spend cap | How you get there |
|---|---|---|
| **Evaluation** | below standard limits (not published) | New orgs / little history; raised automatically as history builds. Fast mode not available. |
| **Start** | **$500** | automatic |
| **Build** | **$1,000** | automatic, or "Request tier increase" |
| **Scale** | **$200,000** | automatic, or "Request tier increase" |
| **Custom** | none (negotiated) | contact sales via Console → Rate limits page |

- See current tier/limits: Console `platform.claude.com/usage/limits`; programmatically via the **Rate Limits API**
  (Admin API). Spend: `platform.claude.com/settings/billing`.
- **Tier spend cap reached** → HTTP **429** `rate_limit_error`, `error.details.error_code =
  "enforced_spend_limit_reached"`, **no `retry-after`**; access returns at **00:00 UTC on the 1st of next month** (or
  after a tier increase). SDK retries are pointless here — detect and stop.
- **Your own (org/workspace) spend limit** reached → HTTP **400** `invalid_request_error`, message starts
  `You have reached your specified API usage limits` (or `...specified workspace API usage limits`). Exception: the
  Claude Code workspace returns 429 *with* `retry-after`.
- Claude Platform on AWS: same caps, billed via AWS Marketplace, starts on Start tier, no "Request tier increase"
  button, no per-workspace rate limits, no fast mode.

---

## 3. Messages API rate limits (standard limits per tier)

Algorithm: **token bucket** — capacity refills continuously up to the max, it is *not* a fixed-window reset. Limits
may be enforced over sub-minute intervals (60 RPM ≈ 1 req/s), so bursts can 429 even under the per-minute number.
Limits are maxima, not guarantees. Each row = its own bucket.

| Model (row) | Start RPM / ITPM / OTPM | Build RPM / ITPM / OTPM | Scale RPM / ITPM / OTPM |
|---|---|---|---|
| Claude Fable 5.2 (own bucket, 11-09) | 4,000 / 500k / 100k | 10,000 / 1.5M / 300k | 13,000 / 4M / 800k |
| Claude Fable 5.1 + Fable 5 ¹ | 4,000 / 500k / 100k | 10,000 / 1.5M / 300k | 13,000 / 4M / 800k |
| Claude Opus 5.5 | 4,000 / 2M / 400k | 10,000 / 5M / 1M | 13,000 / 10M / 2M |
| Claude Opus 5 | 1,000 / 2M / 400k | 5,000 / 5M / 1M | 10,000 / 10M / 2M |
| Claude Opus 4.x ² | 1,000 / 2M / 400k | 5,000 / 5M / 1M | 10,000 / 10M / 2M |
| Claude Sonnet 5.5 | 4,000 / 2M / 400k | 10,000 / 5M / 1M | 13,000 / 10M / 2M |
| Claude Sonnet 5 | 1,000 / 2M / 400k | 5,000 / 5M / 1M | 10,000 / 10M / 2M |
| Claude Sonnet 4.x ³ | 1,000 / 2M / 400k | 5,000 / 5M / 1M | 10,000 / 10M / 2M |
| Claude Haiku 5.5 | 4,000 / 2M / 400k | 10,000 / 5M / 1M | 13,000 / 10M / 2M |
| Claude Haiku 4.5 | 1,000 / 2M / 400k | 5,000 / 5M / 1M | 10,000 / 10M / 2M |
| Claude Haiku 3.5 (retired except Google Cloud) ⁴ | 1,000 / 100k / 20k | 2,000 / 200k / 40k | 4,000 / 400k / 80k |

¹ One combined bucket for Fable 5.1 + Fable 5; **Fable 5.2 is a separate bucket**; Mythos 5.2 / 5.1 / 5 share another combined bucket.
2026-11-17 re-read: **RPM on Fable 5.x, Opus 5.5, Sonnet 5.5, Haiku 5.5 is now 4,000 / 10,000 / 13,000** (Start/Build/Scale;
10-29 table had 1,000 / 5,000 / 10,000, Fable 1,000 / 2,000 / 4,000). ITPM/OTPM unchanged. No release note for this change.
² Combined bucket for Opus 4.8 / 4.7 / 4.6 / 4.5. Opus 5.5 and Opus 5 each have their **own** bucket.
³ Combined bucket for Sonnet 4.6 + Sonnet 4.5 (deprecated). Sonnet 5.5 and Sonnet 5 each have their own bucket.
⁴ Haiku 3.5 is the only row that counts cache reads toward ITPM.

Other facts:
- Rate limits are **shared across `inference_geo` values** (`"us"` and `"global"` draw from one pool).
- **Ramp limits** (docs section, 11-17; earlier described as "acceleration limits"): allowed per-minute usage = your recent
  per-minute peak on that model + a step, rising each minute up to the rate limit and decaying after quiet periods (never
  below a starting floor). A burst within a few seconds can trip it. Input and output counted separately; cache reads
  don't count, uncached input and cache writes do; fast mode has its own ramp. Error = `rate_limit_error` with
  `error.details.error_code: "ramp_limit_exceeded"` (Messages API). **Message Batches are not subject to ramp limits.**
- Over limit → **429** naming the exceeded limit; honour `retry-after` when present.

### Cache-aware ITPM (important)
- Count toward ITPM: `input_tokens` (tokens after the last cache breakpoint) **+** `cache_creation_input_tokens`.
- **`cache_read_input_tokens` do NOT count** toward ITPM (all models except Haiku 3.5). They are billed at the cache
  read rate.
- Total input = `cache_read_input_tokens + cache_creation_input_tokens + input_tokens`.
- Example from docs: 2M ITPM + 80 % cache hit ⇒ ~10M total input tokens/min.
- ITPM is estimated at request start and corrected during the request.
- **OTPM counts only tokens actually generated**; `max_tokens` is *not* reserved against OTPM → no rate-limit penalty for
  a high `max_tokens`.

### Message Batches API limits (shared across all models)

| Tier | RPM (all batch endpoints) | Max batch requests in processing queue | Max requests per batch |
|---|---|---|---|
| Start | 1,000 | 200,000 | 100,000 |
| Build | 2,000 | 300,000 | 100,000 |
| Scale | 4,000 | 500,000 | 100,000 |

"Batch request" = one item inside a batch; it stays in the queue until the model has processed it successfully.

### Other limit families
- **Managed Agents:** create endpoints 300 RPM; read endpoints (retrieve/list/stream) 1,200 RPM — separate from Messages.
- **Files API:** own per-org limit shared across upload/list/retrieve/download/delete (value on the Files page).
- **Fast mode** (`speed: "fast"` on Opus 5.5 / Opus 5 / Opus 4.8): separate buckets; Opus 5.5 has a default fast
  limit on Start/Build/Scale (Evaluation tier excluded); Opus 5 / 4.8 fast is research preview. 429 carries
  `retry-after`. Headers `anthropic-fast-{input,output}-tokens-{limit,remaining,reset}`.

### Workspace limits
- You can set lower spend + rate limits per workspace (per limiter type: RPM, ITPM, OTPM). Rate-limit overrides can
  also be set through the Admin API (`POST /v1/organizations/workspaces/{id}/rate_limits/{rate_limit_id}`; takes
  effect within ~1 h; see admin-and-compliance.md §5).
- Not on the Default workspace. Unset ⇒ equals org limit. Org limit always applies even if workspace limits sum higher.

### Requesting more
Console → Rate limits → **Request tier increase**; urgent → support.claude.com. On AWS platform: account rep/support,
include per-model peak ITPM/OTPM and cached share.

---

## 4. Response headers

| Header | Meaning |
|---|---|
| `request-id` | Unique id, e.g. `req_018EeWyXxfu5pfWkrYcMdjWG`; same value as `request_id` in error bodies. Give it to support. |
| `anthropic-organization-id` | Org of the key/token. |
| `anthropic-workspace-id` | Workspace the credential resolved to (absent on Admin API / pre-auth failures). |
| `retry-after` | Seconds to wait; earlier retries fail. **Not on every 429** (never on the spend-cap 429). |
| `anthropic-ratelimit-requests-{limit,remaining,reset}` | RPM bucket; `reset` = RFC 3339 time of full replenishment. |
| `anthropic-ratelimit-tokens-{limit,remaining,reset}` | **Most restrictive** token limit in effect (e.g. workspace limit if that binds; otherwise input+output total). |
| `anthropic-ratelimit-input-tokens-{limit,remaining,reset}` | ITPM bucket (remaining rounded to nearest 1,000). |
| `anthropic-ratelimit-output-tokens-{limit,remaining,reset}` | OTPM bucket (rounded to nearest 1,000). |
| `anthropic-priority-{input,output}-tokens-{limit,remaining,reset}` | Only for Priority Tier commitments; presence ⇒ request was Priority-eligible. |
| `anthropic-fast-{input,output}-tokens-{limit,remaining,reset}` | Fast mode only. |
| `x-amzn-requestid` | Claude Platform on AWS only (primary id for CloudTrail; `request-id` is secondary). |

Python SDK: `message._request_id`; other headers via `client.messages.with_raw_response.create(...)` →
`resp.headers.get(...)`, then `resp.parse()`.

---

## 5. HTTP errors

Body shape (always JSON):
```json
{"type":"error","error":{"type":"rate_limit_error","message":"...","details":{"error_code":"..."}},"request_id":"req_..."}
```
`details` is optional (e.g. spend cap). New `error.type` values may appear over time.

| HTTP | `error.type` | Meaning / action | Retry? |
|---|---|---|---|
| 400 | `invalid_request_error` | Bad format/content; also used for other unlisted 4xx; **also your own org/workspace spend limit**. | No (fix request) |
| 401 | `authentication_error` | Key malformed/revoked/**expired** (keys can have expiry); on AWS platform: SigV4/creds. | No |
| 402 | `billing_error` | Billing/payment problem (Console or AWS Marketplace). | No |
| 403 | `permission_error` | Key lacks access to resource/workspace. | No |
| 404 | `not_found_error` | Wrong path or resource id. | No |
| 409 | `conflict_error` | Concurrent modification / uniqueness clash. | After resolving |
| 413 | `request_too_large` | Body over size limit; on direct API rejected by **Cloudflare** before reaching Anthropic. | No (shrink) |
| 429 | `rate_limit_error` | RPM/ITPM/OTPM or acceleration limit (**has** `retry-after` usually) **or** tier spend cap (`enforced_spend_limit_reached`, **no** `retry-after`). | Yes if `retry-after`; no for spend cap |
| 500 | `api_error` | Unexpected internal error. | Yes, exp. backoff; persist → support with request id |
| 504 | `timeout_error` | Timed out while processing → use streaming / batches for long jobs. | Yes |
| 529 | `overloaded_error` | API overloaded **across all users** (not your quota). | Yes, backoff |

- **429 vs 529:** 429 = *your org's* limit (or spend cap); 529 = *global capacity* problem. Priority Tier exists to
  reduce 529s. Routines-fire endpoint returns 503 instead of 529 for `overloaded_error`.
- **Mid-stream errors:** with SSE, a 200 can be followed by `event: error` / `data: {"type":"error","error":{"type":"overloaded_error",...}}`.
  Your stream handler must treat this as a failure (the HTTP status won't tell you).
- **SDK retry defaults:** retries connection errors, timeouts, 408, 409, 429 and ≥500 **2 times** with short
  exponential backoff, honouring `retry-after`; configure `max_retries`. SDK exceptions are typed (`anthropic.RateLimitError`,
  `anthropic.InternalServerError`, `anthropic.APIStatusError`, …) — catch specific → generic, don't string-match.
- Beta name invalid or not enabled for org → 400 `Unexpected value(s) ... for the anthropic-beta header`.

### Common 400 validation errors on new models (useful when switching models)
- **Prefill**: Claude 4.6+ (and Mythos Preview) reject a final assistant message → use `output_config.format`.
- **Modified thinking blocks**: thinking/redacted_thinking in the latest assistant turn must be returned byte-identical.
- **`thinking.type: "enabled"`**: rejected on Claude 4.7+ → use `adaptive` + `output_config.effort`.
- **`thinking.type: "adaptive"`**: rejected on Claude 4.5 and earlier (e.g. **Haiku 4.5**) → `enabled` + `budget_tokens`.
- **`thinking.type: "disabled"`**: rejected on Fable 5.1/5, Mythos 5.1/5, **Opus 5.5**, Mythos Preview (always-on
  thinking). **Sonnet 5.5**: use `{"type":"between_tools"}` (lowest setting); with it `xhigh`/`max` effort → 400, and
  effort may not change mid-conversation. Haiku 5.5 accepts `disabled` with the same two effort restrictions.
  `between_tools` on any other model → 400.
- **Forced tool use** (`tool_choice` `any`/`tool`) unsupported on Opus 5.5, **Sonnet 5.5**, Fable 5.1, Mythos 5.1
  (also on count_tokens) → use `auto` + strict tools, or structured outputs.
- **Computer use**: Opus/Sonnet/Haiku 5.5 on Claude API & Google Cloud accept only `computer_toolset_20260801`.
- **Thinking block bound to different conversation** (Fable 5.1, Opus/Sonnet/Haiku 5.5; default "error" for accounts
  created ≥ 2026-08-31): replayed thinking requires unchanged prior system/tools/messages. Beta
  `thinking-binding-controls-2026-08-01` + `thinking.block_binding.prefix_mismatch_behavior: "drop_block"` to drop instead.
- **API version `2026-10-21` only** (any model): `temperature`/`top_p`/`top_k` present at all; `document` block directly
  in an `assistant` turn; `citations` array on user-turn `text` (incl. inside `search_result`).
- **Web fetch disabled for the org** (Console → Capabilities, since 2026-10-20): any request that includes the web
  fetch tool → 400 `invalid_request_error` saying web fetch is not enabled (same pattern as a disabled web search).

---

## 6. Request size limits

| Endpoint | Max body |
|---|---|
| Messages, Token Counting | **128 MB** (first-party, raised from 32 MB on 2026-10-28) |
| Message Batches (create) | 256 MB |
| Files API | 500 MB |
| Sessions / Agents / Environments | 32 MB |
| Amazon Bedrock | 20 MB |
| Google Cloud (Vertex/Agent Platform) | 30 MB |
| Claude Platform on AWS | same as Claude API |

Long requests: non-streaming calls expected to exceed **10 min** are refused client-side by the SDKs (use
`stream` or `messages.stream(...).get_final_message()`); idle TCP connections can be dropped by networks → SDK sets
TCP keep-alive; batches avoid the issue entirely.

---

## 7. Service tiers (`service_tier`)

| Tier | Who | Notes |
|---|---|---|
| **Priority** | Only orgs with an **existing** capacity commitment — **no longer sold** (contact sales for guaranteed capacity). | 99.5 % uptime target; fewer 529s. Commitment = ITPM + OTPM + 1/3/6/12 months + one model version. |
| **Standard** | Default for everyone | Best-effort. |
| **Batch** | Message Batches API | Async, 50 % price. |

- Request param: `service_tier: "auto"` (default; use Priority if capacity available) | `"standard_only"`.
- Response: `usage.service_tier` = `"standard"` | `"priority"` | `"batch"`.
- Priority burndown: cache read 0.1/token, 5-min cache write 1.25, 1-h cache write 2.0, `inference_geo:"us"` on 4.6+
  models 1.1 (input and output), else 1.0. Priority requests consume **both** priority capacity and normal rate limits.
- **Priority NOT supported on:** Fable 5.1, Haiku 5.5, Mythos 5.1, Mythos 5, Mythos Preview, **Opus 5.5, Opus 5,
  Sonnet 5.5, Sonnet 5.** (Older models e.g. Opus 4.8, Sonnet 4.6, Haiku 4.5 are eligible.)
- Separate from service tier: `speed: "standard" | "fast"` (fast mode) and `inference_geo` (data residency; US-only
  inference priced 1.1× on 4.6+ models).

---

## 8. Beta headers

Usage: `anthropic-beta: a,b,c` (or SDK `client.beta.messages.create(..., betas=[...])`). Names follow
`feature-YYYY-MM-DD`. On Bedrock **InvokeModel** betas go in the body as `"anthropic_beta": [...]`; Bedrock Mantle,
Claude Platform on AWS, Foundry and Google Cloud use the header (Google: one header only, comma-joined).

**Endpoint-scoped (required on every call):** `/v1/agents|sessions|environments` → `managed-agents-2026-04-01`;
`/v1/tunnels` → `mcp-tunnels-2026-06-22`; `/v1/memory_stores` → `agent-memory-2026-07-22` (replaces, and must not be
combined with, the managed-agents header → 400). SDK `client.beta` adds them automatically.

Full `AnthropicBeta` enum accepted by the API (from the API reference), with what it's for:

| Beta | Purpose / status |
|---|---|
| `message-batches-2024-09-24`, `prompt-caching-2024-07-31`, `pdfs-2024-09-25`, `token-counting-2024-11-01` | Historic; features now GA — not needed. |
| `computer-use-2024-10-22`, `computer-use-2025-01-24`, `computer-use-2025-11-24` | Legacy computer-use tool versions (5.5 models use `computer_toolset_20260801`, no header). |
| `token-efficient-tools-2025-02-19`, `output-128k-2025-02-19` | Legacy — migration guides say **remove**. |
| `files-api-2025-04-14` | Files API. |
| `mcp-client-2025-04-04` (deprecated), `mcp-client-2025-11-20`, `mcp-client-2026-09-15` | MCP connector versions (newest 2026-09-15). |
| `dev-full-thinking-2025-05-14` | Dev-only full thinking output. |
| `interleaved-thinking-2025-05-14` | Legacy — remove; adaptive thinking interleaves automatically. |
| `fine-grained-tool-streaming-2025-05-14` | Legacy — replace with per-tool `eager_input_streaming: true` (400 with computer/browser toolsets). |
| `effort-2025-11-24` | Legacy — `output_config.effort` needs no header; remove. |
| `code-execution-2025-05-22` | Code execution tool (older version). |
| `extended-cache-ttl-2025-04-11` | 1-hour cache TTL (historic header). |
| `context-1m-2025-08-07` | 1M context for Sonnet 4/4.5 — **retired 2026-04-30, no effect**; 4.6+ have 1M natively. |
| `context-management-2025-06-27` | Context editing (clear tool results / thinking). |
| `model-context-window-exceeded-2025-08-26` | `model_context_window_exceeded` stop reason on older models. |
| `skills-2025-10-02` | Agent Skills (+ code execution). |
| `structured-outputs-2025-11-13` | Only to keep using the **deprecated `output_format`** param; use `output_config.format` (no header). |
| `compact-2026-01-12`, `compact-2026-09-04` | Server-side compaction (2026-09-04 adds keep-recent-turns / on-demand). |
| `fast-mode-2026-02-01` | Fast mode (`speed: "fast"`). |
| `advisor-tool-2026-03-01` | Advisor tool. |
| `task-budgets-2026-03-13` | Task budgets. |
| `output-300k-2026-03-24` | Raises `max_tokens` to 300k **in Batches** for Opus 5.5/5/4.8/4.7/4.6, Sonnet 5.5/5/4.6, Haiku 5.5. |
| `user-profiles-2026-03-24`, `user-profiles-2026-08-18`, `user-profiles-2026-09-04` | Legacy user-profile shapes; user profiles are GA (2026-10-20) without a header, and `-2026-09-04` or older hides `enforcement_status`/`enforcement_actions` (the `enforcement_status[]` filter then → 400). |
| `managed-agents-2026-04-01` | Managed Agents (agents/sessions/environments). |
| `cache-diagnosis-2026-04-07` | Prompt-cache diagnostics (why a cache miss happened). |
| `dreaming-2026-04-21` | Managed Agents "dreams". |
| `thinking-token-count-2026-05-13` | Thinking token count in usage. |
| `server-side-fallback-2026-06-01`, `server-side-fallback-2026-07-01` | Server-side model fallback on refusal/overload. |
| `fallback-credit-2026-06-01`, `fallback-credit-2026-07-01` | Fallback credit (refund semantics when fallback serves). |
| `mcp-tunnels-2026-05-19`, `mcp-tunnels-2026-06-22` | MCP tunnels. |
| `mid-conversation-tool-changes-2026-07-01` | Change tools mid-conversation without breaking cache/thinking. |
| `mid-conversation-output-config-2026-07-01` | Per-message `output_config` (e.g. effort) changes. |
| `mid-conversation-system-clear-at-2026-08-21` | Mid-conversation system messages / clear-at. |
| `ce-user-management-2026-07-13`, `ce-plugins-2026-09-01` | Admin: user management, plugins API. |
| `agent-memory-2026-07-22` | Managed Agents memory stores. |
| `thinking-binding-controls-2026-08-01` | `thinking.block_binding` controls. |
| `telemetry-destinations-2026-08-11` | OpenTelemetry export destinations (API side). |
| `thinking-display-updates-2026-08-18` | New thinking `display` options. |
| `inline-tools-2026-09-15` | Inline tool definitions. |
| `spend-limit-reads-2026-09-26` | Read spend limits via API. |
| `webhooks-2026-10-07` | Organization webhooks (Admin API `/v1/organizations/webhooks`; 404 without it). Added 2026-10-20. |

Other strings seen: `experimental-cc-routine-2026-04-01` (routines fire, now optional), `search-results-2025-06-09`
(now GA), `experimental-claude-tag-2026-10-21` (Claude Tag API, Enterprise only; not in the Messages enum). Betas may have different rate limits/pricing and are not on every platform.

---

## 9. Supported regions

The API is served to an explicit country list. **Uzbekistan ✅ is supported**, as are **Germany ✅** (our server),
Kazakhstan, Kyrgyzstan, Tajikistan, Turkmenistan, Turkey, UAE, Ukraine (except Crimea/Donetsk/Luhansk), UK, US, most of
the EU. Notably **absent**: Russia, China, Iran, Belarus, North Korea, Syria, Cuba, Afghanistan, Venezuela.
The page lists countries only (no rule text); since both our server location and our users' country are on the list,
there is no regional-access risk for UzExam.

---

## 10. IP addresses (firewall allowlists)

| Direction | IPv4 | IPv6 |
|---|---|---|
| **Inbound** (api.anthropic.com receives) | `160.79.104.0/23` | `2607:6bc0::/48` |
| **Outbound** (Anthropic → your servers, e.g. MCP connector, web_fetch) | `160.79.104.0/21` | — |

Phased out (remove from allowlists): `34.162.46.92/32`, `34.162.102.82/32`, `34.162.136.91/32`, `34.162.142.92/32`,
`34.162.183.95/32`. Claude Platform on AWS inbound uses AWS ranges (`aws-external-anthropic.{region}.api.aws`).

---

## 11. Observability extras

- **OpenTelemetry (beta):** SDK emits `CLIENT` spans (`anthropic.messages.create`, `anthropic.messages.count_tokens`,
  `anthropic.<resource>.<method>`); API emits `SERVER` spans (`service.name = claude-platform`) linked via
  `traceparent`. Key attrs: `anthropic.request.id`, `gen_ai.request.model`, `gen_ai.response.model` (differs on alias /
  fallback), `anthropic.response.service_tier`, `error.type`, `http.request.resend_count` (SDK retries),
  `gen_ai.usage.input_tokens` (**includes** cache reads+writes), `gen_ai.usage.cache_read.input_tokens`,
  `gen_ai.usage.cache_write.input_tokens`, `anthropic.usage.cache_creation.ephemeral_{5m,1h}_input_tokens`,
  `gen_ai.usage.reasoning.output_tokens`, `gen_ai.response.time_to_first_chunk` (streaming SDK span). Content
  attributes (prompts/outputs) only in content mode. No API span for `/v1/chat/completions` or count_tokens.
  `anthropic.messages.count_tokens.input_tokens` is **not usage** — don't sum it.
- **Routines fire** (`POST /v1/claude_code/routines/{trig_...}/fire`): Claude Code product, per-routine bearer token
  `sk-ant-oat01-...`, body `{"text": ...}` ≤ 65,536 chars, 30 fires/h per routine, 100/h per account, no idempotency,
  not in SDKs. Not relevant to UzExam backend.
- **Claude Platform on AWS IAM:** namespace `aws-external-anthropic`, resource = workspace ARN; `CreateInference`
  (`POST /v1/messages`) and `CreateBatchInference` are separate actions (deny both to block all inference); managed
  policies `AnthropicFullAccess`, `AnthropicReadOnlyAccess`, `AnthropicInferenceAccess` (narrowest for inference, but
  `Get*`/`List*` read all workspace content), `AnthropicLimitedAccess`, `AnthropicSelfHostedEnvironmentAccess`.

---

## UzExam notes

- **Our models' buckets:** `claude-sonnet-5-5`, `claude-opus-5`, `claude-haiku-4-5` each have their **own** bucket;
  `claude-sonnet-4-6` shares the "Sonnet 4.x" bucket (with 4.5). At Start tier each is 1,000 RPM / 2M ITPM / 400k OTPM.
  35k regen calls/month is far below any RPM limit; the risk is bursts from parallel workers → throttle concurrency
  and honour `retry-after`.
- **Spend cap is the real ceiling:** Start = $500/mo, Build = $1,000/mo. Our regen budget (~$200/mo) fits Start, but
  regen + mentor + other features can cross $500 → **429 `enforced_spend_limit_reached` with no retry-after; everything
  stops until the 1st (00:00 UTC = 05:00 Tashkent)**. Handle it explicitly in `meter_call`/kill-switch logic: detect
  `error.details.error_code`, don't retry, alert the owner, fall back to another provider. Watch the Console tier.
- **Prefer cache reads:** cached prefix tokens (`cache_read_input_tokens`) are free against ITPM and cheap to bill;
  whether our ~1.5k-token fixed system prompt clears each model's minimum cacheable length — see the caching file.
- **529 handling:** mentor chat SSE must handle mid-stream `event: error` (overloaded) and show a human-language
  fallback (inv. 74), not a broken stream; SDK default 2 retries only cover the initial HTTP response.
- **Sonnet 5.5 gotchas:** no `tool_choice` any/tool; thinking off = `{"type":"between_tools"}` and then `xhigh`/`max`
  effort is a 400; Haiku 4.5 rejects `adaptive` thinking.
- **Priority tier** isn't purchasable and doesn't cover Sonnet 5.5 / Opus 5 anyway — ignore. Use Batches (50 %) for the
  regen pipeline where latency doesn't matter; queue cap 200k items at Start.
- **Regions:** Germany (Contabo server) and Uzbekistan are both on the supported list. Outbound web_fetch/MCP from
  Anthropic come from `160.79.104.0/21` — whitelist if we ever expose an MCP server or let Claude fetch our pages
  (nginx honeypot/ban rules must not block it).
- Log `request-id` (`msg._request_id`) on every failed/expensive call for support tickets.
- **API version:** our `anthropic==0.97.0` sends `2023-06-01` (still supported). Don't flip to `2026-10-21` (or SDK 2.x)
  until the sampling-param / document / citation rules are handled; a stray `temperature` would turn into a hard 400.
- A 400 "web fetch is not enabled" means an org admin turned fetch off — non-retryable; degrade to search-only.

## Sources
- https://platform.claude.com/docs/en/api/rate-limits
- https://platform.claude.com/docs/en/api/overview

- https://platform.claude.com/docs/en/api/overview
- https://platform.claude.com/docs/en/api/beta-headers
- https://platform.claude.com/docs/en/api/errors
- https://platform.claude.com/docs/en/api/rate-limits
- https://platform.claude.com/docs/en/api/service-tiers
- https://platform.claude.com/docs/en/api/versioning (2026-10-29)
- https://platform.claude.com/docs/en/api/migration-2026-10-21 (2026-10-29)
- https://platform.claude.com/docs/en/manage-claude/user-profiles (header, 2026-10-29)
- https://platform.claude.com/docs/en/api/supported-regions
- https://platform.claude.com/docs/en/api/ip-addresses
- https://platform.claude.com/docs/en/api/opentelemetry/spans
- https://platform.claude.com/docs/en/api/claude-code/routines-fire
- https://platform.claude.com/docs/en/api/claude-platform-on-aws-iam-actions
- https://platform.claude.com/docs/en/api/messages/create (service_tier / AnthropicBeta enums)
- https://platform.claude.com/docs/en/build-with-claude/fast-mode (fast-mode headers)
- https://platform.claude.com/docs/en/build-with-claude/streaming (error events)

# Claude API changelog (condensed)

> As of 2026-11-17. Source: platform.claude.com/docs (EN).

Condensed from the Claude Platform release notes, newest first. Only API-relevant items are kept: model launches,
GA/beta transitions, beta headers, prices, deprecations/retirements, new endpoints/tools. Console-only,
Compliance/Admin-API and most Managed Agents items are compressed to one line or omitted.
**Bold** = affects what UzExam uses: `claude-sonnet-5-5`, `claude-opus-5`, `claude-haiku-4-5`, `claude-sonnet-4-6`
(from 10-29 also `claude-opus-5-5`: mentor chat runs on Sonnet/Opus 5.5), the Python SDK, prompt caching, Message
Batches, structured outputs, effort/thinking, web search/fetch.

---

## Last 60 days (since 2026-08-18) — quick scan

| Date | Change | Impact for us |
|---|---|---|
| docs (10-29→11-17) | Changes with **no release-note entry**: rate-limit table — RPM for Fable 5.x, **Opus 5.5, Sonnet 5.5, Haiku 5.5** raised to 4,000 / 10,000 / 13,000 (Start/Build/Scale; was 1,000 / 5,000 / 10,000), ITPM/OTPM same; new **Ramp limits** section (`error.details.error_code: "ramp_limit_exceeded"`, cache reads don't count, Batches exempt); `api/completions` reference pages removed; Fable 5.1 and Haiku 4.5 pages now "Active (legacy)" | More RPM headroom for regen/qgen; distinguish ramp 429 from rate-limit 429 in retry logic |
| 11-17 | **Linked billing** (beta `user-profiles-billing-2026-10-01`): end customers link their Claude org via OAuth; per-request `billing_policy` picks who pays; not on Batches | — |
| 11-16 | **Text watermark** now on output of Opus 4.6, Opus 4.5, Sonnet 4.5, **Haiku 4.5**; a non-default `temperature`/`top_p`/`top_k` may remove it | Haiku 4.5 classifiers with `temperature=0`: output just might not carry the watermark — no functional effect |
| 11-12 | Self-hosted Claude Managed Agents (whole service on own infra; access via account team) | — |
| 11-09 | **Claude Fable 5.2** (`claude-fable-5-2`) + Mythos 5.2 (verified orgs): 1M ctx, 128k out, always-on adaptive thinking, default effort `high`, **$8 / $40** (Fable 5.1: $10/$50), cache read $0.20 (0.025x), 5m write $10, 1h write $16, batch $4/$20, fast mode $16/$80 (no beta header); own rate-limit bucket; retirement not sooner than 2027-11-09; 30-day retention required (no ZDR); structured outputs not available in CMEK orgs | Strictly cheaper than Fable 5.1 → replace the `claude-fable-5-1` price row / add `claude-fable-5-2` row before use |
| 11-09 | Fable 5.2 breaking vs 5.1: prefix check enforced for **all** accounts; only Fable/Mythos 5.2 read Fable 5.2 thinking blocks (other models drop them silently); `computer_20251124` → 400 except Bedrock; advisor for a Fable 5.2 executor must be Fable/Mythos 5.2. Unchanged: forced `tool_choice` → 400, thinking can't be disabled. Fallback targets: Opus 4.8, Opus 5 | Single-shot JSON calls unaffected |
| 11-05 | IP allowlist for orgs (beta, Console, ≤1,000 ranges; blocked call → 403 `permission_error`); Compliance API security posture (Enterprise); Admin API sign-out-everywhere (Enterprise) | IP allowlist = optional hardening for our API key (server IP) |
| 11-03 | Text watermark on Mythos 5, Opus 4.7, **Sonnet 4.6** (non-default sampling may remove it on Sonnet 4.6) | — |
| 11-02 | **Message threads** (beta `message-threads-2026-08-12`): conversation kept server-side; later turns send only new messages + `previous_message_id`; expires 5 min after last request; not ZDR-eligible | Possible TTFT win for long mentor chats |
| 10-30 | **Fast mode for Opus 4.8 deprecated, removed 2026-11-30** (→ Opus 5.5 fast mode) | We don't use fast mode |
| 10-29 | **Usage and Cost Analytics API** (beta `analytics-usage-cost-2026-08-24`): `/v1/organizations/analytics/usage` and `/cost`, group by model/workspace/key/actor; old Usage & Cost API and Enterprise usage/cost reports become **legacy** (still supported) | Reconciliation of `AIUsageLog` should target the new endpoints if built |
| 10-28 | Max request size for Messages and Token Counting raised **32 MB → 128 MB** (first-party) | — |
| docs (10-18→10-29) | Changes with **no release-note entry**: web fetch gains a `url_sources` parameter (all versions incl. `_20260209`); structured outputs now listed as GA on Claude in Amazon Bedrock (earlier "not on Bedrock" notes for the 5.5 models are gone); Admin API can **set workspace rate-limit overrides** (`POST /v1/organizations/workspaces/{id}/rate_limits/{rate_limit_id}`); CMEK docs split into 8 pages; `claude-on-vertex-ai` page removed (→ `claude-models-on-google-cloud/*`) | `url_sources` optional hardening for our fetch calls |
| 10-23 | Claude Tag API (beta `experimental-claude-tag-2026-10-21`, `/v1/organizations/claude_tag/…`): Claude-in-Slack settings per channel/workspace, effective settings, Access bundles; **Claude Enterprise only** (scoped Admin key from claude.ai), not for Console orgs | — |
| 10-22 | **Claude Models on Google Cloud (Anthropic managed)**: the Claude API run by Anthropic and reached through a GCP project (`claude.googleapis.com`, IAM roles `roles/claude.*`, Google credentials only — no API keys); billed in CCUs ($0.01) on Google Cloud Marketplace; Batches, structured outputs, caching, web search/fetch, Files/Skills, Managed Agents work; fast mode for Opus 5.5 there. The old Vertex offering is now called "Claude Models on Google Cloud (Google managed)" | Billed via Google Cloud Marketplace; per our GCP account the Startups credits cover only Google's own models, so not this. We stay on 1st party |
| 10-21 | **API version `2026-10-21`**: `temperature`/`top_p`/`top_k` → 400 on every model, even at the default value; a `document` block directly in an `assistant` message → 400; a non-empty `citations` array on a `text` block in a `user` message (also inside `search_result`) → 400; Admin / Enterprise-Analytics fields renamed (`roles`→`role_ids`, `group_id`→`rbac_group_id`, RBAC role `name`→`display_name`, rate-limit `group_type`→`group.type`, API-key `workspace_id`→`scope`, `actor.email`→`actor.email_address`, `summaries`→`data`). `2023-06-01` keeps working; on Bedrock the new version exists only for Claude 4.7+ | **Our `anthropic==0.97.0` still sends `2023-06-01`, so nothing breaks until we upgrade** |
| 10-21 | **New SDK majors send `2026-10-21` by default**: Python 2.0.0, TypeScript 1.0.0, C# 13.0.0, Go 2.0.0 (`/v2` module path), Java 3.0.0, PHP 1.0.0, Ruby 2.0.0, `ant` CLI 2.0.0. Breaks independent of the API version: `MessageParam` becomes a union of per-role types, the API key goes in `Authorization: Bearer` (not `X-Api-Key`), one credential per client (two → error), `betas` removed from non-beta Models methods, client-side compaction removed (TS/Ruby), Text Completions removed (TS/Go/Java/Ruby/CLI). License MIT → Apache 2.0 | **Python 0.97.0 → 2.x = the 1.0 breaks (08-20) plus these; keep 0.97.0 pinned until a migration is planned** |
| 10-21 | User profiles gain `enforcement_status` (`unrestricted`/`restricted`/`banned`; the API reference also lists `pending`) and `enforcement_actions[]`, plus an `enforcement_status[]` list filter; hidden when a `user-profiles-2026-09-04`-or-older beta header is sent | — |
| 10-20 | **User profiles GA** (`/v1/user_profiles`, header `anthropic-user-profile-id`, SDK `user_profile_id=`): say which end customer a request is for, so a safety restriction/ban hits that profile instead of the whole org; free | Optional for mentor chat (user-written prompts) |
| 10-20 | Organization webhooks (beta `webhooks-2026-10-07`, Admin API `/v1/organizations/webhooks`): events `user_profile.enforcement_action_opened` / `_resolved`; access through the account team; event delivery not live yet | — |
| 10-20 | Inference hooks GA (Claude Enterprise) | — |
| 10-20 | **Org admins can turn web fetch off** (Console → Capabilities) → a Messages request that includes the web fetch tool gets a 400; with fetch on, org-level allowed/blocked domains for fetch also apply. Managed Agents `web_fetch`/`web_search` now obey the org lists | **Research calls must treat that 400 as "fetch unavailable", not retry** |
| 10-15 | Models API `capabilities.thinking.types.between_tools` reports whether a model accepts `thinking:{type:"between_tools"}` | **Probe it before relying on `between_tools` (Sonnet 5.5)** |
| 10-15 | Fast mode GA (no research preview, no `fast-mode-2026-02-01` header) for **Opus 5.5** only; Opus 5 / Opus 4.8 fast mode stays research preview (header still required) | Opus 5 fast mode still needs header |
| 10-14 | OpenTelemetry export (beta) for Messages API + Managed Agents; SDK spans in Python etc.; destination set in Console | Optional observability |
| 10-07 | **Sonnet 5.5 cache-read price cut: $0.20 → $0.10 /MTok (0.05x base input, was 0.1x)**; writes unchanged | **Direct saving on our cached ~1.5k system prompt** |
| 10-07 | **Claude Haiku 5.5** (`claude-haiku-5-5`) launched: 1M ctx, 128k out, adaptive thinking + effort | Successor candidate for **Haiku 4.5** |
| 10-07 | **Haiku 4.5 → 5.5 breaking:** `budget_tokens`, `temperature`/`top_p`/`top_k`, assistant prefill → 400; `computer_20250124` → 400; replaying thinking blocks after `system`/`tools`/history edit → 400; adaptive thinking ON by default (text omitted unless `thinking.display:"summarized"`); no structured outputs on Bedrock | **Must migrate code, not just swap model id** |
| 10-07 | SDK (Py/TS) beta classes for browser-use / computer-use toolsets | — |
| 10-07 | Max/Team plans include monthly API credits | — |
| 10-07 | Managed Agents: `limited` networking `allowed_hosts` now also gates `web_search`/`web_fetch`; `web_fetch` only fetches URLs already seen in session (`url_not_in_prior_context`) | Managed Agents only, not Messages API |
| 10-06 | Models API: `capabilities.server_tools` (web search / code execution acceptance per model) | Can probe web-tool support |
| 10-05 | Models API: `capabilities.thinking.types.disabled` | Can probe whether thinking can be turned off |
| 10-01 | Models API: `line` field (e.g. `opus`) | — |
| 09-30 | **Sonnet 4.5 (`claude-sonnet-4-5-20250929`) deprecated, retirement 2026-11-30** → migrate to Sonnet 5.5 | Check no code still points at 4.5 |
| 09-30 | Admin API out of beta in SDKs (`client.organization`; Python SDK 1.10.0) | — |
| 09-28 | **Claude Sonnet 5.5** (`claude-sonnet-5-5`) launched (all clouds) | **Our main bulk model** |
| 09-28 | **Sonnet 5 → 5.5 breaking:** turn off up-front thinking with `thinking:{"type":"between_tools"}` (not `disabled`), at effort ≤ `high`; forced `tool_choice` (`any`/`tool`) → 400; thinking blocks bound to model+conversation; `computer_20251124` rejected on API/Vertex; advisor rejects Opus 4.8/4.7/Sonnet 5 | **Use `output_config.format` / strict tools, never forced tool_choice** |
| 09-28 | **Sonnet 5.5 thinking blocks are account-bound** — replayed from another account they are silently dropped | Don't share thinking history across keys/orgs |
| 09-24 | Refusals before any output are billed again for `stop_details.category` `bio`, `frontier_llm`, `reasoning_extraction`; other early refusals still free | Minor cost accounting |
| 09-23 | **Cache diagnostics GA** — no `cache-diagnosis-2026-04-07` header; opt in with `diagnostics` object; responses always carry `diagnostics` (`null` if not requested) | **Use to debug low cache-hit rates** |
| 09-22 | **Claude Opus 5.5** (`claude-opus-5-5`): 1M ctx, 128k out, always-on adaptive thinking, **$4 / $20** per MTok (Opus 5 is $5/$25) | Cheaper than Opus 5 |
| 09-22 | Opus 5.5: `thinking` disabled/enabled → 400 (omit field, steer with effort); forced `tool_choice` → 400; computer use needs `computer_toolset_20260801` on API/Vertex | — |
| 09-22 | Fast mode (research preview) for Opus 5.5 | — |
| 09-22 | **Tools defined inside mid-conversation system messages** (beta `inline-tools-2026-09-15`): `tool_addition` block with full definition → add/change tools **without invalidating prompt cache**; MCP toolsets with `mcp-client-2026-09-15` | Cache-friendly tool changes |
| 09-18 | Cache diagnostics: with beta header, `diagnostics` always present (`null` if not requested) | superseded by 09-23 GA |
| 09-14 | **On-demand compaction** (beta `compact-2026-09-04`): top-level `compaction` param → signed `compaction` block replaces earlier messages; can keep recent turns verbatim | Long mentor chats |
| 09-14 | `thinking-binding-controls-2026-08-01`: `input_transformations` gains `thinking_mismatch_allowed` | — |
| 09-10 | Managed Agents `auto` permission policy; `ant beta:sessions connect` (CLI 1.32.0) | — |
| 09-09 | **Cache diagnostics fingerprint stored only when request includes `diagnostics`**; include it every turn (`"previous_message_id": null` on first) | Cache-debug gotcha |
| 09-03 | `ant apply` (resources as code, `claude-lock.json`); **per-message effort** also on Google Cloud (Fable 5.1, Mythos 5.1, **Opus 5**) | — |
| 09-01 | **Claude Fable 5.1** (`claude-fable-5-1`) + Mythos 5.1 (Glasswing): 1M ctx, 128k out, adaptive thinking, $10/$50, **cache reads $0.25 (0.025x)** | — |
| 09-01 | Fable 5.1: forced `tool_choice` → 400; thinking-block prefix check (400 for new accounts ≥ 2026-08-31); `thinking-binding-controls-2026-08-01` header (`prefix_mismatch_behavior`, `input_transformations`) | — |
| 09-01 | **Per-message effort** (beta `mid-conversation-output-config-2026-07-01`) on Fable 5.1, Mythos 5.1, **Opus 5**: `role:"system"` message with `output_config.effort` inside `messages`, **cache preserved** | Change effort mid-chat without cache loss |
| 09-01 | **Turn-scoped system messages** (beta `mid-conversation-system-clear-at-2026-08-21`): `clear_at:"next_user_message"`, no accumulation, **no cache invalidation** | Per-turn reminders |
| 09-01 | **`thinking.display:"updates"`** (beta `thinking-display-updates-2026-08-18`) — progress text between tool calls | — |
| 09-01 | Fable 5.1 watermarking; 30-day retention required (no ZDR); `anthropic-version` header now shown for Enterprise Admin/Analytics/Compliance endpoints | — |
| 08-27 | SDKs (Python 1.2.0…): `client.beta.files` / `client.beta.skills` stop sending beta headers; `BetaSkill` → `BetaContainerSkill`; personal & service-account API keys in Console | — |
| 08-26 | Admin API in SDKs/CLI under `client.beta.organization` | — |
| 08-20 | **Python SDK v1.0**: HTTP layer `httpx` → `httpx2` (API-compatible fork; `httpx2.alias_httpx()` for tracing/mocking libs); **Python ≥ 3.10**; **removes `temperature`/`top_p`/`top_k` on Messages methods**, legacy Text Completions, tool-runner `compaction_control`; async `.with_raw_response` needs `await response.parse()`; `AnthropicBedrock` errors without region | **Breaking for our backend on upgrade** |
| 08-20 | Computer/browser toolsets on Google Cloud (Fable 5, Mythos 5, **Opus 5**, Sonnet 5, Opus 4.8) | — |
| 08-19 | Computer use GA as `computer_toolset_20260801` (batch actions, zoom default, `configs`); new **browser use tool** `browser_toolset_20260801`; Files API GA (no `files-api-2025-04-14`; `expires_in_seconds`/`expires_at`, `page`/`next_page`, `ids[]`); Agent Skills / `/v1/skills` GA (no `skills-2025-10-02`); Enterprise user-mgmt GA | — |
| 08-19 | Managed Agents: `allowed_domains`/`blocked_domains` for `web_search`/`web_fetch` in `agent_toolset_20260401` `configs`; memory stores in self-hosted sandboxes | Managed Agents only |
| 08-18 | Console Workbench renamed **playground** | — |

---

## 2026 (full condensed list, newest first)

### November 2026
- **11-17** — Linked billing beta (`user-profiles-billing-2026-10-01`, `billing_policy`).
- **11-16** — Text watermark on Opus 4.6/4.5, Sonnet 4.5, Haiku 4.5.
- **11-12** — Self-hosted Claude Managed Agents.
- **11-09** — **Claude Fable 5.2 / Mythos 5.2** ($8/$40, cache read $0.20, fast mode $16/$80; prefix check for all
  accounts; thinking blocks readable only by Fable/Mythos 5.2; `computer_20251124` rejected except Bedrock; advisor pairing;
  30-day retention; Dreams supports Fable 5.2).
- **11-05** — IP allowlist (beta); Compliance API security posture (beta, Enterprise); Admin API sign-out (beta, Enterprise).
- **11-03** — Text watermark on Mythos 5, Opus 4.7, Sonnet 4.6.
- **11-02** — Message threads (beta `message-threads-2026-08-12`).
- **Docs-only (10-29 → 11-17):** higher RPM for Fable 5.x / Opus 5.5 / Sonnet 5.5 / Haiku 5.5; Ramp limits section;
  Completions reference pages removed; Fable 5.1 marked legacy. No price change for existing models; no new model
  deprecation (Haiku 4.5 still Active (legacy), Sonnet 4.5 retires 2026-11-30, Opus 4.5 earliest 2026-11-24).

### October 2026
- **10-30** — Fast mode on Opus 4.8 deprecated; removal 2026-11-30.
- **10-29** — Usage and Cost Analytics API beta; Usage & Cost API + Enterprise usage/cost reports → legacy.
- **10-28** — Messages / Token Counting max request size 32 MB → 128 MB.
- **Docs-only, 10-18 → 10-29 (no release note):** web fetch `url_sources` parameter; structured outputs listed as GA on
  Claude in Amazon Bedrock; workspace rate-limit overrides settable via Admin API; CMEK docs split into sub-pages;
  `build-with-claude/claude-on-vertex-ai` removed in favour of `claude-models-on-google-cloud/{overview,anthropic-managed,google-managed}`.
- **10-23** — Claude Tag API beta (`experimental-claude-tag-2026-10-21`; Enterprise only; `/v1/organizations/claude_tag/`;
  Admin key with `read:claude_tag` / `write:claude_tag`).
- **10-22** — **Claude Models on Google Cloud (Anthropic managed)** launched (Anthropic-run Claude API through your GCP
  project; Google Cloud IAM; Google Cloud Marketplace billing); fast mode for Opus 5.5 there. The Vertex offering is
  renamed "Claude Models on Google Cloud (Google managed)".
- **10-21** — **API version `2026-10-21`** (sampling params removed → 400 at any value; `document` blocks in assistant
  turns → 400; `citations` on user-turn text → 400; Admin/Analytics field renames). **SDK majors defaulting to it:**
  Python 2.0.0, TS 1.0.0, C# 13.0.0, Go 2.0.0, Java 3.0.0, PHP 1.0.0, Ruby 2.0.0, `ant` 2.0.0 — with extra
  version-independent breaks and an Apache 2.0 license. User profiles get `enforcement_status` / `enforcement_actions`.
- **10-20** — **User profiles** (`/v1/user_profiles`, `anthropic-user-profile-id`). Organization webhooks beta
  (`webhooks-2026-10-07`). Inference hooks GA (Enterprise). **Org-level web fetch switch + domain lists** (400 when off);
  Managed Agents follow the org's web search / web fetch settings.
- **10-15** — Models API `capabilities.thinking.types.between_tools`. Fast mode out of research preview for Opus 5.5 (no `fast-mode-2026-02-01` needed; default fast-mode rate limit in Start/Build/Scale); also on Foundry. **Opus 5** / Opus 4.8 fast mode still research preview + header. Compliance API `user_preferences` endpoint (beta).
- **10-14** — OpenTelemetry export (beta). Managed Agents scheduled deployments on Claude Platform on AWS.
- **10-09** — Managed Agents dynamic workflows (beta, `managed-agents-2026-04-01`; `multiagent_20261001`, `workflow_run.*` events).
- **10-08** — Compliance API: unified-experience chats; Claude Docs as Word (beta).
- **10-07** — **Sonnet 5.5 cache reads → $0.10/MTok (0.05x).** **Claude Haiku 5.5 launched; migration from Haiku 4.5 is breaking** (see table). SDK browser/computer toolset classes. Max/Team API credits. Managed Agents web-tool host restrictions + `web_fetch` prior-context rule; 400 if a web tool's `allowed_domains` entry is outside `allowed_hosts`.
- **10-06** — Models API `capabilities.server_tools` (**web search**/code execution support per model).
- **10-05** — Models API `capabilities.thinking.types.disabled`.
- **10-01** — Models API `line` field. Dreams supports Opus 5.5, Fable 5.1, **Sonnet 5.5**.

### September 2026
- **09-30** — **Sonnet 4.5 deprecated (retire 2026-11-30).** Admin API GA in SDKs (Python 1.10.0, TS 0.130.0, CLI 1.37.0).
- **09-28** — **Claude Sonnet 5.5 launched**; 5 breaking changes vs Sonnet 5 (`between_tools` instead of `disabled`, forced tool_choice 400, model/conversation-bound thinking, no `computer_20251124` on API/Vertex, advisor restrictions); **account-bound thinking blocks**.
- **09-24** — Early-refusal billing resumed for `bio`/`frontier_llm`/`reasoning_extraction`. Compliance API changes (Office agents GA; Activity Feed drops file names/titles).
- **09-23** — **Cache diagnostics GA** (header optional; `diagnostics` always in response).
- **09-22** — **Claude Opus 5.5** ($4/$20, 1M, 128k, always-on adaptive thinking; thinking param → 400; forced tool_choice → 400). Fast mode research preview for it. **Inline tool definitions in mid-conversation system messages** (`inline-tools-2026-09-15`; with MCP `mcp-client-2026-09-15`).
- **09-18** — Cache diagnostics response-shape tweak; Compliance API Claude-in-Chrome transcripts.
- **09-14** — **Compaction on demand** (`compact-2026-09-04`). `thinking_mismatch_allowed` in `input_transformations`.
- **09-10** — Managed Agents `auto` permission policy; CLI `sessions connect`.
- **09-09** — **Cache diagnostics: send `diagnostics` on every turn** or no fingerprint is stored (`previous_message_not_found`).
- **09-03** — `ant apply`. **Per-message effort** on Google Cloud (incl. **Opus 5**).
- **09-01** — **Claude Fable 5.1** + Mythos 5.1 ($10/$50, **cache reads 0.025x**); forced tool_choice unsupported; thinking-block prefix check; **per-message effort beta** (`mid-conversation-output-config-2026-07-01`) on Fable 5.1/Mythos 5.1/**Opus 5**; **turn-scoped system messages** (`mid-conversation-system-clear-at-2026-08-21`); **`thinking.display:"updates"`** (`thinking-display-updates-2026-08-18`); watermarking + C2PA; 30-day retention.

### August 2026
- **08-27** — SDK beta Files/Skills clients drop beta headers; personal/service-account keys.
- **08-26** — Admin API in SDKs (beta namespace); Compliance session endpoints GA for Cowork/Claude Code.
- **08-20** — **Python SDK v1.0** (httpx2, Py ≥ 3.10, sampling params removed from Messages methods). Computer/browser toolsets on Google Cloud.
- **08-19** — Computer use GA (`computer_toolset_20260801`); browser use tool (`browser_toolset_20260801`) for Fable 5, Mythos 5, **Opus 5**, Sonnet 5, Opus 4.8; **Files API GA**; **Agent Skills GA**; Enterprise user-mgmt GA; Managed Agents web-tool domain restrictions.
- **08-18** — Workbench → playground.
- **08-11** — `anthropic-workspace-id` response header. Compliance API local-session transcripts (beta).
- **08-10** — Sonnet 5 intro price ($2/$10) made permanent; planned rise to $3/$15 cancelled.
- **08-07** — Managed Agents: session budgets (`budget_reached`), advisor in roster, `inference_geo`, skills from GitHub repo.
- **08-05** — **Opus 4.1 retired** (`claude-opus-4-1-20250805` → error). Inference hooks (Enterprise beta).
- **08-01** — Dreams supports **Opus 5**.

### July 2026
- **07-24** — **Claude Opus 5** (`claude-opus-5`): 1M ctx (default = max), 128k out, thinking on by default, **$5/$25**. **Breaking: `thinking:{"type":"disabled"}` only allowed at effort ≤ `high`** (400 at `xhigh`/`max`). **Full effort ladder `low`/`medium`/`high`/`xhigh`/`max`.** **Mid-conversation tool changes** beta (`mid-conversation-tool-changes-2026-07-01`) on Fable 5, Mythos 5, Opus 4.8, Opus 5 — **cache preserved**. `fallbacks: "default"` mode (beta `server-side-fallback-2026-07-01`). Fast mode removed for Opus 4.7 (`speed:"fast"` → error).
- **07-22** — Managed Agents: `effort` in agent `model` object; env/memory-store webhooks; `initial_events`; optional `version` on update; thread-level event deltas.
- **07-17** — Legacy Workbench and `/v1/experimental/{generate,improve,templatize}_prompt` retired on 2026-08-17.
- **07-15** — Mid-conversation system messages on Fable 5, Mythos 5, Opus 4.8 (API, Bedrock, Vertex), no header.
- **07-14** — Admin API Enterprise user management (beta `ce-user-management-2026-07-13`).
- **07-10** — Dreams supports Fable 5, Sonnet 5.
- **07-08** — API key expiration (`expires_at`).
- **07-02** — `agent-memory-2026-07-22` header for memory-store listing (replaces `managed-agents-2026-04-01` there).
- **07-01** — Fable 5 / Mythos 5 access restored.

### June 2026
- **06-30** — **Claude Sonnet 5** (`claude-sonnet-5`), $2/$10 (made standard 08-10), 1M ctx, 128k out, same features as **Sonnet 4.6** except Priority Tier. Breaking: **adaptive thinking on by default; manual `budget_tokens` → 400 (was deprecated on Sonnet 4.6)**; non-default `temperature`/`top_p`/`top_k` → 400; **new tokenizer ≈ +30% tokens**. Managed Agents event deltas, backward pagination, per-session overrides, vault `injection_location`, more webhooks.
- **06-29** — Fast mode removed for Opus 4.6 (falls back to standard speed, no error; `usage.speed` reports it).
- **06-26** — **Rate limits raised**; Sonnet/Haiku limits now equal Opus at every tier; tiers consolidated to **Start / Build / Scale**.
- **06-25** — Opus 4.7 fast mode deprecated (removed 07-24).
- **06-22** — MCP tunnels API moved to `/v1/tunnels` (`mcp-tunnels-2026-06-22`).
- **06-18** — SDK support for `code_execution_20260120` (REPL persistence; minimum for programmatic tool calling); no header.
- **06-15** — **Sonnet 4 and Opus 4 (20250514) retired.**
- **06-11** — `code_execution_20260521` (discloses 90 s per-cell limit). **`web_search_20260318` / `web_fetch_20260318` with `response_inclusion`** (drop consumed result blocks from the response); no header.
- **06-10** — Self-hosted sandbox `/work` endpoint on Claude Platform on AWS.
- **06-09** — **Claude Fable 5** + Mythos 5 (Glasswing): 1M, 128k, adaptive-only thinking (`disabled`, `budget_tokens`, prefill → 400), `thinking.display` default `"omitted"`; Opus-4.7 tokenizer (≈ +30% tokens); safety classifiers → `stop_reason:"refusal"`, early refusals not billed; `fallbacks` param beta (**not supported on Message Batches**); `stop_details.category` adds `reasoning_extraction`; 30-day retention. Managed Agents scheduled deployments, env-var credentials. Swift package for Apple Foundation Models (beta).
- **06-05** — Opus 4.1 deprecation announced (retired 08-05).
- **06-02** — Advisor tool `max_tokens`. Refusals with no output not billed.

### May 2026
- **05-29** — Managed Agents webhooks/multiagent/self-hosted sandboxes on Claude Platform on AWS.
- **05-28** — **Claude Opus 4.8** (1M default, 128k out). Mid-conversation system messages launched (no header). `stop_details` documented (`cyber`/`bio`/`null`). **Effort defaults to `high` on Opus 4.8. Prompt-cache minimum 1,024 tokens on Opus 4.8.** Adaptive thinking triggers only when needed. Hi-res images (2576 px). Task budgets, advisor, computer use support. Fast mode research preview; sampling params → 400. Opus 4.6 fast mode deprecated.
- **05-27** — **`usage.output_tokens_details.thinking_tokens`** in responses (streaming: final `message_delta` only).
- **05-19** — MCP tunnels research preview; Managed Agents self-hosted sandboxes; large tool outputs spilled to file.
- **05-18** — **Web search returns richer SEC filing data.**
- **05-13** — **Cache diagnostics public beta** (`cache-diagnosis-2026-04-07`; `diagnostics.previous_message_id` → `cache_miss_reason`).
- **05-12** — Fast mode for Opus 4.7.
- **05-11** — **Claude Platform on AWS** (Messages, Files, **Batches**, Managed Agents, Skills, tools via AWS endpoints/IAM).
- **05-06** — Managed Agents multiagent + Outcomes public beta; webhooks; Dreams research preview (`dreaming-2026-04-21`).
- **05-04** — Workload Identity Federation (OIDC instead of static keys).

### April 2026
- **04-30** — 1M-context beta (`context-1m-2025-08-07`) retired for Sonnet 4.5 / Sonnet 4 (200k cap; 1M on **Sonnet 4.6**/Opus 4.6 at standard price).
- **04-29** — Claude API Agent Skill (open source).
- **04-24** — Rate Limits API (admin).
- **04-23** — Managed Agents memory public beta.
- **04-20** — **Haiku 3 retired** (→ Haiku 4.5).
- **04-16** — **Claude Opus 4.7** ($5/$25; breaking changes; new tokenizer). Bedrock Messages API open to all (Opus 4.7, **Haiku 4.5**; 27 regions). Task budgets beta (`task-budgets-2026-03-13`). Hi-res images up to 2576 px (≈ 3x image tokens). **`xhigh` effort level** added.
- **04-14** — Sonnet 4 / Opus 4 deprecation (retired 06-15).
- **04-09** — Advisor tool public beta (`advisor-tool-2026-03-01`).
- **04-08** — **Claude Managed Agents** public beta (`managed-agents-2026-04-01`); `ant` CLI.
- **04-07** — Claude Mythos Preview (Glasswing, invite-only); Messages API on Bedrock research preview.

### March 2026
- **03-30** — **Message Batches `max_tokens` up to 300k** for Opus 4.6 and **Sonnet 4.6** (beta `output-300k-2026-03-24`). Sonnet 4.5/4 1M beta retirement announced.
- **03-18** — Models API returns `max_input_tokens`, `max_tokens`, `capabilities`.
- **03-16** — **`thinking.display: "omitted"`** (empty thinking text, signature kept; billing unchanged).
- **03-13** — **1M context GA for Opus 4.6 and Sonnet 4.6** at standard pricing; dedicated 1M rate limits removed; media limit 100 → 600 images/PDF pages per request (1M ctx).

### February 2026
- **02-19** — **Automatic prompt caching** (single top-level `cache_control`; cache point moves forward automatically). **Sonnet 3.7 and Haiku 3.5 retired** on API (Haiku 3.5 stays on Bedrock/Vertex). Haiku 3 deprecation (retire 04-20).
- **02-17** — **Claude Sonnet 4.6** launched (extended thinking, 1M beta). **Code execution free when used with web search/web fetch.** **Web search and programmatic tool calling GA (no header). Web search/fetch dynamic filtering** (code execution filters results before they hit context). **Web fetch**, code execution, tool search, tool-use examples, memory tool: no beta header.
- **02-07** — Fast mode research preview for Opus 4.6 (`speed`, up to 2.5x, premium price).
- **02-05** — **Claude Opus 4.6**: adaptive thinking recommended (`thinking:{type:"adaptive"}`), **manual `budget_tokens` deprecated**, no prefill. **Effort parameter GA** (no header). Compaction API beta. Data residency `inference_geo` (US-only 1.1x for models after 2026-02-01). 1M beta for Opus 4.6; long-context pricing > 200k. Fine-grained tool streaming GA.

### January 2026
- **01-29** — **Structured outputs GA** on Claude API for Sonnet 4.5, Opus 4.5, **Haiku 4.5**: no beta header, **`output_format` moved to `output_config.format`**, wider schema support, faster grammar compilation (still beta on Bedrock/Foundry).
- **01-12** — console.anthropic.com → platform.claude.com redirect.
- **01-05** — Opus 3 retired.

---

## 2025 and earlier (compressed)

**Late 2025**
- 2025-12-19 Haiku 3.5 deprecation · **12-04 structured outputs support Haiku 4.5**.
- 2025-11-24 Opus 4.5; programmatic tool calling + tool search tool (beta); **effort parameter beta (Opus 4.5)**; SDK client-side compaction for `tool_runner`.
- 2025-11-21 search-result blocks on Bedrock · 11-19 docs moved to platform.claude.com/docs · 11-18 Claude in Microsoft Foundry (incl. 5-min and 1-hour caching).
- **2025-11-14 structured outputs public beta** (`structured-outputs-2025-11-13`; Sonnet 4.5, Opus 4.1): JSON outputs + strict tool use.
- 2025-10-28 Sonnet 3.5 retired; Sonnet 3.7 deprecation; context editing gains `clear_thinking_20251015`.
- 2025-10-16 Agent Skills beta (`skills-2025-10-02`; `/v1/skills`; needs code execution).
- **2025-10-15 Claude Haiku 4.5 launched.**
- 2025-09-29 Sonnet 4.5; global-endpoint pricing for Bedrock/Vertex; stop reason `model_context_window_exceeded`; memory tool beta; context editing beta.
- 2025-09-17 SDK tool helpers / tool runner (beta) · 09-16 Claude brand unification (endpoints unchanged).
- **2025-09-10 web fetch tool beta**; Claude Code Analytics API · 09-08 C# SDK beta · 09-05 rate-limit charts · 09-03 citable docs in tool results · 09-02 code execution v2 (Bash + files).
- 2025-08-27 PHP SDK beta · 08-26 1M ctx on Vertex · 08-19 request IDs in error bodies · 08-18 Usage & Cost API.
- **2025-08-13 1-hour prompt-cache TTL GA (no header)**; Sonnet 3.5 deprecation · 08-12 1M ctx beta for Sonnet 4 · 08-11 acceleration limits → 429 instead of 529 · 08-08 search-result blocks GA · 08-05 Opus 4.1 (only one of `temperature`/`top_p`).

**Mid 2025**
- 2025-07-28 `text_editor_20250728` (`max_characters`) · 07-21 Claude 2.x / Sonnet 3 retired · 07-03 search-result blocks beta · 06-30 Opus 3 deprecation · 06-11 fine-grained tool streaming beta.
- 2025-05-22 Claude Opus 4 / Sonnet 4; summarized thinking by default; interleaved thinking beta (`interleaved-thinking-2025-05-14`); Files API beta; code execution beta; MCP connector beta; default `top_p` 0.999 → 0.99; Go SDK stable.
- **2025-05-07 web search tool launched** · **05-01 `cache_control` on `tool_result`/`document.source` must sit on the parent block.**

**Early 2025**
- 2025-02-27 URL sources for images/PDFs; `tool_choice: none`; OpenAI-compatible endpoint · 02-24 Sonnet 3.7 (extended thinking); token-efficient tool use; `bash_20250124`, `text_editor_20250124`, `computer_20250124` · 02-10 `anthropic-organization-id` header.
- 2025-01-23 citations; plain-text/custom documents · **01-15 cache reads auto-use longest cached prefix** · **01-10 better prompt caching inside Message Batches** · 01-21 Claude 2/Sonnet 3 deprecation.

**2024**
- **2024-12-17 GA (no header): Models API, Message Batches (50% off), token counting, prompt caching, PDF support**; Java/Go SDK alpha · 12-19 batch delete endpoint.
- 2024-11 Admin API; ITPM/OTPM rate limits; Haiku 3.5; PDF + token counting · 10-22 computer use + upgraded Sonnet 3.5.
- **2024-10-08 Message Batches beta**; relaxed user/assistant ordering · 10-03 `disable_parallel_tool_use`.
- **2024-08-14 prompt caching beta** · 08-19 8k output on Sonnet 3.5 GA · 06-20 Sonnet 3.5 · 05-30 tool use GA.

---

## System prompts section (claude.ai consumer apps — NOT the API)

`release-notes/system-prompts/*` publishes the full system prompt used on claude.ai and the iOS/Android apps, one page
per model, with dated versions (changed text marked with `**` between versions). They contain product info,
current-date/knowledge-cutoff handling, formatting and behavior guidance. **They do not apply to the Claude API** —
our requests get only the system prompt we send. Useful only as prompt-writing reference.

| Model page | Dated versions |
|---|---|
| Haiku 5.5 | 2026-10-07 |
| Sonnet 5.5 | 2026-10-07, 2026-09-28 |
| Opus 5.5 | 2026-09-22 |
| Fable 5.1 | 2026-09-01 |
| Opus 5 | 2026-07-24 |
| Sonnet 5 | 2026-06-30 |
| Fable 5 | 2026-06-09 |
| Opus 4.8 | 2026-05-28 |
| Opus 4.7 | 2026-04-16 |
| Sonnet 4.6 | 2026-10-07, 2026-02-17 |
| Opus 4.6 | 2026-02-05 |
| Opus 4.5 | 2026-01-18, 2025-11-24 |
| Haiku 4.5 | 2026-10-07, 2026-01-18, 2025-11-19, 2025-10-15 |
| Sonnet 4.5 | 2026-01-18, 2025-11-19, 2025-09-29 |
| Opus 4.1 | 2025-08-05 |
| Opus 4 / Sonnet 4 | 2025-08-05, 2025-07-31, 2025-05-22 |
| Sonnet 3.7 | 2025-02-24 |
| Sonnet 3.5 | 2024-11-22, 2024-10-22, 2024-09-09, 2024-07-12 |
| Haiku 3.5 | 2024-10-22 |
| Opus 3 / Haiku 3 | 2024-07-12 |

---

## UzExam notes

- **API version `2026-10-21` + SDK majors (10-21):** the backend pins `anthropic==0.97.0`, which sends `2023-06-01`,
  so nothing changed for us. Moving to Python 2.x means the 1.0 breaks (08-20) plus the 2.0 ones plus the
  `2026-10-21` request rules. If a classifier relies on `temperature` (e.g. `0` on Haiku 4.5), `2026-10-21` offers no
  replacement: either eval the default sampling or keep those calls on `2023-06-01`.
- **User profiles (10-20):** optional. Mentor chat carries user-written text; a profile per user would confine a
  safety action to that user instead of the whole org. Not billable. Internal jobs (regen) send none.
- **Web fetch off switch (10-20):** if an admin disables web fetch, requests with `web_fetch_20260209` fail with a 400
  → don't retry; fall back to search-only research.
- **Sonnet 5.5 (bulk regen, ~35k calls/mo):** cache reads are now 0.05x ($0.10/MTok, since 10-07), so caching the
  fixed ~1.5k-token system prompt pays off even more. Confirm the minimum cacheable length for Sonnet 5.5 in the
  prompt-caching page; it isn't in the release notes. Debug misses with **cache diagnostics** (GA 09-23): send the
  `diagnostics` object on **every** turn (09-09 gotcha).
- **Sonnet 5.5 breaking points:** never use forced `tool_choice` (`any`/`tool` → 400). Keep structured output on
  `output_config.format` (json_schema) or strict tools. To turn off up-front thinking, use `thinking:{"type":"between_tools"}`
  at effort ≤ `high`, not `"disabled"`. Thinking blocks are bound to the account: don't replay them across API keys
  from different orgs.
- **Python SDK ≥ 1.0 (08-20):** `httpx` → `httpx2`. Build any custom `http_client`/`Timeout` from `httpx2`. Sampling
  params are gone from Messages methods. Python ≥ 3.10 is needed (prod runs 3.12, so fine). Pin the SDK major version
  and test before upgrading. Our own Django code keeps using `httpx`; only the SDK internals change.
- **Haiku 4.5:** no deprecation announced yet. Haiku 5.5 (10-07) is the successor, but moving to it is a code change:
  no `temperature`/`top_p`/`top_k`, no `budget_tokens`, no prefill, and thinking is on by default (more output
  tokens). Budget for that before switching.
- **Sonnet 4.6 (mentor chat):** no deprecation announced. It has 1M context GA (03-13) and 300k-output batches beta
  (03-30). Manual `budget_tokens` is deprecated there, so use adaptive thinking + effort. For long chats, consider
  on-demand compaction (beta `compact-2026-09-04`).
- **Opus 5:** turning thinking off is allowed only at effort ≤ `high`. Per-message effort (beta) keeps the cache.
  Opus 5.5 is cheaper ($4/$20 vs $5/$25), but on it thinking can't be disabled at all.
- **Sonnet 4.5 retires 2026-11-30.** Grep our configs and the jk-panel model registry for `claude-sonnet-4-5`.
- **Web search/fetch:** the release notes never name the `*_20260209` versions we use. The newest named versions
  are `web_search_20260318` / `web_fetch_20260318` (06-11), which add `response_inclusion` to drop consumed result
  blocks and save output tokens. Dynamic filtering (02-17) runs through code execution, which is free when paired
  with web search/fetch. You can check per-model support via Models API `capabilities.server_tools` (10-06).
- **Batches:** `fallbacks` isn't supported on Message Batches (06-09). Batches are on Claude Platform on AWS
  (05-11). The release notes show no price change for Batches in 2026; it's still 50% off.
- **Cost accounting (`meter_call`):** refusals with no output aren't billed (06-02), except categories
  `bio`/`frontier_llm`/`reasoning_extraction` since 09-24. Thinking tokens are reported in
  `usage.output_tokens_details.thinking_tokens` (05-27). Use these fields; don't estimate.

## Sources

- https://platform.claude.com/docs/en/release-notes/overview
- https://platform.claude.com/docs/en/release-notes/system-prompts/overview
- https://platform.claude.com/docs/en/release-notes/system-prompts/claude-haiku-5-5
- https://platform.claude.com/docs/en/release-notes/system-prompts/claude-sonnet-5-5
- https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-5-5
- https://platform.claude.com/docs/en/release-notes/system-prompts/claude-fable-5-1
- https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-5
- https://platform.claude.com/docs/en/release-notes/system-prompts/claude-sonnet-5
- https://platform.claude.com/docs/en/release-notes/system-prompts/claude-fable-5
- https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-4-8
- https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-4-7
- https://platform.claude.com/docs/en/release-notes/system-prompts/claude-sonnet-4-6
- https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-4-6
- https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-4-5
- https://platform.claude.com/docs/en/release-notes/system-prompts/claude-haiku-4-5
- https://platform.claude.com/docs/en/release-notes/system-prompts/claude-sonnet-4-5
- https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-4-1
- https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-4
- https://platform.claude.com/docs/en/release-notes/system-prompts/claude-sonnet-4
- https://platform.claude.com/docs/en/release-notes/system-prompts/claude-sonnet-3-7
- https://platform.claude.com/docs/en/release-notes/system-prompts/claude-sonnet-3-5
- https://platform.claude.com/docs/en/release-notes/system-prompts/claude-haiku-3-5
- https://platform.claude.com/docs/en/release-notes/system-prompts/claude-opus-3
- https://platform.claude.com/docs/en/release-notes/system-prompts/claude-haiku-3

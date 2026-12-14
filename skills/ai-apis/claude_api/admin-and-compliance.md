# Admin, usage/cost reporting, data retention and compliance

> As of 2026-11-17 (Usage and Cost Analytics API, IP allowlist, linked billing, security posture added). Source: platform.claude.com/docs (EN).

This file covers the `manage-claude/*` docs section: the Admin API and its keys, workspaces, the Usage & Cost / Rate Limits /
Spend Limits / Analytics APIs, data retention (ZDR, HIPAA), data residency (`inference_geo`), OpenTelemetry, user profiles
and organization webhooks (§13), and short notes on the enterprise-only parts (Compliance API, CMEK, WIF, inference hooks,
Access Transparency, Plugins API, Claude Tag API, App Attest).

---

## 0. Which product and key does each API need?

There are two kinds of organization, and they get different subsets of the API:

| | **Claude Console org** (Claude Platform, `platform.claude.com`), which is **us** | **Claude Enterprise org** (`claude.ai`) |
|---|---|---|
| Admin key | `sk-ant-admin01-...`, created on Console → Settings → **Admin keys**; only the org **admin** role can create one; **no scopes** (full access) | `sk-ant-api01-...` with **scopes**, created at claude.ai → Org settings → API by the primary owner |
| Workspaces, API keys, rate limits, Usage & Cost API, Claude Code Analytics | yes | no |
| Members + invites | yes | yes |
| Groups, custom roles, **Spend Limits API**, Plugins API, Enterprise Analytics API | no | yes |
| Compliance API | Activity Feed only (Admin key; Compliance API must be enabled on Console → Compliance page) | full (Compliance Access Key) |

- The Admin API does **not** work for individual accounts. You have to set up an Organization first.
- A key only manages its own org. Workspace-scoped API keys never work on Admin endpoints.
- Claude Platform on AWS: the Usage & Cost API and the Claude Code Analytics API are **not available** there (use the Console pages instead).

---

## 1. Admin API basics

The base path is `https://api.anthropic.com/v1/organizations/...`. Send `anthropic-version` on every request:
`2023-06-01`, or `2026-10-21` (what the SDK/CLI majors released 2026-10-21 send), which drops the renamed fields below.
In the Python SDK this is `client.organization.*`, and in the CLI it is `ant organization:*`.

Three kinds of credential are accepted:
1. An **Admin API key** in `x-api-key`.
2. An **OAuth bearer token with `org:admin` scope** in `Authorization: Bearer`. Get one with `ant auth login --profile admin --scope "org:admin"`; these tokens are short-lived. The service-account, federation-issuer and federation-rule endpoints accept **only** this credential.
3. A **personal or service-account key that is not scoped to a workspace**. It has the permissions of its linked account.

What you can manage:
- Org members (list, change role, remove; admins cannot be removed through the API).
- Invites (create, list, delete). Invites expire after **21 days**, and that is not configurable.
- Workspaces and workspace members.
- API keys: **list, rename and set status only**. You cannot create keys through the API, only in the Console.
- Service accounts (`svac_`), federation issuers (`fdis_`) and federation rules (`fdrl_`).
- `GET /v1/organizations/me` returns your org's `id`, `type` and `name`.

**Org roles (Console):** `user` (playground only), `claude_code_user`, `developer` (can manage API keys), `billing`, `admin`.
Owners and primary owners have every admin right.

**Enterprise user-management limits:** 100 requests/min per org, and invite creation has its own 1,200/hour.
Lists use ID-based pagination (`limit` default 20 and max 1000, `before_id`/`after_id`).

### Field renames in API version `2026-10-21`
Responses under `2026-10-21` no longer carry the old names (under `2023-06-01` both may appear):

| Endpoint(s) | Old field | New field |
|---|---|---|
| RBAC groups (create/list/retrieve/update) | `roles` | `role_ids` |
| RBAC group members (list/add, remove response) | `group_id` | `rbac_group_id` |
| RBAC roles (list/retrieve) | `name` | `display_name` |
| Org + workspace rate limits (list; set-workspace response) | `group_type` | `group.type` |
| API keys (list/retrieve/update) | `workspace_id` | `scope` — `scope.workspace_id` is the real workspace ID **even for the Default Workspace**; an all-workspaces key has `scope: {"type": "organization"}` |
| Enterprise Analytics per-user usage / cost reports | `actor.email` | `actor.email_address` |
| Enterprise Analytics activity summaries | `summaries` | `data` |

The `group_type` query parameter on the rate-limit lists and the `workspace_id` filter on the API-key list are
unchanged. Code that treated a `null` `workspace_id` as "Default Workspace" must compare `scope.workspace_id` with the
Default Workspace's ID (`GET /v1/organizations/workspaces?include_default=true`, workspace named `"Default"`).

---

## 2. API keys and authentication

### Key types

| Type | Acts as | Stops working when |
|---|---|---|
| **Personal key** | You, with your roles | You leave the org (the key is archived) or lose access to its workspace |
| **Service-account key** | A service account (`svac_`) | The service account is archived or removed from the workspace. It survives its creator leaving. |
| **Workspace key** (legacy) | Nobody; it belongs to the workspace | It expires, is disabled or deleted, or its workspace is archived |

- Anthropic prefers identity-backed keys (personal or service account) or WIF. Workspace keys still work but are now called *legacy*.
- **Header:** the docs now show `Authorization: Bearer <key>`. The legacy `x-api-key` header is still supported, and the SDK reads `ANTHROPIC_API_KEY`.
- **Multi-workspace keys:** every request must carry `anthropic-workspace-id: wrkspc_...`. If it is missing, you get a 400 `invalid_request_error`; an unknown or inaccessible workspace gives a 404. Single-workspace keys omit the header. In Python you can pass `default_headers={"anthropic-workspace-id": ...}`.
- **Expiration:** presets of 3 h, 1 d, 7 d or 30 d, a custom duration, or **Never**. An org can enforce a maximum. Warning emails go out 7 days before expiry (keys with a lifetime of 14 days or more) and 1 day before (lifetime of 7 days or more). An expired key returns `401 authentication_error` and cannot be reactivated. The Admin API shows `expires_at` (`null` means it never expires).
- **Disable vs delete:** disable is reversible (`status: "inactive"`). Delete is permanent: the key is archived but still listed.
- **Removing an identity:** removing a user from a workspace or org kills their personal keys shortly afterwards. Workspace keys keep working.

### Other authentication methods
- **Workload Identity Federation:** short-lived tokens, see §11.
- **App Attest:** iOS/macOS apps call the API directly with no shipped key. Tokens are 1-hour, workspace-scoped and Messages-only, see §11.

### Finding the workspace behind a response
Every Claude API response carries `anthropic-workspace-id`, next to `request-id` and `anthropic-organization-id`.
In Python, read it with `client.messages.with_raw_response.create(...)` and `.headers.get("anthropic-workspace-id")`.
The header is absent on Admin API calls and on 401 errors.

---

## 3. Workspaces

- **IDs and limits:** IDs look like `wrkspc_...`. An org can have at most **100** workspaces by default (archived ones don't count).
- **Default Workspace:** it cannot be renamed, archived or deleted, and **cannot have rate or spend limits**. `List Workspaces` hides it unless you pass `include_default=true`. In Usage/Cost reports and on API key objects it appears as **`workspace_id: null`** (on `2026-10-21` API-key objects have no `workspace_id`; `scope.workspace_id` shows the real Default-Workspace ID — see §1).
- **Workspace roles:** Workspace User (playground only), Limited Developer (API and keys, but no session-tracing views and no file downloads), Developer, Admin, and Billing (inherited only).
  - Org admins automatically get Workspace Admin everywhere.
  - Developers and users must be added to each workspace explicitly.
- **Resources scoped to a workspace:** Files, Message Batches and Skills. Each request runs in exactly one workspace.
- **Prompt caches are isolated per workspace** on the Claude API, Claude Platform on AWS and Microsoft Foundry. (On Bedrock and Google Cloud they are isolated per org.) Splitting one workload across workspaces therefore splits its cache.
- **Limits:** workspace **rate limits** on Usage → Rate limits → pick the workspace → Edit, **or via the Admin API** (§5; documented by 2026-10-29), and **spend limits** (monthly cap plus alert thresholds, Console only) on Settings → Workspaces → pick the workspace → Spend limits.
  - A workspace limit can be lower than the org limit but **never higher**.
  - The org-wide limit always applies, even if workspace limits add up to more.
  - An unset workspace limit equals the org limit.
- **Archiving** is irreversible. It archives every key of that workspace within seconds and preserves historical data for reporting.
- **Claude Code workspace:** created automatically the first time someone signs in to Claude Code with a Console account.
  - It holds per-user keys that you cannot create manually, and it has separate rate limits.
  - It is the only workspace that supports per-user monthly spend limits.
  - Archiving it disables Claude Code sign-in through Console billing for the whole org.
- **Workspace geo** is fixed when the workspace is created (currently only `"us"`). Inference-geo defaults are set per workspace (see §8).

---

## 4. Usage & Cost Admin API (the main reconciliation tool)

> **2026-10-29: this API is now "legacy"** (still supported). Successor: **Usage and Cost Analytics API** (beta header
> `analytics-usage-cost-2026-08-24`): `GET /v1/organizations/analytics/usage` (tokens + request counts) and
> `GET /v1/organizations/analytics/cost` (USD), same endpoints for Console and Enterprise orgs; filter/group by model,
> workspace, API key, service tier, user or service account; daily/hourly/per-minute buckets; Admin key or `org:admin`
> OAuth token (Enterprise: `read:analytics` key). Migration sections exist in the page. The Enterprise
> `usage_report`/`cost_report`/`user_*_report` endpoints are legacy too.
> Source: https://platform.claude.com/docs/en/manage-claude/usage-cost-analytics-api

### Basics
- **Authentication:** an Admin key, an `org:admin` token, or a personal or service-account key that is not scoped to a workspace.
- **Freshness:** data usually appears within **about 5 minutes** of a request finishing; occasionally it takes longer.
- **Polling:** sustained polling of once per minute is fine, and short bursts (for example while paginating) are OK.
- **Integrations:** set your own `User-Agent: App/1.0 (url)`. Partner tools exist (Datadog, Grafana, CloudZero, Vantage, Honeycomb, Harness, Tempo).

### 4.1 Usage report: `GET /v1/organizations/usage_report/messages`

**Query parameters** (list parameters use bracket syntax, e.g. `models[]=a&models[]=b`):

| Param | Values / notes |
|---|---|
| `starting_at` (required) | RFC 3339. Buckets are snapped to the minute/hour/day in **UTC**. |
| `ending_at` | Buckets that end before this time are returned. |
| `bucket_width` | `1m` / `1h` / `1d` (default `1d`) |
| `limit` | Number of buckets per page. `1m`: default 60, max 1,440. `1h`: default 24, max 168. `1d`: default 7, max **31**. |
| `group_by[]` | `model`, `api_key_id`, `workspace_id`, `service_tier`, `context_window`, `inference_geo`, `speed`, `account_id`, `service_account_id` |
| Filters | `models[]`, `api_key_ids[]`, `workspace_ids[]`, `account_ids[]`, `service_account_ids[]`, `service_tiers[]` (`standard`, `batch`, `priority`, `priority_on_demand`, `flex`, `flex_discount`), `context_window[]` (`0-200k`, `200k-1M`), `inference_geos[]` (`global`, `us`, `not_available`), `speeds[]` (`standard`, `fast`) |
| `page` | Pass the `next_page` cursor from the previous response. |

**Response shape:**
- `data[]` holds one bucket per interval, **oldest first**, including empty buckets. Each bucket has `starting_at`, `ending_at` (exclusive) and `results[]`.
- Then `has_more` and `next_page`.

**Fields in each result:**
- **Tokens:**
  - `uncached_input_tokens`
  - `cache_read_input_tokens`
  - `cache_creation.ephemeral_5m_input_tokens`
  - `cache_creation.ephemeral_1h_input_tokens`
  - `output_tokens`
- **Server tools:** `server_tool_use.web_search_requests`.
- **Dimensions:** `model`, `api_key_id`, `workspace_id`, `service_tier`, `context_window`, `inference_geo`, `speed`, `account_id`, `service_account_id`. Each is **`null` unless you grouped by it**.
  - `workspace_id` is also `null` for the Default Workspace.
  - `api_key_id` is also `null` for Console playground or Workbench usage.

Notes:
- Uncached, cache-read and cache-write input are three **separate** counters. Total input = uncached + cache_read + both cache_creation fields.
- `inference_geo` is `not_available` for models that predate the `inference_geo` parameter (anything before Opus/Sonnet 4.6, including **Haiku 4.5**).
- **Code execution is not in the usage endpoint**; it appears only in the cost report.
- The usage report **has no dollar amounts**. Price the tokens yourself, or use the cost report.

Example call (daily usage per model):
```bash
curl "https://api.anthropic.com/v1/organizations/usage_report/messages?starting_at=2026-10-01T00:00:00Z&ending_at=2026-10-18T00:00:00Z&bucket_width=1d&limit=31&group_by[]=model&group_by[]=service_tier" \
  -H "anthropic-version: 2023-06-01" -H "x-api-key: $ANTHROPIC_ADMIN_KEY"
```

### 4.2 Cost report: `GET /v1/organizations/cost_report`

- **Daily buckets only** (`bucket_width=1d`). `limit` defaults to 7, minimum 1, maximum **31**. Uses the same `starting_at`, `ending_at` and `page` parameters as the usage report.
- `group_by[]` accepts only `workspace_id` and/or `description`. The cost report has **no model filter**.
- Each result has:
  - `amount`: a decimal **string in cents**. For example `"123.45"` means **$1.2345**. Parse it with `Decimal` and divide by 100.
  - `currency`: always `"USD"`.
  - `cost_type`: `tokens`, `web_search`, `code_execution` or `session_usage`.
  - `description`: for example `"Claude Opus 5.5 Usage - Input Tokens"`.
- **When you group by `description`**, the response also fills in parsed fields:
  - `model`
  - `token_type`: `uncached_input_tokens`, `cache_read_input_tokens`, `cache_creation.ephemeral_5m_input_tokens`, `cache_creation.ephemeral_1h_input_tokens` or `output_tokens`
  - `service_tier`: `standard` or `batch` only
  - `context_window`, `inference_geo`, `speed`

  These fields are `null` without that grouping, and `null` for non-token costs.
- **Priority Tier costs are NOT in the cost report.** Track them in the usage report with `service_tier=priority`.
- Code execution appears under the description "Code Execution Usage".

**How to get spend per model:**
1. Call `cost_report?group_by[]=description&starting_at=...&limit=31`.
2. Sum `amount` by `model`, and by `token_type` if you want the input/cache/output split.
3. Divide by 100 to get USD.

Add `group_by[]=workspace_id` if you want spend per workspace as well.

### 4.3 Pagination and FAQ
- Loop while `has_more` is true, passing `page=<next_page>` each time.
- For per-user Claude Code cost, use the Claude Code Analytics API (§7).
- With many API keys, you can track token usage per key as a proxy for cost (`group_by[]=api_key_id`).

---

## 5. Rate Limits API (read; workspace overrides writable)

- `GET /v1/organizations/rate_limits` returns org-level limits for the Messages API and related resources. Managed Agents limits are not included.
  - Optional parameters: `model=<id or alias>` (returns only the group that contains that model; 404 if no group matches) and `group_type`.
- `GET /v1/organizations/workspaces/{id}/rate_limits` returns the **workspace overrides only** by default.
  - Add `include_inherited=true` to also see the values inherited from the org. Each limit then carries `source.type` (`workspace` or `organization`) and `org_limit`.
  - Calling it for the Default Workspace returns 404.
- **Entry shape:** `group` has `type` and `id` (`rlg_...`, stable across orgs and the key to match on), plus `display_name` on model groups (label only; it can change).
  - `models[]` lists every model ID and alias that counts against the group. Several model versions share one group, e.g. "Claude Opus 4.x" covers 4.5 through 4.8.
  - `limits[]` is a list of `{type, value}`, e.g. `requests_per_minute`, `input_tokens_per_minute`, `output_tokens_per_minute`, `enqueued_batch_requests`.
  - The `group_type` response field is deprecated in favour of `group.type`: still returned on `2023-06-01`, **gone on
    `2026-10-21`** (the `group_type` query parameter stays).
- **Group types:** `model_group`, `batch`, `token_count`, `files`, `skills`, `web_search`.
- Responses are currently a single page (`next_page: null`), but loop on `next_page` anyway.
- **Setting workspace overrides** (docs by 2026-10-29, no release note): `POST /v1/organizations/workspaces/{workspace_id}/rate_limits/{rate_limit_id}`
  with `limits: [{type, value}]` (1–16 items). Types: `requests_per_minute`, `input_tokens_per_minute`,
  `input_tokens_per_minute_cache_aware`, `output_tokens_per_minute`, `tokens_per_minute`, `tokens_per_day`,
  `tool_uses_per_second`, `fast_itpmca`, `fast_otpm`; an integer sets the override, `null` clears it, unnamed types stay.
  `rate_limit_id` is the **top-level `id` of the organization entry**, not the `rlg_` id inside `group`. The lower of
  the workspace override and the org limit is enforced (a higher value is stored but has no effect); changes take
  effect within about an hour. **Org-level limits still cannot be changed by API.** Rate limits are shared across
  inference geos.
- Python: `client.organization.rate_limits.list(model="claude-sonnet-5-5")`.

---

## 6. Spend limits

- **Console orgs (us):** you can cap a **workspace's** monthly spend and set alert thresholds in the Console only (§3). There is **no API** for Console spend limits.
- **The Spend Limits API is Claude Enterprise only** (claude.ai members). It is not available to Console orgs. In brief:
  - **Scopes:** `read:spend_limits` and `write:spend_limits`. **Rate limit:** 60 requests/min per org.
  - **Prerequisite:** usage credits must be turned on.
  - **Endpoints:** `GET /v1/organizations/spend_limits/effective` (every member's resolved limit, its `source` (`user`, `seat_tier`, `rbac_group` or `organization`), and `period_to_date_spend`). `POST /v1/organizations/spend_limits` is a per-user override, an upsert keyed on `(scope, period)`, and accepts only `scope.type: "user"`. There is also `GET/DELETE /spend_limits/{spl_id}`.
  - **Increase requests:** `GET .../spend_limit_increase_requests` (status `pending`, `approved` or `denied`), plus `POST .../{slir_id}/approve` (with `amount` and optional `suppress_notification`) and `.../deny`.
  - **Units and period:** `period` is only `monthly` (resets at 00:00 UTC on the 1st). Amounts are strings in minor units (cents). `amount: null` means unlimited and `"0"` means included usage only.
  - **Cursors** are bound to the query that issued them. Changing filters mid-sequence gives a 400.

---

## 6b. New org controls (Nov 2026)

- **IP allowlist (beta, 11-05):** Console setting, IPv4/IPv6 or CIDR, ≤ 1,000 entries per org. Covers Console UI,
  Messages, Batches, Token Counting, Models, Files and more, Managed Agents, Admin/Compliance API (org-scoped key).
  A blocked API call gets **403 `permission_error`** ("Your IP address isn't in this organization's allowed range").
  Admins can lock themselves out unless the escape option is set. Docs recommend combining with key expiry or WIF.
- **Linked billing (beta, 11-17, header `user-profiles-billing-2026-10-01`):** your app's end customers link their own
  Claude org via OAuth; per request `billing_policy` decides who pays (`bill_to: "user_profile"` vs `"self"`).
  Only for customers paying Anthropic directly (not cloud-marketplace orgs). Supported on `/v1/messages`,
  `/v1/chat/completions` (count_tokens ignores it); **not** on Message Batches; billing-the-customer can't use
  billable code execution. Requests still run under *your* org's limits, retention and keys.
- **Security posture in Compliance API (beta, 11-05, Enterprise)** and **sign a member out everywhere** (Admin API
  beta, Enterprise) — not relevant to us.

## 7. Analytics APIs

- **Claude Code Analytics API** (Console, Admin key, free): `GET /v1/organizations/usage_report/claude_code?starting_at=YYYY-MM-DD` returns **one UTC day** per call.
  - `limit` defaults to 20, max 1000, and the API uses cursor pagination.
  - **Each record contains:**
    - `actor` (`user_actor.email_address` or `api_actor.api_key_name`), `customer_type` (`api` or `subscription`) and `terminal_type`
    - `core_metrics`: sessions, lines added/removed, commits, PRs
    - `tool_actions`: accepted/rejected counts for edit, multi_edit, write and notebook_edit
    - `model_breakdown[]`: tokens (input, output, cache_read, cache_creation) and `estimated_cost.amount` in cents
  - Data lags by about 1 hour. Only Claude Code usage on the first-party API is covered (not Bedrock, Vertex, Foundry or Claude Platform on AWS).
- **Claude Enterprise Analytics API** (Analytics key with `read:analytics`, under `/v1/organizations/analytics/`): engagement and adoption data, plus cost and usage reports for usage-based Enterprise plans.
  - Data starts on 2026-01-01. Cost data may be revised until about 7 days after the month ends.
  - 60 requests/min per org. **Not relevant to us.**

---

## 8. Data residency (`inference_geo`)

**Two independent settings:**
- **Inference geo** is per request, or a workspace default. It controls where inference runs.
- **Workspace geo** is fixed when the workspace is created (only `"us"` today). It controls storage at rest and endpoint processing such as image transcoding and code execution.

**The request parameter:** `inference_geo` on `POST /v1/messages` takes `"global"` (the default; inference may run anywhere) or `"us"`.
The response reports where inference actually ran in `usage.inference_geo`. The parameter also works per request inside Batch API jobs.

**Model support:** only **Claude 4.6 and later** models accept it. Sending it to Opus 4.5, Sonnet 4.5 or **Haiku 4.5** (or older) returns **400**.
It is not available on Bedrock, Google Cloud or Foundry. (On Foundry the equivalent is the "US Data Zone Standard" deployment.)

**Workspace settings** (Console, or the Admin API `data_residency` field):
- `allowed_inference_geos`: a request using a geo outside this list is rejected.
- `default_inference_geo`: used when the request omits the parameter.

Orgs that had the legacy US-only opt-out were migrated automatically to `["us"]` / `"us"`.

**Pricing:** `"us"` costs **1.1×** standard for every token category (input, output, cache write, cache read). `"global"` is standard price.
With Priority Tier, each US token draws down 1.1 tokens of committed TPM. Rate limits are shared across geos.

**Reporting:** you can `group_by[]=inference_geo` in the usage report, or read `inference_geo` in the cost report when grouping by description.

---

## 9. Data retention, ZDR and HIPAA

**Scope:** these rules cover the Claude API, Claude Platform on AWS and Foundry, where Anthropic is the data processor. On Bedrock and Google Cloud the cloud provider is the processor.

**Baseline commitments:**
- No training on your data without express permission.
- Conversation content is not retained by default, except for *Covered Models*.
- Data is purged on the shortest practical TTL.
- Standard (non-ZDR) retention follows the commercial data-retention policy on privacy.claude.com.

**ZDR (zero data retention):**
- What it means: no prompts or responses are stored at rest after the response is returned.
- How to get it: through **sales, per org**. Each new org has to be enabled separately.
- Not covered:
  - Console and playground usage
  - Managed Agents
  - consumer, Team and Enterprise app interfaces
  - Claude for Excel
  - CORS (browser calls are unsupported under ZDR; use a backend proxy)
- **Features marked "No" are not blocked under ZDR.** Using one simply steps outside ZDR for that data.

**Covered Models** (Claude Fable 5, 5.1 and Mythos 5, 5.1):
- They **require 30-day retention**, so they are not available under ZDR unless Anthropic expressly authorizes it.
- If retention isn't enabled, requests return 400 "...must have data retention enabled".
- A ZDR org can enable 30-day retention for **one non-default workspace** only.

**Kept regardless of arrangement:** flagged content (trust and safety) can be kept for **up to 2 years**, and data under legal hold can be kept as well.

**HIPAA readiness:**
- How to enable: self-serve in Console → Settings → Data retention, using the standard BAA. Once enabled it is **permanent**.
- Enforced per org: requests that use non-eligible features get a 400 listing them. Use a separate org for non-HIPAA work.
- Not available on Claude Platform on AWS or Foundry, and not for Claude Code.
- **Do not put PHI in JSON schemas.** Schemas, including enum values, const values and patterns, are cached outside the PHI protections.

### Feature retention summary (ZDR eligibility, with HIPAA in brackets)

| Feature | ZDR | Retention detail |
|---|---|---|
| Messages, token counting, thinking/adaptive thinking, effort, 1M context, PDF inline, citations, search results, fast mode, `inference_geo`, mid-conversation system messages | Yes (Yes) | Nothing stored after the response |
| Prompt caching | Yes (Yes) | KV cache and hashes held **in memory** for the cache TTL, then deleted |
| **Structured outputs** / strict tools | **Yes (qualified)** (Yes) | Only the **JSON schema/grammar is cached, for up to 24 h since last use** |
| Cache diagnostics | Yes (qualified) (No) | A hash fingerprint and token estimates are kept briefly |
| **Web search**, **web fetch** | Yes (search Yes / fetch No) | Results are returned in the response. **Dynamic filtering is not ZDR/HIPAA eligible.** Publishers may log fetched URLs. |
| Tool search, context editing, compaction, advisor | Yes (No) | Stateless |
| Client tools: bash, text editor, memory, computer use | Yes (Yes) | Run in your environment. Browser use is Yes (No, but not blocked). |
| **Batch API** | **No** | **29-day retention** (asynchronous storage) |
| **Files API** | No | Kept **until you delete the file** or it reaches its configured expiration |
| Code execution, programmatic tool calling | No | Container data kept **up to 30 days** |
| Agent skills, MCP connector | No | Standard policy |
| MCP tunnels | No | Research preview |
| Managed Agents | No | Sessions persist until you delete them |
| OpenTelemetry export | Yes (No, metadata only) | Exported data lives under your observability vendor's retention |

**Compliance-side retention (Enterprise):**
- Activity Feed: **6 years**.
- Local session transcripts: 6 years, or the org's custom retention period, or 30 days for HIPAA orgs.
- Remote sessions: 6 years.

---

## 10. OpenTelemetry for the Claude API (beta)

**Two independent sources of spans:**
- **SDK tracing** (code only; works on any platform):
  - Install `pip install --upgrade anthropic` and register an OTel `TracerProvider`.
  - Configure through the client: `Anthropic(open_telemetry={"tracer_provider": p, "traces": {"content_mode": "content"}})`.
  - Environment variables: `ANTHROPIC_OPEN_TELEMETRY_TRACES_CONTENT_MODE`, `..._MAX_CONTENT_BYTES`, `ANTHROPIC_OPEN_TELEMETRY_PROPAGATION=false`, `ANTHROPIC_OPEN_TELEMETRY=false`.
  - `conversation_id` becomes `gen_ai.conversation.id`. It is exported in both content modes, so keep personal data out of it.
- **API tracing** (requires the org admin role; Claude Platform and Claude Platform on AWS only):
  - Add a *destination* (an OTLP/HTTP protobuf endpoint over HTTPS on port 443) in Console → Settings → OpenTelemetry, or through `client.beta.organization.telemetry_destinations.create(...)`.
  - Choose which workspaces it covers: All, Selected, or All except.
  - Spans arrive with `service.name=claude-platform`. The API reads W3C `traceparent` and does not emit spans when the sampled flag is off.

**Content modes:**
- `metadata_only` (the default): IDs, timing, status and token counts.
- Full content (`content`): also includes `gen_ai.system_instructions`, `gen_ai.input.messages` and `gen_ai.output.messages`. Each span holds up to 0.75 MB by default. Oversized content is truncated and flagged with `anthropic.content.truncated`.

**Counting tokens from spans:**
- Sum only one source per request. Prefer the SERVER `anthropic.messages.create` span (or its `anthropic.model_request` spans, not both).
- `gen_ai.usage.input_tokens` **already includes** cache read and write tokens.
- Compaction tokens are reported separately.
- Deduplicate spans by trace ID plus span ID, because deliveries can be retried.

During the beta the span schema and option names may change, so **pin the SDK version**.

---

## 11. Enterprise and advanced features (brief)

| Feature | What it is | Key facts |
|---|---|---|
| **Compliance API** | Audit API under `/v1/compliance/*` (Activity Feed, plus chats, files, projects, sessions, users, org settings for Enterprise) | Console orgs: Activity Feed only, via an Admin key, after enabling it on the Console → Compliance page. Rate limit 600 requests/min per (parent) org. Scopes include `read:compliance_activities`, `read:compliance_user_data`, `delete:compliance_user_data`, `read:compliance_org_data` and `read:org_audit`. Console/API-key workloads expose **no message content**. |
| **CMEK** | Customer-managed encryption keys in AWS KMS, GCP KMS or Azure Key Vault | Opt in through the account team. **Permanent; losing the key means losing the data.** US regions only (AWS `us-east-2`, GCP `us-central1`/`us-east5`, Azure `northcentralus`/`eastus2`). Per workspace on Claude Platform (attach before first use; otherwise it takes up to a day), per org on Enterprise. Disables the Console playground and the raw-content parts of the Compliance API, and blocks structured outputs for Fable/Mythos. Compatible with ZDR. Since late Oct 2026 the docs are split into sub-pages: how it works, key lifecycle (rotate/disable/delete), coverage on Claude Platform vs Enterprise, data retention & ZDR, attaching keys with the Admin API, per-workspace AWS KMS keys, troubleshooting. |
| **WIF** | Exchange an IdP JWT (AWS, GCP, Azure/Entra, GitHub Actions, Kubernetes, SPIFFE, Okta, or custom OIDC) at `POST /v1/oauth/token` (RFC 7523) for a short-lived `sk-ant-oat01-` token | Three resources: service account `svac_`, issuer `fdis_`, rule `fdrl_` (match on subject prefix, audience, claims or CEL). Scopes: `workspace:developer` (default), `workspace:inference`, `workspace:manage_tunnels`, `org:admin`. Token lifetime defaults to 3600 s via the API and 600 s in the wizard. SDK environment variables: `ANTHROPIC_FEDERATION_RULE_ID`, `ANTHROPIC_ORGANIZATION_ID`, `ANTHROPIC_SERVICE_ACCOUNT_ID`, `ANTHROPIC_IDENTITY_TOKEN[_FILE]`, `ANTHROPIC_WORKSPACE_ID`. **`ANTHROPIC_API_KEY` shadows federation, and an empty string still counts, so unset it.** |
| **Inference hooks** (GA for Enterprise since 2026-10-20) | Anthropic POSTs each governed prompt (and optionally tool calls) to your AI security server, which replies `{"action":"allow"}` or `{"action":"deny","deny_reason":..., "reference_id":...}` | Timeout 1–10,000 ms (default 5 s). One retry, only when the connection fails. A non-200 response is a *failure*, never a deny. Failure handling is either block or allow. Includes a circuit breaker, shadow mode, rollout percentage and role exclusions. Requests are signed with Standard Webhooks and come from `160.79.106.0/24`. Not available to Platform/API orgs. |
| **Access Transparency** | Every human view of your data by Anthropic staff writes an `anthropic_access` event to the Activity Feed | On request only. Reason codes: `safety_review`, `incident_response`, `policy_violation_investigation`, `csae_report`. Covers only Messages API and Claude Code content (the same scope as ZDR). Optional tamper-evident transparency log (beta), never deleted. |
| **Claude Tag API** (beta, Enterprise, 2026-10-23) | Read/change Claude Tag (Claude in Slack) settings on Slack channels and workspaces, see which setting applies and where it comes from, attach Access bundles | Header `experimental-claude-tag-2026-10-21`; `/v1/organizations/claude_tag/…`; Admin key created by the primary owner in claude.ai with `read:claude_tag` / `write:claude_tag`. Not for Console orgs. |
| **Plugins API** (beta, Enterprise) | Inventory and publish org plugins and versions, plus marketplaces | Header `anthropic-beta: ce-plugins-2026-09-01` (without it you get a 404). Scopes `read:plugins` / `write:plugins`. 300 reads/min and 60 writes/min. |
| **User management** (Enterprise) | Members, invites, groups and read-only custom roles through the Admin API | Groups and roles no longer need the `ce-user-management-2026-07-13` header. |
| **App Attest** | iOS/macOS apps call the API through Apple App Attest, with no shipped key | Register the app in Console → App integrations (Team ID, up to 32 bundle IDs) to get a `clid_` client ID. Tokens last 1 h, are workspace-scoped and Messages-only, and carry no end-user identity. Needs a physical device. Uses the Claude for Foundation Models Swift package (beta, OS 27). |

---

## 12. Pitfalls checklist

- Cost `amount` is in **cents**, as a decimal string. Don't parse it as a float or treat it as dollars.
- All buckets are in **UTC**. Our Tashkent (UTC+5) "day" will not line up with a `1d` bucket.
- `null` `workspace_id` means the Default Workspace. Any dimension you didn't group by is also `null`, so don't confuse the two.
- `1d` buckets allow at most 31 per page. Paginate for longer ranges.
- Priority Tier is missing from the cost report. Code execution is missing from the usage report.
- Sending `inference_geo` to Haiku 4.5 (or another pre-4.6 model) returns 400. Usage reports show `not_available` for those models.
- Console playground usage has `api_key_id: null` and is outside ZDR.
- Workspace spend limits can only be set in the Console (there is no Console spend-limit API). Workspace rate-limit overrides: Console or `POST …/workspaces/{id}/rate_limits/{rate_limit_id}`; org rate limits: neither.
- With API version `2026-10-21` (SDK majors from 2026-10-21) the renamed Admin fields in §1 disappear — update code that reads API-key `workspace_id`, rate-limit `group_type`, or the RBAC/Analytics fields.
- Splitting traffic across workspaces also splits the prompt cache.
- You cannot create API keys through the Admin API.

---

## 13. User profiles and organization webhooks (2026-10-20)

### User profiles (end-customer attribution, GA)
- **What for:** tell Anthropic which of your end customers a request serves. Anthropic's automated safety classifiers
  can then restrict or ban **one profile** instead of the whole organization. Requests without a profile count as the
  org's own usage. Profiles are free and change no prices. Available on the Claude API, Claude Platform on AWS
  (IAM actions needed), Foundry hosted on Anthropic, and Google Cloud (Anthropic managed).
- **Who gets one:** each signed-up user of your product (`access_type: "application"`, the default) or each company you
  resell access to (`"passthrough"`; optionally add a per-person id in the Messages `metadata.user_id`). Profiles belong
  to the org (valid in all its workspaces, not across orgs) — Anthropic suggests keeping your own internal traffic in a
  separate org.
- **Create once, store the `uprof_` id:** `POST /v1/user_profiles` is **not idempotent** (a repeated `reference_id`
  creates a second profile). No cap on the count, but creation is rate-limited — talk to the account team before a bulk
  backfill. All fields optional: `name`, `metadata` (update merges per key; `""` deletes a key), and
  `external_user_details` {`reference_id` (your stable id, need not be unique), `country` (the end customer's),
  `entity_type`, `onboarded_at`, `account_status`, `name_hash`, `email_hash`}. Hash names/emails yourself with one
  consistent function and normalization (there is no raw-email field). `external_user_details` values can be replaced
  but not cleared (`null` → 400); leave unknowns out rather than sending placeholders. Anthropic doesn't verify the
  details; profiles hold no conversation content.
- **Attribute requests:** header `anthropic-user-profile-id: uprof_…` (SDK `user_profile_id=`, CLI `--user-profile-id`)
  on Messages, token counting, Batches (applies to every item) and the OpenAI-compatible endpoint. A malformed or
  other-org id → 400 `invalid_request_error`; batch creation checks only the format, so a foreign id makes every item
  `errored`. Claude in Amazon Bedrock (body field `user_profile_id`) and Google Cloud (Google managed) only check the
  format — the AWS account / GCP project must be linked in the Verification Portal (`portal.anthropic.com`); not
  supported on Bedrock InvokeModel/Converse.
- **Enforcement fields (2026-10-21):** every profile response has `enforcement_status` — `unrestricted`, `restricted`,
  `banned` (the API reference also lists `pending`: a restriction an identity check can clear is under review) — and
  `enforcement_actions[]` {`type` `restriction`|`ban`, `id` `enac_…`, `reason` (`unsupported_region`,
  `fraud_or_abuse`, `high_harm`, `usage_policy_violation`, `account_compromise`, `unspecified`), `action` (what the
  customer can do, or `null`), `opened_at`, `expires_at`}. While an action is open, Anthropic refuses some or all
  inference carrying that id. Find them with `GET /v1/user_profiles?enforcement_status[]=restricted&enforcement_status[]=banned`.
  Sending `anthropic-beta: user-profiles-2026-09-04` (or older) hides both fields and makes that filter a 400. Treat
  unknown values conservatively (unknown status → `restricted`). On Claude Platform on AWS the fields always read
  `unrestricted` / empty.
- **Update / delete:** `POST /v1/user_profiles/{id}` changes only sent fields; `DELETE` erases what you supplied (not
  Anthropic's trust & safety records); inference with a deleted id can still pass for ~10 minutes.
- **Verification Portal:** `POST /v1/user_profiles/{id}/action_urls` creates an enrollment link so the end customer can
  link the profile to their own Anthropic org and carry over program approvals (e.g. Cyber Verification Program);
  read-only `programs` field shows the result.

### Organization webhooks (beta `webhooks-2026-10-07`)
- Admin API under `/v1/organizations/webhooks`; turned on per org by the account team; not for orgs with HIPAA
  readiness or a CMEK default workspace. Credentials: Admin key, `org:admin` OAuth token, or a non-workspace-scoped key;
  any member can list, only admin/owner roles can change. Missing beta header → 404.
- Two events: `user_profile.enforcement_action_opened` and `user_profile.enforcement_action_resolved`. Payloads carry
  only ids (`data.id` = profile, `data.enforcement_action_id`) — re-read the profile. **Delivery is not live yet**
  (endpoints can be registered, nothing is sent); actions opened before your endpoint existed produce no event.
- Endpoints: list/create, get/update/delete `/{webhook_endpoint_id}`, `POST …/regenerate_signing_secret` (old secret dies
  immediately). Max 32 endpoints per org (disabled ones count); URL must be HTTPS on 443 with a public domain.
  Deliveries follow Standard Webhooks (`webhook-id`, `webhook-timestamp`, `webhook-signature`, `whsec_…` secret);
  answer 2xx within 5 s, dedupe on the event id, retries only for a few minutes then the event is dropped; endpoints
  that redirect, resolve to non-public IPs or keep failing are auto-disabled.

---

## UzExam notes

- **User profiles (optional):** mentor chat carries user-written prompts, so one `application` profile per UzExam user
  (send just `reference_id` = our user id, maybe `country: "UZ"`) would confine a safety action to that user instead of
  the whole org. Regen and other internal jobs send no profile. Create profiles lazily (first mentor message) rather
  than backfilling everyone — creation is rate-limited. The docs advise keeping end-customer traffic and internal
  traffic in separate orgs (profiles are org-scoped); for us that split only makes sense if we adopt profiles.
- **SDK 2.x / API version `2026-10-21`:** any Admin-API code (reconciliation, rate-limit lookups) must switch to
  `scope.workspace_id` and `group.type` after an SDK upgrade. Workspace rate-limit overrides are now settable by API —
  usable to cap a dedicated regen workspace (keep all regen traffic in that one workspace so its cache isn't split).
- **Reconciling `AIUsageLog` (from `meter_call`) with Anthropic:**
  1. Create one Console **Admin key**. It needs the org admin role and should be stored like our other secrets, via the jk-panel credentials slot rather than `.env` (inv. 116).
  2. Every night, pull the previous days with `usage_report/messages?bucket_width=1d&group_by[]=model&group_by[]=service_tier&group_by[]=api_key_id&limit=31`.
  3. Pull `cost_report?group_by[]=description&limit=31` alongside it.
  4. Compare per **UTC day × model**:
     - our input tokens against `uncached_input_tokens`
     - our cache read against `cache_read_input_tokens`
     - our cache write against `cache_creation.ephemeral_5m` + `_1h`
     - our output against `output_tokens`
     - our USD against Σ`amount` / 100
  5. Bucket our own logs by UTC, not Tashkent time.
  6. Allow a 5 to 60 minute tail for late data, and recheck yesterday's figures the next morning.
- **Things that will cause gaps:**
  - Batch traffic shows `service_tier=batch` at the 50% price.
  - `web_search` request counts appear in the usage report, while their cost shows up as `cost_type=web_search`.
  - Console playground use has `api_key_id=null`.
  - Retries the SDK did internally are billed by Anthropic even if our meter missed them. The AI usage-accounting rule already requires metering SDK retries.
- **Attribution:** we could use **separate API keys, or service-account keys, per subsystem**: content regen (Sonnet 5.5), mentor chat (Sonnet 4.6), essay grading, research with web_search/web_fetch. Then `group_by[]=api_key_id` attributes spend without changing code. Keep them in **one workspace**, because prompt caches are isolated per workspace and splitting our ~1.5k-token regen system prompt across workspaces would lower the cache hit rate.
- **Spend caps:** we can only cap spend on a **non-default workspace**, in the Console. The Spend Limits API is Enterprise-only and of no use to us. Our own `AIOpsSettings` budget kill-switch remains the primary guard. A Console workspace cap is a cheap second safety net (for example just above the ~$200/month regen budget plus mentor). Our keys then have to live in that workspace, not the Default one.
- **Retention:**
  - Our json_schema structured output means the **schema** is cached for up to 24 h. That is harmless, since there is no PII in our schemas; keep it that way.
  - If we move regen to the Batch API, Anthropic keeps request and response data for **29 days**.
  - Files API uploads stay until we delete them.
  - Web search and web fetch are ZDR-eligible, but dynamic filtering is not.
  - Fable/Mythos (Covered Models) would require 30-day retention to be enabled.
- **inference_geo:** don't send it. We are fine with `global` at standard price; `us` would cost 1.1× with no benefit for an Uzbek user base. It would also return a 400 on `claude-haiku-4-5`.
- **Rate Limits API:** `GET /v1/organizations/rate_limits?model=claude-sonnet-5-5` gives the current RPM/ITPM/OTPM. That lets the regen loop size its concurrency from live values instead of hardcoded numbers.

## Sources
- https://platform.claude.com/docs/en/manage-claude/usage-cost-analytics-api
- https://platform.claude.com/docs/en/manage-claude/ip-allowlist
- https://platform.claude.com/docs/en/manage-claude/oauth-apps/organization-billing-connections
- https://platform.claude.com/docs/en/manage-claude/compliance-security-posture/overview

- https://platform.claude.com/docs/en/manage-claude/usage-cost-api
- https://platform.claude.com/docs/en/api/beta/organization/usage_report/retrieve_messages
- https://platform.claude.com/docs/en/api/beta/organization/cost_report/retrieve
- https://platform.claude.com/docs/en/manage-claude/rate-limits-api
- https://platform.claude.com/docs/en/manage-claude/spend-limits-api
- https://platform.claude.com/docs/en/manage-claude/workspaces
- https://platform.claude.com/docs/en/manage-claude/admin-api
- https://platform.claude.com/docs/en/manage-claude/admin-api-keys
- https://platform.claude.com/docs/en/manage-claude/authentication
- https://platform.claude.com/docs/en/manage-claude/api-and-data-retention
- https://platform.claude.com/docs/en/manage-claude/data-residency
- https://platform.claude.com/docs/en/manage-claude/analytics-api
- https://platform.claude.com/docs/en/manage-claude/claude-code-analytics-api
- https://platform.claude.com/docs/en/manage-claude/opentelemetry
- https://platform.claude.com/docs/en/manage-claude/opentelemetry/api
- https://platform.claude.com/docs/en/manage-claude/opentelemetry/sdk
- https://platform.claude.com/docs/en/manage-claude/user-management
- https://platform.claude.com/docs/en/manage-claude/plugins-api
- https://platform.claude.com/docs/en/manage-claude/app-attest
- https://platform.claude.com/docs/en/manage-claude/inference-hooks
- https://platform.claude.com/docs/en/manage-claude/inference-hooks-configuration
- https://platform.claude.com/docs/en/manage-claude/inference-hooks-endpoint
- https://platform.claude.com/docs/en/manage-claude/cmek
- https://platform.claude.com/docs/en/manage-claude/cmek-aws-kms
- https://platform.claude.com/docs/en/manage-claude/cmek-google-cloud-kms
- https://platform.claude.com/docs/en/manage-claude/cmek-azure-key-vault
- https://platform.claude.com/docs/en/manage-claude/cmek-claude-platform-on-aws
- https://platform.claude.com/docs/en/manage-claude/compliance-api
- https://platform.claude.com/docs/en/manage-claude/compliance-api-access
- https://platform.claude.com/docs/en/manage-claude/compliance-activity-feed
- https://platform.claude.com/docs/en/manage-claude/compliance-content-data
- https://platform.claude.com/docs/en/manage-claude/compliance-org-data
- https://platform.claude.com/docs/en/manage-claude/compliance-sessions
- https://platform.claude.com/docs/en/manage-claude/compliance-errors
- https://platform.claude.com/docs/en/manage-claude/compliance-faq
- https://platform.claude.com/docs/en/manage-claude/compliance-integration-patterns
- https://platform.claude.com/docs/en/manage-claude/workload-identity-federation
- https://platform.claude.com/docs/en/manage-claude/wif-reference
- https://platform.claude.com/docs/en/manage-claude/wif-admin-api
- https://platform.claude.com/docs/en/manage-claude/wif-providers/aws
- https://platform.claude.com/docs/en/manage-claude/wif-providers/azure
- https://platform.claude.com/docs/en/manage-claude/wif-providers/gcp
- https://platform.claude.com/docs/en/manage-claude/wif-providers/github-actions
- https://platform.claude.com/docs/en/manage-claude/wif-providers/kubernetes
- https://platform.claude.com/docs/en/manage-claude/wif-providers/okta
- https://platform.claude.com/docs/en/manage-claude/wif-providers/spiffe
- https://platform.claude.com/docs/en/manage-claude/access-transparency
- https://platform.claude.com/docs/en/manage-claude/access-transparency-log
- https://platform.claude.com/docs/en/manage-claude/user-profiles (2026-10-29)
- https://platform.claude.com/docs/en/manage-claude/user-profiles-verification-portal (2026-10-29)
- https://platform.claude.com/docs/en/manage-claude/organization-webhooks (2026-10-29)
- https://platform.claude.com/docs/en/api/user_profiles (enforcement enum, 2026-10-29)
- https://platform.claude.com/docs/en/api/organization/workspaces/rate_limits/update (2026-10-29)
- https://platform.claude.com/docs/en/api/migration-2026-10-21 (Admin/Analytics field renames)
- https://platform.claude.com/docs/en/release-notes/overview (Claude Tag API, inference hooks GA)
- New CMEK sub-pages (titles only): manage-claude/cmek-how-it-works, cmek-key-lifecycle, cmek-coverage-claude-platform,
  cmek-coverage-claude-enterprise, cmek-data-retention, cmek-admin-api, cmek-aws-kms-workspaces, cmek-troubleshooting

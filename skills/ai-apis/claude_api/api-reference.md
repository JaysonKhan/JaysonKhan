# API Reference (endpoint inventory + Messages / Batches / Models / Files / Skills detail)

> As of 2026-11-17 (Text Completions reference pages removed from docs; new admin/analytics endpoints listed). Source: platform.claude.com/docs (EN).

Base URL `https://api.anthropic.com`. Auth header `x-api-key` or `Authorization: Bearer <key>` (the SDK majors released
2026-10-21 send the key in `Authorization`; Admin endpoints: Admin API key or OAuth token, see below),
`anthropic-version: 2023-06-01` or `2026-10-21` (newest; see rate-limits-errors.md §1), `content-type: application/json`.
Optional request headers on most endpoints:
`anthropic-workspace-id` (only for credentials that can act on several workspaces; must match if sent),
`anthropic-user-profile-id` (attribute the call to an end customer's user profile; GA since 2026-10-20, no beta header),
`anthropic-beta` (comma list / array of beta strings). Conventions: "update" is **POST** to the resource URL (no PATCH/PUT
anywhere); many resources are **archived** (`POST …/archive`) rather than deleted. List endpoints page with either
`after_id`/`before_id` + `limit` (returns `first_id`, `last_id`, `has_more`) or an opaque `page` cursor (returns `next_page`).
Default `limit` 20, range 1–1000.

---

## 1. Endpoint inventory

Status: **GA** = documented under the non-beta reference; **beta** = only under `/api/beta/...` (SDK `client.beta.*`),
with the required `anthropic-beta` value when the page states one. 286 unique method+path pairs at the 2026-10-18 count;
the 2026-10-29 additions (user profiles, organization webhooks, workspace rate-limit setter, compliance user
preferences, Claude Tag) are listed below but not re-counted.

**2026-11-17 additions (inventory only, not re-counted):** `GET /v1/organizations/analytics/usage` and `/cost` (beta
`analytics-usage-cost-2026-08-24`); Enterprise analytics sub-resources (`analytics/apps/chat/projects`, `artifacts`,
`connectors`, `plugins`, `skills`, `summaries`, `users`); `rbac_groups` (+members) and `rbac_roles` (+permissions);
`spend_limits/effective` and `spend_limits/increase_requests` (list/retrieve/approve/deny); beta
`users/{id}/sign_out` (Enterprise); Claude Tag bundles/targets/Slack resources; compliance
`organizations/{id}/security_posture` (beta). Messages API gains beta `thread` param (message threads) and, with
beta `user-profiles-billing-2026-10-01`, `billing_policy` (linked billing). Removed: `api/completions`, `api/completions/create`.

### 1.1 Core inference (GA)

| Method | Path | Purpose |
|---|---|---|
| POST | `/v1/messages` | Create a message (sync or SSE stream) |
| POST | `/v1/messages/count_tokens` | Count input tokens of a would-be request (no generation) |
| POST | `/v1/messages/batches` | Create a batch (≤100 000 requests, async, ≤24 h) |
| GET | `/v1/messages/batches` | List batches in workspace (newest first) |
| GET | `/v1/messages/batches/{message_batch_id}` | Retrieve/poll a batch (idempotent) |
| GET | `/v1/messages/batches/{message_batch_id}/results` | Stream results as `.jsonl` |
| POST | `/v1/messages/batches/{message_batch_id}/cancel` | Start cancellation (`canceling`) |
| DELETE | `/v1/messages/batches/{message_batch_id}` | Delete a finished batch |
| GET | `/v1/models` | List models (filter by `lifecycle`) |
| GET | `/v1/models/{model_id}` | Get one model / resolve alias |
| POST | `/v1/complete` | **Legacy** Text Completions — deprecated, use Messages |

The beta namespace mirrors Messages/Batches/count_tokens/Models/Files/Skills with extra beta-only params (see §2.3).

### 1.1b User profiles (GA since 2026-10-20)

| Method | Path | Purpose |
|---|---|---|
| POST | `/v1/user_profiles` | Create a profile (not idempotent): `name`, `access_type` (`application` default / `passthrough`), `external_user_details`, `metadata` |
| GET | `/v1/user_profiles` | List; filter `enforcement_status[]` (`unrestricted`/`pending`/`restricted`/`banned`) |
| GET | `/v1/user_profiles/{user_profile_id}` | Retrieve (incl. `enforcement_status`, `enforcement_actions[]`, read-only `programs`) |
| POST | `/v1/user_profiles/{user_profile_id}` | Update (only sent fields; `metadata` merges) |
| DELETE | `/v1/user_profiles/{user_profile_id}` | Delete → `{id, type:"user_profile_deleted"}` |
| POST | `/v1/user_profiles/{user_profile_id}/action_urls` | Verification-Portal enrollment link (was `…/enrollment_url` in the early beta) |

Legacy shapes stay reachable with `user-profiles-2026-03-24` / `-2026-08-18` / `-2026-09-04` beta headers (top-level
`external_id`, `trust_grants`, no enforcement fields). Guide: admin-and-compliance.md §13.

### 1.2 Files and Skills (GA)

| Method | Path | Purpose |
|---|---|---|
| POST | `/v1/files` | Upload (multipart `file`, optional `expires_in_seconds`) |
| GET | `/v1/files` | List files (`page` cursor or `ids` filter) |
| GET | `/v1/files/{file_id}` | File metadata |
| GET | `/v1/files/{file_id}/content` | Download bytes (only if `downloadable`) |
| DELETE | `/v1/files/{file_id}` | Delete file |
| POST | `/v1/skills` | Create custom Skill (multipart `files[]`, needs root `SKILL.md`) |
| GET | `/v1/skills` | List skills (`source` filter `custom`/`anthropic`) |
| GET | `/v1/skills/{skill_id}` | Get skill |
| DELETE | `/v1/skills/{skill_id}` | Delete skill |
| POST | `/v1/skills/{skill_id}/versions` | Upload a new version |
| GET | `/v1/skills/{skill_id}/versions` | List versions |
| GET | `/v1/skills/{skill_id}/versions/{version}` | Get version |
| DELETE | `/v1/skills/{skill_id}/versions/{version}` | Delete version |
| GET | `/v1/skills/{skill_id}/versions/{version}/content` | Download version archive (**beta only**) |

### 1.3 Admin API — organization (GA)

Most need an **Admin API key**. Exceptions: federation issuers/rules, service accounts and workspace service-account
membership require an **OAuth access token with `org:admin` scope** (`ant auth login --scope org:admin` or a WIF rule);
Admin keys are rejected there. All paths below are under `/v1/organizations`.

| Resource | Endpoints | Purpose |
|---|---|---|
| Org | `GET /me` | Current organization |
| Users | `GET /users`, `GET/POST/DELETE /users/{user_id}` | List, get, update role, remove members |
| Invites | `GET/POST /invites`, `GET/DELETE /invites/{invite_id}` | Invite management |
| Workspaces | `GET/POST /workspaces`, `GET/POST /workspaces/{id}`, `POST /workspaces/{id}/archive` | Workspace CRUD (archive, no delete) |
| Workspace members | `GET/POST /workspaces/{id}/members`, `GET/POST/DELETE …/members/{user_id}` | Per-workspace roles |
| Workspace service accounts | `GET/POST /workspaces/{id}/service_accounts`, `GET/POST/DELETE …/{service_account_id}` | (OAuth org:admin) |
| API keys | `GET /api_keys`, `GET/POST /api_keys/{api_key_id}` | List/get/update (rename, status); never returns secret; no create. On `2026-10-21`: `scope` replaces `workspace_id` |
| Rate limits | `GET /rate_limits`, `GET /workspaces/{id}/rate_limits`, `POST /workspaces/{id}/rate_limits/{rate_limit_id}` | Read org / workspace limits; set or clear workspace overrides (`limits[]` of `{type, value}`, `value: null` clears; new by 2026-10-29). On `2026-10-21`: `group.type` only |
| Compliance settings | `GET/POST /compliance_settings` | Org compliance config |
| External keys | `GET/POST /external_keys`, `GET/POST/DELETE /external_keys/{id}`, `POST …/{id}/validate` | Customer-managed key configs |
| Federation issuers | `GET/POST /federation_issuers`, `GET/POST /…/{id}`, `POST …/{id}/archive` | Trusted OIDC issuers for workload identity federation |
| Federation rules | `GET/POST /federation_rules`, `GET/POST /…/{id}`, `POST …/archive`, `GET/POST …/{id}/workspaces`, `DELETE …/workspaces/{workspace_id}` | WIF rules + workspace scoping |
| Service accounts | `GET/POST /service_accounts`, `GET/POST /…/{id}`, `POST …/archive`, `GET/POST …/{id}/workspaces`, `DELETE …/workspaces/{workspace_id}` | Machine identities |

### 1.4 Admin API — beta namespace (usage, analytics, governance)

| Resource | Endpoints (under `/v1/organizations`) | Required beta / note |
|---|---|---|
| Usage & cost | `GET /usage_report/messages`, `GET /usage_report/claude_code`, `GET /cost_report` | beta ns, no header stated. Messages report: `starting_at` (req), `ending_at`, `bucket_width` `1d`/`1h`/`1m`, filters `models`, `api_key_ids`, `workspace_ids`, `service_account_ids`, `account_ids`, `service_tiers` (`batch`,`flex`,`flex_discount`,`priority`,`priority_on_demand`,`standard`), `speeds`, `inference_geos`, `context_window`; `group_by` (`model`,`api_key_id`,`workspace_id`,`service_tier`,`speed`,`inference_geo`,`context_window`,…). Cost report: `bucket_width` `1d` only, `group_by` `description`/`workspace_id` |
| Analytics | `GET /analytics/{usage_report, user_usage_report, cost_report, user_cost_report, users, summaries, skills, plugins, connectors, artifacts, apps/chat/projects}` | beta ns; daily activity/usage/cost (Claude apps + API). On `2026-10-21`: per-user reports `actor.email_address` (not `actor.email`), summaries under `data` |
| RBAC | `GET/POST /rbac_groups`, `GET/POST/DELETE /rbac_groups/{id}`, `GET/POST …/members`, `DELETE …/members/{user_id}`, `GET /rbac_roles`, `GET /rbac_roles/{id}`, `GET …/permissions` | beta ns. On `2026-10-21`: `role_ids`, `rbac_group_id`, `display_name` |
| Organization webhooks | `GET/POST /webhooks`, `GET/POST/DELETE /webhooks/{webhook_endpoint_id}`, `POST …/{webhook_endpoint_id}/regenerate_signing_secret` | `webhooks-2026-10-07` (404 without it; enabled per org by Anthropic); events about user-profile enforcement actions |
| Claude Tag | `/claude_tag/…` (Slack channel / workspace settings, effective settings, Access bundles) | `experimental-claude-tag-2026-10-21`; Claude Enterprise only |
| Spend limits | `GET/POST /spend_limits`, `GET /spend_limits/effective`, `GET/DELETE /spend_limits/{id}`, `GET /spend_limit_increase_requests[/{id}]`, `POST …/{id}/approve`, `POST …/{id}/deny` | reads: `spend-limit-reads-2026-09-26` |
| Telemetry destinations | `GET/POST /telemetry_destinations`, `GET/POST/DELETE /…/{destination_id}`, `POST …/test`, `GET …/workspaces`, `POST/DELETE …/workspaces/{workspace_id}` | `telemetry-destinations-2026-08-11`; OTel export, max 10 per org |
| Plugins | `GET/POST /plugins`, `GET/POST/DELETE /plugins/{id}`, `GET/POST …/versions`, `GET …/versions/{version}[/content]`, `GET …/shares`, `GET …/installation_settings`, `POST/DELETE …/installation_settings/{target}` | `ce-plugins-2026-09-01` |
| Plugin marketplaces | `GET /plugin_marketplaces`, `GET/POST /…/{marketplace_id}`, `POST /…/validate_archive`, `POST /…/validate_repository` | `ce-plugins-2026-09-01` |
| Org MCP tunnels (old) | `GET /tunnels`, `GET /tunnels/{id}`, `POST …/archive`, `…/reveal_token`, `…/rotate_token`, `GET/POST …/certificates`, `GET …/certificates/{id}`, `POST …/certificates/{id}/archive` | `mcp-tunnels-2026-05-19`; superseded by `/v1/tunnels`, kept during migration |

### 1.5 Compliance API (GA, separate tenant-level API)

Read/delete access to Claude apps data for compliance tooling. All under `/v1/compliance`.

| Area | Endpoints |
|---|---|
| Activity feed | `GET /activities` (audit events for the tenant) |
| Chats | `GET /apps/chats`, `GET /apps/chats/{claude_chat_id}/messages`, `DELETE /apps/chats/{claude_chat_id}` |
| Chat files | `GET /apps/chats/files/{claude_file_id}[/content]`, `DELETE /apps/chats/files/{claude_file_id}`, `GET /apps/chats/generated-files/{claude_gen_file_id}[/content]` |
| Artifacts | `GET /apps/artifacts/{artifact_version_id}[/content]`; Code artifacts `GET /apps/code/artifacts`, `GET …/{artifact_id}/content`, `GET …/{artifact_id}/versions/{version_id}`, `DELETE …/{artifact_id}` |
| Projects | `GET /apps/projects`, `GET/DELETE /apps/projects/{project_id}`, `GET …/attachments`, `GET …/collaborators`, `GET /apps/projects/documents/{document_id}[/metadata]`, `DELETE /apps/projects/documents/{document_id}` |
| Claude Code sessions | `GET /apps/sessions/local[/{local_session_id}[/messages]]`, `GET /apps/sessions/remote`, `GET /apps/sessions/remote/{id}/messages` |
| Groups | `GET /groups`, `GET /groups/{group_id}`, `GET /groups/{group_id}/members` |
| Organizations | `GET /organizations`, `GET /organizations/{org_uuid}/users`, `GET …/roles[/{role_id}[/permissions]]`, `GET /organizations/{organization_id}/settings`, `GET /organizations/{org_uuid}/user_preferences` (beta, 10-15) |

### 1.6 Beta: Managed Agents platform

Header `managed-agents-2026-04-01` unless noted. Server-hosted agents running in managed (or self-hosted) sandboxes.

| Resource | Endpoints | Purpose / notes |
|---|---|---|
| Agents | `POST/GET /v1/agents`, `GET/POST /v1/agents/{agent_id}`, `POST …/archive`, `GET …/versions` | Versioned agent config: `name`, `model` (string or model_config), `system`, `tools` (agent toolset `…20260401`, `mcp_toolset`, custom; ≤256 tools), `mcp_servers` (≤20, each must be referenced by an mcp_toolset), `skills`, `multiagent`, `execution_identity`, `metadata`. Every update bumps `version`. No delete |
| Environments | `POST/GET /v1/environments`, `GET/POST/DELETE /v1/environments/{id}`, `POST …/archive` | Container config: `config.type` `cloud` or `self_hosted`, `scope` `organization`/`account` |
| Env work queue | `GET …/{id}/work`, `GET …/work/poll` (long poll), `GET …/work/stats`, `GET/POST …/work/{work_id}`, `POST …/ack`, `…/heartbeat`, `…/stop` | Used automatically by the SDK/CLI self-hosted worker; not for direct use |
| Sessions | `POST/GET /v1/sessions`, `GET/POST/DELETE /v1/sessions/{id}`, `POST …/archive` | Run of an agent: `agent` (id = latest version, or {id,version}), `environment_id` (req), `resources` (GitHub repo / file / memory store mounts), `vault_ids`, `budget` (spend ceiling; models must have list price), `initial_events`, `title`, `metadata`. `status`: `idle` (start state) → `running` → `idle`/`rescheduling`/`terminated` |
| Session events | `POST/GET /v1/sessions/{id}/events`, `GET …/events/stream` (SSE) | Send `user.message`, `user.interrupt`, `user.tool_confirmation`, `user.tool_result`, `user.custom_tool_result`, `user.define_outcome`; receive `agent.*`, `session.status_*`, `span.model_request_*`, `session.usage`… |
| Session resources | `POST/GET …/resources`, `GET/POST/DELETE …/resources/{resource_id}` | Mounts after creation |
| Session threads | `GET …/threads`, `GET …/threads/{thread_id}`, `GET …/threads/{id}/events`, `GET …/threads/{id}/stream`, `POST …/threads/{id}/archive` | Multi-agent sub-threads |
| Vaults | `POST/GET /v1/vaults`, `GET/POST/DELETE /v1/vaults/{id}`, `POST …/archive` | Credential stores for agents |
| Vault credentials | `POST/GET …/credentials`, `GET/POST/DELETE …/credentials/{id}`, `POST …/archive`, `POST …/mcp_oauth_validate` | `auth.type`: `mcp_oauth`, `static_bearer`, `environment_variable` |
| Deployments | `POST/GET /v1/deployments`, `GET/POST /v1/deployments/{id}`, `POST …/archive`, `…/pause`, `…/unpause`, `…/run` | Scheduled/triggered sessions (`agent`, `environment_id`, `initial_events`, `schedule`, `budget`, `resources`, `vault_ids`) |
| Deployment runs | `GET /v1/deployment_runs`, `GET /v1/deployment_runs/{id}` | Run history |
| Memory stores | `POST/GET /v1/memory_stores`, `GET/POST/DELETE /…/{id}`, `POST …/archive`; memories `POST/GET …/memories`, `GET/POST/DELETE …/memories/{memory_id}` (`path`, `content`); versions `GET …/memory_versions[/{id}]`, `POST …/{id}/redact` | `agent-memory-2026-07-22` **or** `managed-agents-2026-04-01` |
| Dreams | `POST/GET /v1/dreams`, `GET /v1/dreams/{id}`, `POST …/archive`, `POST …/cancel` | `dreaming-2026-04-21`; async job that reorganizes a memory store from past sessions (writes a new store by default; poll until `completed`/`failed`/`canceled`) |
| Tunnels | `POST/GET /v1/tunnels`, `GET /v1/tunnels/{id}`, `POST …/archive`, `…/reveal_token`, `…/rotate_token`, `POST/GET …/certificates`, `GET …/certificates/{id}`, `POST …/certificates/{id}/archive` | `mcp-tunnels-2026-06-22` (research preview); private MCP connectivity; creation not idempotent; rejects traffic until ≥1 CA cert added |
| User profiles | now GA — see §1.1b | The `user-profiles-*` beta headers only select legacy response shapes |
| Webhooks | — (no endpoints; event payload types only) | Events: `agent.*`, `deployment.*`, `deployment_run.{started,succeeded,failed}`, `environment.*`, `memory_store.*`, `session.*` (e.g. `session.status_idled`, `session.budget_reached`, `session.requires_action`), `vault.*`, `vault_credential.*` |

### 1.7 `anthropic-beta` values listed in the reference enum

`message-batches-2024-09-24`, `prompt-caching-2024-07-31`, `computer-use-2024-10-22`, `computer-use-2025-01-24`,
`computer-use-2025-11-24`, `pdfs-2024-09-25`, `token-counting-2024-11-01`, `token-efficient-tools-2025-02-19`,
`output-128k-2025-02-19`, `output-300k-2026-03-24`, `files-api-2025-04-14`, `mcp-client-2025-04-04`, `mcp-client-2025-11-20`,
`mcp-client-2026-09-15`, `dev-full-thinking-2025-05-14`, `interleaved-thinking-2025-05-14`, `code-execution-2025-05-22`,
`extended-cache-ttl-2025-04-11`, `context-1m-2025-08-07`, `context-management-2025-06-27`,
`model-context-window-exceeded-2025-08-26`, `skills-2025-10-02`, `fast-mode-2026-02-01`, `user-profiles-2026-03-24`,
`user-profiles-2026-08-18`, `user-profiles-2026-09-04`, `advisor-tool-2026-03-01`, `managed-agents-2026-04-01`,
`cache-diagnosis-2026-04-07`, `dreaming-2026-04-21`, `thinking-token-count-2026-05-13`, `server-side-fallback-2026-06-01`,
`server-side-fallback-2026-07-01`, `fallback-credit-2026-06-01`, `fallback-credit-2026-07-01`, `agent-memory-2026-07-22`,
`mid-conversation-tool-changes-2026-07-01`, `mid-conversation-output-config-2026-07-01`,
`mid-conversation-system-clear-at-2026-08-21`, `compact-2026-01-12`, `compact-2026-09-04`, `mcp-tunnels-2026-06-22`,
`structured-outputs-2025-11-13`, `task-budgets-2026-03-13`, `thinking-display-updates-2026-08-18`,
`thinking-binding-controls-2026-08-01`, `ce-user-management-2026-07-13`, `inline-tools-2026-09-15`, `ce-plugins-2026-09-01`,
`spend-limit-reads-2026-09-26`, `telemetry-destinations-2026-08-11`, `webhooks-2026-10-07` (added by 2026-10-29). Several are old (features since promoted to GA); send only what a page says it needs.

---

## 2. `POST /v1/messages`

Stateless: send the whole conversation each call. Consecutive same-role turns are merged.

### 2.1 Request body (GA)

| Param | Type | Notes |
|---|---|---|
| `model` | string (req) | Enum in reference: `claude-haiku-5-5`, `claude-sonnet-5-5`, `claude-fable-5-1`, `claude-opus-5-5`, `claude-mythos-5-1`, `claude-sonnet-5`, `claude-fable-5`, `claude-mythos-5`, `claude-opus-5`, `claude-opus-4-8`, `claude-opus-4-7`, `claude-opus-4-6`, `claude-sonnet-4-6`, `claude-haiku-4-5[-20251001]`, `claude-opus-4-5[-20251101]`; deprecated: `claude-mythos-preview` (EOL 2026-06-30), `claude-sonnet-4-5[-20250929]` (EOL **2026-11-30**, migrate to `claude-sonnet-5-5`). Any string accepted |
| `max_tokens` | int ≥0 (req) | Hard cap on generated tokens (model-specific max; see Models API `max_tokens`). **`0` = pre-warm prompt cache without generating.** Thinking tokens count toward it |
| `messages` | array (req) | `{role: "user"|"assistant", content: string | blocks[]}`. Final `assistant` turn = prefill; models without prefill support return **400** |
| `system` | string or `TextBlockParam[]` | Blocks may carry `cache_control`, `citations` |
| `metadata` | object | Only `user_id` (opaque id ≤512 chars, no PII) |
| `stop_sequences` | string[] | Hit → `stop_reason: "stop_sequence"`, `stop_sequence` set |
| `stream` | bool | SSE. SDK: prefer `client.messages.stream()` |
| `temperature` | 0–1, default 1.0 | **Removed in `2026-10-21`** (any value → 400, every model). On `2023-06-01`: models released after Claude Opus 4.6 accept only `1.0`; others → 400 |
| `top_p` | 0–1 | **Removed in `2026-10-21`**. On `2023-06-01`: post-Opus-4.6 models accept only ≥0.99 |
| `top_k` | int ≥0 | **Removed in `2026-10-21`**. On `2023-06-01`: post-Opus-4.6 models reject any value |
| `tools` | `ToolUnion[]` | Custom + server/client tools (§2.2) |
| `tool_choice` | object | `{type:"auto"}`, `{type:"any"}`, `{type:"tool", name}`, `{type:"none"}`; first three take `disable_parallel_tool_use` (auto: ≤1 tool call; any/tool: exactly 1) |
| `thinking` | object | `{type:"adaptive", display?}` (model decides), `{type:"enabled", budget_tokens ≥1024 & < max_tokens, display?}`, `{type:"disabled"}`, `{type:"between_tools"}`. `display`: `summarized` / `omitted` (redacted, signature kept). Accepted types and default when omitted are per model |
| `output_config` | object | `effort`: `low`/`medium`/`high`/`xhigh`/`max`; `format`: `{type:"json_schema", schema:{…}}` (structured outputs). Beta adds `task_budget` (§2.3) |
| `cache_control` | `{type:"ephemeral", ttl?:"5m"|"1h"}` | **Top-level** = auto-place a breakpoint on the last cacheable block. Same object on individual blocks/tools/system; `ttl` default `5m` |
| `service_tier` | `"auto"` \| `"standard_only"` | `auto` uses Priority capacity if you have it |
| `inference_geo` | string | Region for inference; default = workspace `default_inference_geo` |
| `speed` | `"standard"` \| `"fast"` | Fast mode (high output tok/s, premium price); some models need `fast-mode-2026-02-01` |
| `container` | string id or `{id?, skills?[]}` | Reuse a code-execution container; load ≤20 skills `{type:"anthropic"|"custom", skill_id, version?|"latest"}` |
| `diagnostics` | `{previous_message_id: string|null}` | Ask server to explain prompt-cache misses vs. a previous `msg_…` (`null` on first turn to opt in) |

Content block params in `messages`: `text`, `image` (source `base64` [jpeg/png/gif/webp] / `url` / `file` {file_id}),
`document` (source `base64` PDF / `text` plain / `content` / url / file; supports citations), `search_result`, `thinking`,
`redacted_thinking`, `tool_use`, `tool_result`, `server_tool_use`, `web_search_tool_result`, `web_fetch_tool_result`,
`code_execution_tool_result`, `bash_code_execution_tool_result`, `text_editor_code_execution_tool_result`,
`tool_search_tool_result`, `container_upload`. Most accept `cache_control`. Under `2026-10-21`: a `document` block placed
directly in an `assistant` message → 400 (nested in e.g. a web fetch result is fine), and a `text` block with a
non-empty `citations` array in a `user` message (also inside `search_result`) → 400.

### 2.2 Tools in `tools[]`

Custom tool: `name`, `input_schema` (JSON Schema object), `description`, `type?: "custom"`, `strict` (guaranteed schema
validation), `cache_control`, `defer_loading` (hidden until surfaced by tool search), `allowed_callers`
(`direct` and/or `code_execution_20250825|20260120|20260521` = programmatic tool calling), `eager_input_streaming`,
`input_examples`.

Versioned Anthropic tools (GA reference): `bash_20250124`; `code_execution_20250522|20250825|20260120|20260521`;
`text_editor_20250124` (`str_replace_editor`), `text_editor_20250429|20250728` (`str_replace_based_edit_tool`);
`memory_20250818`; `browser_toolset_20260801`; `computer_toolset_20260801`;
`web_search_20250305|20260209|20260318`; `web_fetch_20250910|20260209|20260309|20260318`;
`tool_search_tool_bm25[_20251119]`, `tool_search_tool_regex[_20251119]`.
Beta-only: `advisor_20260301`, `computer_20241022|20250124|20251124`, `bash_20241022`, `text_editor_20241022`, `mcp_toolset`.

| Server tool | Key fields |
|---|---|
| `web_search_20260209` | `max_uses` (≥1), `allowed_domains` XOR `blocked_domains`, `user_location`, plus common `allowed_callers`/`cache_control`/`defer_loading`/`strict` |
| `web_fetch_20260209` | `max_uses`, `allowed_domains`, `blocked_domains`, `citations`, `max_content_tokens`, `url_sources` |
| `*_20260318` | adds `response_inclusion: "full"|"excluded"` (drop nested results consumed by code execution); fetch also `use_cache` |

### 2.3 Beta-only request params (`client.beta.messages.create`)

| Param | Notes |
|---|---|
| `output_config.task_budget` | `{type:"tokens", total ≥1024, remaining?}` token budget across contexts (`task-budgets-2026-03-13`) |
| `context_management.edits[]` | `clear_tool_uses_20250919` (`trigger` input_tokens/tool_uses, `keep`, `clear_at_least`, `exclude_tools`, `clear_tool_inputs`), `clear_thinking_20251015` (`keep` thinking_turns or `"all"`), `compact_20260112` (`trigger` default **150 000** input tokens, `instructions`, `pause_after_compaction`) |
| `compaction` | `{type:"summarize", instructions?≤16384}` — makes the call a compaction request; response holds only a `compaction` block, `stop_reason: "compaction"` |
| `mcp_servers[]` | ≤20 `{type:"url", name, url, authorization_token?, tool_configuration?{allowed_tools, enabled}}` (MCP connector) |
| `fallbacks` | Ordered list of `{model, max_tokens?, output_config?, speed?, thinking?}` or `"default"`; server retries on a substitute model when the requested model **declines for policy reasons**. Unsupported model + list → 400 |
| `fallback_credit_token` | String or `{token, mode:"strict"|"best_effort"}` (object form needs `fallback-credit-2026-07-01`). From a refusal's `stop_details`; retry within **5 min**, same org/workspace/platform/body → re-cache cost billed at cache-read rate. Batch items ignore it |
| `thinking.display` | adds `"updates"`; `thinking.block_binding.prefix_mismatch_behavior` `error` (default) / `drop_block` |
| `output_format` | **Deprecated** → use `output_config.format` |

### 2.4 Response (`Message`)

| Field | Notes |
|---|---|
| `id` (`msg_…`), `type: "message"`, `role: "assistant"`, `model` | |
| `content[]` | `text` (with `citations`), `thinking` (+`signature`), `redacted_thinking`, `tool_use`, `server_tool_use`, `web_search_tool_result`, `web_fetch_tool_result`, `code_execution_tool_result`, `bash_code_execution_tool_result`, `text_editor_code_execution_tool_result`, `tool_search_tool_result`, `container_upload` |
| `stop_reason` | `end_turn`, `max_tokens`, `stop_sequence`, `tool_use`, `pause_turn` (resend as-is to continue), `refusal`, `model_context_window_exceeded`; beta adds `compaction`. Null only in `message_start` when streaming |
| `stop_sequence` | matched string or null |
| `stop_details` | Refusal info: `type:"refusal"`, `category` `cyber`/`bio`/`frontier_llm`/`reasoning_extraction`/`general_harms`/null, `explanation`. Beta adds `fallback_credit_token`, `fallback_has_prefill_claim`, `recommended_model` |
| `container` | `{id, expires_at, skills[]}` when a container tool ran |
| `diagnostics.cache_miss_reason` | `model_changed` / `system_changed` / `tools_changed` / `messages_changed` (each with `cache_missed_input_tokens`), `previous_message_not_found`, `unavailable`; `null` = still pending |
| `usage` | see below |
| beta: `context_management.applied_edits`, `input_transformations[]` (`thinking_dropped`, `thinking_mismatch_allowed`; needs `thinking-binding-controls-2026-08-01`) | |

**`usage` fields:**

| Field | Meaning |
|---|---|
| `input_tokens` | Uncached input tokens (after last cache breakpoint) |
| `cache_creation_input_tokens` | Tokens written to cache |
| `cache_read_input_tokens` | Tokens read from cache |
| `cache_creation.ephemeral_5m_input_tokens` / `.ephemeral_1h_input_tokens` | Cache-write split by TTL (priced differently) |
| `output_tokens` | Billed output (non-zero even for empty text) |
| `output_tokens_details.thinking_tokens` | Reasoning part of `output_tokens` (re-tokenized estimate, ≤ output_tokens) |
| `server_tool_use.web_search_requests` / `.web_fetch_requests` | Server-tool call counts (billed per search) |
| `service_tier` | `standard` / `priority` / `batch` |
| `inference_geo` | Region actually used |
| `speed` | `standard` / `fast` |
| beta `iterations[]` | Per sampling iteration (`type:"message"` with own input/output/cache counts + `model`; `type:"compaction"` = cost of the summarization call itself). Last `message` entry ≈ current context size |
| beta `fallback_credit` | `status.type` `redeemed` / `not_applied` (+`reason`: `body_mismatch`, `expired`, `wrong_workspace`, `variant_fields_present` + `remove_to_redeem`, …) |

Total input = `input_tokens + cache_creation_input_tokens + cache_read_input_tokens`.

**Streaming events:** `message_start` (full `message`, usage so far), `content_block_start`, `content_block_delta`
(`text_delta`, `input_json_delta`, `thinking_delta`, `signature_delta`, `citations_delta`), `content_block_stop`,
`message_delta` (`delta.stop_reason/stop_sequence/stop_details/container` + **cumulative** `usage`), `message_stop`.

---

## 3. Message Batches

**Create** `POST /v1/messages/batches` body: `requests[]` (1–**100 000**), each `{custom_id, params}`.
`custom_id`: unique in batch, `^[a-zA-Z0-9_-]{1,64}$`. `params` = full Messages create body (same GA field set incl.
`output_config`, `tools`, `cache_control`, `service_tier`, `speed`, `diagnostics`; `stream` is listed but pointless).
Header `anthropic-user-profile-id` applies to every request; a conflicting per-request `user_profile_id` errors that item.
Batch creation only checks the id's format: a well-formed id from another org still creates the batch, then every item
ends `errored` (`invalid_request_error`). A batch created with `anthropic-version: 2026-10-21` applies that version's
rules to each item.
Processing starts immediately; up to **24 h**.

**`MessageBatch` object:** `id`, `type:"message_batch"`, `processing_status` `in_progress`/`canceling`/`ended`,
`request_counts {processing, succeeded, errored, canceled, expired}` (non-processing counts stay 0 until the whole batch
ends), `created_at`, `expires_at` (created + 24 h), `ended_at`, `cancel_initiated_at`, `archived_at` (results gone),
`results_url` (set once ended).

| Op | Behavior |
|---|---|
| Retrieve | Idempotent; use for polling |
| List | `after_id`/`before_id`/`limit` (20, 1–1000); newest first; workspace-scoped |
| Results | JSONL stream, **not in request order** — match by `custom_id`. Line = `{custom_id, result}`; `result.type`: `succeeded` (`message`), `errored` (`error: {type:"error", error:{type, message}, request_id}`; error types `invalid_request_error`, `authentication_error`, `billing_error`, `permission_error`, `not_found_error`, `rate_limit_error`, `timeout_error`, `api_error`, `overloaded_error`), `canceled`, `expired` |
| Cancel | Any time before end → `canceling`; in-flight non-interruptible requests may still finish (cancel can yield 0 canceled) |
| Delete | Only after processing ended (cancel first); returns `{id, type:"message_batch_deleted"}` |

Batch usage reports `service_tier: "batch"`.

---

## 4. `POST /v1/messages/count_tokens`

Body: `model`, `messages` (req), `system`, `tools`, `tool_choice`, `thinking`, `output_config`, `cache_control`, `speed`
(no `max_tokens`). Beta version also accepts `context_management`, `compaction`, `mcp_servers`, beta tools.
Returns `{input_tokens}`; beta adds `context_management.original_input_tokens` (count before edits). Counts include tools,
images and documents.

---

## 5. Models API

`GET /v1/models` query: `after_id`, `before_id`, `limit` (20, 1–1000), `lifecycle[]` (≤3 of `active`/`deprecated`/
`retired`; default returns active+deprecated, retired only on request). `GET /v1/models/{model_id}` accepts id or alias
(resolves alias). Passing `anthropic-beta` to these GA methods is deprecated; the SDK majors from 2026-10-21 removed
`betas` from them (use `client.beta.models`, which returns `BetaModelInfo`).

**`ModelInfo`:** `type:"model"`, `id`, `display_name`, `created_at` (release; epoch if unknown), `lifecycle`
(`active` / `deprecated` = callable by existing users, closed to new / `retired` = calls fail), `deprecated_at`,
`retires_at` (can be revised), `line` (`haiku`/`sonnet`/`opus`/`fable`/`mythos`/null — don't parse from id),
`max_input_tokens` (context window), `max_tokens` (max output param), `capabilities`:

| Capability key | Sub-keys (`{supported: bool}` each) |
|---|---|
| `batch`, `citations`, `image_input`, `pdf_input`, `structured_outputs` | — |
| `code_execution` | whether code-exec can call other tools (programmatic tool calling / dynamic filtering) |
| `server_tools` | `code_execution`, `web_search` (≥1 version supported; org admin may still disable) |
| `context_management` | `clear_thinking_20251015`, `clear_tool_uses_20250919`, `compact_20260112` |
| `effort` | `low`, `medium`, `high`, `xhigh`, `max` |
| `thinking` | `types.adaptive`, `types.enabled`, `types.disabled` (`disabled:false` ⇒ sending it is a 400), `types.between_tools` (10-15; Sonnet 5.5's "no up-front thinking" mode) |

---

## 6. Files API (GA, no beta header in GA reference)

- Upload: multipart `file` (only final path component of filename kept; empty → `unnamed.<ext>`),
  optional `expires_in_seconds` **3600–7 776 000** (1 h – 90 d).
- `FileMetadata`: `id`, `type:"file"`, `filename` (≤500), `mime_type`, `size_bytes`, `created_at`, `downloadable`
  (default false), `expires_at` (null = no expiry).
- List: `limit`, opaque `page` cursor (`page_…`, response `next_page`), or `ids[]` (≤100, mutually exclusive with
  page/limit; unknown/deleted ids silently omitted).
- Delete returns `{id, type:"file_deleted"}`. Reference in messages via `{source:{type:"file", file_id}}` (image/document)
  or `container_upload`.

## 7. Skills API (GA)

- Create: multipart `files[]` (single top-level dir with `SKILL.md` at root), optional `display_name` (≤255; defaults to
  SKILL.md `name`, not unique). `Skill`: `id`, `display_name`, `source.type` (`custom`, `anthropic`, `anthropic_example`,
  `plugin`), `latest_version_id` (what `"latest"` resolves to), `created_at`, `updated_at`.
- `SkillVersion`: `id`, `skill_id`, `name` (immutable kebab-case slug from first upload; later uploads must match),
  `description` (from SKILL.md), `created_at`. Lists use `page`/`next_page`.
- Use in Messages via `container.skills[]` (≤20) with a code-execution tool.

## 8. Legacy Text Completions

**2026-11-17:** the `api/completions` and `api/completions/create` reference pages are gone from the docs index (no
release note). Whether `/v1/complete` still answers is not stated in the docs — treat it as unsupported.

`POST /v1/complete` — deprecated; `prompt`, `model`, `max_tokens_to_sample` (≥1), `stop_sequences`, `stream`,
`metadata`, deprecated sampling params. Returns `{type:"completion", completion, stop_reason, model}`. Future models and
features are not supported — don't use. Removed from the TypeScript/Go/Java/Ruby SDKs and `ant` in their 2026-10-21
majors (Python dropped it in 1.0).

---

## 9. Gotchas

- Sampling params: on newer models `temperature≠1`, `top_p<0.99`, any `top_k` → **400**. Remove them rather than tune.
  With `anthropic-version: 2026-10-21` any value, even the default, → 400 on every model.
- `2026-10-21` also rejects `document` blocks directly in assistant turns and `citations` arrays on user-turn text
  (re-sending Claude's cited replies as `assistant` turns is fine).
- Prefill (final assistant turn) returns 400 on models that don't support it.
- `budget_tokens` must be ≥1024 and < `max_tokens`; thinking counts toward `max_tokens`.
- `allowed_domains` and `blocked_domains` are mutually exclusive on web search.
- Batch results are unordered; always key on `custom_id`. Results vanish at `archived_at`.
- In streaming, `message_delta.usage` is cumulative — don't sum deltas.
- Admin updates are `POST`, not `PATCH`; agents/workspaces/service accounts archive instead of delete.
- `output_format` (beta) is deprecated; use `output_config.format`.

## 10. UzExam notes

- **Content regen on `claude-sonnet-5-5`** (~35k calls/mo): `output_config: {effort, format:{type:"json_schema", schema}}`
  is GA — no beta header. Do not send `temperature`/`top_p`/`top_k` (post-Opus-4.6 models reject them). Check
  `GET /v1/models/claude-sonnet-5-5` → `capabilities.effort.*` and `structured_outputs` before changing effort levels.
- **Metering (`meter_call`)**: bill from `usage` — `input_tokens`, `cache_creation.ephemeral_5m/1h_input_tokens` (different
  write prices), `cache_read_input_tokens`, `output_tokens`, `server_tool_use.web_search_requests` (per-search charge),
  `service_tier` (`batch` = discounted). `output_tokens_details.thinking_tokens` is a breakdown, not extra cost.
- **Fixed ~1.5k system prompt**: put `cache_control` on the system block (or top-level `cache_control`); check that it
  meets the model's minimum cacheable length. For "cache hit rate low" debugging send
  `diagnostics.previous_message_id` and read `diagnostics.cache_miss_reason`. `max_tokens: 0` pre-warms the cache.
- **Bulk regen via Batches**: ≤100 000 requests/batch, `custom_id` ≤64 chars `[A-Za-z0-9_-]` (use question id), 24 h
  window, poll `retrieve`, then stream `results`; handle `errored`/`expired` items individually.
- **Mentor chat SSE (`claude-sonnet-4-6`)**: final stop/usage come in `message_delta`; handle `stop_reason`
  `refusal` (read `stop_details.category`) and `pause_turn` with server tools.
- **Web research tools**: `web_search_20260209` / `web_fetch_20260209` are GA; set `max_uses` to cap spend. Newer
  `_20260318` versions add `response_inclusion` (and `use_cache` for fetch).
- **API version (2026-10-29):** our SDK `anthropic==0.97.0` sends `2023-06-01`; the `2026-10-21` request rules above
  only apply after an upgrade to SDK 2.x (or a manual header change).
- **Model list**: our models `claude-sonnet-5-5`, `claude-opus-5`, `claude-haiku-4-5`, `claude-sonnet-4-6` are not marked
  deprecated. `claude-sonnet-4-5` reaches EOL **2026-11-30**. Watch `lifecycle`/`retires_at` from the Models API.

## Sources

Read in detail:
- https://platform.claude.com/docs/en/api/messages/create
- https://platform.claude.com/docs/en/api/messages/count_tokens
- https://platform.claude.com/docs/en/api/messages/batches/create
- https://platform.claude.com/docs/en/api/messages/batches/retrieve
- https://platform.claude.com/docs/en/api/messages/batches/list
- https://platform.claude.com/docs/en/api/messages/batches/results
- https://platform.claude.com/docs/en/api/messages/batches/cancel
- https://platform.claude.com/docs/en/api/messages/batches/delete
- https://platform.claude.com/docs/en/api/beta/messages/create
- https://platform.claude.com/docs/en/api/beta/messages/count_tokens
- https://platform.claude.com/docs/en/api/models
- https://platform.claude.com/docs/en/api/models/list
- https://platform.claude.com/docs/en/api/models/retrieve
- https://platform.claude.com/docs/en/api/files/upload
- https://platform.claude.com/docs/en/api/files/list
- https://platform.claude.com/docs/en/api/files/retrieve_metadata
- https://platform.claude.com/docs/en/api/files/download
- https://platform.claude.com/docs/en/api/files/delete
- https://platform.claude.com/docs/en/api/skills/create
- https://platform.claude.com/docs/en/api/skills/list
- https://platform.claude.com/docs/en/api/skills/retrieve
- https://platform.claude.com/docs/en/api/skills/delete
- https://platform.claude.com/docs/en/api/skills/versions/create
- https://platform.claude.com/docs/en/api/skills/versions/list
- https://platform.claude.com/docs/en/api/skills/versions/retrieve
- https://platform.claude.com/docs/en/api/skills/versions/delete
- https://platform.claude.com/docs/en/api/completions/create
- https://platform.claude.com/docs/en/api/beta/agents (+ /create)
- https://platform.claude.com/docs/en/api/beta/sessions (+ /create)
- https://platform.claude.com/docs/en/api/beta/webhooks
- https://platform.claude.com/docs/en/api/user_profiles (+ /create, /list, /retrieve, /update, /delete, /action_urls) — 2026-10-29
- https://platform.claude.com/docs/en/api/organization/workspaces/rate_limits/update — 2026-10-29
- https://platform.claude.com/docs/en/api/beta/organization/webhooks (+ sub-pages) — 2026-10-29
- https://platform.claude.com/docs/en/api/migration-2026-10-21 — 2026-10-29

Note: the endpoint inventory (§1) was built from the front matter, method+path lines and header requirements of all
~494 `api/…` reference pages (GA, beta, organization/Admin, compliance), excluding the guide pages covered elsewhere.

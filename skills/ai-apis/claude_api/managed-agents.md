# Claude Managed Agents

> As of 2026-10-18; 2026-11-17 note: **self-hosted Claude Managed Agents** launched 11-12 (whole service on your own
> infrastructure — agents, sessions, history stored there; model requests to a provider you pick, Anthropic by default;
> access via account team; https://platform.claude.com/docs/en/managed-agents/self-hosted). Dreams supports Fable 5.2.
> Source: platform.claude.com/docs (EN).

Status: **beta**. Every endpoint needs `anthropic-beta: managed-agents-2026-04-01` (the SDK adds it for you). Enabled
by default on all API accounts. MCP tunnels and dreaming are a narrower **research preview** that needs an access request.

## 1. What it is, and how it compares

Managed Agents is an agent harness that Anthropic hosts: the agent loop, tool execution, a sandbox, history, prompt caching
and compaction. You send events and read events back. It suits long-running, asynchronous, stateful work, and scheduled runs.

| | Messages API + tool use | Claude Agent SDK | Managed Agents |
|---|---|---|---|
| Who runs the loop | You (`messages.create` in a loop) | Your process (SDK) | Anthropic's servers |
| Tool execution | You run every tool | SDK runs built-in tools on your filesystem | Built-in tools run in a sandbox (cloud, or your self-hosted worker); you run only custom tools |
| State | You resend the history array each turn | In-process | Stored server-side (events, sandbox checkpoint) |
| Config | Sent with each request | `ClaudeAgentOptions` per run | `agents.create` once, **versioned** server-side |
| Batch 50% discount | Yes | n/a | **No** (there is no batch mode) |
| Structured output (`output_config.format`) | Yes | — | Not exposed on the agent. Deliverables are files or messages; use an outcome rubric to check them |
| ZDR / HIPAA BAA | Eligible | — | **Not eligible** (stateful by design) |
| Billing | Tokens | Tokens | Tokens + **$0.08 per session-hour** of `running` time |

Request parameters such as `max_tokens` defaults, `thinking` config, prefill and tool-argument JSON escaping are handled by
the runtime. They are not on the agent definition, so upgrading the model is usually a one-field change to `model`.

## 2. Core objects

| Object | ID prefix | Key facts |
|---|---|---|
| **Agent** | `agent_` | Holds `name` (required), `model` (required, Claude 4.5+), `system`, `tools`, `mcp_servers`, `skills`, `multiagent`, `description`, `metadata`. Versioned: `version` starts at 1 and goes up only when an update changes something (no-op updates return the current version). Archiving is one-way: the agent becomes read-only, new sessions can't use it, and running sessions continue. |
| **Agent version** | — | `GET /v1/agents/{id}/versions`. A session can pin a version with `agent={"type":"agent","id":…,"version":N}`. A plain string means the latest version. |
| **Environment** | `env_` | Where the sandbox runs: `config.type` `cloud` or `self_hosted`. **Not versioned.** Many sessions can share one, but each session gets its own fresh container. You can delete one only when no session references it. |
| **Session** | `sesn_` | A running agent instance in an environment. Statuses: `idle` (sessions without `initial_events` start here), `running`, `rescheduling` (transient retry), `terminated` (unrecoverable error or archived). A session that finishes its work goes **idle**, not terminated. |
| **Event** | `sevt_` | Named `{domain}.{action}`: `user.*`, `agent.*`, `session.*`, `span.*`, `system.message`, `workflow_run.*`. Persisted, with `processed_at`. |
| **Session thread** | `sthr_` | One context-isolated event stream per agent in a multiagent session. The session-level stream is the primary thread. |
| **Vault / credential** | `vlt_` / `vcrd_` | Workspace-scoped store of per-end-user credentials, attached with `vault_ids` when the session is created. |
| **Memory store** | `memstore_` | Workspace-scoped set of text docs mounted at `/mnt/memory/<slug>/`. Every write creates a version (`memver_`). |
| **Deployment** | `depl_` | Cron schedule plus session config. Each fire produces a **deployment run** (`drun_`). |
| **Workflow run** | — | A background program that the agent writes to fan out work to many agents (dynamic workflows). |
| **Dream** | `drm_` | Async job that rebuilds a memory store from that store plus 1–100 past sessions. |
| **Outcome** | `outc_` | A rubric-graded goal sent with `user.define_outcome`. A separate grader context iterates until the goal is met. |
| **Webhook** | `whe_` | Console-registered HTTPS endpoint for lifecycle notifications. |

Python SDK names: `client.beta.agents.{create,update,archive,versions.list}`,
`client.beta.environments.{create,list,retrieve,archive,delete,work.stats,work.stop}`,
`client.beta.sessions.{create,retrieve,list,update,archive,delete}`,
`client.beta.sessions.events.{send,list,stream}`, `client.beta.sessions.threads.{list,archive,events.stream,events.list}`,
`client.beta.sessions.resources.{add,list,update,delete}`, `client.beta.vaults(.credentials).*`,
`client.beta.memory_stores(.memories|.memory_versions).*`, `client.beta.deployments.{create,update,pause,unpause,archive,run}`,
`client.beta.deployment_runs.list`, `client.beta.dreams.*`, `client.beta.webhooks.unwrap`. The CLI is `ant` (`ant apply <file>.md|.yaml`
for declarative agent/env/vault/deployment files; it records IDs in `claude-lock.json`).

### Beta headers

| Header | Scope |
|---|---|
| `managed-agents-2026-04-01` | All agents, environments, sessions, threads, vaults, deployments, and session-scoped `GET /v1/files?scope_id=` |
| `agent-memory-2026-07-22` | Alternative header for **memory-store** endpoints. Sending it together with `managed-agents-2026-04-01` on a memory-store call returns **400**: use one or the other. Attaching a store to a session still uses the managed-agents header. |
| `dreaming-2026-04-21` | Dream endpoints (in addition to the managed-agents header). Research preview. |

## 3. Agent definition details

```python
agent = client.beta.agents.create(
    name="Content QA",
    model={"id": "claude-sonnet-5-5", "effort": "medium"},   # or just "claude-sonnet-5-5"
    system="…",
    tools=[{"type": "agent_toolset_20260401",
            "default_config": {"enabled": False, "permission_policy": {"type": "always_ask"}},
            "configs": [{"name": "read", "enabled": True,
                         "permission_policy": {"type": "always_allow"}}]}],
)
```

- **`model` object fields**: `id`, `effort` (`low|medium|high|xhigh|max`, or `{"type":"high"}`; the default is filled in, e.g. `medium`),
  `speed` (`standard` or `fast`; fast mode works on Opus 5.5/5/4.8 at premium price), `inference_geo` (`us` or `global`;
  `us` costs 1.1× on tokens). The geo pin is checked against the workspace `allowed_inference_geos` on save, on session create
  and on **every turn**. In multiagent setups, every listed agent must share the same pin, or none can have one.
- **Update semantics** (`POST /v1/agents/{id}`):
  - `version` is optional. If you send it, a mismatch returns 409 (optimistic concurrency). If you omit it, the last write wins.
  - Fields you omit are kept.
  - Scalars are replaced. Arrays (`tools`, `mcp_servers`, `skills`) are **fully replaced**.
  - `metadata` is merged per key, and a `null` value deletes that key.
  - Sending `model` without `inference_geo` clears the pin. With the same model `id`, `effort` is kept; with a changed `id`, `effort` resets to that model's default.
- **Per-session overrides**: `agent={"type":"agent_with_overrides","id":…,"version"?:…, "model"|"system"|"tools"|"mcp_servers"|"skills": …}`.
  - An override replaces the field in full and never merges. A `model` override drops the agent's `effort`, so set it again inside the override.
  - `model: null` returns 400 `agent_model_required`. Clearing `tools` fails if skills remain, because skills need `read`.
- **After creation**, only `tools` and `mcp_servers` can change, and only while the session is `idle`. The change is local to the session. To steer the agent
  mid-session use a `system.message` event; `system` itself is fixed.
- Pinning gotcha: agents listed in `predefined_agents` stay pinned to the version that was resolved when the parent was saved. Deployments
  pin a version too, so after an update, repoint them.

## 4. Tools in sessions

`agent_toolset_20260401` enables 8 built-in tools: `bash`, `read`, `write`, `edit`, `glob`, `grep`, `web_fetch`, `web_search`.

- Use `configs: [{name, enabled, permission_policy, …}]` per tool, and `default_config` for the baseline. Allowlist style:
  `default_config.enabled=false`, then enable the tools you need.
- A tool output over **100,000 chars (~25k tokens)** is written to a file in the sandbox. The model sees a truncated preview plus the file path.
- **Web tools run on Anthropic's servers**, not in the sandbox:
  - Per-tool `allowed_domains` or `blocked_domains` (one list per entry, 1–64 domains each). A listed domain covers its subdomains.
  - Not accepted in the lists: wildcards, schemes, ports, IPs, `web_fetch` paths, or non-ASCII names.
  - `max_content_tokens` sets a fetch cap. `user_location` localizes search.
  - Not available on the toolset: `max_uses`, `citations`, `cache_control`.
  - A disallowed fetch returns `is_error` with `url_not_allowed`.
  - Org-level web settings in the Console do **not** apply to Managed Agents.
- **Custom tools**: `{"type":"custom","name","description","input_schema"}`.
  - The agent emits `agent.custom_tool_use`, and you reply with `user.custom_tool_result` (`custom_tool_use_id`). You can reply before the idle event arrives.
  - Names can't start with `mcp__` or `ant__` (`ant__` is reserved), and can't match a built-in tool name.
  - At most 256 entries in `tools`. `input_schema` must not use `$ref` or a top-level `oneOf`, `anyOf` or `allOf`.
- **MCP connector**:
  - Declare up to **20** servers per agent in `mcp_servers` (`type:"url"`, `name`, `url` ≤2,048 chars), and pair each with `{"type":"mcp_toolset","mcp_server_name":…}`.
  - The transport is streamable HTTP; SSE-only servers still work through a fallback.
  - Auth comes from vaults, matched by normalized URL.
  - Connection failures surface as a `session.error` (`mcp_connection_failed_error` or `mcp_authentication_failed_error`). The session keeps running, and the connection is retried on the next idle→running transition.
- **Skills**:
  - Use `skills: [{"type":"anthropic"|"custom","skill_id","version"?}]`. Anthropic skills are `pptx`, `xlsx`, `docx`, `pdf`.
  - Up to **500 skills per session**. More skills means a slower sandbox start.
  - A mounted GitHub repo's `.claude/skills/<name>/SKILL.md` is auto-discovered, cloud only, and acts as agent instructions with no review step.
- **Files**:
  - Mount Files API uploads as `resources: [{"type":"file","file_id","mount_path"}]`. They appear read-only under `/mnt/session/uploads/`. Max **500 files/session**.
  - Anything the agent writes to `/mnt/session/outputs/` is listable with `files.list(scope_id=session.id)`. Files can appear a few seconds after the session goes idle.
- **GitHub**:
  - `{"type":"github_repository","url":"https://github.com/o/r","authorization_token","mount_path"?,"checkout"?}`. The repo clones to `/workspace/<repo>` and is cached across sessions.
  - Tokens can be rotated mid-session, but the set of mounted repos is fixed for the session.
- In a cloud sandbox, `read` also loads `CLAUDE.md`/`AGENTS.md` files from parent directories, and up to 5 levels of `@path` imports. Only disabling `read` turns this off.

## 5. Permission policies

| Policy | Behavior |
|---|---|
| `always_allow` | Runs with no confirmation. **Default for the agent toolset.** |
| `always_ask` | The session pauses (`requires_action`) until it gets `user.tool_confirmation`. **Default for MCP toolsets.** |
| `auto` | The server evaluates each call. It either runs it, denies it (`reason_code: high_risk`, cannot be overridden), or asks you (`indeterminate`). Not a human checkpoint. |

- Every `agent.tool_use` and `agent.mcp_tool_use` event carries `evaluated_permission` (`allow`/`ask`/`deny`) and usually an `evaluation` object.
- To answer, send `{"type":"user.tool_confirmation","tool_use_id":…, "result":"allow"|"deny","deny_message"?}`. Confirming a call that isn't `ask` returns 400.
- **A paused session waits indefinitely**, so unattended jobs need code that answers or interrupts.
- Under `auto`, text in `user.message` (and the description in `user.define_outcome`) counts as *your intent*. Tool results, fetched pages and inter-thread messages don't.
- Policies don't govern custom tools; your code decides those. Agent policy updates apply only to new sessions.
- Security guide's recommendation: `auto` on `bash/write/edit/web_fetch` and on read-only MCP tools; `always_ask` on irreversible or data-changing tools and on `bash` when relaying end-user text; `always_allow` on `read/glob/grep`.

## 6. Environments and sandboxes

**Cloud** (`type: cloud`). Specs:

| Spec | Value |
|---|---|
| OS / arch | Ubuntu 24.04, x86_64 |
| Resources | ≤8 GB RAM, ≤10 GB disk |
| Languages | Python 3.10–3.13 (pip, uv, poetry), Node 20–22, Go 1.24/1.25, Rust, Java 21, Ruby, PHP 8.3, GCC/Clang |
| Databases | PostgreSQL 16 and Redis 7 (installed, not running), SQLite |
| Other tools | ffmpeg, ImageMagick, pandoc, LibreOffice, poppler, tesseract (English only), TeX Live, Playwright + Chromium (`/opt/pw-browsers`) |

Configuration:
- `packages`: `{apt,cargo,gem,go,npm,pip}`. Installed alphabetically and cached per environment. Requires `allow_package_managers: true` under `limited` networking.
- **Networking**: `limited` (only `allowed_hosts`, as exact hosts or `*.x.com`, plus optional `allow_package_managers` and `allow_mcp_servers`) or `unrestricted`.
  - **Gotcha: an API create that omits `networking` gets `unrestricted`** (the Console defaults to Limited).
  - Under `limited`, `allowed_hosts` also filters `web_search`/`web_fetch`. With an empty list, the web tools return nothing.
  - A blocked request on port 80/443 gets a 403 that names the host.
  - Session create returns 400 if an MCP host or web `allowed_domains` entry falls outside `allowed_hosts`.
- Access is granted **per host**, not per operation (e.g. `git push` to an allowed host works). That makes allowed hosts an exfil path under prompt injection.
- Checkpoints: the sandbox is checkpointed on idle and **kept 30 days from sandbox creation**. Activity does not extend this. After 30 days, a resumed session gets a fresh sandbox.

**Self-hosted** (`type: self_hosted`). The environment is a work queue, and your **worker** claims items, runs bash/file/custom tools locally, and posts results back.
- Claude, history and tool I/O still go through Anthropic; only files and processes stay on your side.
- Workers: `ant beta:worker poll|run` (flags `--environment-id`, `--environment-key`, `--workdir`, `--on-work`, `--max-idle` default 60s), or the Python/TS/Go SDK
  (`EnvironmentWorker`, `work.poller()`, `sessions.events.tool_runner()`). Needs a Linux host with `/bin/bash` and outbound HTTPS only.
- The environment key (`ANTHROPIC_ENVIRONMENT_KEY`) is generated **only in the Console**. Each work item also carries a per-session `secret`, which memory-store access requires.
- Supports `memory_store` resources only (`file` or `github_repository` returns 400). No repo skill discovery, no env-var vault credentials, no pre-installed runtimes.
- Memory is a local copy that the worker syncs every 15 s by default (min 5 s). Custom tools are served by SDK workers only.
- Queue health: `GET /v1/environments/{id}/work/stats` returns `depth`, `pending`, `oldest_queued_at`, `workers_polling` (polled in the last 30 s). Graceful stop: `POST …/work/{work_id}/stop` (`force:true` stops immediately).
- Sessions queue (they don't fail) when no worker is connected. Platform guides exist for Cloudflare, Daytona, E2B, Modal, Fly.io, Vercel, GKE, AWS Lambda MicroVMs and others.
- Shared responsibility: you own image hardening, egress, key rotation, log retention and per-session isolation.

## 7. Sessions and the event stream

- Create with `sessions.create(agent=…, environment_id=…, title?, vault_ids?, resources?, budget?, initial_events?)`.
  - `initial_events`: ≤50 events, only `user.message`/`user.define_outcome`, all-or-nothing validation. A non-empty list starts the session `running` immediately.
  - Limits: >1 outcome or >100 file document blocks returns 400; a body over 32 MB returns 413.
- The sandbox starts provisioning as soon as the session is created.
- **Open the stream before sending** (`with client.beta.sessions.events.stream(id) as stream:`), because a stream only carries events emitted after it opens.
  To reconnect: open the stream, list the history to build a set of seen IDs, then tail the stream and skip IDs you've seen.
- Events you send:

| Event | Purpose |
|---|---|
| `user.message` | Text, image or document content |
| `user.interrupt` | Stop the agent; optional `session_thread_id`. Ends no workflow run. |
| `user.custom_tool_result` | Answer a custom tool call |
| `user.tool_confirmation` | Allow or deny a call under a permission policy |
| `user.define_outcome` | Start an outcome |
| `user.tool_result` | Self-hosted only |
| `system.message` | 1–1000 text items appended as a `role:system` turn |

  - `system.message` is supported only on Fable 5.1/5, Mythos 5.1/5, Opus 5.5/5/4.8, Sonnet 5.5 and Haiku 5.5. **Not Sonnet 4.6 or Haiku 4.5**: those return `model_does_not_support_mid_conversation_system`.
- `session.status_idle.stop_reason.type` values:

| Value | Meaning | What to do |
|---|---|---|
| `end_turn` | Done, or interrupted | Send more work if you have it |
| `requires_action` | Calls are waiting on you; `event_ids` lists them | Answer each one |
| `budget_reached` | The budget cap was hit | Raise or remove the budget |
| `retries_exhausted` | Retries ran out or the error isn't retryable | Read the preceding `session.error` |
| `refusal` | The model refused | — |

- Other key events:
  - Agent: `agent.message` (buffered, one per model request), `agent.thinking` (progress signal, no content), `agent.tool_use`/`tool_result`, `agent.mcp_tool_use`/`mcp_tool_result`, `agent.custom_tool_use`, `agent.thread_context_compacted`.
  - Session: `session.error` (typed `error` plus `retry_status`: `retrying` or `exhausted`), `session.usage`, `session.updated`, `session.deleted`.
  - Spans: `span.model_request_start/end` (`model_usage`).
  - Content withheld by policy arrives as a `{"type":"redacted"}` block. Clients can't send one (400).
- **Event deltas** (live text preview):
  - Add `?event_deltas[]=agent.message` (and/or `agent.thinking`) on `/v1/sessions/{id}/events/stream` or `/threads/{tid}/stream`.
  - You get `event_start`, then `event_delta`s (`delta.type:"content_delta"`, keyed by `(event_id, index)`), then the buffered `agent.message`, which is authoritative.
  - Best-effort: deltas can be shed under load, are never persisted, aren't replayed on reconnect, and cover text only.
  - The format differs from Messages SSE (no block start/stop events), so Messages accumulators don't carry over.
- Operations:
  - List sessions: cursor pagination (`page`/`next_page`/`prev_page`, `order` asc/desc).
  - Archive (keeps history, blocks new events) and delete (removes record, events, sandbox and session-produced files) both require a non-`running` session, so interrupt first.

## 8. Session budgets

- `budget={"type":"limit","max_list_cost":{"amount":"125","currency":"USD"}}`. `amount` is **whole US cents as a string** (`"125"` = $1.25; `"25.00"` is rejected). USD only.
- The cost is measured at **public list prices**, not your contract price:
  - tokens at each served model's rate,
  - web search at $10/1k,
  - runtime at $0.08/h.
- The cap is checked **between model requests**. The request that crosses it finishes, and so do its tool calls, so overshoot is up to about one request per thread
  (e.g. a `"50"` cap can pause at `"53"`).
- At the cap, each thread pauses with `budget_reached`, then a `session.usage` event, then `session.status_idle(budget_reached)`. The session is not terminated.
  While paused, it accepts only settle events (tool results and confirmations, interrupt); `user.message` returns 400.
- A budget can be attached **only at creation**. You can change it (the new value must be > consumed list cost; base it on `usage.list_cost` + 1¢) or remove it.
  Removal is one-way. Either change auto-resumes the paused work.
- Multiagent sessions share one budget across threads, and advisor calls count at the advisor model's price. A model with no list price makes a budgeted create return 400.
- Deployments copy the budget **onto each run** (it is not cumulative), and a deployment's budget can be cleared and set again.
- This is a hard dollar cap. It is different from the Messages API's advisory `task budgets`.

## 9. Multiagent orchestration and dynamic workflows

Set this in `multiagent: {"type":"multiagent_20261001", "subagents":…, "workflows":…, "advisor":…}`. The older `coordinator` type has subagents and an advisor only.

| Setting | Default | Notes |
|---|---|---|
| `subagents` | enabled | Delegation is **one level deep**. `predefined_agents` takes up to 20 (ID string, `{"type":"agent","id","version"?}`, or `{"type":"self"}`). `inline_agents` is on by default; inline agents use the parent's model, tools and MCP servers. ≤**25 child threads** at once, idle ones included; archiving a thread frees its slot. Listed agents can't have `multiagent` themselves. |
| `workflows` | enabled | The agent writes a program (phases, fan-out, retries) and the server runs it in the background as a **workflow run**. There is no approval step before a run starts. Limits: 64 concurrent threads/run, 1,000 agents/run lifetime (`thread_limit_error`), 24 h default lifetime (`timeout_error`, and the clock keeps running while paused), 10 open runs/session (`max_workflow_runs_error`). Runs don't nest. You can't see the workflow code or the per-thread results. Results: `completed`, `stopped`, `error` (`program_error`, `unknown_error`, …). |
| `advisor` | disabled | `{"type":"enabled","model":…}`. Only the primary thread consults it, through an `anthropic.advisor` thread whose advice arrives as `agent.thread_message_received`. Opus 5.5 returns **redacted** advice (the client sees a placeholder). The advisor can't be less capable than the agent. Billed at the advisor's rates. |

- All agents in a session share **one sandbox, filesystem and vault credentials**. Only their context and tools are separate. For real isolation, use separate sessions.
- Session status aggregates its threads: `running` if any thread runs. Tool calls that need you are cross-posted to the primary stream with `session_thread_id`.
- "Work is done" only when every run you saw has `workflow_run.status_ended` **and** a later `session.status_idle(end_turn)` arrives that you didn't trigger.
- While a run is open, archive or delete may return 400 (`workflow_run_open`) and session `agent` updates are refused. An interrupt doesn't end runs: send a `user.message` asking the agent to stop them.
- Web domain lists combine across agents: allowlists intersect, blocklists add up. The outcome grader never has web tools.

## 10. Outcomes, memory, dreams, vaults, deployments, webhooks

- **Outcomes**: `{"type":"user.define_outcome","description","rubric":{"type":"text","content":…}|{"type":"file","file_id":…},"max_iterations"}`.
  - `max_iterations` defaults to 3, max 20. The rubric is required. One outcome at a time; chain them after a terminal end event.
  - Grader events: `span.outcome_evaluation_start/ongoing/end` with result `satisfied`, `needs_revision`, `max_iterations_reached`, `failed` or `interrupted`.
  - The grader uses a separate context and has no web tools.
  - Read results from `session.outcome_evaluations`. Deliverables go to `/mnt/session/outputs/`.
- **Memory stores**:
  - Limits: ≤100 kB (~25k tokens) per memory, ≤10,000 memories per store, ≤**8 stores per session**. Stores attach at creation only, with `access` `read_write` (default) or `read_only`, and `instructions` ≤4,096 chars.
  - Writes create a version (`memver_`), retained **30 days**, though recent versions of live memories are always kept.
  - Optimistic concurrency: send a `content_sha256` precondition. You can redact old versions.
  - Risk: a read-write store plus untrusted input means poisoned memory for later sessions.
- **Dreams** (research preview, header `dreaming-2026-04-21`):
  - Input is a memory store plus 1–100 sessions, and the output is a **new** store; the input is never modified.
  - Models: Opus 5.5/5/4.8/4.7, Fable 5.1/5, Sonnet 5.5/5/4.6. `instructions` ≤4,096 chars.
  - Billed at plain token rates. Lifecycle: `pending` → `running` → done; you can cancel or archive.
- **Vaults**: the vault reference is set per session, and vaults are **workspace-scoped**, so any key in the workspace can use them. Max 20 credentials per vault; keys are unique and immutable (a duplicate returns 409). Credential types:
  - `mcp_oauth`: Anthropic refreshes the token if you give it a `refresh` block. `mcp_oauth_validate` diagnoses refresh failures.
  - `static_bearer`: a fixed token for an MCP server.
  - `environment_variable` (`secret_name`): code in the sandbox sees an opaque placeholder, which is swapped for the real secret at **egress** only on credential `allowed_hosts` and enabled `injection_location` (`header`/`body`).
    - It breaks clients that validate the key format or sign requests (SigV4).
    - Tokens obtained by exchanging the secret land in the sandbox unredacted.
    - Not available on self-hosted environments.
  - Secrets are write-only and never returned. Credentials are re-resolved periodically, so rotation reaches running sessions.
- **Scheduled deployments**:
  - Create with `deployments.create(name, agent, environment_id, initial_events=[user.message|user.define_outcome], schedule={"type":"cron","expression","timezone"}, budget?, resources?, vault_ids?)`.
  - Cron is POSIX with minute granularity and an IANA timezone, matched against wall-clock time. On DST days, nonexistent times are skipped and duplicated times fire twice, so avoid 1–3 AM local or use UTC.
  - Jitter is up to 15% of the interval, between 5 s and 9 min. Max **1,000 deployments per org**.
  - Each fire writes a `deployment_run`, including failed ones (`session_rate_limited_error` gets no retry and waits for the next slot; also `environment_archived_error`, `agent_archived_error`).
  - Unrecoverable errors auto-pause the deployment (`paused_reason`). An archived agent auto-archives it.
  - `pause` keeps manual `run()` working. `unpause` doesn't backfill missed runs. `archive` is terminal.
  - Manual runs emit no `deployment_run.*` webhooks.
- **Webhooks**:
  - Register in the Console. HTTPS on port 443, public host, `whsec_` signing secret; verify with `client.beta.webhooks.unwrap()` (5-minute freshness window).
  - Payloads carry only `data.type` and `data.id`, so fetch the object yourself.
  - Delivery: at-least-once (dedupe on `event.id`), unordered, 3 attempts with 5–120 s backoff, then dropped. There is no backfill.
  - A 3xx response, or a URL that resolves to a non-public IP, disables the endpoint immediately.
  - Names differ from the stream: `session.status_idled`, `session.status_run_started`, `session.budget_reached`.
  - Other event families: `deployment.*`, `deployment_run.{started,succeeded,failed}`, `vault*`, `agent.*`, `environment.*`, `memory_store.*`.

## 11. Observability

- Console session viewer (`platform.claude.com/sessions`, Developer/Admin roles only): timeline per thread, transcript, and an inspector with tabs for
  Session (cost vs. budget), Events (with Deltas), Tools (calls, failures, median duration), Resources and Threads. Add `?event=<id>` to deep-link. CLI: `ant beta:sessions connect`.
- `session.usage` fields: `input_tokens`, `output_tokens`, `cache_read_input_tokens`, `cache_creation.{ephemeral_5m,ephemeral_1h}_input_tokens`,
  `list_cost{amount,currency}`, `active_seconds` (overlapping threads counted once), `server_tool_use.{web_search_requests,web_fetch_requests (always 0)}`.
  A `session.usage` event is emitted right before every idle. Per-thread usage excludes runtime cost and doesn't sum exactly to the session total. The session total is authoritative.
- The cache TTL defaults to 5 minutes, so back-to-back turns benefit. Optionally run an offline reviewer: a Messages API job that reads events and flags overreach, repeated attempts, or misreporting.

## 12. Pricing

| Item | Rate |
|---|---|
| Tokens | Standard model prices; prompt-cache multipliers apply (Opus/Sonnet 5.5 cache hits are 0.05× input) |
| Session runtime | **$0.08 per session-hour**, metered to the ms, only while `running` (idle, rescheduling and terminated are free). Replaces code-execution container-hours. |
| Web search | $10 / 1,000 searches (web fetch has no per-request fee) |
| Modifiers that apply | Fast mode premium (`speed:"fast"`); `inference_geo:"us"` 1.1× |
| Modifiers that **don't** apply | **Batch API 50% discount** (there is no batch mode); partner cloud pricing (not available on Bedrock/Vertex/Foundry) |
| Dreams | Token rates of the chosen model |

Worked example from the docs: 1 h of Opus 5.5, 50k input and 15k output tokens: $0.20 + $0.30 + $0.08 = **$0.58**. With 40k of the input as cache reads it drops to **$0.428**.

## 13. Limits

| Limit | Value |
|---|---|
| Create endpoints (agents, sessions, environments, …) | 300 req/min per org |
| Read endpoints (retrieve, list, stream) | 1,200 req/min per org |
| Model requests | Count against normal Messages API rate limits and spend limits |
| MCP servers per agent | 20 |
| Skills per session | 500 |
| Files per session | 500 |
| Memory stores per session | 8 |
| Memories per store | 10,000 (100 kB each) |
| `initial_events` | 50 events; 32 MB body |
| Child threads | 25 (advisor and workflow-run threads exempt) |
| `predefined_agents` per list | 20 |
| Workflow runs | 10 open/session; 64 concurrent threads; 1,000 agents; 24 h lifetime |
| Vault credentials | 20 per vault |
| Deployments | 1,000 per org |
| Sandbox | 8 GB RAM, 10 GB disk; state kept 30 days |
| Domain lists | 1–64 domains |

## 14. Migration notes

- **From a Messages API loop**:
  - Drop the history array, the `tool_use` dispatch loop, your sandbox and your "is it done" logic. Idle with `end_turn` means done.
  - Keep the system prompt, model, and custom tools (now handled as events).
  - Web tool settings move into the toolset `configs`.
- **From the Agent SDK**:
  - `ClaudeAgentOptions` becomes `agents.create` (versioned). `query`/`ClaudeSDKClient` becomes sessions plus events.
  - `@tool` functions become `type: custom` tools. `permission_mode` and `can_use_tool` become `permission_policy`.
  - The `CLAUDE.md` hierarchy becomes a single `system` string.
  - Plan mode, output styles, slash commands, hooks and `max_turns` move to your client. For hooks, use `always_ask` and inspect each call.
- Checklist: environment, then agent, then sessions + streaming, then upload local files as resources, then move custom tool handlers into the event loop, then run a test session.

## UzExam notes

- **Bulk regen (Sonnet 5.5, ~35k calls/month, json_schema output)**: **stay on Messages API + Batch.** Managed Agents has no batch discount
  (−50% lost), adds $0.08/h of runtime, doesn't expose `output_config.format`, and adds agent overhead tokens (toolset definitions,
  memory/skill notes) to every request. Same work would cost roughly 2× or more for no quality gain.
- **Nightly content QA job** (e.g. a Sonnet 5.5 agent reviewing a few hundred flagged questions, cross-checking facts with web_search):
  technically a good fit (scheduled deployment, budget per run, outcome rubric, dynamic workflow fan-out).
  - Rough cost: 1 h, 2M input (1.6M cached) and 200k output tokens: $0.80 + $0.16 + $2.00 + $0.08 ≈ **$3/run, ~$90/month nightly**. Searches are extra at $10/1k.
  - That is comparable to our whole ~$200/month regen budget, so pilot weekly with `budget` `"300"` and measure first.
- **Policy conflicts if we adopt it**:
  - (1) `meter_call` must be written *before* every paid call. Managed Agents makes calls autonomously server-side, so we could only meter at
    session level: write a reserved record from the `budget` cap before `sessions.create`, then reconcile from `session.usage.list_cost`
    (list price, ≈ billed for us).
  - (2) A deployment's cron lives outside `ops/crontab.engagement.txt` (inv. 37: single schedule source). Prefer our own cron calling
    `sessions.create` with `initial_events`, so CronRun and `cron_health_check` still see it.
  - (3) Not ZDR-eligible. Never put user PII or answer keys from paid mocks in a session. Content questions are fine.
- **Safety defaults if piloting**:
  - Set networking `limited` explicitly (the API default is unrestricted).
  - No `bash`. Read and write content through a narrow **custom tool** that our Django side executes (HMAC creds stay with us, results go to the moderation queue rather than auto-publish).
  - `web_fetch`/`web_search` `allowed_domains` limited to trusted sources (e.g. uzbmb.uz, gov sites).
  - Memory store `read_only` for style rules.
  - Subscribe to `session.status_idled` and `session.budget_reached` webhooks at uzexam.uz.
- **Mentor chat (Sonnet 4.6 SSE)**: not a fit. It adds latency and per-hour runtime, `system.message` is unsupported on Sonnet 4.6, and we already own the SSE and billing.
- Scheduled deployments and dreams are the most interesting pieces long-term (e.g. weekly log-audit agent), but for now Claude Code
  sessions and our cron jobs cover this at lower cost. Revisit once the API leaves beta.

## Sources

- https://platform.claude.com/docs/en/managed-agents/overview
- https://platform.claude.com/docs/en/managed-agents/quickstart
- https://platform.claude.com/docs/en/managed-agents/onboarding
- https://platform.claude.com/docs/en/managed-agents/agent-setup
- https://platform.claude.com/docs/en/managed-agents/sessions
- https://platform.claude.com/docs/en/managed-agents/session-operations
- https://platform.claude.com/docs/en/managed-agents/budgets
- https://platform.claude.com/docs/en/managed-agents/events-and-streaming
- https://platform.claude.com/docs/en/managed-agents/event-deltas
- https://platform.claude.com/docs/en/managed-agents/environments
- https://platform.claude.com/docs/en/managed-agents/choosing-an-environment
- https://platform.claude.com/docs/en/managed-agents/cloud-sandboxes-reference
- https://platform.claude.com/docs/en/managed-agents/tools
- https://platform.claude.com/docs/en/managed-agents/tools-web-restrictions
- https://platform.claude.com/docs/en/managed-agents/permission-policies
- https://platform.claude.com/docs/en/managed-agents/mcp-connector
- https://platform.claude.com/docs/en/managed-agents/skills
- https://platform.claude.com/docs/en/managed-agents/files
- https://platform.claude.com/docs/en/managed-agents/github
- https://platform.claude.com/docs/en/managed-agents/vaults
- https://platform.claude.com/docs/en/managed-agents/memory
- https://platform.claude.com/docs/en/managed-agents/dreams
- https://platform.claude.com/docs/en/managed-agents/define-outcomes
- https://platform.claude.com/docs/en/managed-agents/scheduled-deployments
- https://platform.claude.com/docs/en/managed-agents/webhooks
- https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration
- https://platform.claude.com/docs/en/managed-agents/session-threads
- https://platform.claude.com/docs/en/managed-agents/workflow-runs
- https://platform.claude.com/docs/en/managed-agents/session-observability
- https://platform.claude.com/docs/en/managed-agents/migration
- https://platform.claude.com/docs/en/managed-agents/reference
- https://platform.claude.com/docs/en/managed-agents/secure-deployment
- https://platform.claude.com/docs/en/managed-agents/secure-deployment-risks
- https://platform.claude.com/docs/en/managed-agents/secure-deployment-monitoring
- https://platform.claude.com/docs/en/managed-agents/self-hosted-sandboxes
- https://platform.claude.com/docs/en/managed-agents/self-hosted-sandboxes-workers
- https://platform.claude.com/docs/en/managed-agents/self-hosted-sandboxes-memory
- https://platform.claude.com/docs/en/managed-agents/self-hosted-sandboxes-custom-tools
- https://platform.claude.com/docs/en/managed-agents/self-hosted-sandboxes-operations
- https://platform.claude.com/docs/en/managed-agents/self-hosted-sandboxes-reference
- https://platform.claude.com/docs/en/managed-agents/self-hosted-sandboxes-security
- https://platform.claude.com/docs/en/about-claude/pricing (Managed Agents pricing section)

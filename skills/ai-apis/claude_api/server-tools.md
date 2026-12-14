# Server tools and Anthropic-defined tools

> As of 2026-10-29. Source: platform.claude.com/docs (EN).

Covers the server-executed tools (web search, web fetch, code execution, programmatic tool calling, tool search,
advisor) and the Anthropic-schema client tools (memory, bash, text editor, computer use, browser use + SDK toolsets).

## 0. Map: who runs what

| Tool | `type` (current versions) | `name` | Runs | Beta header | Extra cost |
|---|---|---|---|---|---|
| Web search | `web_search_20260318`, `web_search_20260209`, `web_search_20250305` | `web_search` | Server | none | **$10 / 1,000 searches** + tokens |
| Web fetch | `web_fetch_20260318`, `web_fetch_20260309`, `web_fetch_20260209`, `web_fetch_20250910` | `web_fetch` | Server | none | **free** (tokens only) |
| Code execution | `code_execution_20260521`, `code_execution_20260120`, `code_execution_20250825` (legacy `code_execution_20250522`, Python-only) | `code_execution` | Server | none | 1,550 free h/org/month, then $0.05/h/container; **free when a `_20260209`+ web tool is in the request** |
| Programmatic tool calling | (feature of code exec `_20260120`+, via `allowed_callers`) | — | Server sandbox calls *your* tools | none | same as code execution |
| Tool search | `tool_search_tool_regex_20251119`, `tool_search_tool_bm25_20251119` (undated aliases `tool_search_tool_regex` / `_bm25` resolve to latest) | `tool_search_tool_regex` / `tool_search_tool_bm25` | Server | none | not metered; loaded defs = input tokens |
| Advisor | `advisor_20260301` | `advisor` | Server (sub-inference) | **`advisor-tool-2026-03-01`** | advisor-model token rates |
| Memory | `memory_20250818` | `memory` | Client | none | tokens |
| Bash | `bash_20250124` (old `bash_20241022` + `computer-use-2024-10-22`, retired model only) | `bash` | Client | none | +325 tok (4.7+) / +244 (≤4.6) |
| Text editor | `text_editor_20250728` (Claude 4+), `text_editor_20250124` (older) | `str_replace_based_edit_tool` | Client | none | +974 tok (4.7+) / +745 (≤4.6) |
| Computer use | `computer_toolset_20260801` (toolset, no `name`); earlier `computer_20251124`, `computer_20250124` | toolset_name `computer` | Client | none for toolset; `computer-use-2025-11-24` / `computer-use-2025-01-24` for earlier | ~4,500 tok overhead |
| Browser use | `browser_toolset_20260801` (toolset, no `name`) | toolset_name `browser` | Client | none | ~6,600 tok overhead |

- Server tools: you never send `tool_result` for them; the result block follows the `server_tool_use` block in the
  same assistant turn, paired by `tool_use_id`. IDs use prefix `srvtoolu_`.
- Client tools: Claude emits `tool_use`, your code executes, you return `tool_result` (standard loop). Schema-less:
  you send only `type` + `name`; no `input_schema` (built into the model, not modifiable).
- Check support at runtime via Models API: `capabilities.server_tools.web_search.supported`,
  `capabilities.server_tools.code_execution.supported` (sandbox exists), and top-level
  `capabilities.code_execution.supported` (= programmatic tool calling, i.e. sandbox can call your tools).

## 1. Shared server-tool mechanics

### 1.1 Server-side loop and `pause_turn`
- The API runs the server tool calls in an internal agentic loop inside one `/v1/messages` request.
- Long turn → response may end with `stop_reason: "pause_turn"`. Continue by re-sending the request with the
  assistant `content` appended **as-is** (no new user message), with the **same `tools`** — the paused turn can end
  in a `server_tool_use` whose tool hasn't run yet; missing tool definition → validation error.
- A continued turn can pause again: loop on `stop_reason`, cap continuations (like a retry loop).
- Batches: same loop with a higher per-turn iteration limit; hitting it also yields `pause_turn`.

### 1.2 Mixing server + client tools in one turn
- If Claude calls a server tool and a client tool in the same parallel group, the API **does not run the server
  tool**; it returns immediately with `stop_reason: "tool_use"` (not `pause_turn`). The `server_tool_use` block has
  no matching result block — that is the only marker (same for MCP `mcp_tool_use`).
- Continue with a user message containing **only** `tool_result` blocks (one per client `tool_use`), same `tools`.
  The next response begins with the deferred server result (e.g. `web_fetch_tool_result`) paired by `tool_use_id`;
  the `server_tool_use` is not repeated.
- Errors (400 `invalid_request_error`):
  - text after the results → `` `web_fetch` tool use with id `srvtoolu_…` was found without a corresponding `web_fetch_tool_result` block ``
  - missing/partial results or content before them → `` `tool_use` ids were found without `tool_result` blocks immediately after … ``
  - resume without the waiting server tool in `tools` → message ending ``but no `web_fetch` tool was provided``.
- Need to add user input? Send it as a separate user message after the turn completes.

### 1.3 Errors return HTTP 200
Server-tool failures (rate limit, bad input, max uses…) come back as **200** with an error object *inside* the
result block, e.g. `{"type":"web_search_tool_result","content":{"type":"web_search_tool_result_error","error_code":"max_uses_exceeded"}}`.
Claude sees it and continues. Request-level problems (tool disabled by org, both domain lists, bad domain format,
invalid advisor pair…) are real 400s.

### 1.4 `allowed_callers`, dynamic filtering, ZDR
- `allowed_callers`: `["direct"]`, `["code_execution_20260120"]` (or `"code_execution_20260521"`, interchangeable),
  or both. Responses always tag the caller as `code_execution_20260120`.
- Web tools `_20260209`+ **default to `["code_execution_20260120"]`** (dynamic filtering: Claude writes code that
  filters search/fetch results before they enter context). Earlier versions default to `["direct"]`.
- The API auto-provisions code execution for dynamic filtering; you don't add it. If you do add one, it must be
  `code_execution_20260120`+ (older versions rejected alongside these web tools). Search and fetch share one container.
- Dynamic filtering requires Claude 4.6+ (and Mythos Preview). **Models without programmatic tool calling (e.g.
  Claude Haiku 4.5) require `allowed_callers: ["direct"]`** on `_20260209`+ web tools, else 400 telling you to set it.
- ZDR: `web_search_20250305` and `web_fetch_20250910` are ZDR-eligible. `_20260209`+ are not by default (they use
  code execution); set `allowed_callers: ["direct"]` to make them ZDR-usable. Code execution and PTC: not ZDR-eligible.
  Website publishers may still log URL parameters of fetched URLs.
- `allowed_callers` is guidance, not a security boundary (Claude may still call a tool directly).

### 1.5 Domain filtering (`allowed_domains` / `blocked_domains`)
- Use one or the other, never both (400). No scheme (`example.com`, not `https://…`).
- Subdomains included automatically; a specific subdomain restricts to just it.
- Paths: supported for **search** (`example.com/blog` matches below it); **fetch matches domain only** — an entry
  with a path never matches a fetch URL.
- `*` only in the path (`example.com/*/articles`), never in the host (`*.example.com` invalid → 400).
- Request-level `allowed_domains` must be a subset of the org-level Console allowlist; conflicts with org blocks → 400.
  Org-level lists (Console → Capabilities) exist for web search and, since 2026-10-20, for web fetch.
- Use ASCII-only domains (homograph risk, e.g. Cyrillic `а`).
- Managed Agents: ≤64 entries per list, no paths for `web_fetch`, no `max_uses`/`citations`/`cache_control`. Since
  2026-10-20 sessions also obey the org's web search / web fetch settings: a URL (including one reached by redirect)
  must pass both the org list and the agent tool's list.

### 1.6 Streaming
`server_tool_use` streams like `tool_use` (`content_block_start` + `input_json_delta`); the result block arrives
complete in one `content_block_start` (no deltas). Expect a quiet pause while the tool runs.

### 1.7 Caching of server-tool results
- If the request already has ≥1 `cache_control` marker, the API **automatically places a cache breakpoint on each
  server tool result** before the next loop iteration, so later iterations read the growing prefix from cache.
- That auto breakpoint always uses the **5-minute TTL** (shows as `cache_creation.ephemeral_5m_input_tokens`) even if
  your markers use 1h. No `cache_control` in the request → no auto breakpoint.
- Adding/removing web search or web fetch from `tools` invalidates system + messages caches. Code-exec container
  state is independent of prompt cache. Tool search preserves the prefix (`tool_reference` blocks appended inline).
- Web fetch has a separate *content* cache on Anthropic's side (see §3).

## 2. Web search

- Versions: `web_search_20250305` (basic), `_20260209` (+dynamic filtering), `_20260318` (+`response_inclusion`).
- Parameters:
  - `max_uses` — cap searches per request; exceeding → result error `max_uses_exceeded`. Simple facts use 1–3
    searches; comparative research 10+.
  - `allowed_domains` / `blocked_domains` (§1.5).
  - `user_location`: `{"type":"approximate","city","region","country","timezone"}` — at least one field; `country`
    = ISO 3166-1 alpha-2 (unsupported → 400); `timezone` = IANA ID.
  - `allowed_callers` (§1.4).
  - `response_inclusion` (`_20260318`+): `"full"` (default) | `"excluded"` — drops nested search pairs consumed by a
    *completed* code-exec call from the response (saves output tokens). Direct-call results and results of paused
    code-exec calls are always returned.
- Response blocks: `server_tool_use` (`input.query`) → `web_search_tool_result` with list of `web_search_result`
  {`url`, `title`, `page_age`, `encrypted_content`}. Dynamic-filter responses also contain code-exec blocks and a
  `caller` field on nested pairs.
- **Multi-turn: send `encrypted_content` (and `encrypted_index`) back unmodified**; missing/changed → 400.
- Citations **always on**: text blocks carry `citations` of type `web_search_result_location` {`url`, `title`,
  `encrypted_index`, `cited_text` ≤150 chars}. `cited_text`, `title`, `url` don't count as tokens. Display
  citations to end users when showing output directly.
- Error codes (inside 200): `too_many_requests`, `invalid_tool_input`, `max_uses_exceeded`, `query_too_long`,
  `request_too_large` (e.g. huge domain list), `unavailable`. Zero hits = empty `content` list, not an error.
- Org-disabled in Console → request fails with 400 `invalid_request_error` (not an in-result error).
- Usage: `usage.server_tool_use.web_search_requests`. **$10 per 1,000 searches**, each search = 1 use regardless
  of result count; failed searches not billed. Search results count as input tokens in the same turn's iterations
  *and* in later turns. Batches: same price, but org-level web-search throttling may slow large batches.
- Platforms: Claude API, Claude Platform on AWS, Google Cloud (Anthropic managed, all versions), Microsoft Foundry
  (Anthropic-hosted: all versions; Azure-hosted: basic only), Google Cloud (Google managed): basic only (no dynamic
  filtering). **Not on Amazon Bedrock.**
- Triggering is steerable via system prompt; `max_uses` is the hard cap.

## 3. Web fetch

- Versions: `web_fetch_20250910` (basic), `_20260209` (+dynamic filtering), `_20260309` (+`use_cache`),
  `_20260318` (+`response_inclusion`).
- Parameters: `max_uses` (no default limit; failed fetches count), `allowed_domains`/`blocked_domains`,
  `citations: {"enabled": true}` (**off by default**), `max_content_tokens` (approximate truncation of text content;
  doesn't apply to binary like PDFs), `use_cache` (`_20260309`+, default `true`; `false` = fresh fetch, more
  latency), `response_inclusion` (`_20260318`+), `allowed_callers`, and **`url_sources`** (all four versions;
  documented by 2026-10-29 without a release note).
- `url_sources` narrows which earlier conversation content counts as a legal URL source. Keys (each default
  `{"type":"all"}`): `user_input` (`all`/`none`), `client_tool_results` (`all`/`none`/`only`/`except` + `tools: [{type:
  "tool_reference", name}]`), `server_tool_results` (same, naming `web_search`/`web_fetch`). Named tools must exist in
  `tools`. Use it to stop e.g. a code-running client tool (whose output echoes URLs Claude wrote) from making those
  URLs fetchable. A URL seen only in excluded sources → `url_not_in_prior_context`.
- **Org switch (2026-10-20):** an org admin can turn web fetch off on Console → Capabilities; then any Messages request
  that includes the tool fails with **400 `invalid_request_error`** ("web fetch is not enabled"), and Managed Agents
  `web_fetch` calls return an error result. With fetch on, the admin may also set org allowed/blocked domains.
- Result: `web_fetch_tool_result` → `web_fetch_result` {`url`, `retrieved_at`, `content`: `document` block}. Text:
  `source.type:"text"`, `media_type:"text/plain"`; PDF: `source.type:"base64"`, `application/pdf` (processed like an
  attached PDF). Citations (if on) are `char_location` with `document_index`, `start/end_char_index`.
- No JavaScript rendering (use browser use tool for that). Content types: text, HTML, PDF only.
- **URL validation (anti-exfiltration):** Claude may fetch only URLs that already appeared in user messages,
  client-side tool results, or previous web search/fetch results. Not allowed: URLs only in Claude's own output,
  only in the system prompt (repeat it in a user message), or from other server tools (code exec, MCP, tool search).
  URLs that look like they contain a credential are refused unless that credential is in the system prompt or user
  text. Residual exfiltration risk remains → use `allowed_domains`, `max_uses`, or disable in sensitive contexts.
- Error codes (inside 200): `invalid_tool_input`, `url_too_long` (>250 chars), `url_not_allowed` (domain rules, org
  settings, private addresses, robots.txt, credential-looking URL), `url_not_in_prior_context`,
  `url_not_accessible` (HTTP error), `too_many_requests`, `unsupported_content_type`, `max_uses_exceeded`,
  `unavailable`. (`url_not_in_prior_context` also covers URLs present only in sources `url_sources` excludes.)
- Anthropic caches fetched content; results may be stale unless `use_cache:false`.
- Usage: `usage.server_tool_use.web_fetch_requests`; **no extra charge**, only tokens. Rough sizes: 10 kB page
  ≈ 2,500 tok; 100 kB doc page ≈ 25,000; 500 kB PDF ≈ 125,000 → always set `max_content_tokens`.
- Platforms: Claude API, Claude Platform on AWS, Google Cloud (Anthropic managed), Foundry (Azure-hosted: basic only).
  **Not on Bedrock or Google Cloud (Google managed).**
- With both search+fetch enabled, Claude searches to locate a named page, then fetches it.

## 4. Code execution

- Versions: `_20250825` (Bash + file ops), `_20260120` (+REPL state persistence + programmatic tool calling),
  `_20260521` (same runtime; tool description discloses the **90 s per-cell** limit in PTC; overrun → normal result
  with non-zero `return_code` and `detection_timeout` message). No beta header needed. Legacy `_20250522` used beta
  `code-execution-2025-05-22` and `code_execution_result` blocks.
- Supported models (all three versions): Fable 5.1/5, Mythos 5.1/5, Opus 5.5/5/4.8/4.7/4.6/4.5, Sonnet 5.5/5/4.6/4.5,
  Haiku 5.5, Haiku 4.5 (on Haiku 4.5 the newer versions behave like `_20250825`: no PTC, no REPL persistence).
- Definition: `{"type":"code_execution_20250825","name":"code_execution"}` (both fixed). Sub-tools:
  `bash_code_execution`, `text_editor_code_execution`.
- Result blocks: `bash_code_execution_tool_result` → `bash_code_execution_result` {`stdout`, `stderr`,
  `return_code`, `content`: list of `{file_id}`}; `text_editor_code_execution_tool_result` →
  `…_view_result` {`file_type`,`content`,`num_lines`,`start_line`,`total_lines`}, `…_create_result`
  {`is_file_update`}, `…_str_replace_result` {`old_start`,`old_lines`,`new_start`,`new_lines`,`lines`}.
  PTC final block: `code_execution_tool_result` → `code_execution_result`.
- Errors: `*_tool_result_error` with `unavailable`, `execution_time_exceeded`, `invalid_tool_input`,
  `too_many_requests`; bash `output_file_too_large`; editor `file_not_found`.
- Files: upload via Files API, reference with `{"type":"container_upload","file_id":…}`. Generated files: only top
  level of `$OUTPUT_DIR` (fresh per bash call) is captured as `file_id`s → download via Files API. Generated
  images/video/audio get C2PA Content Credentials on download.
- Container: Python 3.11, Linux x86_64, 5 GiB RAM, 5 GiB disk, 1 CPU, **no internet**, no pip installs (preinstalled:
  pandas, numpy, scipy, scikit-learn, statsmodels, matplotlib, seaborn, pyarrow, openpyxl, pypdf, pdfplumber,
  python-docx/pptx, sympy, …; CLI: rg, fd, sqlite, 7zip…). Scoped to workspace.
- Reuse: response top-level `container` {`id`, `expires_at`}; pass `container=<id>` next request. Checkpointed after
  ~5 min idle, restorable up to **30 days** after creation (`expires_at` is a shorter rolling value). Expired → error;
  resend without `container`.
- `pause_turn` may occur; resend as-is.
- Pricing: **free when `web_search_20260209`+ or `web_fetch_20260209`+ is in the request** (covers dynamic filtering
  *and* any code Claude runs directly). Otherwise billed by execution time: min 5 min; 1,550 free hours/org/month;
  then $0.05/hour/container; files in the request bill execution time even if the tool isn't called (preloaded).
  Usage: `usage.server_tool_use.code_execution_requests`.
- With a client bash tool also present Claude may confuse the two environments → state in system prompt that
  state/files don't cross environments. This also applies when `_20260209` web tools auto-enable code execution.
- Data retention: container data up to 30 days; Files API outputs persist until deleted.
- Platforms: Claude API, Claude Platform on AWS, Foundry (Anthropic-hosted deployments only).

## 5. Programmatic tool calling (PTC)

- Claude writes Python in the code-exec sandbox that calls **your** tools as async functions (one dict arg → string
  = your `tool_result` text). Intermediate results never enter Claude's context; only final stdout does.
- Enable: code exec `_20260120`+ in `tools` and `allowed_callers: ["code_execution_20260120"]` on each tool. Pick
  either direct or code-exec per tool (both allowed but less clear guidance).
- Models: Fable/Mythos 5.1 & 5, Opus 5.5/5/4.8/4.7/4.6/4.5, Sonnet 5.5/5/4.6/4.5, Haiku 5.5. **Not Haiku 4.5.**
- Flow: response `stop_reason:"tool_use"` with `tool_use` whose `caller` = `{"type":"code_execution_20260120",
  "tool_id":"srvtoolu_…"}`; reply with **only `tool_result` blocks** (no text at all), **pass `container` id
  (required while calls are pending)**, same `tools`. Repeat until `code_execution_tool_result` arrives.
- Timing: pending call raises `TimeoutError` in the code after ~4 min (270 s); idle containers reclaimed ~5 min.
- Restrictions: no `strict: true` tools; can't force via `tool_choice` (400 if `tool_choice` names a tool lacking
  `"direct"`); `disable_parallel_tool_use: true` unsupported; recursive `$ref` schemas → 400 `Circular $ref detected`;
  MCP connector tools and computer/browser toolsets can't be called programmatically; PTC `tool_result` content must
  be string/text blocks only.
- Token accounting: programmatic tool results don't count toward input/output tokens. Measured: −38% billed input on
  75-tool benchmark; +8% cost on τ²-bench (sequential 1–2 calls/turn); 10–49 tools → typical 20–40% savings;
  BrowseComp/DeepSearchQA +11% accuracy with −24% input tokens.
- Good fit: fan-out, large filterable results, agentic search. Poor fit: strictly sequential reasoning-dependent
  calls, few small calls, calls needing user feedback. Validate results (code-injection risk: results are strings
  processed in the sandbox).

## 6. Tool search

- Variants: regex (`pattern`, Python `re.search`, case-insensitive, ≤200 chars) and BM25 (`query`, natural
  language, ≤500 chars). Both search names, descriptions, arg names, arg descriptions.
- Models: all current incl. Haiku 4.5, Sonnet 4.6/4.5, Sonnet 5/5.5, Opus 4.5+…; not Opus 4.1 and earlier.
- Set `defer_loading: true` on tools to keep them out of context; **still send every full definition each
  request**. At least one tool must be non-deferred (never defer the search tool itself) → else 400
  `At least one tool must have defer_loading=false…`. Keep 3–5 hottest tools non-deferred.
- Result: `tool_search_tool_result` → `tool_search_tool_search_result` {`tool_references`: [{`type`:
  `tool_reference`, `tool_name`}]}; default 5 results, Claude may set `limit` 1–10,000. API expands references.
  Never return a `tool_result` for the `srvtoolu_` id. Unknown reference → 400 `Tool reference '…' not found`.
- Errors (200): `tool_search_tool_result_error` with `invalid_tool_input`, `unavailable`, `too_many_requests`,
  `execution_time_exceeded` (+ `error_message`).
- Limits: ≤10,000 deferred tools/request. Deferred tools can't carry `cache_control` (400). Prefix cache preserved.
- Custom search: your own tool returning `tool_result` content `[{"type":"tool_reference","tool_name":…}]`.
- Toolsets/MCP: `defer_loading` goes in `configs` (toolsets) or `mcp_toolset.default_config`/`configs`.
- Use when ≥10 tools or >10k tokens of definitions (typical ~55k-token multi-server setups cut >85%; selection
  accuracy degrades past 30–50 tools). Not metered separately. Bedrock: InvokeModel API only (not Converse).

## 7. Advisor tool (beta `advisor-tool-2026-03-01`)

- Executor (top-level `model`) calls advisor (stronger model) mid-generation; advisor reads full transcript (system,
  tools, prior turns, current partial output), runs without tools, returns advice; executor continues. One request.
- Definition: `{"type":"advisor_20260301","name":"advisor","model":"claude-opus-5-5", "max_uses":…, "max_tokens":…,
  "caching":{"type":"ephemeral","ttl":"5m"|"1h"}}`. `max_uses` per request (not per conversation); `max_tokens`
  ≥1024, caps advisor thinking+text per call (recommended start 2048: ~7× less output, ~0% truncation; 1024 → ~10×
  less but ~10% truncated; truncation adds `stop_reason:"max_tokens"` + marker text). `caching` is an on/off switch,
  breaks even at ~3 advisor calls/conversation; keep it constant through the conversation.
- Blocks: `server_tool_use` (`name:"advisor"`, always empty `input`) → `advisor_tool_result`:
  `advisor_result` {`text`, `stop_reason`?} (plaintext) or `advisor_redacted_result` {`encrypted_content`,
  `stop_reason`?}. **Encrypted for advisors Sonnet 5.5, Fable 5.1/5, Mythos 5.1/5, Opus 5.5, Opus 5, Haiku 5.5**;
  plaintext for others (e.g. `claude-opus-4-8`). Round-trip verbatim.
- Errors (request doesn't fail): `advisor_tool_result_error` with `max_uses_exceeded`, `too_many_requests`,
  `overloaded`, `prompt_too_long`, `execution_time_exceeded`, `model_not_found`, `unavailable`. Executor rate limit
  → HTTP 429 for the whole request; advisor shares the advisor model's rate bucket.
- Billing: `usage.iterations[]` with `type:"message"` (executor rates) and `type:"advisor_message"` (+`model`,
  advisor rates). Top-level usage = executor only. Advisor output typically 400–700 text tokens (1,400–1,800 with
  thinking). Top-level `max_tokens` doesn't bound advisor; no task-budget draw; Priority Tier per model.
- `pause_turn` with pending advisor call: resend assistant content unchanged with same tool + header (dropping the
  tool → 400). Can drop the tool on later turns (header still needed for history blocks). No conversation-level cap:
  count client-side.
- Forcing: `tool_choice {"type":"tool","name":"advisor"}` — not with manual `thinking:{type:"enabled"}` (400);
  Opus 5.5, Sonnet 5.5, Fable 5.1, Mythos 5.1 executors reject `tool_choice` `tool`/`any`.
- Haiku executor nudge (extra user message at turn 2) +~7 pp on Haiku 4.5; none on Sonnet; hurts Opus.
- `clear_thinking` with `keep` ≠ `"all"` breaks advisor-side caching (default `thinking_turns:1` on older models).
- Platforms: Claude API and Claude Platform on AWS only (not Bedrock/Vertex/Foundry). Managed Agents: `advisor` in
  agent `multiagent` block.

### Advisor pairing table (advisor must be ≥ Sonnet 4.6 and ≥ executor capability)

| Executor | Allowed advisors |
|---|---|
| claude-haiku-4-5 | mythos-5-1, fable-5-1, mythos-5, fable-5, opus-5-5, opus-5, opus-4-8, opus-4-7, opus-4-6, sonnet-5-5, sonnet-5, sonnet-4-6, haiku-5-5 |
| claude-haiku-5-5 | mythos-5-1, fable-5-1, mythos-5, fable-5, opus-5-5, opus-5, opus-4-8, opus-4-7, sonnet-5-5, sonnet-5, haiku-5-5 |
| claude-sonnet-4-6 | mythos-5-1, fable-5-1, mythos-5, fable-5, opus-5-5, opus-5, opus-4-8, opus-4-7, opus-4-6, sonnet-5-5, sonnet-5, sonnet-4-6, haiku-5-5 |
| claude-sonnet-5 | mythos-5-1, fable-5-1, mythos-5, fable-5, opus-5-5, opus-5, opus-4-8, opus-4-7, sonnet-5-5, sonnet-5, haiku-5-5 |
| claude-sonnet-5-5 | mythos-5-1, fable-5-1, mythos-5, fable-5, opus-5-5, opus-5, sonnet-5-5 |
| claude-opus-4-6 | mythos-5-1, fable-5-1, mythos-5, fable-5, opus-5-5, opus-5, opus-4-8, opus-4-7, opus-4-6, sonnet-5-5, sonnet-5, haiku-5-5 |
| claude-opus-4-7 / claude-opus-4-8 | mythos-5-1, fable-5-1, mythos-5, fable-5, opus-5-5, opus-5, opus-4-8, opus-4-7, sonnet-5-5 |
| claude-opus-5 / claude-opus-5-5 / claude-fable-5 / claude-mythos-5 | mythos-5-1, fable-5-1, mythos-5, fable-5, opus-5-5, opus-5 |
| claude-fable-5-1 / claude-mythos-5-1 | mythos-5-1, fable-5-1 |

Invalid pair → 400 `invalid_request_error`. Sonnet 5.5 / Opus 5(.5) / Fable / Mythos executors can only get
encrypted advice (unreadable in your response). Coding tip: Sonnet executor at medium effort + Opus advisor ≈ Sonnet
default-effort quality at lower cost.

## 8. Memory tool (client)

- `{"type":"memory_20250818","name":"memory"}`; Claude 4+ models. API auto-injects a system instruction to view
  `/memories` first and record progress ("assume interruption").
- Commands: `view` (`path`, `view_range` [start,end], −1 = EOF; dir listing 2 levels, sizes, tab-separated; file with
  6-wide right-aligned line numbers; >999,999 lines → error; Claude expects images and >16,000-char truncation),
  `create` (`file_text`; Claude may expect overwrite), `str_replace` (`old_str`, optional `new_str`; unique match),
  `insert` (`insert_line` 0 = start, `insert_text`), `delete` (recursive; refuse root), `rename`
  (`old_path`,`new_path`; don't overwrite; refuse root). Errors → `tool_result` with `is_error: true`.
- SDK helpers: Python `BetaAbstractMemoryTool`, ready `BetaLocalFilesystemMemoryTool(base_path=…)` with
  `client.beta.messages.tool_runner(...)` (beta namespace, but no beta header).
- Security: **path traversal** (`/memories/../../secrets.env`, `%2e%2e%2f`) → canonicalize with
  `Path.resolve()`/`relative_to()`; size caps; expiry; strip sensitive data. Pairs with context editing/compaction.

## 9. Bash tool (client)

- `{"type":"bash_20250124","name":"bash"}`, all current models. Inputs: `command`, or `restart: true`.
- You own a persistent shell (cwd/env persist), timeouts (kill process group, restart), output truncation (API
  doesn't truncate; oversized request rejected), audit logging, secret redaction. Allowlist > blocklist; real control
  is container/VM isolation as least-privileged user. No interactive or GUI commands; no streaming of output.
- Run multiple `tool_use` blocks in order in the same session; return all results in one user message.

## 10. Text editor tool (client)

- `text_editor_20250728` (Claude 4+; supports `max_characters` for view truncation) with name
  `str_replace_based_edit_tool`; `text_editor_20250124` for older models. `undo_edit` removed since `_20250429`.
- Commands: `view` (`path`, `view_range`), `str_replace` (`old_str` exact incl. whitespace, `new_str`), `create`
  (`file_text`), `insert` (`insert_line`, `insert_text`). Return line numbers in views. Errors via `is_error`:
  not found, multiple matches, no match, permission. Validate paths, back up files.

## 11. Computer use (client toolset)

- `{"type":"computer_toolset_20260801"}` — no `name`, no beta header; 17 members: `screenshot`, `zoom`,
  `left_click`, `right_click`, `middle_click`, `double_click`, `triple_click`, `left_click_drag`, `mouse_move`,
  `left_mouse_down`, `left_mouse_up`, `cursor_position`, `scroll`, `type`, `key` (`repeat` 1–100), `hold_key`
  (≤300 s), `wait` (≤300 s). Calls are `tool_use` with `name` = member and `"toolset_name":"computer"`; input has no
  `action` field.
- Entry params: `type`, `configs` (per member `enabled` default true incl. zoom, `defer_loading`),
  `cache_control`, `allowed_callers` (`["direct"]` only). Rejected: `name`, `display_width_px`, `display_height_px`,
  `display_number`, `enable_zoom`; can't coexist with `computer_20251124` or another tool named `computer`.
- Models (toolset): Fable/Mythos 5.1 & 5, Opus 5.5/5/4.8, Sonnet 5.5/5, Haiku 5.5. **5.5-generation models on Claude
  API/Google Cloud accept only the toolset.** `computer_20251124` (beta `computer-use-2025-11-24`): Fable/Mythos,
  Opus 5, Sonnet 5, Opus 4.8/4.7/4.6, **Sonnet 4.6**, Opus 4.5 (and 5.5 models on Bedrock).
  `computer_20250124` (beta `computer-use-2025-01-24`): Sonnet 4.5, **Haiku 4.5**, older. Platforms: toolset on
  Claude API + Google Cloud (GA); AWS/Bedrock/Foundry: earlier beta versions.
- Batch actions: run blocks in order, stop at first failure, failed block `is_error`, later blocks `is_error` with
  exact text `Not executed: an earlier computer action in this turn failed.`; every result echoes `toolset_name`
  (else rejected); only `screenshot`/`zoom` return images. Unanswered block → 400. `disable_parallel_tool_use` for
  one action per turn.
- Coordinates = pixels of the screenshots you return; **API doesn't downscale** — images must fit model limits
  (Opus 4.7+ incl. all toolset models: 2576 px long edge, 4784 visual tokens ≈3.75 MP; earlier 1568 px/≈1.15 MP);
  >20 images per request → stricter per-image limit (keep ≤2000 px/side or ≤20 images). Retina = 2× scaling.
- Screenshots ~1,000–1,800 input tokens each. On 5.5 models avoid client pruning (invalidates later thinking blocks);
  use server-side tool-result clearing. Overhead ~4,500 tok (~410 less without zoom); earlier versions 466–499
  system + ~735 definition.
- Security: VM/container, no sensitive data, domain allowlist, human confirmation for consequential actions;
  prompt-injection classifiers scan returned screenshots (opt-out via support). ZDR eligible (client-side).

## 12. Browser use (client toolset) + SDK toolsets

- `{"type":"browser_toolset_20260801"}`, toolset_name `browser`; 27 default members + 4 optional
  (`javascript_exec`, `file_upload`, `read_console`, `read_network` — disabled by default). Members include
  `navigate` (`url` or `back`/`forward`/`reload`), `screenshot`, `zoom`, click variants, `hover`, `left_click_drag`,
  `scroll` (1–10, default 3), `scroll_to`, `type`, `key`, `hold_key`/`wait` (0–30 s), `read_page` (accessibility
  tree with `[ref_N]`, `filter` `interactive`/`all`, `depth` default 15, cap 50,000 chars), `find` (≤20 matches),
  `get_page_text`, `form_input`, tab members `new_tab`/`list_tabs`/`switch_tab`/`close_tab`.
- Targets: `{"type":"coordinate","x","y"}` (viewport px) or `{"type":"ref","ref":"ref_2"}`; refs are executor-owned,
  per-tab, invalid after navigation.
- Tab state via `browser_state` content block (`tabs` full inventory with exactly one `active`, `state_changes`:
  `tab_opened`, `download_started/completed/failed`); tab-management results = exactly one `browser_state` block;
  never on error results; ≤100 tabs, ≤200 changes, fields ≤4,096 chars. Halt text:
  `Not executed: an earlier action in this turn failed.`
- Models: same as computer toolset; platforms Claude API + Google Cloud. Overhead ~6,600 tok (+~880 for all
  optional). Whole-input streaming only. ZDR eligible.
- Security: refuse non-http(s) schemes in `navigate` (API doesn't filter URLs), network-level domain allowlist,
  fresh credential-less profile, treat titles/URLs/downloads as injection surface, keep `javascript_exec` and
  `file_upload` off unless needed (uploads only from a dedicated allowlisted dir).
- SDK (Python/TS, beta): subclass `BetaAbstractBrowserToolset20260801` / `BetaAbstractComputerToolset20260801`
  (async variants exist); options `configs`, `confirm`, `url_policy`, `file_policy`, `tool_configs`,
  `_browser_state`. Partner drivers: Browser Use, Browserbase, Daytona, E2B. Without a URL policy the SDK checks
  nothing; URL policy sees only `navigate` calls. Injection classifiers don't run for browser toolset on Bedrock.

## 13. Gotchas checklist

- Always continue `pause_turn` with same `tools`; cap loop iterations.
- Detect "unfinished server call" = `server_tool_use` id without a result block when `stop_reason == "tool_use"`.
- Round-trip `encrypted_content` / `encrypted_index` / `advisor_redacted_result` verbatim.
- `_20260209`+ web tools on a model without PTC (Haiku 4.5) → must set `allowed_callers:["direct"]`.
- Don't mix `allowed_domains` and `blocked_domains`; no wildcard in host; fetch ignores path entries.
- Web fetch can't fetch URLs only present in the system prompt or produced by Claude.
- If the org has web fetch switched off (Console → Capabilities), a request carrying the tool is a 400, not an
  in-result error — handle it as non-retryable.
- Structured outputs: `output_config.format` + citations enabled → 400. Web search citations are always on; web fetch
  citations are opt-in.

## UzExam notes

- Fact research uses `web_search_20260209` + `web_fetch_20260209` on `claude-sonnet-5-5` (PTC-capable, so dynamic
  filtering default `allowed_callers` is fine). Code execution in that request is free; search costs **$10/1k**;
  fetch is free but its content is input tokens → keep `max_content_tokens: 8000` and a sane `max_uses` per tool.
- Meter (`meter_call`) each request **before** sending, including every `pause_turn` continuation (each continuation
  is a new billed request). Read `usage.server_tool_use.web_search_requests` / `web_fetch_requests` and add
  searches × $0.01 to the cost; don't record unknown search counts as 0.
- `pause_turn` loop: append `{"role":"assistant","content": resp.content}`, resend with identical `tools`, cap at a
  few continuations; persist nothing between continuations other than the message list.
- **Citations vs structured output:** our regen pipeline uses `output_config.format` json_schema; citation-bearing
  output conflicts with it (docs: 400 when citations are enabled with `output_config.format`; web search citations
  can't be turned off). Keep research as a separate free-text call (no `output_config`), then feed the extracted
  facts (plain text, stripped of citation blocks) into the structured generation call without web tools. Leave web
  fetch `citations` disabled.
- Adding/removing web tools invalidates our cached ~1.5k-token system prompt prefix — keep the tools array stable
  per pipeline. Server-result auto cache breakpoints use 5-min TTL.
- Content-safety: fetched pages are untrusted (prompt injection); prefer `allowed_domains` for official sources
  (e.g. uzbmb.uz, gov.uz) when the task is about Uzbek exam regulations; remember `allowed_domains` must be within
  the org Console allowlist.
- Mentor chat on `claude-sonnet-4-6` (SSE): if web tools are ever added, expect quiet stream gaps during searches and
  result blocks arriving whole; Sonnet 4.6 supports PTC/dynamic filtering. Haiku 4.5 needs `allowed_callers:["direct"]`.
- **2026-10-29 re-check:** no new web search/fetch versions or price changes since 10-18 (newest are still the
  `_20260318` pair with `response_inclusion`). New: an admin can switch web fetch off org-wide → our research call gets a
  400 (don't retry; continue with search only), and the optional `url_sources` parameter (also on `_20260209`) — not
  needed while research calls have no client tools.
- Advisor (beta) not used. If tried for regen, Sonnet 5.5 executor only pairs with Opus 5/5.5, Sonnet 5.5,
  Fable/Mythos advisors and gets encrypted advice; billed separately in `usage.iterations` — metering must sum
  `advisor_message` iterations at advisor rates.

## Sources

- https://platform.claude.com/docs/en/agents-and-tools/tool-use/server-tools
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-fetch-tool
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/bash-tool
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/text-editor-tool
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-tool
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-sdk
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-reference
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-use-with-prompt-caching
- https://platform.claude.com/docs/en/build-with-claude/structured-outputs

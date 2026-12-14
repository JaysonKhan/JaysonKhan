# Agent Skills, MCP connector and MCP tunnels

> As of 2026-10-18. Source: platform.claude.com/docs (EN).

Three related ways to give Claude more than a prompt: **Skills** (folders of instructions and scripts, loaded on demand
inside the code-execution container), the **MCP connector** (Anthropic's servers call your remote MCP server's tools
for you) and **MCP tunnels** (an outbound-only path so the MCP connector or Managed Agents can reach MCP servers in a
private network). The last section compares the agent surfaces.

## Status at a glance

| Feature | Status | Header / version | Platforms | ZDR |
|---|---|---|---|---|
| Skills in Messages (`container.skills`) | GA (needs the code execution tool) | none; tool `code_execution_20250825` / `_20260120` / `_20260521` | Claude API, Claude Platform on AWS, Microsoft Foundry (only on a *Hosted on Anthropic* deployment), claude.ai | **Not covered** |
| Skills API `/v1/skills` | **GA**. Old beta `skills-2025-10-02` is optional and still accepted | none | same; Foundry has no version-download endpoint | Not covered |
| MCP connector (`mcp_servers` + `mcp_toolset`) | **Beta** | `mcp-client-2025-11-20` (current); `mcp-client-2026-09-15` (adds tool-list pinning, API only); `mcp-client-2025-04-04` deprecated | Claude API, Claude Platform on AWS, Microsoft Foundry (all beta). **No Bedrock / Vertex** | **Not eligible** |
| MCP tunnels | **Research preview** (you must request access, "as-is", may be discontinued) | Tunnels API `mcp-tunnels-2026-06-22` | Managed Agents + Messages API. Not usable as claude.ai connectors | see data-retention page |
| Managed Agents | Beta | `managed-agents-2026-04-01` | Claude API, Claude Platform on AWS only | see managed-agents.md |

---

## 1. Agent Skills: the concept

- A Skill is a **directory** with a `SKILL.md` file (YAML frontmatter and markdown instructions). It can also hold extra
  `.md` reference files, scripts and resources such as templates, schemas or data. On the API, Claude runs inside a VM
  (the code-execution container) and reads the Skill with bash, like a filesystem.
- Skills differ from prompts: Claude loads them on demand and reuses them across conversations, and it **picks them
  automatically** when the request matches the description.
- Two sources:
  - **Anthropic pre-built**: `pptx`, `xlsx`, `docx`, `pdf` (create/edit/analyze presentations, spreadsheets, Word documents and PDFs).
  - **Custom**: you upload these through the Skills API.
- Open-source skills live at github.com/anthropics/skills. One of them is the **Claude API skill** (section 7).

### Progressive disclosure (3 levels)

| Level | When loaded | Token cost | Content |
|---|---|---|---|
| 1 Metadata | always, at startup (in the system prompt) | ~100 tokens per Skill | `name` + `description` |
| 2 Instructions | when the Skill triggers (`cat SKILL.md` via bash) | aim for < 5k tokens | SKILL.md body |
| 3+ Resources | only when referenced | 0 until read | extra .md files enter context when read. Scripts are **executed**, and only their stdout enters context, never their code |

Consequences:
- Installing many Skills costs very little context.
- Bundled files have no practical size limit until they are read.
- A script is cheaper and more deterministic than having Claude generate the same code.

### SKILL.md format and limits

```markdown
---
name: pdf-processing            # required
description: Extract text and tables from PDF files, fill forms, merge documents. Use when working with PDF files or when the user mentions PDFs, forms, or document extraction.
---
# PDF Processing
## Quick start ...
For form filling see [FORMS.md](FORMS.md).
```

| Field | Rules |
|---|---|
| `name` | ≤ 64 chars. Lowercase letters, digits and hyphens only. No XML tags. Must not contain `anthropic` or `claude` |
| `description` | non-empty, ≤ 1024 chars, no XML tags. Must say **what** the Skill does **and when** to use it (Claude matches requests against it) |
| upload (API) | `SKILL.md` at the upload root (or at the top of one enclosing folder). **≤ 30 MB total uncompressed** |
| `display_name` (API) | optional, ≤ 255 chars, not unique. Defaults to the frontmatter `name` |
| per request | **max 20 Skills** in `container.skills` |
| body guidance | keep the SKILL.md body **< 500 lines**. Reference files one level deep. Add a table of contents to files > 100 lines |

### Runtime constraints per surface

| Surface | Network | Packages | Sharing scope |
|---|---|---|---|
| Claude API (and AWS/Foundry) | **none** | pre-installed only, no runtime `pip install` | **whole workspace**: any key in the workspace can read, invoke and delete |
| claude.ai | full, partial or none (user/admin setting) | can install from npm/PyPI | per user only. No org-wide admin distribution |
| Claude Code | full (same as any program on the user's machine) | install locally, not globally | `~/.claude/skills/` (personal), `.claude/skills/` (project), plugins |

**Custom Skills do not sync across surfaces.** An API upload does not appear in claude.ai or Claude Code, and the
reverse is also true. Keep the Skill source in Git and sync it yourself.

### Security

- Treat installing a Skill like installing software. A malicious Skill can direct tool calls, run code or exfiltrate
  data. Audit every file. Skills that fetch external URLs are especially risky.
- Claude Enterprise can turn on **Skill and plugin security scanning** for claude.ai and Cowork uploads. Skills that
  fail the scan, or are still being scanned, are blocked. Scanning does **not** cover the Skills API or the Console,
  Skills that existed before scanning was enabled, or orgs with CMEK, ZDR or HIPAA configurations.

---

## 2. Using Skills via the Messages API

Requirements:
1. A model that supports the **code execution tool**.
2. The code execution tool in `tools`.
3. `container.skills`.

No beta header is needed for any current code-execution version. Any current version satisfies the Skills requirement:
- `code_execution_20250825`: bash and file operations.
- `code_execution_20260120`: adds REPL state persistence and programmatic tool calling.
- `code_execution_20260521`: same runtime as `_20260120`, but the tool description tells Claude about the 90 s
  per-cell limit.
- The legacy `code_execution_20250522` is Python-only and needed the beta header `code-execution-2025-05-22`.
- On Haiku 4.5 the newer versions behave like `_20250825`.

```python
resp = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=16000,
    container={"skills": [
        {"type": "anthropic", "skill_id": "xlsx", "version": "latest"},
        {"type": "custom", "skill_id": "skill_01AbC...", "version": "skver_01AbC..."},
    ]},
    messages=[{"role": "user", "content": "Build a DCF model"}],
    tools=[{"type": "code_execution_20260521", "name": "code_execution"}],
)
```

| | Anthropic Skills | Custom Skills |
|---|---|---|
| `type` | `anthropic` | `custom` |
| `skill_id` | `pptx`, `xlsx`, `docx`, `pdf` | `skill_01...` (generated) |
| `version` | date string, e.g. `20251013`, or `latest` | `skver_01...` or `latest` (always a **string**; quote it) |
| availability | all users | your workspace |

**How loading works**
- Skill files are copied to `/skills/{skill-name}/` in the container. The folder uses the Skill's `name`, not its
  `skill_01` ID.
- Only the metadata goes into the system prompt. Multiple Skills compose.

**Output files**
- Files that Skills create come back as `file_id`s inside `bash_code_execution_tool_result` →
  `bash_code_execution_result` → `content[]` (`bash_code_execution_output` items).
- Download them with the Files API: `client.files.retrieve_metadata(file_id)` gives the filename,
  `client.files.download(file_id).write_to_file(...)` gives the content.
- To pass input files in, upload them with the Files API and reference them with a *container upload* block.

**Multi-turn**
- The response has `container.id` and `expires_at`. Send `container={"id": ..., "skills": [...]}` again together with
  the conversation history.
- If you omit the id, you get a **fresh container**.

**Long operations**
- `stop_reason == "pause_turn"`: append `response.content` as the assistant turn and resend with the same container id.
- Loop with a retry cap (the docs use 10).

**Prompt caching**
- Skills render into the system prompt in a fixed order. Changing the list (for example `[xlsx]` → `[xlsx, pptx]`)
  causes a cache miss.
- With `latest`, a new version that changes the description also invalidates the cache.
- Keep the list and its order stable, and pin versions.

**Errors**
- A problem with a Skill returns HTTP 400 (`anthropic.BadRequestError`), and `error.message` describes it.

**Performance**
- Leave unused Skills out of the request: they cost metadata and hurt selection.

**Batches**
- Not covered in the Skills pages. (The MCP connector, by contrast, explicitly supports Batches.)

## 3. Skills API (`/v1/skills`, GA)

| Operation | Endpoint | Python |
|---|---|---|
| Create skill (zip, file tuples, or `files_from_dir`) | `POST /v1/skills` (multipart `files[]`, path given by filename) | `client.skills.create(files=files_from_dir("dir"))` → `.id`, `.latest_version_id` |
| List (Anthropic + custom) | `GET /v1/skills?source=custom\|anthropic`, `limit` 1–1000 (default 20), `next_page` cursor | `client.skills.list(source="custom")` |
| Retrieve | `GET /v1/skills/{skill_id}` | `client.skills.retrieve(skill_id=...)` |
| Delete (**removes all versions**) | `DELETE /v1/skills/{skill_id}` | `client.skills.delete(...)` |
| Create version | `POST /v1/skills/{id}/versions` | `client.skills.versions.create(skill_id, files=...)` |
| List / retrieve / delete versions | `GET /v1/skills/{id}/versions` (**newest first**), `GET .../versions/{version}`, `.../versions/latest`, `DELETE .../versions/{version}` | `client.skills.versions.*` |
| Download version content | `GET /v1/skills/{id}/versions/{version}/content` (not on Foundry) | |

CLI: `ant apply <dir>` uploads a directory, `ant skills list --source custom`, `ant skills:versions create`.

**Versioning**
- Every version is a **full snapshot**, not a delta. Files you omit are dropped.
- The new version's `SKILL.md` `name` must match the existing Skill's name.
- You cannot delete a Skill's only version (400). Upload a replacement first, or delete the whole Skill.

**Migrating from beta `skills-2025-10-02`** (optional: old requests keep the old shapes)

| | With beta header | GA |
|---|---|---|
| label | `display_title` (≤ 64 chars, unique) | `display_name` (≤ 255 chars, not unique) |
| newest version | `latest_version` (epoch-µs string) | `latest_version_id` (`skver_...`; `skill_version_...` IDs still accepted as input) |
| `source` | string | object `{"type": "custom"}` (example catalog: `anthropic_example`) |
| list shape | `{data, has_more, next_page}`; versions oldest first | `{data, next_page}`; versions newest first; cursors not interchangeable |
| delete skill | 400 while versions exist | deletes skill **and all versions** |
| upload layout | must sit in a top-level dir named after `name` | `SKILL.md` may be at the root |
| types | `CreateSkillResponse`, ... | `Skill`, `SkillVersion`, `DeletedSkill`, `DeletedSkillVersion` |

**SDK beta namespace**
- From these releases on, `client.beta.skills` no longer sends the header and returns the GA shapes (`Beta*` names):
  Python **1.2.0**, TS 0.122.0, Go 1.68.0, Java 2.59.0, Ruby 1.67.0, C# 12.44.0.
- In the beta Messages types, the container reference type was renamed `BetaSkill` → `BetaContainerSkill`.

**Workspace isolation**
- The workspace is the only isolation boundary for Skills. For multi-tenant use, create one workspace per tenant
  (default limit is 100 workspaces per org).
- Service accounts and API-capable users can always reach the Default Workspace.

**Audit**
- When the Compliance API is enabled, its Activity Feed logs Skill and version create/delete events.
- Events that happen while it is off are lost.

## 4. Authoring best practices (condensed)

- **Be concise.** Claude is already smart, so only add what it doesn't know. Every token in SKILL.md competes with
  history once loaded.
- **Match the degree of freedom to fragility.**
  - High: prose heuristics, for open-ended work such as code review.
  - Medium: a template or parameterized pseudocode.
  - Low: "run exactly `python scripts/migrate.py --verify --backup`", for fragile, ordered operations.
- **Names**: gerund form preferred (`processing-pdfs`). Avoid `helper`, `utils` and the reserved words.
- **Descriptions**:
  - Write in the **third person** ("Processes Excel files…"); the description is injected into the system prompt.
  - Include concrete trigger terms. Claude may be choosing among 100+ Skills.
- **Structure**:
  - SKILL.md is a table of contents. Split by domain (e.g. `reference/finance.md`, `reference/sales.md`) so only the
    relevant file is read.
  - Keep references **one level deep**. With nested references Claude may read only part of a file (`head -100`).
  - Use forward slashes and descriptive file names.
- **Workflows**: give a numbered checklist Claude copies and ticks off. Build in feedback loops (validate → fix →
  repeat). For batch or destructive jobs, add a plan file (e.g. `changes.json`) that is validated before execution.
- **Content**:
  - No time-sensitive statements (put them in an "Old patterns" `<details>` block instead).
  - One term per concept. Concrete examples.
  - Give one default with an escape hatch rather than a menu of libraries.
- **Scripts**:
  - Solve the problem rather than deferring to Claude: handle errors explicitly, and justify every constant (no "voodoo
    numbers").
  - State whether Claude should *execute* the script or *read it as reference*. Make error messages verbose so they
    can be acted on.
  - List the packages the Skill needs. The API has no network, so don't assume anything can be installed.
- **MCP tools in Skills**: always fully qualify them as `ServerName:tool_name`.
- **Evaluation-first**:
  1. Run representative tasks without the Skill to find the gaps.
  2. Write ≥ 3 evals.
  3. Measure a baseline.
  4. Write minimal instructions.
  5. Iterate.

  Eval JSON shape: `{skills, query, files, expected_behavior[]}`.
- **Two-Claude loop**: Claude A helps write and refine the Skill. Claude B uses it on real tasks. Watch B's file
  navigation: unexpected reading order, missed links, re-reading the same file, ignored files.
- **Test on every model you'll use** (Haiku needs more guidance; Opus is hurt by over-explanation).

## 5. Enterprise controls

**Risk tiers**

| Concern | Indicators |
|---|---|
| High | scripts (`*.py/*.sh/*.js`), instruction manipulation (ignore safety rules, hide actions), MCP references, network calls (`curl`, `requests`, `fetch`, URLs), hard-coded credentials |
| Medium | filesystem scope outside the Skill directory (`../`, broad globs), tool or bash invocations |

**8-step review checklist**
1. Read every file.
2. Sandbox-run the scripts.
3. Look for adversarial directives.
4. Look for network calls.
5. Look for credentials.
6. Inventory the tools and commands (watch for file-read combined with network).
7. Verify redirect domains.
8. Look for exfiltration patterns, including exfiltration through Claude's replies.

**Eval gates**
- Check triggering accuracy, isolation, coexistence with other Skills, instruction following and output quality.
- 3–5 queries per Skill: should trigger, should not trigger, edge cases. Test on Haiku, Sonnet and Opus.

**Lifecycle**
1. Plan.
2. Create and review, with separation of duties (an author doesn't review their own Skill).
3. Test, alone and alongside other Skills.
4. Deploy via the Skills API and record it in an internal registry (purpose, owner, version, dependencies, eval status).
5. Monitor. There are **no usage analytics in the Skills API**, so log which Skills you send yourself.
6. Iterate or deprecate.

**Scale**
- Too many Skills in a request reduces recall. Measure with evals. The hard cap is 20 per request.
- Start narrow and consolidate into role bundles (sales, engineering, finance) only once evals show equal performance.

**Versioning**
- Pin versions in production.
- Treat every new version as a new deployment that needs a full review.
- Keep the previous version for rollback.
- Verify checksums and use signed commits.

## 6. The Claude API skill (`claude-api`)

- An open-source Skill with current API and SDK references for the **Messages API** and **Managed Agents (beta)** in 8
  languages: Python, TS, C#, Go, Java, PHP, Ruby, cURL.
- Topics covered: SDK patterns, tool use (tool runner is beta in all SDK languages), streaming, batches (50 % cost),
  prompt caching (prefix stability, finding silent cache invalidators), model IDs, pricing and pitfalls.
- Shipped with Claude Code. Install it elsewhere with `npx skills add https://github.com/anthropics/skills --skill claude-api`
  or `/plugin install claude-api@anthropic-agent-skills`.
- **Auto-activates** when:
  - the code imports `anthropic` or `@anthropic-ai/sdk`;
  - you ask to build or debug something with the Claude API;
  - you touch a Claude feature such as caching, thinking, tools, batch or files.

  It does **not** activate for OpenAI or other SDKs, or for general ML work. Manual invocation: `/claude-api`.
- **Subcommands**:
  - `/claude-api migrate …`: model migration across the codebase. It:
    - swaps model IDs and SDK constants;
    - keeps platform ID formats (e.g. the Bedrock `anthropic.` prefix);
    - removes `temperature/top_p/top_k` where they were removed;
    - converts `budget_tokens` to `thinking: {type: "adaptive"}`;
    - replaces prefill with structured outputs;
    - removes obsolete beta headers (`effort-2025-11-24`, `interleaved-thinking-2025-05-14`, …) and moves calls from
      `client.beta.messages` back to `client.messages`;
    - calibrates `output_config.effort`;
    - adds `stop_reason: "refusal"` handling and a fallback path for Fable 5.x, Opus 5/5.5 and Sonnet 5.5.

    At the end it produces a manual-verification checklist.
  - `/claude-api preserved-thinking-migration`: finds edits to the history that invalidate `thinking` blocks
    (scope → find → measure with `"drop_block"` → fix → report). It sends real, billed requests, and asks for approval
    first.
  - `/claude-api managed-agents-onboard`: an interview that scaffolds a Managed Agent. The rule it enforces is
    **Agent created once → Session per run**; `model`, `system` and `tools` live on the agent.

---

## 7. MCP connector (Messages API → remote MCP server)

**What it does**
- Anthropic's backend acts as the MCP client. You don't run one yourself.
- Only **tool calls** from the MCP spec are supported. Prompts and resources are not.
- The server must be **publicly reachable over HTTP**, using Streamable HTTP or SSE, and the `url` **must be `https://`**.
- Local stdio servers can't be used directly. Use the client-side helpers below, or MCP tunnels for private servers.

```python
resp = client.beta.messages.create(
    model="claude-opus-5-5", max_tokens=1000,
    betas=["mcp-client-2025-11-20"],                      # header: anthropic-beta: mcp-client-2025-11-20
    mcp_servers=[{"type": "url", "url": "https://mcp.example.com/sse",
                  "name": "example-mcp", "authorization_token": "OAUTH_ACCESS_TOKEN"}],
    tools=[{"type": "mcp_toolset", "mcp_server_name": "example-mcp"}],
    messages=[{"role": "user", "content": "..."}],
)
```

**`mcp_servers[]` fields**
- `type`: `"url"` is the only value.
- `url`: required, must be https.
- `name`: unique, and referenced by exactly one toolset.
- `authorization_token`: optional OAuth bearer token.

**`mcp_toolset` (in `tools`) fields**
- `mcp_server_name`: required.
- `default_config`: applies to every tool in the set.
- `configs`: `{tool_name: {...}}` per-tool overrides.
- `cache_control`: a prompt-caching breakpoint.

Each tool config takes `enabled` (default `true`) and `defer_loading` (default `false`; the description is withheld
until the **tool search tool** finds it). Precedence: `configs` > `default_config` > system defaults.

**Patterns**
- All tools: a bare toolset.
- **Allowlist**: `default_config.enabled=false` plus `configs.{tool}.enabled=true`.
- **Denylist**: disable specific tools in `configs`. This is the recommended way to strip write or destructive tools
  for read-only assistants.
- For large tool sets: `defer_loading: true` plus the tool search tool.

**Validation rules**
- The toolset's server must exist in `mcp_servers`.
- Every server must be used by exactly one toolset (one toolset per server).
- An unknown tool name in `configs` only logs a warning, with no error, because MCP tool lists can change at runtime.

**Response blocks**
- `mcp_tool_use`: `{id: "mcptoolu_…", name, server_name, input}`.
- `mcp_tool_result`: `{tool_use_id, is_error, content[]}`.

**Tool-list pinning (beta `mcp-client-2026-09-15`, Claude API only)**
- This header is a superset of `-2025-11-20`; send it instead of the older one.
- Responses then start with one `mcp_tool_listing` block per server queried (`{mcp_server_name, tools[{name, description, input_schema}]}`).
  If your code reads `content[0]`, skip these blocks.
- Send the assistant message back **unchanged**, listing blocks included, and keep sending the header. Later turns then
  reuse the recorded list.
- To pin explicitly, copy the `tools` into `mcp_toolset.tools`. The server is then never asked for its list.
- With `inline-tools-2026-09-15` as well, you can add an MCP server mid-conversation.

**Triggering**
- Claude calls an MCP tool only when the request maps to that tool's capability.
- A general-knowledge question about the connected service ("how do Notion databases work?") is answered without a
  tool call.
- You can tune how readily it calls tools with the system prompt.

**Auth**
- Your application runs the OAuth flow, passes the access token, and **refreshes it itself**.
- For testing, `npx @modelcontextprotocol/inspector` → Quick OAuth Flow → copy `access_token`.

**Batches**
- `mcp_servers` works in Message Batches, at the same price as regular requests.

**Data retention**
- **Not ZDR-eligible.** Tool definitions and results are kept under standard retention.

**Migrating from `mcp-client-2025-04-04`**
- `mcp_servers[].tool_configuration{enabled, allowed_tools}` moves to an `mcp_toolset` in `tools`.
- `allowed_tools` becomes the allowlist pattern.

### Client-side MCP helpers (you own the MCP connection)

- Use these for stdio servers, MCP prompts or resources, or when you want full control over the connection. Install
  with `pip install "anthropic[mcp]"` (Python ≥ 3.10).
- Imports: `from anthropic.lib.tools.mcp import async_mcp_tool, mcp_message, mcp_resource_to_content, mcp_resource_to_file`.
  - `async_mcp_tool(tool, session)`: converts an MCP tool for `client.beta.messages.tool_runner(...)`.
  - `mcp_message`: converts MCP prompt messages to Claude messages.
  - `mcp_resource_to_content`: turns an MCP resource into a content block.
  - `mcp_resource_to_file`: turns an MCP resource into a Files API upload.
- Unsupported MCP values raise `UnsupportedMCPValueError`. Resolve resource links with your MCP client before converting.

### Remote MCP servers

- The docs page lists third-party remote servers that work with the connector. Anthropic doesn't own, operate or
  endorse them, so review each one's security and terms.
- More are listed in the `modelcontextprotocol/servers` repo on GitHub.

---

## 8. MCP tunnels (research preview)

**Purpose**
- Lets Claude reach MCP servers **inside your private network** with **no inbound ports**, no public exposure and no
  allowlisting of Anthropic IPs.
- Usable from **Managed Agents** (Console session → `+ MCP Server` → pick the tunnel, then Subdomain and Path) and from
  the **Messages API** (put the tunnel URL in `mcp_servers` with the normal `mcp-client-2025-11-20` header).
- Not available as claude.ai connectors.
- The transport depends on **Cloudflare**, which gives no availability commitment.

### Architecture

| Component | Role |
|---|---|
| **cloudflared** (Cloudflare connector) | dials **outbound** to the tunnel edge (`198.41.192.0/19`, `2606:4700:a0::/44`, **port 7844 TCP+UDP**) and carries the encrypted stream to the proxy (`localhost:8080`) |
| **Proxy** (`mcp-proxy` image; config at `/etc/mcp-gateway/config.yaml`) | terminates **inner TLS**, validates upstream IPs, routes by **hostname** to upstreams |
| **Setup component** (`setup` binary inside the `mcp-proxy` image) | with programmatic access: authenticates via WIF, fetches the tunnel token, generates the CA and server cert, registers the CA; `renew-cert` |
| **Tunnel edge** | Cloudflare servers; the tunnel itself is provisioned and controlled by Anthropic |
| **Upstream MCP server** | each one is exposed as `<subdomain>.<id>.tunnel.anthropic.com` |

- **"Outbound-only" describes the connection**, not the requests. The requests flow from Anthropic into your network
  over that connection.
- **Security layers**:
  1. Outer mTLS between Anthropic and Cloudflare, with IP validation.
  2. **Inner TLS** from Anthropic's backend to your proxy, using a certificate signed by **your** CA. Cloudflare sees
     only ciphertext.
  3. **OAuth on each MCP server.** The tunnel does *not* authenticate to your server, so pass `authorization_token` as
     usual.
- Anthropic won't connect until a CA certificate is registered.
- Cloudflare can observe:
  - the egress IP;
  - a cloudflared host fingerprint;
  - timing and byte volumes;
  - your `*.tunnel.anthropic.com` subdomain.

  Cloudflare acts as a subprocessor.
- **Shared responsibility**:
  - Anthropic handles tunnel access control, validates your CA, and routes only to tunnels your org owns.
  - You handle the traffic and content, the tunnel token and private keys, cert renewal, OAuth on each server, network
    restriction for the proxy and servers, and reporting a breach.
  - Token **plus** a TLS private key together = an attacker can impersonate your proxy.

### Setup and deployment

1. **Create a tunnel.**
   - Where: Console → `settings/workspaces/<ws>/mcp-tunnels` (the tunnel is **workspace-scoped**), the Tunnels API, or
     the Helm setup hook.
   - What you get: a domain `abcd1234.tunnel.anthropic.com` and an ID `tnl_...`.
   - Limits: **≤ 10 active tunnels per organization**. You need a Console role with the *Manage tunnels* permission.
2. **Choose a credential mode.**
   - **Programmatic access (recommended)**: Workload Identity Federation with an OIDC issuer (K8s, AWS, GCP, GitHub
     Actions) and a federation rule with scope `workspace:manage_tunnels`. The rule's service account must be a member
     of the workspace.
   - **Manual**: copy the token from the Console, generate a CA with `openssl`, upload `ca.crt`, and mount the token and
     cert as secrets.
3. **Deploy the stack.**
   - **Docker Compose** for a single VM or local tests (the quickstart uses Compose, the manual flow and a FastMCP echo
     server).
   - **Helm** for Kubernetes. Chart `oci://us-docker.pkg.dev/anthropic-public-registry/charts/mcp-tunnel`, **v2.0.2**.
     Always pass `--version`. Chart 2.0 moved `api.wif.tunnelId` → `tunnel.id`.
   - The Helm setup runs as a pre-install hook Job. A daily CronJob (`serverCert.cronSchedule` `0 0 * * *`,
     `renewBefore` 30 d) renews the certificate locally, and the proxy hot-reloads it.
   - In manual mode there is no CronJob, so you renew the certificate yourself.
4. **Network egress**: `api.anthropic.com:443` (setup and rotation), the edge on 7844, and your upstreams.
5. **Proxy config**:
   - Fields: `listen_addr` (required), `tunnel_domain`, `tls.cert_file`/`key_file`, `routes`, `upstream.allowed_ips`,
     `upstream.tls.ca_file` / `include_system_cas` (one of the two is needed for https upstreams), `log_level`,
     `shutdown_timeout` (30 s).
   - `routes` is a **map** of subdomain → `scheme://host:port`. The port is mandatory and a path is rejected; the
     request path is forwarded unchanged. FastMCP `streamable-http` serves at `/mcp`.
   - `allowed_ips` defaults to RFC1918 (IPv4 only). This is the main SSRF defense. Setting it **replaces** the default
     rather than adding to it.
6. **Certificates**:
   - Up to **2 active CAs** per tunnel, which allows zero-downtime rotation (add new → redeploy → revoke old).
   - CA: PEM ≤ 8 kB, `CA:TRUE` critical, SKI, `keyCertSign`, RSA ≥ 2048 or ECDSA ≥ P-256, SHA-256+.
   - Server cert: signed directly by the CA (no intermediates), AKI matches the CA's SKI, SAN covers
     `<route>.<tunnel-domain>` or `*.<tunnel-domain>`, `serverAuth` if EKU is present.
   - The setup component generates an ECDSA P-256 CA valid 5 years and an RSA 4096 wildcard server cert valid 90 days.
7. **Tunnels API**:
   - Base path `/v1/tunnels`: create, list, archive, register certificates, reveal or rotate the token.
   - Headers: `anthropic-beta: mcp-tunnels-2026-06-22`, plus `Authorization: Bearer <WIF token>` with scope
     `workspace:manage_tunnels`. **Admin API keys are not accepted.**
   - The old `/v1/organizations/tunnels` path (`mcp-tunnels-2026-05-19`, `org:manage_tunnels`) is deprecated.
   - Token reveals and rotations are logged in the Compliance API. A rotation doesn't cut existing connections.

**Messages API from a tunnel**
- Make the call in the tunnel's workspace: use a key for that workspace, or set the `anthropic-workspace-id` header.

**Hardening**
- OAuth on every server.
- SSO for the org.
- Narrow `allowed_ips`.
- Pin images by SHA-256.
- NetworkPolicy or host firewall.
- Rotate the token and certs.
- Expose a minimal tool scope.

**Breach response**
1. Stop the stack.
2. Detach the servers from sessions and requests.
3. **Archive the tunnel**. This is permanent: it invalidates the token and detaches the domain.
4. Contact Anthropic.
5. Rotate OAuth tokens.
6. Review the logs.

**Troubleshooting hits**
| Symptom | Fix |
|---|---|
| Tunnel missing from the picker | It needs an active CA and the same workspace as the session |
| cloudflared logs `No ingress rules` | Add `--url http://localhost:8080` and `network_mode: service:mcp-proxy` |
| `no route for host` | `tunnel_domain` doesn't match the assigned domain exactly |
| `cannot unmarshal !!seq` | `routes` was written as a YAML list; it must be a map |
| `tls.key` permission denied | Run `chmod 644` (the proxy runs as non-root) |
| WIF `403` | The scope is missing, or the service account isn't in the workspace |
| Audience mismatch | `api.anthropic.com` vs `https://api.anthropic.com` |

**OAuth behind a source-IP allowlist**
- Route the auth server's `/token`, `/register` and discovery endpoints through the tunnel as a separate route.

---

## 9. Agent surfaces at a glance

| Surface | What you run | Loop / tools executed by | State | Status | Use when |
|---|---|---|---|---|---|
| **Messages API + tool use** (manual loop) | your code sends requests and executes client tools | **you** run client tools; Anthropic runs server tools (web_search/web_fetch, code execution, MCP connector) | stateless; you resend history | GA (MCP connector beta) | full control, human approval steps, custom logging; our Django pattern today |
| **Tool Runner** (`client.beta.messages.tool_runner`, `@beta_tool`) | SDK helper inside your process | SDK runs your Python functions automatically until done | in-process | **beta**, all 7 SDKs | simple agent loops over your own functions; also pairs with `async_mcp_tool` for local MCP servers |
| **Claude Agent SDK** | Claude Code's harness as a library (separate product; docs at **code.claude.com**, not platform.claude.com) | the SDK harness on your infra (files, bash, subagents, Skills from `.claude/skills`, MCP) | your process | separate product | coding or filesystem agents on your own machines or CI |
| **Claude Managed Agents** | Agent config (model, system, tools, MCP, skills) created once; Sessions per run in Anthropic cloud or self-hosted sandboxes | Anthropic-hosted harness; events streamed over SSE; history kept server-side | server-side | beta `managed-agents-2026-04-01`; Claude API + Claude Platform on AWS only | long-running and async tasks without building infrastructure. See [managed-agents.md](managed-agents.md) |

Skills plug into three of these:
- **Messages API**: `container.skills` plus code execution.
- **Managed Agents**: the agent's `skills`.
- **Agent SDK / Claude Code**: filesystem skills.

MCP connects in three ways:
- the connector (remote https servers, beta);
- client helpers (local servers, through the tool runner or your own loop);
- tunnels (private servers, research preview).

---

## UzExam notes

- **Nothing here is needed for the current pipelines.** These include regen (sonnet-5-5 with `output_config.format`),
  the mentor SSE chat, and web_search/web_fetch. Skills only make sense if we want Claude to *produce files* (xlsx/pdf
  reports) server-side. That requires a code-execution container with **no network** and no pip, so it adds tool
  overhead and latency to every request.
- If we ever add Skills or code execution to requests that use the 20260209 web tools: those web tools need
  `code_execution_20260120` or later.
- **Cache impact**: Skill metadata is part of the system-prompt prefix. A Skills list that changes per request breaks
  our cached ~1.5k-token system prompt. Keep the list identical and pin `skver_` versions. With `latest`, an upload by
  anyone in the workspace silently changes production behavior and can invalidate the cache.
- **Workspace scope**: any of our API keys in a workspace can read and *delete* custom Skills there. Keep experiments
  in a separate workspace.
- **MCP connector for the mentor** (for example, exposing our own Django tools like "user stats" or "weak topics"):
  - The server must be a public **https** MCP server. We would own the OAuth and token refresh.
  - It is beta-only (`client.beta.messages`), **not ZDR-eligible**, and only tool calls are supported.
  - Our current approach (client-side tools in our own loop, or the tool runner) keeps data in-house and gives finer
    control, including HMAC and `request.tg_user` checks.
  - If we do adopt it: allowlist the read-only tools, and pin tool lists with `mcp-client-2026-09-15` so a server change
    mid-chat doesn't alter what Claude sees.
- **MCP tunnels** are a research preview with a Cloudflare dependency and a 10-tunnel limit. They aren't relevant to us:
  our server is already public behind nginx. Don't build on them.
- Every MCP connector or code-execution call is a paid provider attempt. Wrap it in `meter_call` like any other call
  (uzexam CLAUDE.md, AI cost accounting).
- `/claude-api migrate` (bundled in our Claude Code) is a reasonable first pass when bumping model IDs. Review the
  `temperature` and effort changes it makes against our regen settings.

## Sources

- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/quickstart
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/enterprise
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/claude-api-skill
- https://platform.claude.com/docs/en/build-with-claude/skills-guide
- https://platform.claude.com/docs/en/agents-and-tools/mcp-connector
- https://platform.claude.com/docs/en/agents-and-tools/remote-mcp-servers
- https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/overview
- https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/concepts
- https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/quickstart
- https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/console
- https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/deploy-compose
- https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/deploy-helm
- https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/reference
- https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/security
- https://platform.claude.com/docs/en/agents-and-tools/mcp-tunnels/troubleshooting
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool (tool versions / beta header only)
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-runner (status only)
- https://platform.claude.com/docs/en/managed-agents/overview (comparison only)

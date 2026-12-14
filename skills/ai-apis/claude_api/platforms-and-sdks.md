# Platforms (Bedrock, Google Cloud, Foundry, Claude Platform on AWS), SDKs and `ant` CLI

> As of 2026-10-29. Source: platform.claude.com/docs (EN).

---

## 1. Platform map

| Platform | Operator | Base URL | Billing | Python client | Feature lag |
|---|---|---|---|---|---|
| **Claude API** (1st party) | Anthropic | `https://api.anthropic.com/v1/...` | Anthropic credits / invoice | `Anthropic`, `AsyncAnthropic` | none (reference) |
| **Claude Platform on AWS** | **Anthropic** (AWS = auth + billing) | `https://aws-external-anthropic.{region}.api.aws/v1/...` | AWS Marketplace, CCUs | `AnthropicAWS` (beta, `anthropic[aws]`) | typically same day |
| **Microsoft Foundry** | **Anthropic** (hosted on Azure or on Anthropic) | `https://{resource}.services.ai.azure.com/anthropic/v1/...` | Azure Marketplace, CCUs | `AnthropicFoundry` (base package) | small |
| **Claude in Amazon Bedrock** (Mantle, Opus 4.7+) | AWS | `https://bedrock-mantle.{region}.api.aws/anthropic/v1/messages` | AWS native | `AnthropicBedrockMantle` (`anthropic[bedrock]`) | Bedrock schedule |
| **Amazon Bedrock legacy** (InvokeModel/Converse, Opus 4.6 and earlier) | AWS | `bedrock-runtime.{region}.amazonaws.com` | AWS native | `AnthropicBedrock` | Bedrock schedule |
| **Claude Models on Google Cloud (Anthropic managed)** — new 2026-10-22 | **Anthropic** (GCP = IAM + billing) | `https://claude.googleapis.com/v1/projects/{project}/locations/global/workspaces/{workspace}/invoke/v1/...` (org routes and `/v1/user_profiles`: `…/locations/global/claudeOrganization/invoke/v1/...`) | Google Cloud Marketplace, CCUs | `AnthropicGoogleCloud` (beta, `anthropic[google_cloud]`) | none (it is the Claude API) |
| **Claude Models on Google Cloud (Google managed)** (ex-Vertex AI, Google's Agent Platform) | Google | `https://aiplatform.googleapis.com/v1/projects/{p}/locations/{loc}/publishers/anthropic/models/{model}:rawPredict` (`:streamRawPredict` for streaming) | GCP (Agent Platform usage) | `AnthropicVertex` (`anthropic[vertex]`) | Google schedule |

Each platform has its **own capacity pool** (Claude Platform on AWS is separate from both 1st-party and Bedrock), so you
can fail over between them. Rate limits: 1st-party/AWS-platform/Foundry follow Anthropic tiers; Google Cloud
(Anthropic managed) limits are set by Anthropic (raise via the account rep); Bedrock and Google Cloud (Google managed)
follow the cloud's quotas.

---

## 2. Model IDs per platform

| Model | Claude API / Claude Platform on AWS / Google Cloud (Anthropic managed) | Bedrock (Mantle) | Bedrock legacy (InvokeModel) | Google Cloud (Google managed) | Foundry (default deployment name) |
|---|---|---|---|---|---|
| Opus 5.5 | `claude-opus-5-5` | `anthropic.claude-opus-5-5` | reachable via InvokeModel | `claude-opus-5-5` | `claude-opus-5-5` |
| Opus 5 | `claude-opus-5` | `anthropic.claude-opus-5` | via InvokeModel | `claude-opus-5` | `claude-opus-5` |
| Sonnet 5.5 | `claude-sonnet-5-5` | `anthropic.claude-sonnet-5-5` | via InvokeModel | `claude-sonnet-5-5` | `claude-sonnet-5-5` (Global Standard only) |
| Sonnet 5 | `claude-sonnet-5` | `anthropic.claude-sonnet-5` | via InvokeModel | `claude-sonnet-5` | `claude-sonnet-5` |
| Haiku 5.5 | `claude-haiku-5-5` | `anthropic.claude-haiku-5-5` | via InvokeModel | `claude-haiku-5-5` | `claude-haiku-5-5` |
| Opus 4.8 / 4.7 | `claude-opus-4-8` / `-4-7` | `anthropic.claude-opus-4-8` / `-4-7` | via InvokeModel | `claude-opus-4-8` / `-4-7` | yes (4.7 Anthropic-hosted only) |
| Opus 4.6 | `claude-opus-4-6` | — (legacy page) | `anthropic.claude-opus-4-6-v1` (`global.`/`us.`/`eu.`/`jp.`/`apac.` profile) | `claude-opus-4-6` | Anthropic-hosted |
| Sonnet 4.6 | `claude-sonnet-4-6` | — | `anthropic.claude-sonnet-4-6` (global/us/eu/jp) | `claude-sonnet-4-6` | Anthropic-hosted |
| Haiku 4.5 | `claude-haiku-4-5` | `anthropic.claude-haiku-4-5` | `anthropic.claude-haiku-4-5-20251001-v1:0` (global/us/eu) | `claude-haiku-4-5@20251001` | both hostings |
| Fable 5.1 / 5 | `claude-fable-5-1` / `claude-fable-5` | `anthropic.claude-fable-5-1` / `-5` | via InvokeModel | same as API | Anthropic-hosted |

Notes:
- Bedrock legacy newer models need an **inference-profile prefix** (`global.` / `us.` …); passing the bare base id gives
  400 "on-demand throughput isn't supported".
- Google Cloud (Google managed): `model` is in the **URL**, not the body; body carries `"anthropic_version":
  "vertex-2023-10-16"` (or `"2026-10-21"`). Older models use `@date` suffixes. Regional endpoints serve only Sonnet 4.6
  and earlier; newer models need `global` or `us`/`eu`.
- Google Cloud (Anthropic managed): `model` in the body, `anthropic-version` header, Claude API IDs; a model not enabled
  for the org fails with `Model {model} is not available for this organization's inference configuration.`
- Foundry: the `model` you send is the **deployment name** you chose (defaults to the model id; immutable after creation).
- Lifecycle/retirement dates on Bedrock / Google Cloud (Google managed) are set by the partner and may differ from
  Anthropic's; Foundry and Google Cloud (Anthropic managed) follow Anthropic's schedule.

---

## 3. Feature availability differences

| Feature | Claude API | Claude Platform on AWS | Foundry (Anthropic-hosted / Azure-hosted) | Bedrock Mantle | Bedrock legacy | Google Cloud (Google managed) |
|---|---|---|---|---|---|---|
| Messages, streaming, thinking, tool use, citations | ✓ | ✓ | ✓ / ✓ | ✓ | ✓ (EventStream, not SSE) | ✓ |
| Prompt caching | ✓ (incl. automatic) | ✓ (5m, 1h, automatic) | ✓ | ✓ | ✓ explicit breakpoints only (no top-level `cache_control`) | ✓ |
| **Structured outputs** (`output_config.format`) | ✓ | ✓ | ✓ | ✓ per 10-29 docs (was ✗) | ✓ per 10-29 docs (was some models only) | ✓ |
| **Message Batches** (50 % off) | ✓ | ✓ | **✗** | **✗** | **✗** | **✗** |
| Files API / URL image+doc sources | ✓ | ✓ | ✓ / ✗ | ✗ | ✗ | ✗ |
| Web search | ✓ | ✓ | ✓ / only `web_search_20250305` | ✗ | ✗ | ✓ |
| Web fetch | ✓ | ✓ | ✓ / only `web_fetch_20250910` | ✗ | ✗ | ✗ |
| Code execution, Agent Skills, programmatic tool calling | ✓ | ✓ | ✓ / ✗ | ✗ | ✗ | ✗ |
| MCP connector | ✓ | ✓ (MCP tunnels: public servers only) | ✓ | ✗ | ✗ | ✗ |
| Advisor tool | ✓ | ✓ | ✗ | ✗ | ✗ | ✗ |
| Server-side fallback (`fallbacks`) | ✓ (beta) | — | ✗ | ✗ | ✗ | ✗ |
| Models / Admin / Usage & Cost APIs | ✓ | partial Admin (workspaces, CMEK keys, telemetry) | ✗ | ✗ | ✗ | ✗ |
| Managed Agents | ✓ | ✓ (sessions re-auth after 6 h autonomy) | ✗ | ✗ | ✗ | ✗ |
| Fast mode | ✓ | ✗ | — | — | — | — |
| OpenAI-compatible endpoint | ✓ | ✗ | — | — | — | — |
| `computer_toolset_20260801` / browser toolset | ✓ | ✗ (beta tool versions OK) | ✗ | ✗ | ✗ | ✓ (computer) |
| 1M context (Fable 5.x, Opus 5.5/5/4.8/4.7/4.6, Sonnet 5.5/5/4.6, Haiku 5.5) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Max request body | 32 MB | 32 MB | — | 20 MB | 20 MB | 30 MB |
| Beta header style | `anthropic-beta` (repeatable) | header | header | header | body `anthropic_beta: [...]` | **one** header only, comma-joined |
| Anthropic HIPAA-ready program | ✓ | ✗ | — | n/a (AWS governs data) | n/a | n/a (Google governs data) |

Foundry Azure-hosted 400s by design on code execution, newer web search/fetch versions, Skills, PTC, Files API.
Bedrock structured outputs: the 10-29 docs (Bedrock page + structured-outputs front matter) list them as GA on both
Bedrock integrations; there was no release note — test before depending on it.

**Claude Models on Google Cloud (Anthropic managed)** behaves like the Claude API column: fast mode (Opus 5.5), web
search / web fetch / code execution / memory / advisor / MCP connector, Agent Skills + Files API, caching, thinking,
server-side fallback, structured outputs, token counting, **Message Batches**, Models API, user profiles, Managed Agents
(incl. scheduled deployments, self-hosted sandboxes; sessions keep running after the creator loses GCP access).
Not supported there: API keys, MCP tunnels, memory stores on self-hosted environments, the prebuilt self-hosted workers.
Compliance API toggle and CMEK (Google Cloud KMS) are configured in its Claude Console.

### Prompt-cache isolation
- Caches are **never shared across organizations**.
- **Per-workspace** isolation on Claude API, Claude Platform on AWS, Foundry → splitting traffic over workspaces splits
  the cache (lower hit rate).
- **Per-organization** isolation on Bedrock and Google Cloud (Google managed). (Not stated for the Anthropic-managed
  Google route.)

---

## 4. Pricing differences

| Platform | Pricing |
|---|---|
| Claude API | List price; global by default; `inference_geo: "us"` on Claude 4.6+ = **1.1×**. |
| Claude Platform on AWS | Same USD list rates → converted to **CCU at $0.01** (100 CCU = $1), metered hourly to AWS Marketplace, postpaid, no prepaid credits; discounts reduce CCUs. `inference_geo:"us"` 1.1×. Bedrock private-offer discounts don't transfer. |
| Foundry | Same CCU model via Azure Marketplace. US Data Zone Standard = 1.1× (≡ `inference_geo:"us"`). |
| Bedrock | AWS price list. **Global endpoint = no premium; regional / geo inference profiles = +10 %** (Sonnet 4.5 / Haiku 4.5 / Opus 4.5 and later). Fable 5.1 regional only in `us-east-1`. |
| Google Cloud (Google managed) | Google price list. **Global = no premium; multi-region (`us`, `eu`) and regional = +10 %** (Sonnet 4.5 and later). All three take pay-as-you-go; provisioned throughput needs regional. |
| Google Cloud (Anthropic managed) | Same USD list rates → **CCUs ($0.01)** on Google Cloud Marketplace; Anthropic meters, Google bills (no Anthropic invoice); counts toward a GCP spend commitment like other Marketplace purchases; existing discounts must be set up before onboarding (not retroactive); `inference_geo:"us"` 1.1×. Usage/Cost pages in its Claude Console. |

Spend caps on Claude Platform on AWS = same tier caps as 1st party; spend is computed at list price with ~2 h lag, so
overshoot is possible (and billed).

---

## 5. Auth & quotas per platform (short)

- **Claude Platform on AWS:** SigV4 (service `aws-external-anthropic`) or API key from **AWS Console** (Claude Console
  keys don't work) via `x-api-key`; principal needs `aws-external-anthropic:CallWithBearerToken`. Short-term keys from
  AWS token-generator libs (≤12 h, no auto-refresh). Credential precedence: `api_key` → access/secret key → `aws_profile`
  → `ANTHROPIC_AWS_API_KEY` → AWS default chain. **Region mandatory** (`aws_region` / `AWS_REGION` /
  `AWS_DEFAULT_REGION`), and the workspace id (`workspace_id` or `ANTHROPIC_AWS_WORKSPACE_ID`, header
  `anthropic-workspace-id`). One-time `aws iam enable-outbound-web-identity-federation` per AWS account. Workspace AWS
  region does **not** pin inference location — use `inference_geo` (4.6+ models only; 400 on Opus 4.5 / Sonnet 4.5 /
  Haiku 4.5). Workspaces created before 2026-09-18 may run outside AWS. ZDR opt-in on request. Starts on Start tier.
  Request IDs: `x-amzn-requestid` (CloudTrail) + `request-id`.
- **Bedrock Mantle:** service role (recommended), IAM assumed roles (12 h), or short-term bearer token in `x-api-key`
  (`aws-bedrock-token-generator`). Permission `bedrock-mantle:CreateInference`. Default quota **2M input TPM**,
  self-serve up to 5M input / 500k output TPM; RPM via AWS support. Open models: Fable 5.1/5, Opus 4.8, Sonnet 5,
  Opus 4.7, Haiku 4.5 (others per AWS model-access page). Support: bedrock-ant-eap@amazon.com.
- **Bedrock legacy:** SigV4 or `AWS_BEARER_TOKEN_BEDROCK`; `anthropic_version: "bedrock-2023-05-31"` in body when using
  boto3; `AnthropicBedrock` now **raises if no region** (SDK v1.0; previously defaulted `us-east-1`).
- **Google Cloud (Google managed):** ADC (`gcloud auth application-default login`); IAM permission
  `aiplatform.endpoints.predict` (e.g. `roles/aiplatform.user`); `region="global" | "us" | "eu" | <region>`.
- **Google Cloud (Anthropic managed):** Google OAuth access token (scope `cloud-platform`) as `Authorization: Bearer`;
  no `x-api-key` and no `anthropic-workspace-id` (the workspace is in the URL). Project IAM roles `roles/claude.viewer`
  (read), `roles/claude.user` (messages, token counting, batches, files, skills, Managed Agents), `roles/claude.admin`
  (+ org-level routes; the only role that opens the Claude Console). Enable `claude.googleapis.com` and the Marketplace
  service `anthropic-managed-claude.cloudpartnerservices.goog`. Env: `ANTHROPIC_GOOGLE_CLOUD_PROJECT` (falls back to
  `GOOGLE_CLOUD_PROJECT`, then the ADC project), `ANTHROPIC_GOOGLE_CLOUD_WORKSPACE_ID` (`wrkspc_…`, required unless a
  base URL is set), `ANTHROPIC_GOOGLE_CLOUD_LOCATION` (`global`; use `inference_geo` for US-only),
  `ANTHROPIC_GOOGLE_CLOUD_BASE_URL`. The client ignores `ANTHROPIC_API_KEY` / `ANTHROPIC_AUTH_TOKEN` /
  `ANTHROPIC_BASE_URL`; credential order `token_provider` → `credentials` → ADC (`skip_auth` behind a token-adding
  proxy). Setup creates a **separate Anthropic org per GCP project** — keys, workspaces, files, batches and ZDR
  arrangements don't carry over (ZDR on request). Cloud Audit Logs under `claude.googleapis.com` (Data Access logs off
  by default).
- **Foundry:** Azure API key (`api-key` or `x-api-key`) or Entra ID bearer (`azure_ad_token_provider`); env
  `ANTHROPIC_FOUNDRY_API_KEY`, `ANTHROPIC_FOUNDRY_RESOURCE` **or** `ANTHROPIC_FOUNDRY_BASE_URL` (mutually exclusive).
  Support needs both `request-id` and `apim-request-id`. Ruby SDK lacks Foundry.
- `ant` CLI: **no** Bedrock, **no** Google Cloud (Google managed); works with Foundry and Claude Platform on AWS via
  `--base-url` + key, and with Google Cloud (Anthropic managed) via `--google-cloud-{project,workspace-id,location,base-url}`
  or the `ANTHROPIC_GOOGLE_CLOUD_*` env (ADC only; no API key/profile/WIF variables may be set).

---

## 6. Official SDKs

| Language | Package | Min runtime | Notes |
|---|---|---|---|
| **Python** | `pip install anthropic` (extras `[bedrock]`, `[vertex]`, `[aws]`, `[google_cloud]`, `[aiohttp]`) | **Python 3.10+** | sync + async, Pydantic responses, TypedDict params |
| TypeScript | `@anthropic-ai/sdk` (+ `@anthropic-ai/bedrock-sdk`, `vertex-sdk`, `foundry-sdk`, `aws-sdk`, `google-cloud-sdk`) | Node 20 LTS+, Bun 1.0+, Deno, browsers | MCP helpers, tool helpers |
| Go | `github.com/anthropics/anthropic-sdk-go/v2` (v1 path without `/v2`) | Go 1.25+ for v2 (v1: 1.24+) | one error type `*anthropic.Error` |
| Java | `com.anthropic:anthropic-java` (+ `-bedrock`, `-vertex`, `-foundry`, `-google-cloud`), v3 (3.3.0 in docs) | Java 8+ | builders, `CompletableFuture` |
| C# | `Anthropic` NuGet (+ `Anthropic.Bedrock` / `.Vertex` / `.Foundry`) | .NET Standard 2.0+ | `IChatClient` integration |
| PHP | `anthropic-ai/sdk` + `guzzlehttp/guzzle:^7` | PHP 8.1+ | named params, value objects |
| Ruby | `anthropic` gem | Ruby 3.2+ | Sorbet types; request-id via middleware |
| Swift (library) | Claude for Foundation Models | iOS/macOS/visionOS/watchOS 27 beta, Xcode 27 | Apple `LanguageModelSession`; auth `.appAttest` (1st-party API only, physical device), `.proxied`, `.apiKey` (dev) |

All SDKs: retry **2×** with short exponential backoff on connection errors, 408, 409, 429, ≥500 (and timeouts),
honouring `retry-after`; typed errors; auto-pagination; `beta` namespace that auto-adds endpoint beta headers.

**API version per SDK major.** Each SDK major sends one `anthropic-version` and a new major ships with each new API
version. The majors released 2026-10-21 send **`2026-10-21`**: Python 2.0.0, TypeScript 1.0.0 (the platform packages
`@anthropic-ai/{bedrock,vertex,foundry,aws,google-cloud}-sdk` must move to their 1.x together, or npm installs a second
old core), C# 13.0.0, Go 2.0.0, Java 3.0.0, PHP 1.0.0 (`composer require "anthropic-ai/sdk"`; `composer update` alone stays
inside the current version constraint), Ruby 2.0.0, `ant` CLI 2.0.0 (`go install 'github.com/anthropics/anthropic-cli/v2/cmd/ant@latest'`; the old path
silently keeps installing v1). Earlier majors keep sending `2023-06-01`, which still works. From these versions the
SDKs and CLI are licensed **Apache-2.0** (earlier: MIT). On Bedrock, `2026-10-21` exists only for Claude 4.7+ — calls to
older Bedrock models must stay on the old SDK major (or old header).

**What API version `2026-10-21` changes** (Messages, token counting and every request of a batch created with it):
`temperature`/`top_p`/`top_k` → 400 even at their defaults (no replacement; a lowered temperature on models that
honoured it, e.g. Sonnet 4.6 / Haiku 4.5, just stops applying); a `document` block placed directly in an `assistant`
message → 400 (documents nested in e.g. a web fetch result are fine); a `text` block with a non-empty `citations` array
in a `user` message (also inside `search_result`) → 400 (citations on assistant turns and `citations: {enabled: true}`
configs are fine). Admin / Enterprise-Analytics responses drop renamed fields (see admin-and-compliance.md §1).

---

## 7. Python SDK specifics (v1.x, v2.x)

### v2.0 (released 2026-10-21) breaking changes
- Sends API version **`2026-10-21`** by default (all of the request rules above apply). Overriding with
  `default_headers={"anthropic-version": "2023-06-01"}` (or per request via `extra_headers`) is possible, but the docs
  warn that overriding default headers can leave the SDK's types out of step — test it.
- `MessageParam` is now a **union** of `UserMessageParam` / `AssistantMessageParam` / `SystemMessageParam` (same for
  `BetaMessageParam`). Dict literals such as `{"role": "user", "content": "…"}` need no change; calling
  `MessageParam(role=…, content=…)` or subclassing it raises `TypeError`. Type-checker only: a dict whose `role` is a
  variable spanning roles matches no member — build one dict per role; `clear_at`/`output_config` exist only on the
  beta system type, whose `content` is optional (use `.get("content")`). Wire format unchanged.
- `client.models.list()/retrieve()` no longer take `betas` (`TypeError`) → use `client.beta.models.*`.
- The API key goes out as **`Authorization: Bearer <key>`** instead of `X-Api-Key` (for `Anthropic`, `AsyncAnthropic`,
  `AnthropicAWS`; `AnthropicFoundry` still uses `x-api-key`). Proxies, gateways, log filters or test stubs that read
  `X-Api-Key` must change (the API accepts both); to keep `X-Api-Key`, pass an `httpx2` `auth=` hook through
  `DefaultHttpxClient`. `extra_headers={"X-Api-Key": other}` no longer replaces the key (both are sent) — use
  `extra_headers={"Authorization": f"Bearer {other}"}`; to strip the key use `{"Authorization": omit}`.
- **One credential per client:** passing two of `api_key` / `auth_token` / `credentials` / `config` / `profile` →
  `ValueError` (also in `copy()` / `with_options()`, which now *replace* the credential). With none passed, the first
  set of `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_PROFILE`, the WIF variables, the active on-disk profile
  is used (warning if both of the first two are set).
- Recent SDK additions (not in our 0.97.0): `user_profile_id=` request option (sends `anthropic-user-profile-id`) and
  `client.user_profiles.*` (10-20), `AnthropicGoogleCloud` (beta, 10-22) for Google Cloud (Anthropic managed).
- License Apache-2.0. Full list: docs page "Migrating to API version 2026-10-21" + GitHub `MIGRATION.md`.

### v1.0 (released 2026-08-20) breaking changes
- HTTP layer moved **`httpx` → `httpx2`** (API-compatible fork). Custom `http_client`, `Timeout`, transports must be
  `httpx2` objects; passing a plain `httpx` client → `TypeError`. Use `DefaultHttpxClient` / `DefaultAsyncHttpxClient`
  (keeps SDK defaults for timeouts & connection limits).
- Tools that patch `httpx` (OpenTelemetry `HTTPXClientInstrumentor`, Sentry httpx integration, `respx`, `pytest-httpx`)
  **don't see SDK traffic** unless you call `httpx2.alias_httpx()` once at startup **before anything imports `httpx`**.
- Requires **Python ≥ 3.10**.
- **Removed:** legacy Text Completions API; **`temperature`, `top_p`, `top_k` on Messages methods** (passing them →
  `TypeError`; the API itself 400s non-default values on Claude 4.7+); tool runner's client-side `compaction_control`;
  `output_format=` on `client.beta.messages.create()` / `count_tokens()` (use `output_config={"format": ...}`;
  `parse(output_format=Model)` / `stream()` helpers unchanged).
- Async `.with_raw_response` results now need `await response.parse()`.
- `AnthropicBedrock` errors if no AWS region instead of defaulting to `us-east-1`.
- Later minors: 1.2.0 — `client.beta.files` / `beta.skills` stop sending their beta headers (GA shapes); 1.10.0 — Admin
  API under `client.organization`.
- Full list: GitHub `anthropic-sdk-python/MIGRATION.md`.

### Client config
```python
import httpx2
from anthropic import Anthropic, AsyncAnthropic, DefaultHttpxClient, DefaultAioHttpClient

client = Anthropic(                       # reads ANTHROPIC_API_KEY, ANTHROPIC_BASE_URL
    max_retries=2,                        # default 2; 0 disables
    timeout=httpx2.Timeout(60.0, connect=5.0),  # default 600 s (10 min); float also OK
    default_headers={"anthropic-workspace-id": "wrkspc_..."},  # only for multi-workspace keys
    http_client=DefaultHttpxClient(proxy="http://..."),
    middleware=[my_middleware],
)
client.with_options(timeout=20, max_retries=5).messages.create(...)   # per-request override

async with AsyncAnthropic(http_client=DefaultAioHttpClient()) as aclient:   # pip install "anthropic[aiohttp]"
    ...
```
- **Timeouts:** default **10 min**; on timeout raises `APITimeoutError` and the request **is retried (2×)** — so worst
  case ≈ 3× timeout. Non-streaming requests whose expected duration > ~10 min raise `ValueError` up front unless
  `stream=True` or an explicit `timeout` is set. SDK sets TCP keep-alive (overridable via custom `http_client`).
- **Errors:** `APIConnectionError` (cause in `e.__cause__`), `APITimeoutError`, `APIStatusError` subclasses:
  400 `BadRequestError`, 401 `AuthenticationError`, 403 `PermissionDeniedError`, 404 `NotFoundError`, 409
  `ConflictError`, 422 `UnprocessableEntityError`, 429 `RateLimitError`, ≥500 `InternalServerError` (covers 500, 504 and 529 —
  branch on `e.status_code`). Use `e.status_code`, `e.response`, `e.body`.
- **Request id:** `message._request_id` (public despite underscore). Raw headers:
  `r = client.messages.with_raw_response.create(...); r.headers["anthropic-ratelimit-tokens-remaining"]; msg = r.parse()`.
  `.with_streaming_response` streams the raw body (context manager required).
- **Streaming:** `client.messages.create(..., stream=True)` = raw events, low memory; `client.messages.stream(...)` =
  helper with `text_stream`, `get_final_message()`.
- **Other:** `count_tokens()`, `messages.batches.create/results/list`, `files.upload(file=Path|tuple|BinaryIO)`,
  `@beta_tool` + `client.beta.messages.tool_runner(...)`, `.to_json()` / `.to_dict()`, `model_fields_set` to tell null
  from missing, `response.model_extra` for undocumented fields, `extra_body` / `extra_headers` / `extra_query` (override
  documented params — trusted input only), `client.post("/path", cast_to=httpx2.Response, body=...)`.
- **Logging:** `ANTHROPIC_LOG=debug|info` (stdlib `logging`).
- **Resources:** connections closed on GC; prefer `with Anthropic() as client:` or `client.close()` for short-lived
  clients — in Django create **one module-level client** and reuse it (connection pooling).
- SemVer-ish: some type-only/internal breaking changes may land in minors → pin a range and check
  `anthropic.__version__`.

### Middleware
`Anthropic(middleware=[fn, ...])`, `fn(request: APIRequest, call_next: CallNext) -> APIResponse`. Order: first listed
runs first on the way out, last on the way back; client-level before per-request. Custom HTTP client runs after all
middleware. Uses: logging, custom retries, request annotation (e.g. cost metering), refusal fallback.
Built-in: `BetaRefusalFallbackMiddleware([{"model": "claude-opus-4-8"}])` + `BetaFallbackState()` — retries
`stop_reason: "refusal"` on a fallback model through `client.beta.messages` (also splices streams) and sends the
fallback-credit beta header automatically. Not in `ant`.

---

## 8. `ant` CLI

- Install: `brew install anthropics/tap/ant`, release tarball (current 1.42.0), or `go install
  github.com/anthropics/anthropic-cli/cmd/ant@latest` (Go 1.25+).
- Auth: `ant auth login` (browser OAuth to Console, workspace-scoped token; `--no-browser`, `--workspace-id`,
  `--profile`, `--scope org:admin` for Admin API), or `ANTHROPIC_API_KEY` (overrides all profiles!), or WIF for CI.
  `ant auth status`, `ant auth print-credentials --access-token` (use as `Authorization: Bearer` with curl),
  `ant profile list|activate|set`.
- Shape: `ant <resource>[:<sub>] <action> [flags]`, e.g. `ant messages create --model ... --max-tokens ... --message
  '{role: user, content: "Hi"}'`; beta resources under `beta:` auto-send their header; `--beta x,y` for others.
- Flags: `--format auto|json|jsonl|yaml|pretty|raw|explore`, `--transform <GJSON>`, `-r/--raw-output`, `--debug`
  (prints full HTTP incl. `request-id`, keys redacted), `--base-url`, `--workspace-id`, `--format-error`,
  `--transform-error`. Bodies via flags, stdin YAML/JSON, `@./file` inlining (auto base64 for binary).
- `ant apply` (≥1.30.0): Managed Agents resources (agents, environments, skills, memory stores, deployments, vaults) as
  files + `claude-lock.json`; flags `--dry-run`, `--yes`, `--force`, `--prune`, `--upgrade`, `--lock-file`.
- `ant beta:sessions connect <id>` (≥1.32.0) to follow/steer a Managed Agents session.
- Useful for us mostly for ad-hoc debugging (`ant --debug messages create ...`, `ant models list`).

---

## 9. OpenAI SDK compatibility layer

`OpenAI(api_key=ANTHROPIC_API_KEY, base_url="https://api.anthropic.com/v1/")` → `POST /v1/chat/completions`.
Officially **for testing/comparison, not production**. Same rate limits as `/v1/messages`.

Limitations:
- **No prompt caching**, no PDFs/citations, thinking content not returned (enable via `extra_body={"thinking": ...}`).
- `strict` on functions **ignored** → schema not guaranteed; `response_format` **ignored** (no JSON mode) → use native
  structured outputs.
- System/developer messages anywhere are **hoisted and concatenated** (`\n`) into top-level `system`.
- Audio input stripped; `n` must be 1; ignored: `logprobs`, `metadata`, `prediction`, penalties, `seed`,
  `service_tier`, `logit_bias`, `store`, `user`, `modalities`, `top_logprobs`, **`reasoning_effort`**.
- `temperature` 0–1 (capped); on Claude 4.7+ any value < 1 → 400; `top_p` other than default → 400; both together → 400.
- `tool_choice: "required"`/named → error on Opus 5.5, Sonnet 5.5, Fable 5.1, Mythos 5.1.
- Response: `choices` length 1; `usage.*_details`, `system_fingerprint`, `logprobs` always empty.
- Headers: `x-ratelimit-{limit,remaining,reset}-{requests,tokens}`, `retry-after`, `request-id`; error messages differ
  from OpenAI's — log only. Not available on Claude Platform on AWS; no OTel API span.

---

## 10. API keys

- Console → `platform.claude.com/settings/keys`. Key shown **once** (`sk-ant-api03-...`). Choose expiration at creation.
- Types: **personal key** (acts as you; dies when you leave the org), **service account key** (for workloads — use for
  prod), legacy **workspace key** (ownerless, survives creator leaving — discouraged).
- Multi-workspace keys (personal/service account) require `anthropic-workspace-id` on every request.
- For CI/servers Anthropic recommends **Workload Identity Federation** (short-lived tokens via `POST /v1/oauth/token`).
- Admin API can list/retrieve keys but cannot recover a lost key or mint an inference key.

---

## UzExam notes

- **Stay on the 1st-party Claude API.** Our stack needs **structured outputs** (`output_config.format`),
  **Batches** (regen pipeline, −50 %), **web_search + web_fetch 20260209**, prompt caching, and fast access to
  `claude-sonnet-5-5`. Bedrock Mantle lacks batches and web search/fetch (structured outputs: listed as supported only
  since the 10-29 docs); Google Cloud (Google managed) lacks batches and web fetch; Foundry lacks batches. Claude Platform on AWS has parity but adds AWS Marketplace billing and AWS-only keys
  — no benefit for a Contabo (Germany) server. The new Claude Models on Google Cloud (Anthropic managed) route has
  feature parity too, but bills through Google Cloud Marketplace (per our GCP account, Google for Startups credits
  cover only Google's own models, so they would not pay for it) and needs a separate Anthropic org.
- Multi-provider fallback is already ours (OpenAI/Gemini/xAI/DeepSeek); a second Claude platform is only worth it as a
  capacity failover, and then Google `region="global"` (no +10 %) is the most compatible for mentor chat (caching,
  structured outputs, web search) — but costs would bypass Anthropic tier/spend-cap accounting, so `meter_call` must
  record the platform.
- **Current pin `anthropic==0.97.0` (checked 2026-10-29):** pre-1.0, sends `2023-06-01`, so the 2026-10-21 release
  changed nothing for us. Keep it pinned until a migration is planned. A jump to 2.x = the v1.x checklist below
  **plus**: no `MessageParam(...)` constructor calls (dict literals are fine); `client.models.*(betas=…)` →
  `client.beta.models`; key now sent in `Authorization` (anything that reads `X-Api-Key` must change); exactly one
  credential per client; and the `2026-10-21` request rules (no `temperature`/`top_p`/`top_k` at all, no `document`
  blocks in assistant turns, no `citations` arrays on user-turn text). Calls that truly need a non-default
  `temperature` (e.g. a Haiku 4.5 classifier) can stay on `2023-06-01` via the header override — eval first whether
  default sampling is good enough.
- **Python SDK v1.x upgrade checklist** for `apps/content_import`, `apps/mentor`, `ai_ops`:
  1. Python 3.12 on server ✓ (≥3.10).
  2. Grep for `temperature=` / `top_p=` / `top_k=` passed to `messages.create` → **TypeError** in v1 (and 400 on
     4.7+/5.x models anyway); remove or only pass for Haiku 4.5 / Sonnet 4.6 via `extra_body` if really needed.
  3. Grep `output_format=` → move to `output_config={"format": {...}}`.
  4. Any custom `httpx.Client`/`httpx.Timeout` passed to the SDK → switch to `httpx2` / `DefaultHttpxClient`.
     Our own Django code keeps using `httpx` (project rule) — that is fine; only the SDK's client must be `httpx2`.
  5. Sentry/OTel httpx instrumentation won't see Claude calls unless `httpx2.alias_httpx()` runs first (in
     `manage.py`/`wsgi.py` before imports) — or rely on the SDK's own OTel spans.
  6. Async raw responses: `await r.parse()`.
- **Timeouts/retries vs gunicorn:** SDK default 600 s timeout × (1 + 2 retries) far exceeds gunicorn `--timeout 180`
  (inv. 12). Set an explicit client `timeout` (e.g. 60–120 s, `connect=5`) and `max_retries` ≤ 2 for request-path calls;
  mentor SSE streaming should use `messages.stream(...)`. Each SDK retry is a paid attempt → meter it (AI accounting
  rule: SDK internal retries must not be hidden) — easiest via a **middleware** that calls `meter_call` per HTTP
  attempt, or `max_retries=0` + our own retry loop.
- **Bot (aiohttp/asyncio):** if the aiogram bot ever calls Claude directly, `AsyncAnthropic(http_client=
  DefaultAioHttpClient())` with `anthropic[aiohttp]`; today it goes through the Django API (inv. 1), so not needed.
- **Key hygiene:** use a **service account key** with expiration for prod (stored via jk-panel credentials slot,
  inv. 116), not a personal key; personal keys die if the owner's Console membership changes.
- Uzbekistan and Germany are supported regions; nothing platform-specific is required for our users.

## Sources

- https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock
- https://platform.claude.com/docs/en/build-with-claude/claude-on-amazon-bedrock-legacy
- https://platform.claude.com/docs/en/build-with-claude/claude-models-on-google-cloud/overview
- https://platform.claude.com/docs/en/build-with-claude/claude-models-on-google-cloud/anthropic-managed
- https://platform.claude.com/docs/en/build-with-claude/claude-models-on-google-cloud/google-managed (replaces the
  removed `build-with-claude/claude-on-vertex-ai`)
- https://platform.claude.com/docs/en/api/migration-2026-10-21
- https://platform.claude.com/docs/en/api/versioning
- https://platform.claude.com/docs/en/build-with-claude/claude-in-microsoft-foundry
- https://platform.claude.com/docs/en/build-with-claude/claude-platform-on-aws
- https://platform.claude.com/docs/en/cli-sdks-libraries/overview
- https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/python
- https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/typescript
- https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/go
- https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/java
- https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/csharp
- https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/php
- https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/ruby
- https://platform.claude.com/docs/en/cli-sdks-libraries/libraries/openai-sdk
- https://platform.claude.com/docs/en/cli-sdks-libraries/libraries/apple-foundation-models
- https://platform.claude.com/docs/en/cli-sdks-libraries/middleware
- https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart
- https://platform.claude.com/docs/en/cli-sdks-libraries/cli/authentication
- https://platform.claude.com/docs/en/cli-sdks-libraries/cli/using
- https://platform.claude.com/docs/en/cli-sdks-libraries/cli/scripting
- https://platform.claude.com/docs/en/cli-sdks-libraries/cli/apply
- https://platform.claude.com/docs/en/cli-sdks-libraries/cli/sessions-connect
- https://platform.claude.com/docs/en/get-api-key
- https://platform.claude.com/docs/en/about-claude/pricing (cloud platform / CCU sections)
- https://platform.claude.com/docs/en/build-with-claude/prompt-caching (cache isolation)
- https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback (fallback middleware)
- https://platform.claude.com/docs/en/release-notes/overview (Python SDK v1.0 notes; 2026-10-21 SDK majors; 2026-10-22 Google Cloud launch)

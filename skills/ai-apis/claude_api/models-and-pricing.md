# Claude models, pricing, lifecycle and migrations

> As of 2026-11-17 (Fable 5.2 / Mythos 5.2 added; prices, lifecycle re-checked). Source: platform.claude.com/docs (EN).

Current lineup (Nov 2026): **Fable 5.2** (frontier, from 2026-11-09), **Opus 5.5** (recommended default — docs: start with
Opus 5.5, move to Fable 5.2 only when Opus 5.5 at higher effort still fails your evals), **Sonnet 5.5**, **Haiku 5.5**.
Mythos 5.x = same as Fable but only for verified orgs (Cyber Verification Program). Everything else is "legacy" or
deprecated/retired.

---

## 1. Model table

All current models: text + image input, text output, vision, multilingual, tool use. Max output = synchronous
Messages API limit. On the **Batch API**, Opus 5.5, Opus 5, Sonnet 5.5, Sonnet 5, Haiku 5.5, Opus 4.8, Opus 4.7,
Opus 4.6 and Sonnet 4.6 can emit up to **300k output tokens** with beta header `output-300k-2026-03-24` (Fable 5.x not in
that list).

| Model | Claude API ID (alias) | Released | Status | Context | Max out | Thinking | Default effort | Reliable / training cutoff | Retirement (Anthropic platforms) |
|---|---|---|---|---|---|---|---|---|---|
| **Fable 5.2** | `claude-fable-5-2` | 2026-11-09 | Active (latest) | 1M | 128K | Adaptive, always on | `high` | Jun 2026 / Jun 2026 | not sooner than 2027-11-09 |
| Mythos 5.2 | `claude-mythos-5-2` | 2026-11-09 | Active (verification) | 1M | 128K | Adaptive, always on | `high` | Jun 2026 / Jun 2026 | not sooner than 2027-11-09 |
| Fable 5.1 | `claude-fable-5-1` | 2026-09-01 | Active (legacy since 11-09) | 1M | 128K | Adaptive, always on | `high` | Jun 2026 / Jun 2026 | not sooner than 2027-09-01 |
| Mythos 5.1 | `claude-mythos-5-1` | 2026-09-01 | Active (verification) | 1M | 128K | Adaptive, always on | `high` | Jun 2026 / Jun 2026 | not sooner than 2027-09-01 |
| Opus 5.5 | `claude-opus-5-5` | 2026-09-22 | Active (latest) | 1M | 128K | Adaptive, always on | `medium` | Jun 2026 / Jun 2026 | not sooner than 2027-09-22 |
| Sonnet 5.5 | `claude-sonnet-5-5` | 2026-09-28 | Active (latest) | 1M | 128K | Adaptive (on by default) | `high` | Jun 2026 / Jun 2026 | not sooner than 2027-09-28 |
| Haiku 5.5 | `claude-haiku-5-5` | 2026-10-07 | Active (latest) | 1M | 128K | Adaptive (on by default) | `medium` | Jun 2026 / Jun 2026 | not sooner than 2027-10-07 |
| Fable 5 | `claude-fable-5` | 2026-06-09 | Legacy | 1M | 128K | Adaptive, always on | `high` | Jan 2026 / Jan 2026 | not sooner than 2027-06-09 |
| Mythos 5 | `claude-mythos-5` | 2026-06-09 | Active (verification) | 1M | 128K | Adaptive, always on | `high` | Jan 2026 | not sooner than 2027-06-09 |
| Opus 5 | `claude-opus-5` | 2026-07-24 | Legacy | 1M | 128K | Adaptive (on by default) | `high` | May 2026 / May 2026 | not sooner than 2027-07-24 |
| Sonnet 5 | `claude-sonnet-5` | 2026-06-30 | Legacy | 1M | 128K | Adaptive (on by default) | `high` | Jan 2026 / Jan 2026 | not sooner than 2027-06-30 |
| Opus 4.8 | `claude-opus-4-8` | 2026-05-28 | Legacy | 1M | 128K | Adaptive (off unless requested) | `high` | Jan 2026 | not sooner than 2027-05-28 |
| Opus 4.7 | `claude-opus-4-7` | 2026-04-16 | Legacy | 1M | 128K | Adaptive (off unless requested) | `high` | Jan 2026 | not sooner than 2027-04-16 |
| Sonnet 4.6 | `claude-sonnet-4-6` | 2026-02-17 | Legacy | 1M | 128K | Adaptive; extended deprecated | `high` | Aug 2025 / Jan 2026 | not sooner than 2027-02-17 |
| Opus 4.6 | `claude-opus-4-6` | 2026-02-05 | Legacy | 1M | 128K | Adaptive; extended deprecated | `high` | May 2025 / Aug 2025 | not sooner than 2027-02-05 |
| Opus 4.5 | `claude-opus-4-5-20251101` (`claude-opus-4-5`) | 2025-11-24 | Legacy | 200K | 64K | Extended (manual) | `high` | May 2025 / Aug 2025 | not sooner than 2026-11-24 |
| Haiku 4.5 | `claude-haiku-4-5-20251001` (`claude-haiku-4-5`) | 2025-10-15 | Legacy | 200K | 64K | Extended (manual) | not supported | Feb 2025 / Jul 2025 | **not sooner than 2026-10-15** |
| Sonnet 4.5 | `claude-sonnet-4-5-20250929` (`claude-sonnet-4-5`) | 2025-09-29 | **Deprecated** 2026-09-30 | 200K | 64K | Extended (manual) | not supported | Jan 2025 / Jul 2025 | **retires 2026-11-30** → `claude-sonnet-5-5` |

Comparative latency (current lineup): Fable 5.2 moderate · Opus 5.5 moderate · Sonnet 5.5 fast · Haiku 5.5 fastest.
1M tokens ≈ 555k words / 2.5M Unicode chars on the new tokenizer (≈750k words on pre-4.7 models); 200k ≈ 150k words.

### Platform IDs

| Model | Amazon Bedrock | Google Cloud (Google managed, ex-Vertex) | Microsoft Foundry / Claude Platform on AWS / Google Cloud (Anthropic managed) |
|---|---|---|---|
| Fable 5.2 / Mythos 5.2 | `global.anthropic.claude-fable-5-2` or `us.…` (inference profile, `bedrock-runtime` only) | same as Claude API | same as Claude API (Mythos 5.2 not on Platform on AWS); Foundry only on Anthropic-hosted deployments |
| Fable 5.1 / Opus 5.5 / Sonnet 5.5 / Haiku 5.5 | `anthropic.claude-<name>` e.g. `anthropic.claude-sonnet-5-5` | same as Claude API | same as Claude API (Mythos not on Platform on AWS) |
| Opus 5, Sonnet 5, Opus 4.8, Opus 4.7, Fable 5 | `anthropic.claude-opus-5`, `anthropic.claude-sonnet-5`, ... | same as API | same as API |
| Sonnet 4.6 | `anthropic.claude-sonnet-4-6` (InvokeModel) | `claude-sonnet-4-6` | `claude-sonnet-4-6` |
| Opus 4.6 | `anthropic.claude-opus-4-6-v1` (last ID with `-v1`) | `claude-opus-4-6` | `claude-opus-4-6` |
| Opus 4.5 | `anthropic.claude-opus-4-5-20251101-v1:0` | `claude-opus-4-5@20251101` | `claude-opus-4-5` |
| Haiku 4.5 | `anthropic.claude-haiku-4-5` (Messages); InvokeModel `anthropic.claude-haiku-4-5-20251001-v1:0` | `claude-haiku-4-5@20251001` | `claude-haiku-4-5` |
| Sonnet 4.5 | `anthropic.claude-sonnet-4-5-20250929-v1:0` | `claude-sonnet-4-5@20250929` | `claude-sonnet-4-5` |

- Bedrock "Messages-API endpoint" IDs exist for Opus 4.7+ and Haiku 4.5; others only through InvokeModel.
- Bedrock and Google Cloud (Google managed) set **their own** lifecycle dates; Foundry, Claude Platform on AWS and
  Claude Models on Google Cloud (Anthropic managed, since 2026-10-22) follow Anthropic's. The Anthropic-managed Google
  route takes the plain Claude API IDs (incl. dated ones such as `claude-haiku-4-5-20251001`).
- Bedrock: global vs regional endpoints (Sonnet 4.5+). Google Cloud: global / multi-region / regional (regional only
  Sonnet 4.6 and earlier). **Regional/multi-region = +10%** over global (from Claude 4.5 generation on).

---

## 2. Model IDs and versioning rules

- **4.6 generation and later:** dateless `claude-{name}-{major}[-{minor}]` (major releases omit minor: `claude-opus-5`).
  The dateless ID **is the pinned snapshot**, not an evergreen pointer. Updated weights always ship under a new ID.
- **Before 4.6:** `claude-{name}-{major}-{minor}-{YYYYMMDD}`; the dateless form (`claude-haiku-4-5`) is a convenience
  **alias** to the latest dated snapshot of that minor version. Bedrock: `anthropic.<id>-v1:0`; Vertex: `<id>@YYYYMMDD`.
- Each ID (dated or dateless) has its own deprecation/retirement schedule.
- Weights are fixed per ID, but serving infra (router, safety classifiers, sampling) can change → small behavior
  drift on a stable ID is most likely an infra update.
- **Models API** (`GET /v1/models`): `max_input_tokens`, `max_tokens`, `capabilities`, `line` (e.g. `opus`; may be
  `null`; don't infer from ID). `capabilities.thinking.types.disabled.supported` tells whether
  `thinking:{type:"disabled"}` is accepted. `capabilities.server_tools.web_search/code_execution.supported` = accepts
  at least one version (web fetch not covered). Top-level `capabilities.code_execution` = programmatic tool calling
  (e.g. Haiku 4.5: server code exec true, programmatic false).

---

## 3. Prices (USD per million tokens, Claude API first-party)

| Model | Base input | 5m cache write (1.25x) | 1h cache write (2x) | Cache read / refresh | Output | Batch in / out (−50%) |
|---|---|---|---|---|---|---|
| **Fable 5.2 / Mythos 5.2** (11-09) | **$8** | $10 | $16 | **$0.20 (0.025x)** | **$40** | $4 / $20 |
| Fable 5.1 / Mythos 5.1 | $10 | $12.50 | $20 | **$0.25 (0.025x)** | $50 | $5 / $25 |
| Fable 5 / Mythos 5 | $10 | $12.50 | $20 | $1 (0.1x) | $50 | $5 / $25 |
| **Opus 5.5** | **$4** | $5 | $8 | **$0.20 (0.05x)** | **$20** | $2 / $10 |
| Opus 5, 4.8, 4.7, 4.6, 4.5 | $5 | $6.25 | $10 | $0.50 | $25 | $2.50 / $12.50 |
| Opus 4.1 / Opus 4 (retired on API) | $15 | $18.75 | $30 | $1.50 | $75 | $7.50 / $37.50 |
| **Sonnet 5.5** | **$2** | $2.50 | $4 | **$0.10 (0.05x)** | **$10** | $1 / $5 |
| Sonnet 5 | $2 | $2.50 | $4 | $0.20 | $10 | $1 / $5 |
| Sonnet 4.6, 4.5 (Sonnet 4 retired) | $3 | $3.75 | $6 | $0.30 | $15 | $1.50 / $7.50 |
| **Haiku 5.5, prompt ≤ 100k** | **$0.10** | $0.125 | $0.20 | $0.01 | **$0.50** | $0.05 / $0.25 |
| **Haiku 5.5, prompt > 100k** | $0.50 | $0.625 | $1 | $0.05 | $2.50 | $0.25 / $1.25 |
| Haiku 4.5 | $1 | $1.25 | $2 | $0.10 | $5 | $0.50 / $2.50 |
| Haiku 3.5 (retired on API) | $0.80 | $1 | $1.60 | $0.08 | $4 | $0.40 / $2 |

- **Cache-read multiplier:** 0.1x standard; **0.05x on Opus 5.5 and Sonnet 5.5; 0.025x on Fable 5.2 / Mythos 5.2 / Fable 5.1 / Mythos 5.1.**
  Fable 5.2 and Opus 5.5 therefore have the same cache-read price ($0.20).
  Break-even: 5m cache pays off after 1 read, 1h cache after 2 reads (at 0.1x).
- Sonnet 5's $2/$10 "intro price" became permanent; the planned Sept 1 2026 rise to $3/$15 was cancelled.
- No price changes for existing models between 2026-10-29 and 2026-11-17 (pricing page re-checked).
- Output is 5× input on Haiku 5.5, Sonnet 5.5, Opus 5.5, Fable 5.1/5.2. Thinking tokens bill as output even when the
  thinking text is omitted.
- **Discounts stack:** cache multipliers × batch 50% × data-residency 1.1x × fast mode all multiply together.
- New accounts get small free credits; Max/Team subscribers get monthly API credits ($100 Max 5x, $200 Max 20x,
  Team $20/Standard seat, $100/Premium seat, pooled cap $500; Claude API/Console only, no rollover).

### Long context
- Claude 4.6+ models (except Haiku 5.5): full 1M window at standard per-token price (900k-token request billed at
  same rate as a 9k one); caching/batch discounts apply normally. No context-window beta header needed.
- **Haiku 5.5:** prompt length > 100,000 tokens → the whole request (input, cache reads/writes **and output**) is billed
  at the higher tier (5×). Prompt length counts cache reads + writes. Each request priced independently. Docs advise
  compacting long Haiku 5.5 sessions before they cross 100k.
- Haiku 4.5 / Sonnet 4.5 / Opus 4.5: 200k window.

### Data residency (`inference_geo`)
- Claude 4.6+ only. `inference_geo: "us"` → **1.1x on every token category** (input, output, cache writes, cache
  reads; on Haiku 5.5 also the >100k tier). `"global"` (default) = standard price.
- Applies on Claude API, Claude Platform on AWS and Google Cloud (Anthropic managed); Foundry "US Data Zone Standard" =
  same 1.1x. Bedrock / Google Cloud (Google managed) have their own regional pricing. Sending `inference_geo` to pre-4.6
  models → **400**.

### Fast mode (`speed: "fast"`)
| Model | Input | Output | Notes |
|---|---|---|---|
| Fable 5.2 / Mythos 5.2 | $16 | $80 | from 11-09, no beta header; Fable 5.2 also on Google Cloud (both kinds; Google sets its own price there) and Foundry Anthropic-hosted (own deployment ID `claude-fable-5-2-fast`, no `speed`) |
| Opus 5.5 | $8 | $40 | GA, no beta header; Claude API, Google Cloud (Anthropic managed, from 10-22) and Foundry (Azure-hosted) only |
| Opus 5 / Opus 4.8 | $10 | $50 | research preview on Opus 5; **Opus 4.8 fast mode deprecated 10-30, removed 2026-11-30** (then `speed:"fast"` on `claude-opus-4-8` errors) |
- Up to ~2.5x output speed. Price applies across the full context. Stacks with caching and residency multipliers.
  **Not** available on Batch, Bedrock, Google Cloud (Google managed), Claude Platform on AWS. Opus 4.7 rejects `speed:"fast"`.

### Tool-use token overheads (added input tokens)
Auto-injected tool-use system prompt, when ≥1 tool is supplied:

| Model | `tool_choice` auto / none | any / tool |
|---|---|---|
| Opus 5.5, Sonnet 5.5 | 286 | n/a (forced tool use rejected) |
| Opus 5, Haiku 5.5 | 286 | 406 |
| Opus 4.8 | 290 | 410 |
| Opus 4.7 | 675 | 804 |
| Opus 4.6, Sonnet 4.6 | 497 | 589 |
| Opus 4.5, Sonnet 4.5, Haiku 4.5 | 496 | 588 |
| Sonnet 5 | 354 | 474 |
| Opus 4.1/4, Sonnet 4 | 313 | 315 |
| Haiku 3.5 | 264 | 355 |

Plus the tokens of the `tools` definitions, `tool_use` and `tool_result` blocks. Specific tools:
- **bash:** +325 (Claude 4.7+), +244 (4.6 and earlier). **text_editor_20250728:** +974 (4.7+), +745 (≤4.6).
- **computer_toolset_20260801:** ≈4,500 incl. tool-use prompt (≈4,590 Sonnet 5; disabling `zoom` saves ≈410).
  Older `computer_20251124/20250124`: 466–499 system + ≈735 per definition. **browser_toolset_20260801:** ≈6,600
  (+≈880 with all four optional members). Screenshots billed as image input.

### Server tools
| Tool | Price |
|---|---|
| Web search | **$10 per 1,000 searches** + tokens of results (results stay in context on later turns as input). Errors not billed. Usage: `usage.server_tool_use.web_search_requests` |
| Web fetch | **No extra charge**, only tokens. Cap with `max_content_tokens` (≈2.5k tok per 10 kB page, ≈25k per 100 kB, ≈125k per 500 kB PDF) |
| Code execution | **Free** when the request also includes `web_search_20260209`+ or `web_fetch_20260209`+. Otherwise billed by container time: min 5 min, **1,550 free hours/org/month**, then **$0.05 per container-hour**; files attached ⇒ billed even if tool not called. `server_tool_use.code_execution_requests` |

### Claude Managed Agents
- Tokens at normal model prices (cache multipliers apply; web search $10/1k; fast mode if `model.speed:"fast"`;
  1.1x if `model.inference_geo:"us"`). **No Batch discount**, not on Bedrock/Vertex.
- **Session runtime $0.08 per session-hour**, metered to the ms only while status is `running` (not `idle`,
  `rescheduling`, `terminated`). Replaces code-execution container-hour billing.
- Example: 1 h Opus 5.5 session, 50k in / 15k out = $0.20 + $0.30 + $0.08 = $0.58; with 40k of the input as cache
  reads = $0.428.
- Session budgets (`stop_reason: budget_reached`) + workspace spend limits are the hard spend caps.

### Marketplace billing
Claude Platform on AWS, Foundry and Claude Models on Google Cloud (Anthropic managed; Google Cloud Marketplace, counts
toward a GCP spend commitment like other Marketplace purchases) bill in **CCUs** ($0.01 each, 100 CCU = $1) at standard
rates, hourly metering, postpaid; discounts reduce CCU count. Prices themselves are unchanged 2026-10-18 → 10-29.

---

## 4. Tokenizer change (Claude 4.7 and later)

- Opus 4.7+, Opus 4.8/5/5.5, Sonnet 5/5.5, Haiku 5.5, Fable/Mythos 5.x, Mythos Preview use a newer tokenizer:
  **≈30% more tokens for the same text** (Opus guide: 1.0–1.35x, content-dependent).
- Sonnet 4.6, Sonnet 4.5, Haiku 4.5 and older use the old tokenizer. Sonnet 5.5 = same tokenizer as Sonnet 5.
- Consequences: recount with token counting using the target model ID; revisit `max_tokens`, compaction triggers,
  client-side token estimates, cost models. Compare models on **cost per completed task**, not per token.
- Images: Opus 4.7+, Sonnet 5.5, Haiku 5.5 use high-res tier (2,576 px long edge, up to 4,784 visual tokens/image vs
  1,568/1,568 on Sonnet 4.6/Haiku 4.5). A 2000×1500 image ≈ 2.5× tokens; up to ≈3× for full-res. Coordinates 1:1 with
  pixels on 4.7+.

---

## 5. Lifecycle and deprecations

States: **Active → Legacy** (no more updates) **→ Deprecated** (replacement + retirement date assigned) **→ Retired**
(requests fail). ≥ **60 days' notice** before retirement for public models. Retirement dates in the model table are
"not sooner than" commitments for Anthropic platforms. Audit: Console → Usage → Export CSV (per API key + model).

| Model ID | State | Deprecated | Retirement | Replacement |
|---|---|---|---|---|
| `claude-sonnet-4-5-20250929` | Deprecated | 2026-09-30 | **2026-11-30** | `claude-sonnet-5-5` |
| Fast mode on `claude-opus-4-8` (feature, not model) | Deprecated | 2026-10-30 | **2026-11-30** | fast mode on `claude-opus-5-5` |
| `claude-mythos-preview` | Deprecated | 2026-06-09 | TBA | — |
| `claude-opus-4-1-20250805` | Retired | 2026-06-05 | 2026-08-05 | `claude-opus-4-8` |
| `claude-opus-4-20250514`, `claude-sonnet-4-20250514` | Retired | 2026-04-14 | 2026-06-15 | Opus 4.8 / Sonnet 5.5 |
| `claude-3-haiku-20240307` | Retired | 2026-02-19 | 2026-04-20 | Haiku 4.5 |
| `claude-3-5-haiku-20241022`, `claude-3-7-sonnet-20250219` | Retired | 2025-12 / 2025-10 | 2026-02-19 | Haiku 4.5 / Sonnet 5.5 |
| Claude 3 Opus, 3.5 Sonnet, 2.x, 1.x, Instant | Retired | — | 2024–2026 | — |

Retired-on-API models may still exist on Bedrock/Vertex (Opus 4.1, Sonnet 4: Bedrock+Vertex; Opus 4, Haiku 3.5: Vertex).
Status re-checked **2026-11-17**: no new model deprecations or retirements since 10-18 (only Opus 4.8 *fast mode* was
deprecated, 10-30); new rows `claude-fable-5-2` / `claude-mythos-5-2` (not sooner than 2027-11-09); Fable 5.1 and
Haiku 4.5 pages now say "Active (legacy)". Earlier note (10-29): `claude-haiku-4-5-20251001` is still
Active although its "not sooner than 2026-10-15" date has passed; `claude-opus-4-5-20251101` is the next model whose
earliest date arrives (2026-11-24). The dates apply to all Anthropic-operated platforms (Claude API, Claude Platform on
AWS, Google Cloud (Anthropic managed), Foundry).

### Parameter deprecations
| Parameter | Status | Behavior |
|---|---|---|
| `temperature`, `top_p`, `top_k` | **Removed in API version `2026-10-21`** (every model); under `2023-06-01` deprecated on Claude 4.7+ and Mythos Preview | `2026-10-21`: any value, even the default → **400**; there is no substitute setting (a lowered temperature on e.g. Sonnet 4.6 / Haiku 4.5 simply stops applying, or keep that call on `2023-06-01`). `2023-06-01`: non-default value → **400** on 4.7+. **Python SDK v1.0+ removed them: passing raises `TypeError`.** Haiku 5.5 detail: `temperature` only `1`, `top_p` only `0.99`; any `top_k`, `top_p:1`, or both temperature+top_p → 400. Use prompting. |
| `thinking: {type:"enabled", budget_tokens}` | Deprecated on Opus 4.6 / Sonnet 4.6; rejected (400) on 4.7+ | Use `{type:"adaptive"}` + `output_config.effort` |
| Assistant prefill | Rejected on Opus 4.6+, Sonnet 4.6+, Haiku 5.5 | End `messages` with a user turn; use structured outputs |
| `output_format` | Deprecated | Needs `structured-outputs-2025-11-13` beta or 400; use `output_config.format` |
| Beta headers `effort-2025-11-24`, `interleaved-thinking-2025-05-14`, `fine-grained-tool-streaming-2025-05-14`, `token-efficient-tools-2025-02-19`, `output-128k-2025-02-19`, context-window betas | Obsolete | Remove; fine-grained streaming → per-tool `eager_input_streaming: true` (header + a toolset entry → 400) |

---

## 6. Choosing a model

- Docs default: **start with Opus 5.5** (at default `medium`) for most work; Fable 5.2 only for demanding
  reasoning/long-horizon agents or when Opus 5.5 at higher effort falls short (Fable 5.2 = 2× Opus 5.5 per token, same
  $0.20 cache read; default effort `high` vs `medium`, so effectively more).
- Sonnet 5.5 = everyday coding/agents/content/data; Haiku 5.5 = high-volume, latency-sensitive, checkable output
  (classification, extraction, routing, sub-agents).
- **Tune effort before switching models.** Effort levels: `low`, `medium`, `high`, `xhigh`, `max`, set in
  `output_config.effort`. On Opus 4.7/4.8 `xhigh` is best for coding/agentic.
- Efficiency-first (start Haiku 5.5, upgrade on gaps) vs capability-first (start Opus 5.5, then lower effort or downgrade).
- Anthropic-internal measurements (directional): SWE-bench Pro subset — Sonnet 5.5 `high` 87.6% at $0.11/solved task;
  Opus 5.5 `low` 87.4% $0.12; Opus 5.5 `medium` 92.8% $0.22; Fable 5.1 92.3% $1.19. Sonnet 5→5.5: ~10 pts better,
  87% cheaper per solved task. Opus 5→5.5: same score, 78% cheaper. Haiku 4.5→5.5 (Managed Agents set): 62%→93% pass,
  ~84% cheaper per passed attempt. Haiku 5.5 GPQA 85% vs 91% Opus/Sonnet 5.5 at ~1/10 of Sonnet 5.5's cost.
- Other levers: caching first (typical agent loops read 84% of input from cache), Batch for anything nobody waits on,
  prompt audit after each model change (`/claude-api prompt-audit`), run `low` + re-run failures at `high`
  (~40% cheaper, same pass rate), `max_tokens` 64k for agentic work, ask for shorter answers.
- Multi-model: advisor (cheap executor escalates to frontier advisor) or orchestrator (frontier delegates bulk to
  cheaper workers). Advisor pairings are model-restricted (see Sonnet 5.5 below).
- Cache gotchas: byte-exact prefix (tools → system → messages); changing `effort`, thinking config, system, tools, or
  the **output format** invalidates it. Broken turn on 100k prefix costs 25× the read on Opus/Sonnet 5.5, 50× on Fable
  5.1, 12.5× elsewhere. Keep-alive: resend previous request with `max_tokens: 0` (no stream, same headers) every
  <4 min; not allowed with structured outputs, forced tool choice, `thinking.type:"enabled"`, or `compaction`.
- **Minimum cacheable prompt:** 512 tokens on Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.x (incl. 5.2); 1,024 on Sonnet 5,
  Sonnet 4.6, Sonnet 4.5, Opus 4.8; **4,096 on Haiku 4.5**.
- **Priority Tier is not supported** on Opus 5.5 or Haiku 5.5 (nor Fable 5.1/Mythos 5.1).

---

## 7. Breaking changes per migration

### Thinking behavior by model (quick reference)
| Model | No `thinking` field ⇒ | Accepted `thinking.type` | Default `display` | Forced `tool_choice` (`any`/`tool`) |
|---|---|---|---|---|
| Fable 5.2, Fable 5.1, Opus 5.5 | adaptive (always on) | `adaptive` only | `omitted` | **400** |
| Sonnet 5.5 | adaptive | `adaptive`, `between_tools` | `omitted` | **400** |
| Haiku 5.5 | adaptive | `adaptive`, `disabled` (effort ≤ `high`) | `omitted` | accepted, but skips thinking |
| Opus 5 | adaptive | `adaptive`, `disabled` (effort ≤ `high`) | `omitted` | accepted |
| Sonnet 5 | adaptive | `adaptive`, `disabled` (any effort) | `omitted` | accepted |
| Opus 4.7 / 4.8 | no thinking | `adaptive`, `disabled` | `omitted` | accepted |
| Sonnet 4.6 / Opus 4.6 | no thinking | `adaptive`, `disabled`, `enabled` (deprecated) | `summarized` | accepted (not with `enabled`) |
| Sonnet 4.5, Haiku 4.5, Opus 4.5 | no thinking | `disabled`, `enabled` | `summarized` | accepted (not with `enabled`) |

Error texts: `tool_choice: type "tool" and "any" are not supported for this model.`;
`"thinking.type.disabled" is not supported for this model. Use "thinking.type.adaptive" and "output_config.effort"...`.

### Sonnet 5 → Sonnet 5.5 (5 breaking + 1 shape change)
1. **`thinking:{type:"disabled"}` → 400**; send `thinking:{type:"between_tools"}` (lowest setting, no up-front
   thinking; no beta). Only at `low`/`medium`/`high` (400 at `xhigh`/`max`); takes no other fields (`display`,
   `budget_tokens`, `block_binding` → 400); per-message effort change with it → 400. Without tools the response is
   text only. Server-side fallback to Sonnet 5 runs it as `disabled`.
2. **Forced tool use → 400** (also on token counting). Use `auto` + `strict: true` (≤20 strict tools,
   `additionalProperties:false` everywhere) or structured outputs, and say in the prompt when to call the tool.
3. **Thinking blocks bound to model + conversation + account.** Sonnet 5.5 reads blocks from Sonnet 5, Opus 4.8,
   Haiku 4.5 and earlier (+ Haiku 5.5 on API/Vertex), not Opus 5/5.5/Fable/Mythos. Only Opus 5.5 (API/Vertex) reads
   Sonnet 5.5 blocks. Unreadable blocks are silently dropped (not billed); with beta
   `thinking-binding-controls-2026-08-01` reported in `input_transformations`. Accounts created ≥ 2026-08-31 00:00 UTC:
   replaying a block after editing `system`/`tools`/earlier messages → 400 (opt into
   `thinking.block_binding.prefix_mismatch_behavior:"drop_block"`, adaptive only). Keep history append-only; use
   mid-conversation system messages.
4. `computer_20251124` rejected on API/Vertex → `computer_toolset_20260801` (Bedrock still takes `computer_20251124`).
5. Advisor tool: Sonnet 5.5 executor needs Opus 5/5.5, Sonnet 5.5, Fable 5/5.1, Mythos 5/5.1 as advisor
   (Opus 4.6–4.8, Sonnet 4.6/5, Haiku 5.5 → 400); advice returned encrypted (`advisor_redacted_result`).
6. Shape: text between tool calls (longer than a sentence or two) arrives as progress-update **`thinking` blocks**,
   empty at default `display:"omitted"`. Use `display:"updates"` (beta `thinking-display-updates-2026-08-18`) or
   `"summarized"`; with `between_tools` the text comes back anyway.
- Also: effort levels recalibrated (re-sweep; `high` default, `medium`/`low` for chat/latency-sensitive), cache min
  512 (was 1,024), more refusal categories in `stop_details` (`cyber`, `bio`, `frontier_llm`,
  `reasoning_extraction`, `general_harms`; HTTP 200 + `stop_reason:"refusal"`); `fallbacks:"default"` (beta) retries
  only `cyber`/`frontier_llm` on Sonnet 5. **Structured outputs/strict tools were not available for Sonnet 5.5 on
  Bedrock** (10-18 docs; the 10-29 docs dropped that note and list structured outputs on Claude in Amazon Bedrock). Price same as Sonnet 5 except cache read halved ($0.10). New: per-message effort, mid-conversation system
  messages and tool changes (beta), compact on demand (`compact-2026-09-04`), inline tools (`inline-tools-2026-09-15`).

### Sonnet 4.6 (or 4.5 / Haiku 4.5) → Sonnet 5.5 (in addition to the above)
- Thinking now runs when the field is absent → read content blocks **by `type`** (not `content[0].text`), pass thinking
  blocks back unchanged in tool loops, raise `max_tokens`. Thinking text omitted by default (set
  `display:"summarized"` if shown).
- `budget_tokens` → 400; remove `temperature`/`top_p`/`top_k`; ≈30% more tokens; high-res images (≈2.5× tokens).
- From 4.5/Haiku 4.5: prefill → 400; set effort explicitly; parse tool `input` with a JSON parser; remove obsolete
  beta headers; `output_format` → `output_config.format`. Haiku 4.5 → cache min drops 4,096 → 512.

### Opus 5 → Opus 5.5 (4 breaking + 1 shape change)
1. **Thinking can't be disabled**: `disabled` and `enabled`+`budget_tokens` → 400; omit `thinking` or send
   `adaptive`; lower effort instead.
2. **Forced tool use → 400** (same fix as Sonnet 5.5; the 10-18 docs said Bedrock had no strict/structured outputs
   for Opus 5.5 → validate in code; the 10-29 docs no longer say so).
3. Thinking blocks bound to model/conversation (reads Opus 5, earlier Opus/Sonnet/Haiku, + Sonnet 5.5/Haiku 5.5 on
   API/Vertex; only Fable 5.1/Mythos 5.1 on API read Opus 5.5 blocks); same append-only enforcement for accounts
   ≥ 2026-08-31.
4. `computer_20251124` rejected on API/Vertex → toolset.
5. Shape: text between tool calls → `thinking` blocks (≤1 before each tool call), empty by default.
- **Default effort is now `medium`** (Opus 5: `high`) — set effort explicitly; at a given level it thinks *more* per
  turn (esp. `xhigh`/`max`; start `max_tokens` at 64k there). Adds bio classifier. Sharper chart/screenshot reading.
- Price down: $4/$20 (was $5/$25), cache read $0.20. Fast mode GA ($8/$40, `speed:"fast"`, no beta). Cache min 512.
  Priority Tier unsupported. Supports task budgets, mid-conversation system messages, per-message effort (beta).
- From Opus 4.8/4.7: thinking now on when field omitted; 1M default; `role:"system"` mid-conversation messages
  accepted; fast mode new vs 4.7. From Opus 4.6 and earlier: sampling params → 400, `budget_tokens` → 400, thinking
  omitted by default, new tokenizer (1–1.35x), high-res images (~3×), cyber safeguards; move from
  `client.beta.messages.create()` to `client.messages.create()`.

### Haiku 4.5 → Haiku 5.5
| Change | Type | Action |
|---|---|---|
| Adaptive thinking + effort (default `medium`), on by default | New | Read blocks by `type`; `max_tokens` covers thinking (can stop with `max_tokens` after a thinking block, before any text); `disabled` still allowed at effort ≤ `high` |
| 1M context / 128k output | New | >100k-token prompts billed at 5× tier |
| `budget_tokens` | Breaking | → `adaptive` + effort |
| `temperature`/`top_p`/`top_k` | Breaking | Omit (only `temperature:1` / `top_p:0.99` tolerated) |
| Assistant prefill | Breaking | Rejected even with thinking off |
| `computer_20250124` | Breaking | Toolset on API/Vertex; `computer_20251124` + `computer-use-2025-11-24` on Bedrock |
| Structured outputs on Bedrock | Was breaking (10-18 docs) | 10-29 docs no longer say this and list structured outputs as GA on Claude in Amazon Bedrock (no release note) — verify before relying on it |
| Editing earlier turns with thinking blocks | Breaking | Append-only (enforced for accounts ≥ 2026-08-31) |
| Thinking text | Changed | Omitted by default; `display:"summarized"` |
| Tokens | Changed | ≈30% more; high-res images ≈2.5× |
| Thinking blocks of all earlier turns kept in context | Changed | More input tokens; use thinking block clearing |
| Thinking blocks account-bound | Changed | Replay through the producing (or linked) account |
| Cache minimum 4,096 → 512 | Changed | More prompts now cacheable |
| Context-awareness tags not injected | Changed | Use task budgets (beta) |
| Safety classifiers | New | Handle `stop_reason:"refusal"`; **no server-side fallback** |
- Forced `tool_choice` still accepted on Haiku 5.5, but the response starts with the tool call and has no thinking.
- `claude-haiku-5-5` is a fixed ID; no separate alias. Priority Tier not supported. Browser use tool supported
  (API/Vertex).

### Fable 5.1 (or Opus 5.5) → Fable 5.2 (added 2026-11-17)
Breaking vs Fable 5.1 (4): (1) **prefix check enforced for every account** — editing `system`, `tools` or an earlier
message and then sending back a later Fable 5.2 thinking block → 400 `The block is bound to a different conversation`
(stopgap: beta `thinking-binding-controls-2026-08-01` + `thinking.block_binding.prefix_mismatch_behavior:"drop_block"`,
can raise output tokens); (2) only Fable 5.2 / Mythos 5.2 read Fable 5.2 thinking blocks (moving to Opus 5.5, Fable 5.1
or the fallback models drops them silently, not billed); Fable 5.2 itself reads blocks of Opus/Sonnet/Haiku 5.5, Fable
5.x, Opus 5 etc. on the Claude API; (3) `computer_20251124` → 400 except on Bedrock (use `computer_toolset_20260801`);
(4) advisor tool: a Fable 5.2 executor accepts only a Fable 5.2 / Mythos 5.2 advisor.
Unchanged vs Fable 5.1 / Opus 5.5: always-on adaptive thinking (`enabled`/`disabled` → 400), forced `tool_choice` → 400
(use `auto` + `strict:true` or `output_config.format`), omit sampling params. Extra from Opus 5.5: **30-day retention
required (no ZDR)**, default effort `high` (Opus 5.5 `medium`) → set effort explicitly, separate and **lower** rate
limits, structured outputs unavailable in CMEK orgs, server-side fallback targets only Opus 4.8 and Opus 5, thinking
blocks account-bound. Behavior: at `medium`+ it thinks even if the prompt says "answer directly"; may stop long tasks
early (more at `low`/`medium`); follows style rules literally; fewer user-facing updates during long tool runs.
Per-message effort and on-demand compaction are supported (see thinking-and-effort.md / context-management.md).

### Fable 5 → Fable 5.1 (for completeness)
Breaking: forced tool use → 400; only Fable 5.1/Mythos 5.1 read Fable 5.1 thinking blocks; editing earlier turns
invalidates thinking blocks (error text `The block is bound to a different conversation`). Additive: per-message effort
(beta `mid-conversation-output-config-2026-07-01`), turn-scoped system messages (`clear_at:"next_user_message"`,
beta `mid-conversation-system-clear-at-2026-08-21`), `display:"updates"`, cache read $1 → $0.25, text watermark +
C2PA. Behavior: fewer parallel tool calls, fewer progress updates, searches less at `low` effort, denser prose, less
formatting, whole-file rewrites.

### What's-new highlights (Sept–Nov 2026)
- Fable 5.2 / Mythos 5.2 (11-09): $8/$40 (Fable 5.1 was $10/$50), cache read $0.20, fast mode $16/$80, own rate-limit
  bucket, prefix check for all accounts.
- Opus 5.5 (09-22): cheaper than Opus 5, `medium` default effort, always-on thinking, fast mode GA.
- Sonnet 5.5 (09-28): `between_tools` thinking mode, cache read $0.10, big quality/cost gain over Sonnet 5.
- Haiku 5.5 (10-07): $0.10/$0.50 (≤100k prompts), 1M context, adaptive thinking — 10× cheaper input than Haiku 4.5.
- Fable 5.1 (09-01): cache read 0.025x, per-message effort, turn-scoped system messages.
- Cross-cutting: thinking blocks bound to model/conversation/account; progress updates in thinking blocks
  (`display:"updates"`); forced tool use removed on newest big models; `computer_toolset_20260801`.

---

## UzExam notes

**claude-sonnet-5-5 (bulk regen, ~35k calls/month, structured output, ~1.5k-token system prompt)**
- $2 in / $10 out; cache read $0.10 (0.05x), 5m write $2.50. 1.5k system prompt ≥ 512 minimum → cacheable; put
  `cache_control` on the system block and keep the JSON schema identical across a job — changing `output_config.format`
  invalidates the cache. Back-to-back regen calls (<5 min apart) keep the 5m cache warm; 1h cache only pays if pauses
  of 5–60 min are common.
- **Batch API = $1 / $5** and stacks with caching: regen is offline work → biggest remaining lever (~50% off). Note
  Batch results arrive within 24 h; `max_tokens: 0` keep-alive is not allowed with structured outputs.
- Thinking is ON by default at `high` effort; thinking tokens are billed as output and count against `max_tokens`.
  For regen, sweep `low`/`medium` vs `high` on a sample (effort recalibrated vs Sonnet 5), and size `max_tokens` with
  headroom. `thinking:{type:"disabled"}` → 400; use `between_tools` (effort ≤ `high`) if we want no up-front thinking.
- `output_config.format` json_schema is fine (forced `tool_choice` is what's rejected). Read text by block `type`.
  (Bedrock structured-output support for Sonnet 5.5 is now listed in the docs; irrelevant for us on first party.)
- Never pass `temperature`/`top_p`/`top_k` (400; Python SDK ≥1.0 raises `TypeError`).
- Meter cost with: uncached_in×$2 + cache_read×$0.10 + cache_write×$2.50 + out×$10 per MTok (halve for Batch);
  include thinking in output.

**claude-opus-5**
- $5 / $25, cache read $0.50, batch $2.50/$12.50; legacy, retirement not sooner than 2027-07-24 (no urgency).
- Opus 5.5 is cheaper ($4/$20, cache read $0.20 = 2.5× cheaper reads) and ~same/better quality, but migration needs:
  remove any `thinking:{type:"disabled"}`/budget, no forced `tool_choice`, **set `effort` explicitly** (default drops to
  `medium`), handle progress text inside thinking blocks. Same tokenizer as Opus 5 → no token recount needed.

**claude-haiku-4-5 (alias → `claude-haiku-4-5-20251001`)**
- $1 / $5, cache read $0.10, 200K context, 64K output, manual extended thinking only, no effort param.
- **Retirement "not sooner than 2026-10-15" has already passed** (re-checked 2026-10-29: still Active (legacy), no
  deprecation notice). A deprecation can now be announced at any time with ≥60 days' notice → plan to move off it,
  don't build new features on it.
- Classifiers that pass `temperature` (e.g. `0`) only work while we send API version `2023-06-01` (our
  `anthropic==0.97.0` does): SDK ≥ 1.0 raises `TypeError`, and `2026-10-21` rejects the parameter on every model.
- **Minimum cacheable prompt is 4,096 tokens** — our ~1.5k system prompt is NOT cached on Haiku 4.5.
- Replacement `claude-haiku-5-5`: $0.10 / $0.50 (10× cheaper per token, ~30% more tokens → still ~7–8× cheaper),
  cache read $0.01, 512-token cache minimum. Migration: drop sampling params and prefill, replace `budget_tokens`,
  read blocks by `type`, raise small `max_tokens` (thinking on by default; or `thinking:{type:"disabled"}`), handle
  `refusal` (no server-side fallback). Keep prompts < 100k tokens (5× tier above). Priority Tier not supported.
  Haiku 5.5 already accepts only the default sampling values, so dropping the params (as `2026-10-21` requires) loses
  nothing there.

**claude-sonnet-4-6 (mentor chat, SSE streaming)**
- $3 / $15, cache read $0.30, batch $1.50/$7.50, 1M context at standard price, cache min 1,024; legacy, retirement
  not sooner than 2027-02-17. Old tokenizer. Thinking off unless requested; `display` default `summarized`;
  extended thinking deprecated; `inference_geo` supported (1.1x if `"us"`; we use default global).
- Moving mentor to Sonnet 5.5: per-token price −33%, but ~30% more tokens → roughly 10–15% cheaper per same text,
  before thinking. Thinking then runs by default (extra output tokens + latency before first text) → for chat use
  `effort` `low`/`medium`, or `between_tools` (no tools ⇒ text-only responses). Stream handler must branch on
  `content_block_start` type (first block may be `thinking`). Check mentor code for `temperature` (would 400) and
  prefill (400). Thinking blocks are account/conversation-bound — fine for append-only chat history.

**Server tools (web_search / web_fetch 20260209)**
- Web search $10 / 1,000 searches + result tokens (re-billed as input on every later turn — trim history).
  Web fetch: tokens only; set `max_content_tokens`. Code execution is free when used alongside these 20260209 tools.

**claude-fable-5-1 → claude-fable-5-2 (added 2026-11-17)**
- Fable 5.2 is cheaper on every axis: $8/$40 vs $10/$50, cache read $0.20 vs $0.25, batch $4/$20. Breaking items above
  (prefix check, computer tool, advisor) don't touch single-shot JSON calls. A price row for `claude-fable-5-2` is needed
  before any call (pricing: in 8 / out 40 / cache-read 0.20 / 5m write 10 / 1h write 16; batch −50 %).

**General**
- Haiku 4.5 output now carries Anthropic's text watermark (11-16); a non-default `temperature`/`top_p`/`top_k` may
  remove it (Sonnet 4.6: same, from 11-03). Not a functional change for us.
- Sonnet 4.5 (`claude-sonnet-4-5-20250929`) retires **2026-11-30** — grep the codebase and AI-ops registry for it.
- Pricing table in `apps.content_import.metering` must use per-model cache-read multipliers (0.05x for Sonnet/Opus 5.5,
  not 0.1x) and the Haiku 5.5 >100k tier.

## Sources
- https://platform.claude.com/docs/en/models/fable-5-2/overview
- https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2
- https://platform.claude.com/docs/en/models/fable-5-2/migration-guide
- https://platform.claude.com/docs/en/models/mythos-5-2/overview
- https://platform.claude.com/docs/en/models/overview
- https://platform.claude.com/docs/en/api/migration-2026-10-21 (sampling parameters, 2026-10-29)
- https://platform.claude.com/docs/en/api/versioning
- https://platform.claude.com/docs/en/build-with-claude/claude-models-on-google-cloud/overview
- https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock (structured outputs listed, 2026-10-29)
- https://platform.claude.com/docs/en/models/overview
- https://platform.claude.com/docs/en/about-claude/pricing
- https://platform.claude.com/docs/en/about-claude/model-deprecations
- https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions
- https://platform.claude.com/docs/en/about-claude/models/choosing-a-model
- https://platform.claude.com/docs/en/about-claude/models/migration-guide
- https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
- https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers
- https://platform.claude.com/docs/en/models/fable-5-1/overview
- https://platform.claude.com/docs/en/models/fable-5/overview
- https://platform.claude.com/docs/en/models/mythos-5-1/overview
- https://platform.claude.com/docs/en/models/mythos-5/overview
- https://platform.claude.com/docs/en/models/opus-5-5/overview
- https://platform.claude.com/docs/en/models/opus-5-5/whats-new-opus-5-5
- https://platform.claude.com/docs/en/models/opus-5-5/migration-guide
- https://platform.claude.com/docs/en/models/opus-5/overview
- https://platform.claude.com/docs/en/models/opus-4-8/overview
- https://platform.claude.com/docs/en/models/opus-4-7/overview
- https://platform.claude.com/docs/en/models/opus-4-6/overview
- https://platform.claude.com/docs/en/models/opus-4-5/overview
- https://platform.claude.com/docs/en/models/sonnet-5-5/overview
- https://platform.claude.com/docs/en/models/sonnet-5-5/whats-new-sonnet-5-5
- https://platform.claude.com/docs/en/models/sonnet-5-5/migration-guide
- https://platform.claude.com/docs/en/models/sonnet-5/overview
- https://platform.claude.com/docs/en/models/sonnet-4-6/overview
- https://platform.claude.com/docs/en/models/sonnet-4-5/overview
- https://platform.claude.com/docs/en/models/haiku-5-5/overview
- https://platform.claude.com/docs/en/models/haiku-5-5/whats-new-haiku-5-5
- https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide
- https://platform.claude.com/docs/en/models/haiku-4-5/overview
- https://platform.claude.com/docs/en/resources/overview
- https://platform.claude.com/docs/en/intro
- https://platform.claude.com/docs/en/get-started
- https://platform.claude.com/docs/en/home
- https://platform.claude.com/docs/en/claude_api_primer
- https://platform.claude.com/docs/en/build-with-claude/overview

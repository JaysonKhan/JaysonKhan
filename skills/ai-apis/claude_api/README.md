# Claude (Anthropic) API — UzExam knowledge base

> **As of 2026-11-17** (incremental: release notes 10-28 → 11-17, Fable 5.2 / Mythos 5.2 pages, pricing, deprecations,
> models, rate limits, batch, caching, 2026-10-21 migration re-read; 107 new pages listed, 4 removed. Previous: 2026-10-29
> incremental update of the 2026-10-18 full build). Built from the full English docs at https://platform.claude.com/docs (index:
> https://platform.claude.com/llms.txt — 783 EN pages; all 783 downloaded as raw markdown and hashed; 290 guide pages read (267 in full, 23 release-note system-prompt pages skimmed) + 32 API-reference pages in detail;
> the other 462 per-endpoint API-reference pages were used for the endpoint inventory). Condensed in our own
> words. Page list + hashes: [`manifest.json`](manifest.json). To detect doc changes later:
> `python3 docs/ai_apis/tools/sync_docs.py claude_api`.

## Files

| File | What's inside |
|---|---|
| [models-and-pricing.md](models-and-pricing.md) | Every model (IDs, context, max output, default effort, thinking mode, cutoffs, retirement dates), the full price table (base / cache write / cache read / batch / fast mode / long context / data residency / tool overheads), tokenizer change, lifecycle & deprecations, model-to-model breaking changes from the migration guides. |
| [prompt-caching.md](prompt-caching.md) | How prefix caching works (breakpoints, 20-block lookback, 4 breakpoints, TTL 5m/1h), per-model minimum cacheable length, price multipliers (0.1× / 0.05× / 0.025× reads, 1.25× / 2× writes), usage fields, what invalidates the cache, pre-warming with `max_tokens: 0`, caching inside batches, troubleshooting, and the concrete fix for our regen calls. |
| [batch.md](batch.md) | Message Batches API: 50 % discount, 100k requests / 256 MB per batch, < 1 h typical / 24 h max, 29-day results, endpoints, result types, what can't be batched, batch rate limits, stacking with caching (1h TTL), and how to stage our regen pipeline into batches. |
| [structured-outputs.md](structured-outputs.md) | `output_config.format` JSON-schema outputs and `strict: true` tools: supported schema subset, complexity limits, 24 h grammar cache, the injected format prompt (tokens + cache impact), refusals/max_tokens, incompatibilities (citations, prefill). |
| [tool-use.md](tool-use.md) | Client tools: definitions, `tool_choice` (forced `any`/`tool` is a 400 on Sonnet 5.5 / Opus 5.5 / Fable 5.1), parallel tool use, `tool_result`/`is_error`, Tool Runner, eager input streaming, tool search/`defer_loading`, token overheads, caching interplay, troubleshooting. |
| [server-tools.md](server-tools.md) | Anthropic-hosted tools: web search ($10/1k), web fetch (free), code execution, programmatic tool calling, tool search, memory, bash, text editor, computer/browser use, advisor; version strings per model, parameters, result/error shapes, `pause_turn`. |
| [thinking-and-effort.md](thinking-and-effort.md) | Adaptive thinking matrix per model (what 400s), `display` modes, `effort` levels & defaults, preserved thinking, task budgets, fast mode, mid-conversation system messages / per-message effort, and how all of these interact with caching and billing. |
| [stop-reasons-and-refusals.md](stop-reasons-and-refusals.md) | All `stop_reason` values, `stop_details` refusal categories, server-side `fallbacks` (two forms, beta headers), refusal billing, fallback credits, streaming refusals, batch behaviour. |
| [context-management.md](context-management.md) | Context windows, compaction (threshold / background / on-demand / keep-recent), context editing (`clear_tool_uses_*`, `clear_thinking_*`), token counting endpoint (free, own RPM), cache diagnostics (GA). |
| [messages-and-streaming.md](messages-and-streaming.md) | Messages API request/response shape, roles, prefill status, SSE event sequence and usage reporting, mid-stream errors, multilingual notes, embeddings guidance. |
| [files-citations-vision.md](files-citations-vision.md) | Files API (limits, retention), citations, search-result blocks, vision (formats, sizes, token cost), coordinates, PDF support. |
| [rate-limits-errors.md](rate-limits-errors.md) | Usage tiers, RPM/ITPM/OTPM per model, cache reads vs ITPM, batch queue limits, rate-limit headers, every error code (429/529/...), request size limits, service tiers, versioning (`2023-06-01` vs `2026-10-21`), beta-header catalogue, supported regions, IPs. |
| [platforms-and-sdks.md](platforms-and-sdks.md) | Claude API vs Claude Platform on AWS vs Bedrock vs Google Cloud (Anthropic managed / Google managed) vs Foundry (feature/ID/caching differences), API version `2026-10-21` and the SDK majors that send it (Python 1.x → 2.x specifics), `ant` CLI, OpenAI-compat layer, middleware. |
| [admin-and-compliance.md](admin-and-compliance.md) | Admin API & keys, workspaces, Usage & Cost API (for reconciling our `AIUsageLog`), spend/rate-limit APIs (workspace overrides now settable), `2026-10-21` field renames, data retention & ZDR, data residency, user profiles (end-customer attribution) + organization webhooks, plus short notes on enterprise features (compliance API, CMEK, WIF, inference hooks, Claude Tag API, OpenTelemetry). |
| [managed-agents.md](managed-agents.md) | Claude Managed Agents (beta): agents, environments, sessions, vaults, memory stores, scheduled deployments, multiagent/workflows, outcomes, self-hosted sandboxes, pricing ($0.08/session-hour + tokens). |
| [agents-skills-mcp.md](agents-skills-mcp.md) | Agent Skills (SKILL.md, prebuilt document skills, Skills API), MCP connector, MCP tunnels, and a comparison of agent surfaces (Messages + tools, Tool Runner, Claude Agent SDK, Managed Agents). |
| [prompting-and-evaluation.md](prompting-and-evaluation.md) | Prompting best practices and per-model prompting guides (Sonnet 5.5, Opus 5.5, Haiku 5.5, Fable 5.x), evals, guardrails (hallucinations, consistency, injection, latency), use-case guides, glossary. |
| [api-reference.md](api-reference.md) | Endpoint inventory (Messages, Batches, count_tokens, Models, Files, Skills, User profiles, Admin/Organization incl. webhooks, Compliance, beta Managed-Agents resources) and full `POST /v1/messages` parameter + `usage` field reference. |
| [changelog.md](changelog.md) | Condensed platform release notes, newest first, with a "last 60 days" section and our models highlighted. |

---

## UzExam uchun eng muhim

### 2026-11-17 yangilanish

Joriy foydalanish (30 kun): `claude-opus-5-5` 29 366 chaqiruv $230 (regen/kalit-tekshiruv), `claude-sonnet-5-5` 2 708
($14.5; mentor, insho), `claude-haiku-5-5` 317, `claude-haiku-4-5-20251001` 93, `claude-fable-5-1` 18. SDK `anthropic==0.97.0`.

- **Yangi model: Claude Fable 5.2** (`claude-fable-5-2`, 11-09): $8 kirish / $40 chiqish / kesh-o'qish $0.20 (0.025×) /
  5m yozish $10 / 1h yozish $16; batch $4/$20; fast mode $16/$80. 1M kontekst, 128K chiqish, thinking doim yoqiq,
  default effort `high`, kesh minimumi 512, retire ≥ 2027-11-09, alohida rate-limit bucket. Fable 5.1 dan **har
  ko'rsatkichda arzon** ($10/$50/$0.25) → `claude-fable-5-1` o'rniga shu; UzExam narx-jadvaliga qator qo'shish kerak.
  Opus 5.5 dan 2× qimmat (kesh-o'qish bir xil $0.20); hujjat: «avval Opus 5.5, yetmasa Fable 5.2». 30 kunlik saqlash
  majburiy (ZDR yo'q). Breaking (5.1 → 5.2): prefix-check hamma akkauntda, thinking-bloklarni faqat Fable/Mythos 5.2
  o'qiydi, `computer_20251124` 400, advisor juftligi — bir martalik JSON-chaqiruvlarga ta'sir qilmaydi.
- **Mavjud modellar narxi o'zgarmagan** (Opus 5.5 4/20/0.20, Sonnet 5.5 2/10/0.10, Haiku 5.5 0.10/0.50/0.01, Haiku 4.5
  1/5/0.10, Opus 5/4.8/4.6 5/25/0.50, Sonnet 5 2/10/0.20, Sonnet 4.6 3/15/0.30, Fable 5 10/50/1.00, Fable 5.1 10/50/0.25;
  batch −50 %).
- **Deprecation:** yangi model-deprecation yo'q. `claude-haiku-4-5-20251001` hamon «Active (legacy)», «not sooner than
  2026-10-15» o'tgan, e'lon yo'q (≥ 60 kun ogohlantirish → eng erta retire ≈ e'londan 60 kun keyin). Sonnet 4.5 —
  **2026-11-30** retire. Opus 4.5 — eng erta 2026-11-24. Opus 4.8 **fast mode** — 2026-11-30 da olib tashlanadi.
- **Rate limit:** 5.5-avlod (Opus/Sonnet/Haiku 5.5) va Fable RPM oshirilgan (4k/10k/13k); yangi «ramp limit» —
  keskin o'sishda limitdan past bo'lsa ham 429, `error.details.error_code == "ramp_limit_exceeded"`; Batch'ga ta'sir
  qilmaydi, kesh-o'qish hisoblanmaydi → qgen/regen'ni bosqichma-bosqich ishga tushiring.
- **API versiya `2026-10-21` / SDK 2.0.0:** 10-29 dan beri o'zgarmagan; `2023-06-01` uchun to'xtatish sanasi hujjatda
  yo'q. 0.97.0 pin xavfsiz.
- Boshqa (ixtiyoriy): message threads (beta, uzun mentor-chat TTFT), Usage and Cost Analytics API (beta; eski Usage &
  Cost API legacy), IP allowlist (beta; API kalitni server IP'ga bog'lash), Messages so'rov hajmi 128 MB, Haiku 4.5 /
  Sonnet 4.6 matn-watermark (`temperature` berilsa tushmasligi mumkin — funksional ta'sir yo'q).

### 2026-10-29 yangilanish

Joriy foydalanish: regen `claude-sonnet-5-5` (structured outputs + `cache_control`), bir nechta klassifikator
`claude-haiku-4-5`, mentor-chat Sonnet/Opus 5.5, server `web_search`/`web_fetch` `_20260209`.

- **API versiyasi `2026-10-21` (10-21) + Python SDK 2.0.** Yangi versiyada `temperature`/`top_p`/`top_k` **har qanday
  qiymatda** (default ham) 400 beradi; `assistant` xabarida to'g'ridan-to'g'ri `document` bloki → 400; `user`
  xabaridagi `text` blokida bo'sh bo'lmagan `citations` → 400; Admin API maydonlari qayta nomlangan. `2023-06-01`
  ishlashda davom etadi. Python SDK **2.0.0** (TS 1.0.0, Go 2.0.0, Java 3.0.0 va boshqalar ham) sukut bo'yicha
  `2026-10-21` yuboradi. Qo'shimcha buzilishlar: `MessageParam` endi har rol uchun alohida tiplar union'i
  (`MessageParam(...)` chaqiruvi `TypeError`, dict-literal ishlaydi), kalit `X-Api-Key` emas `Authorization: Bearer`da
  ketadi, klientga bitta credential (ikkitasi → `ValueError`), `client.models.list(betas=…)` olib tashlangan,
  litsenziya Apache 2.0. **Backend `anthropic==0.97.0` da (1.0 dan oldingi, `2023-06-01` yuboradi) — hech narsa
  buzilmagan; migratsiya rejalashtirilmaguncha 0.97.0 ni pin qilib qo'ying.** 2.x ga o'tish = 1.0 buzilishlari
  (httpx→httpx2, sampling parametrlari yo'q) + 2.0 buzilishlari + `2026-10-21` qoidalari. Klassifikator
  `temperature=0` ga tayansa, yangi versiyada uning o'rnini bosuvchi sozlama yo'q.
- **Haiku 4.5 holati o'zgarmagan:** `claude-haiku-4-5-20251001` hamon Active; "not sooner than 2026-10-15" sanasi
  o'tib ketgan, lekin deprecation e'lon qilinmagan (≥ 60 kun oldin ogohlantiriladi). 10-16 → 10-29 da yangi model,
  narx o'zgarishi va deprecation yo'q; `claude-sonnet-4-5` 2026-11-30 da retire bo'ladi.
- **User profiles (10-20, ixtiyoriy):** har oxirgi foydalanuvchiga `POST /v1/user_profiles` bilan `uprof_…` profil
  ochib, so'rovda `anthropic-user-profile-id` (SDK: `user_profile_id=`) yuborilsa, xavfsizlik cheklovi yoki bani butun
  tashkilotga emas, faqat o'sha profilga tushadi. Pullik emas. Mentor-chat (foydalanuvchi yozgan matn) uchun foydali,
  regen (ichki ish) uchun kerak emas. Profil yaratish rate-limitli; `enforcement_status` (10-21) cheklovni ko'rsatadi.
- **Claude Models on Google Cloud (Anthropic managed, 10-22):** Anthropic boshqaradigan Claude API, GCP loyihasi
  orqali (IAM, API kalit yo'q), Google Cloud Marketplace'da CCU bilan hisoblanadi; Batch, structured outputs, kesh,
  web search/fetch ishlaydi. **Google for Startups kreditlari buni qoplamaydi** — ular faqat Google'ning o'z
  modellariga ishlaydi. Eski Vertex endi "Google managed" deb ataladi (u yerda batch va web fetch yo'q). Biz 1st-party
  API'da qolamiz.
- Yana: admin Console → Capabilities'da web fetch o'chirilsa, `web_fetch` bilan so'rov 400 qaytaradi (qayta urinmang,
  search-only'ga tushing); web fetch'da yangi `url_sources` parametri; workspace rate-limitlarini Admin API bilan
  o'rnatish mumkin.

### 2026-10-18 holatidagi asosiy tahlil

Bizning modellar: `claude-sonnet-5-5` (regen, ~35k chaqiruv/oy, 87M input token, kesh-o'qish **0**),
`claude-opus-5`, `claude-haiku-4-5`, `claude-sonnet-4-6` (mentor chat). Narxlar — Claude API list-price, $/MTok.

### Xarajat/kechikish dastaklari (raqamlar bilan)

| Dastak | Raqam | Bizga ta'siri |
|---|---|---|
| **Kesh-o'qish narxi** | base × **0.05** Sonnet 5.5 ($0.10) va Opus 5.5 ($0.20); × **0.025** Fable 5.1 ($0.25); qolganlar × **0.1** (Opus 5 $0.50, Sonnet 4.6 $0.30, Haiku 4.5 $0.10) | Regen system-prompti har chaqiruvda bir xil → 95 % arzonroq o'qiladi |
| **Kesh-yozish** | 5 daqiqa TTL = **1.25×**, 1 soat TTL = **2×**; har o'qish TTL'ni bepul yangilaydi | Bir marta qayta o'qilsa o'zini oqlaydi |
| **Minimal keshlanadigan prefiks** | **512** token: `claude-sonnet-5-5`, `claude-opus-5-5`, `claude-opus-5`, `claude-fable-5-1`, `claude-haiku-5-5` · **1 024**: `claude-sonnet-4-6`, Sonnet 5, Opus 4.8 · **2 048**: Opus 4.7 · **4 096**: `claude-haiku-4-5`, Opus 4.6/4.5 | Undan qisqa prefiks jim (xatosiz) keshlanmaydi |
| **Batch API** | **−50 %** input + output; 100k so'rov/256 MB batch; ko'pi < 1 soat, maksimal 24 soat; natija 29 kun | Regen uchun ideal (interaktiv emas) |
| **Batch + kesh** | birga ishlaydi: Sonnet 5.5 batch kesh-o'qish = **$0.05/MTok** (sync base'ning 2.5 %); batch'da hit-rate 30–98 %, 1h TTL tavsiya | Regen input'ini ~65–75 % kamaytiradi |
| **Effort** | Sonnet 5.5 default `high`, Opus 5.5/Haiku 5.5 default `medium`; effort'ni o'zgartirish keshni buzadi | Regen `medium`da — bir yurish ichida o'zgarmasin |
| **Model tanlash** | Haiku 5.5 $0.10/$0.50 (Haiku 4.5 $1/$5 dan 10× arzon); Opus 5.5 $4/$20 (Opus 5 $5/$25 dan arzon, kesh-o'qish $0.20 vs $0.50) | Haiku 4.5 va Opus 5 o'rnini bosish — eval bilan |
| **Structured output** | Sxema grammatikasi 24 soat keshlanadi (birinchi so'rovda kechikish); format o'zgarsa prompt-kesh buziladi | Bir yurishda bitta sxema saqlansin |
| **Rate limit** | Kesh-o'qish tokenlari ITPM limitiga **kirmaydi**; batch Messages limitlariga ta'sir qilmaydi | Throughput ham oshadi |
| **Tokenizer** | Opus 4.7+ (Sonnet 5.5 ham) ~**30 % ko'proq token** shu matn uchun | Eski hisob-kitoblarni `count_tokens` bilan qayta o'lchang |

### (a) Nega regen'da kesh-o'qish 0 — va aniq nima o'zgartiriladi

**Sabab:** Claude API'da *implicit* (avtomatik, so'rovsiz) kesh **yo'q** — kesh faqat `cache_control` belgisi bo'lsa
yoziladi/o'qiladi. Bizning `apps/content_import/ai_models.py::_chat_anthropic` `system`ni oddiy satr sifatida
yuboradi (`extra = {'system': system}`), hech qanday `cache_control` yo'q (top-level ham) → API keshga umuman
yozmaydi → `cache_read_input_tokens` doim 0. (Gemini/OpenAI/DeepSeek implicit kesh qiladi — Claude qilmaydi.)

**O'zgartirish (regen chaqiruvlari):**
1. `system`ni blok-ro'yxat qilib, **oxirgi barqaror blokka** aniq breakpoint qo'ying:
   ```python
   system=[{"type": "text", "text": GEN_SYSTEM, "cache_control": {"type": "ephemeral"}}]
   ```
   Top-level `cache_control={"type":"ephemeral"}` (automatic caching) **ishlatmang**: u breakpoint'ni oxirgi blokka —
   har savolda o'zgaradigan user-xabarga qo'yadi → har chaqiruv 1.25× yozish to'laydi, hech qachon o'qimaydi.
2. Breakpoint oldidagi hamma narsa bayt-bayt bir xil bo'lsin: model, `output_config.effort` (`medium`),
   `output_config.format` sxemasi (sxema ham prompt'ga qo'shiladi), tools yo'qligi. Savol-matni, evidence,
   `closer_prompt` — faqat `messages` ichida (breakpoint'dan keyin).
3. ThreadPool ishga tushganda birinchi chaqiruv javob boshlaguncha kuting (kesh yozuvi faqat birinchi javob boshlangach
   mavjud bo'ladi), keyin worker'larni ochib yuboring. Uzluksiz oqimda 5 daqiqa TTL yetadi; uzilishlar bo'lsa `"ttl": "1h"`.
4. `SOLVE_SYSTEM` (~0.7k belgi ≈ 200 token) 512-token minimumidan qisqa — keshlanmaydi; foyda kerak bo'lsa uni
   kengaytiring (masalan, namunalar). `RESEARCH_SYSTEM` (~1.4k belgi) chegarada — birinchi chaqiruvda
   `cache_creation_input_tokens > 0` ekanini tekshiring.
5. Tekshiruv: 2-chaqiruvdan boshlab `usage.cache_read_input_tokens ≈ prefiks uzunligi`. `meter_call`/`price_usage`
   allaqachon `cache_read`/`cache_write` maydonlarini qabul qiladi. ⚠️ `apps/content_import/ai_bench.py`da Sonnet 5.5
   kesh-o'qish **$0.20** deb yozilgan — hujjat bo'yicha **$0.10** (0.05×); keshni yoqishdan oldin tuzating.

**Kutilgan tejash (faqat sync + kesh):** 87M input × $2 = **~$174/oy**. Barqaror ~1.5k-token prefiks × 35k ≈ 52M token
(≈60 % input). ~95 % hit bilan: 49.9M × $0.10 + 2.6M yozish × $2.50 + 34.5M × $2 ≈ **$81/oy → ~$93/oy (−54 % input)**.

### (b) Message Batches API regen'ga mosmi? — Ha

Regen interaktiv emas, minglab mustaqil chaqiruv, 24 soatgacha kutish mumkin — Batch API aynan shu holat uchun.
Barcha kerakli narsalar batch'da ishlaydi: `output_config.format`, effort, thinking, server `web_search`/`web_fetch`
(`pause_turn` bilan davom). Ishlamaydi: `stream`, `speed`, `max_tokens: 0`, `fallbacks`.

- Pipeline bosqichlarga bo'linadi: **gen** batch → (kerak bo'lganlar uchun) **research** batch → **gen2** → **solve**
  batch; har biri odatda < 1 soat. `custom_id = q-<id>-<stage>` (natijalar tartibsiz keladi).
- **Tejash:** butun regen hisobi **−50 %** (input ham, output ham). Input: $174 → **$87**.
- **Batch + kesh (1h TTL, 70–90 % hit):** 34.5M × $1 + 52M × ($0.05 hit / $1.25–2 miss) ≈ **$45–68/oy** →
  input **−61…−75 %**; output ham yarmiga tushadi. Oylik ~$199 regen byudjeti ≈ **$55–80** ga tushishi kutiladi
  (aniq raqam output ulushiga bog'liq — `AIUsageLog`dan o'lchang).
- Kerakli ish: `meter_call`ni batch-uchun moslash (topshirishda rezerv, natija `usage`dan yakuniy narx;
  `price_usage` hozir `batch` metadata'ni `unknown` deb qaytaradi — 0.5× tarifni o'rgatish kerak), errored/expired
  qatorlarni qayta topshirish, refusal'larni (`succeeded` + `stop_reason: "refusal"`) alohida yig'ish.

### (c) Bizning modellarga ta'sir qiluvchi deprecation'lar

| Model | Holat (2026-10-18) | Retirement | Izoh |
|---|---|---|---|
| `claude-sonnet-5-5` | Active | ≥ 2027-09-28 | xavf yo'q |
| `claude-opus-5` | Active (legacy) | ≥ 2027-07-24 | `claude-opus-5-5` arzonroq ($4/$20, kesh $0.20) — lekin breaking: thinking o'chirib bo'lmaydi, default effort `medium`, majburiy `tool_choice` 400 |
| `claude-sonnet-4-6` | Active (legacy) | ≥ 2027-02-17 | mentor uchun ~4 oy xotirjam; reja: Sonnet 5.5 ($2/$10 — 33 % arzon) |
| `claude-haiku-4-5` (`-20251001`) | **Active, lekin "not sooner than 2026-10-15" sanasi o'tib ketgan** | e'lon qilinmagan | Deprecation xabari istalgan payt kelishi mumkin; Anthropic ≥ 60 kun oldin ogohlantiradi → eng erta ~2026-12 o'rtasi. **Haiku 5.5** ga ko'chishni rejalang: 10× arzon ($0.10/$0.50), 512-token kesh minimumi (4.5 da 4 096), lekin thinking xatti-harakati boshqa (migration guide) |
| `claude-sonnet-4-5` | Deprecated | **2026-11-30** | Kodda faqat narx-jadvali/migratsiya default'larida qolgan — jonli chaqiruv yo'qligini tekshiring |

Parametr deprecation'i: `temperature` / `top_p` / `top_k` Claude 4.7+ modellarida (Sonnet 5.5, Opus 5) default
bo'lmagan qiymatda **400**; Python SDK v1.x ularni butunlay olib tashlagan (`TypeError`). `budget_tokens`
Sonnet 5.5/Opus 5.x da 400 — faqat `effort`.

### Yana muhim topilmalar
- Web search **$10 / 1 000** qidiruv + tokenlar; web fetch faqat tokenlar; `web_search_20260209`/`web_fetch_20260209`
  bilan code execution **bepul**.
- Structured outputs **citations bilan 400** — research chaqiruvi formatsiz qolishi to'g'ri.
- Sonnet 5.5 / Opus 5.5 da majburiy `tool_choice` (`any`/`tool`) **400** (batch va count_tokens'da ham) —
  `output_config.format` yoki `auto` + `strict: true`.
- Cache diagnostics (2026-09-23 dan GA, header shart emas; `diagnostics.previous_message_id`) — ikki so'rov orasida prefiks
  qayerda farq qilganini API o'zi aytadi.
- Yangiroq veb-asboblar bor: `web_search_20260318` / `web_fetch_20260318` (`response_inclusion: "excluded"` — code
  execution iste'mol qilgan natija-bloklarini javobdan olib tashlaydi → kamroq token). Biz hali `_20260209`da.
- Haiku 4.5 (va pre-4.6 modellar) `inference_geo` yuborilsa 400 beradi; `"us"` hamma tokenlarni 1.1× qiladi — yubormang.
- Python SDK v1.0 (2026-08-20): `httpx` → `httpx2`, Python ≥ 3.10, `temperature/top_p/top_k` olib tashlangan; default
  timeout 10 daqiqa + 2 retry — har SDK-retry pullik chaqiruv, `meter_call`dan o'tishi kerak (`max_retries=0` hozir to'g'ri).
- Regen JSON-sxemasida `reasoning`/`thinking` kabi «fikrlashni yoz» maydonlari bo'lmasin — Sonnet 5.5 `reasoning_extraction`
  bilan rad etishi mumkin (refusal ham billed).
- Sonnet 5.5 kesh-o'qish narxi 2026-10-07 da $0.20 → **$0.10** ga tushirilgan — shuning uchun bizdagi jadval eskirgan.

## Sources
Index: https://platform.claude.com/llms.txt · Home: https://platform.claude.com/docs/en/home · per-topic source lists
are at the bottom of every file; the complete list of pages (783 + llms.txt) with SHA-256 is in `manifest.json`.

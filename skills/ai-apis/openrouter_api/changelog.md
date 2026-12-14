# OpenRouter — reliz qaydlari, versiyalash va deprecation'lar

> **2026-11-17 qo'shimchasi** — pastdagi «§0» bo'limi (API Changelog 10-28 → 11-12, blog 10-26 → 11-16, jonli `/models` 11-17).
> Holat: 2026-10-29. Yangisi tepada.

## 0. 2026-11-17 yangilanishi (10-29 → 11-17)

Manba: `https://openrouter.ai/docs/changelog.md` (11-17 da o'qilgan nusxa **11-12** gacha), blog «Announcements», jonli JSON.

### 0a. API Changelog (10-28 → 11-12), UzExam'ga tegishli tartibda

| Sana | Nima | UzExam'ga ta'siri |
|---|---|---|
| 11-12 | `POST /responses`, `/embeddings`, `/credits/purchases` — tavsif/sxema yangilandi | yo'q |
| 11-11 | `GET /endpoints/zdr` va `GET /models/{author}/{slug}/endpoints` endi **401** qaytarishi mumkin (spec'da). 11-17 da kalitsiz so'rov hamon 200 qaytardi | narx/endpoint keshi 401 ni ham vaqtinchalik xato deb ko'rsin |
| 11-11 | `BatchObject` ga yangi union-variant, `BatchSubmitBody` ga yangi enum qiymati (qaysi ekani yozilmagan); `POST /batches` tavsifi yangilandi | batch-klient yozilsa noma'lum enum/variantda yiqilmasin |
| 11-11 | Guardrail-policy endpointlarida `workspace_id` majburiy emas (No action) | yo'q |
| 11-10 | **Yangi:** `POST /credits/purchases` (mashina-to'lovi bilan kredit sotib olish), `GET /credits/purchases/{id}`, agent uchun `SKILL.md`/`setup`; `POST /presets/{slug}/restore`; `GET /presets` 404, `POST /auth/keys/code` 503 | yo'q (kredit hozircha qo'lda) |
| 11-10 | `ExtractionListAnswer.spans` → `array \| null` (Action required, faqat Extractions) | yo'q |
| 11-09 | `deferred_tools.scope: "client"` olib tashlandi (Action required; faqat `all` yoki `mcp`) | biz yubormaymiz |
| 11-06 | **Guardrail policies** API: account / budget / model-availability / moderation siyosatlari, kalit va a'zo bo'yicha tayinlash (≈23 endpoint) | ixtiyoriy: kalit-budjeti |
| 11-05 | `ChatRequest.reasoning.max_tokens`; `ChatUsage.deferred_tools_details`; `ImageGenerationRequest`: `frame_count`, `frame_duration_ms`, `markup` (GIF va markup-tahrir); `OutputMcpServerToolItem` olib tashlandi (hech qachon qaytarilmagan) | yangi `usage` maydonlari — defensive parse to'g'ri |
| 11-04 | **Olib tashlandi** (Action required): `PUT /private-endpoints/{id}/pricing` va `…/parameters` → 404; o'rniga `PATCH /private-endpoints/{id}`. `POST /private-endpoints` top-level `max_completion_tokens` → `settings.max_completion_tokens`. `GET /providers/{slug}/endpoints` qayta yaratildi | yo'q (Enterprise) |
| 11-03 | `GET /models` ga `endpoints` parametri (masalan `?endpoints=/api/alpha/extractions`) | yo'q |
| 10-31 | Private providers: `data_policy` olib tashlandi (Action required) | yo'q |
| 10-30 | **Yangi:** `POST /api/alpha/extractions` (Extractions API, alpha); Extraction field-sxemalari noma'lum kalitni 400 bilan rad etadi; `GET /keys` 403 | OCR uchun eslatma — `platform-and-agents.md` |
| 10-29 | Private providers CRUD; `PATCH /private-endpoints/{id}` merge-patch; eski PUT'lar deprecated | yo'q |
| 10-28 | `GET /models` yangi kodlar: 401, 404, 408, 409, 429 (`/models/user`: 408, 409, 429); S3 observability `roleArn` faqat commercial AWS + `sts:ExternalId` (Action required); `configuration_update` nomlangan sxemaga ko'chdi (No action) | narx-keshi: 429/408 ham vaqtinchalik |

**O'zgarmagan:** Chat `response_format`/`json_schema`, `provider.require_parameters`/`data_collection`/`allow_fallbacks`, `usage.cost`
semantikasi, `max_tokens`. 10-28 → 11-12 changelog'ida ularga yozuv yo'q.

### 0b. Hujjat-sahifalardagi o'zgarishlar (changelog'da yozuvi yo'q)

- **Images API `provider` ga `zdr` va `data_collection` qo'shildi** — qo'llanma ham, API-referens ham (10-29 da yo'q edi). Qaysi kuni qo'shilgani changelog'da
  ko'rsatilmagan ⚠️ ([image-generation](image-generation.md)).
- **Structured outputs qo'llanmasi kengaydi:** qo'llab-quvvatlash **endpoint** bo'yicha belgilanadi va vaqt o'tib o'zgaradi. `strict: true` ni hamma provayder
  bir xil bajarmaydi: ba'zilari kafolatlaydi, boshqalari sxemani o'z formatiga o'giradi yoki «kuchli maslahat» deb oladi. Kafolatli yo'naltirish uchun
  `require_parameters: true` tavsiya qilinadi ([structured-outputs-and-tools](structured-outputs-and-tools.md)).
- **Safety Retention** — uchinchi data-policy darajasi (blog 10-26): ZDR / Safety Retention / Retention and Training. Google 10-18 dan Vertex orqali
  Gemini uchun Safety Retention talab qiladi ([privacy-zdr](privacy-zdr.md)).
- **Batch API:** provayder narxi eng arzonidan ≤ 2× bo'lgan batch-provayderlar orasida yuk taqsimlanishi mumkin; Vertex BYOK uchun `input` (GCS fayl/jadval);
  rasm-skrining rad etsa 202 dan keyin `failed` ([batch](batch.md)).
- **Provider selection:** `max_tokens` (Chat) berilsa, so'rov faqat shuncha uzunlikdagi javobni qo'llaydigan provayderlarga yo'naltiriladi.
- `pricing.md`: komissiya **o'zgarmagan** — Standard 5,5 %, Business 8 %, kredit-xaridda olinadi. BYOK: oyiga $25 000 list-narx inference bepul, keyin 5 %.

### 0c. Blog e'lonlari (10-26 → 11-16)

| Sana | E'lon | Qisqa |
|---|---|---|
| 11-16 | OpenRouter Hugging Face Inference Providers'ni boshqaradi | HF chat-modellari OpenRouter routing'i orqali; trace'larni HF Storage Bucket'ga yuborish |
| 11-16 | Scoped Management Keys | management-kalitni read-only va/yoki bitta workspace bilan cheklash |
| 11-12 | Lokalizatsiya tizimi | sayt 8 tilda — UzExam'ga aloqasi yo'q |
| 11-10 | **Extractions API** (alpha) | matn/rasm/PDF dan tipli maydonlar; 3 model: `cloudflare/clairic` $0.10/M, `scaledown/extract` $0.04/M (PDF), `inception/mercury-decide` $0.02/M (faqat matn); chiqish bepul |
| 11-06 | Yangi Auto va Auto Code router'lar | 11 omil + jonli narx/sog'lik/kesh; Auto narxi oldingidan yuqoriroq — avvalgisi kabi arzon kerak bo'lsa `cost_tier: "low"` |
| 10-30 | Guardrail Policies | tashkilot chegaralari + workspace default'lari alohida siyosatlar |
| 10-28 | Provider routing qayta qurildi | 10-29 da yozilgan (§4) |
| 10-27 | CSAM-tekshiruv | 10-29 da yozilgan |
| 10-26 | **Safety Retention** | yangi data-policy darajasi — faqat suiiste'molga qarshi saqlash, o'qitish yo'q |

### 0d. `expiration_date` (jonli `/models?output_modalities=all`, 2026-11-17: 736 qator, 28 tasida sana)

| Sana | Model |
|---|---|
| 2026-11-20 | `liquid/d1`, `meta-llama/llama-3.2-1b-instruct`, `meta-llama/llama-3.2-3b-instruct`, `z-ai/glm-5.1` |
| 2026-11-28 / 11-30 | `recraft/recraft-v4.1-flash-v2:free` / `heygen/heygen-voice-1-turbo:free` |
| 2026-12-01 | `openai/gpt-5-image-mini`, `openai/gpt-image-1-mini` |
| **2026-12-11** | `openai/gpt-5`, `-mini`, `-nano`, `-pro`, `-image`, `openai/o3`, `o3-pro` (+ `:batch` variantlari) |
| 2026-12-22 / 12-31 | `microsoft/mai-transcribe-1.5` / `microsoft/mai-voice-2(-flash)`, `z-ai/glm-4.5(v)`, `dots-studio/dots-3-note-preview:free` |
| 2027-01-31 | `mistralai/mistral-medium-3-5` |
| **2027-02-10** | `openai/gpt-image-2` (OpenRouter katalogida) |

10-29 jadvalidagi muddatlar (10-30 → 11-11) o'tib ketdi va o'sha modellar ro'yxatdan chiqdi. UzExam ishlatadigan OpenRouter modellarining birortasida sana **yo'q**.
`gpt-image-2` UzExam badge'da ishlatiladi (`../README.md` 27-band). Qaysi API orqali ekani bu yangilanishda tekshirilmadi. Bu sana — OpenRouter katalogidagi
muddat, OpenAI'ning o'z muddati emas ⚠️ (`../openai_api/` da tekshirilsin).

### 0e. Indeks yana ko'chdi (§7 ga qo'shimcha)

11-17 da `https://openrouter.ai/docs/_llms/docs.txt` (161 sahifa) va `https://openrouter.ai/docs/_llms/api-reference.txt` (186 sahifa) yana **200**.
`docs/llms.txt` (≈36 KB) endi qo'llanma va API-referensni o'zi sanamaydi — shu ikki sub-indeksga havola beradi, o'zida faqat client/agent SDK va cookbook qoladi.
`tools/sync_docs.py` faqat `docs/llms.txt` + manifestni kuzatadi. Shuning uchun 10-29 dan keyin qo'shilgan **39 ta sahifa** hisobotga tushmagan:
Extractions qo'llanmasi, Guardrail Policies (+ migratsiya), Auto Code / routers overview / router-metadata, Compatibility, Decisions, body-builder,
latest-resolution, broadcast/vantage, 23 ta guardrail-policies API-referensi, `alphaextractions`, presets restore/delete, `api_reference/models`, `api_reference/videos`.
Ular 11-17 da manifestga qo'shildi (6 tasi o'qildi, qolgani «ro'yxat»). **Tavsiya (bu yerda tahrir qilinmadi):** `INDEXES['openrouter_api']` ga ikkala
`_llms/*.txt` ni qaytarish.

### 0f. Ori changelog

Versiya-yozuvlari sanasiz. 11-17 nusxasi biroz kengaygan (chat TUI, mavzular, approvals). UzExam'ga ta'siri yo'q.

Sources (§0): https://openrouter.ai/docs/changelog.md · https://openrouter.ai/blog/announcements/ ·
https://openrouter.ai/blog/announcements/extractions-api/ · https://openrouter.ai/blog/announcements/introducing-safety-retention/ ·
https://openrouter.ai/blog/announcements/auto-and-auto-code-routers/ · https://openrouter.ai/blog/announcements/guardrail-policies/ ·
https://openrouter.ai/blog/announcements/hugging-face-inference-providers/ · https://openrouter.ai/blog/announcements/scoped-management-keys/ ·
https://openrouter.ai/pricing.md · https://openrouter.ai/docs/guides/overview/multimodal/image-generation.md ·
https://openrouter.ai/docs/guides/features/structured-outputs.md · https://openrouter.ai/docs/guides/routing/provider-selection.md ·
https://openrouter.ai/docs/guides/ori/changelog.md · https://openrouter.ai/api/v1/models?output_modalities=all (2026-11-17) 10-22 da o'qilgan nusxaga 10-29 deltalari qo'shildi.
> Asosiy manba — API Changelog (OpenAPI-diff'dan avtomatik yaratiladi). O'qilgan nusxa endi **2026-07-03 → 2026-10-27** ni qamraydi:
> 10-22 da u 10-09 da to'xtagan edi. RSS'ga ko'ra 10-10 → 10-22 yozuvlari bitta to'plamda 2026-10-22 18:02 GMT da (bizning o'qishdan keyin),
> 10-23 va 10-26 — 10-27 01:08 GMT da, 10-27 — 10-27 20:49 GMT da e'lon qilingan. Ya'ni changelog ~1–2 haftagacha kechikishi mumkin.
> Ikkinchi manba — blog «Announcements» (10-29 da olindi; `/announcements` → `/blog/` ga yo'naltiradi).

## 1. Versiyalash siyosati

- Bitta barqaror versiya — `v1`, URL yo'li orqali (`https://openrouter.ai/api/v1`). Versiya-sarlavha yo'q, sanaga «pin» yo'q
  ([manba](https://openrouter.ai/docs/api_reference/versioning)).
- API raqamli relizlarsiz uzluksiz o'zgaradi; spec'ni o'zgartirgan har reliz Changelog'da yozuv hosil qiladi.
- **Oldindan ogohlantirishsiz** chiqadi (non-breaking): yangi endpoint, yangi ixtiyoriy parametr, javobda yangi maydon,
  yangi status-kod, yangi sxema / ixtiyoriy xossa / union-variant. → Klient noma'lum maydon va noma'lum enum qiymatida
  yiqilmasligi kerak.
- **Breaking** (odam ko'rib chiqadi, Changelog'da **Breaking** yorlig'i + migratsiya izohi): endpoint/parametr/maydonni
  o'chirish yoki qayta nomlash; maydon turini o'zgartirish; doim bor maydonni `null` bo'lishi mumkin qilish; ixtiyoriy
  parametrni majburiy qilish.
- Amalda har breaking yozuvi yonida `Action required` yoki `No action needed` turadi — javobga yangi majburiy maydon
  qo'shilishi ham «Breaking / No action needed» bo'lib chiqadi ([manba](https://openrouter.ai/docs/changelog)).
- `null` = «qiymat yo'q»; o'rniga default qo'ymang (misol: BYOK / guardrail `workspace_id: null` — na «default workspace»,
  na «hamma workspace»).
- **Deprecation**: Changelog'da e'lon + API Reference'da `deprecated` belgisi; olib tashlash breaking-jarayon orqali.
  ⚠️ **Ogohlantirish muddati raqam bilan berilmagan.** `beta.responses` misolida «olib tashlash sunset-sanasi bilan oldindan
  e'lon qilinadi» deyilgan; SDK alias'lari uchun hozircha «sunset date TBD» ([llms.txt](https://openrouter.ai/docs/llms.txt)).
- **Model mavjudligi versiyalashdan alohida** — modellarni provayderlar mustaqil qo'shadi/olib tashlaydi. Signal:
  `/api/v1/models` dagi `expiration_date` (aks holda `null`) ([manba](https://openrouter.ai/docs/guides/overview/models));
  deprecated modelga so'rov → 404 «no endpoints for this model found» ([manba](https://openrouter.ai/pricing)). Provayder-feed
  `deprecation_date`: faqat sana bo'lsa 13:00 UTC; muddati o'tgan model marketplace'dan avtomatik yashirilishi mumkin
  ([manba](https://openrouter.ai/docs/guides/providers/integration)). Email «Model deprecation alert» — yaqinda ishlatilgan
  model retire bo'lishidan oldin, hamma planda; Slack/webhook — Business/Enterprise
  ([manba](https://openrouter.ai/docs/guides/features/notifications)).
- Kuzatish: Changelog sahifasi, RSS `https://openrouter.ai/docs/changelog/rss.xml`, **Breaking** filtri. 10-29: `https://openrouter.ai/docs/changelog`
  (HTML), `https://openrouter.ai/docs/changelog.md` va RSS — 200; `https://openrouter.ai/changelog` — 404.

## 2. Deprecation / o'chirish jadvali (eng muhimi)

### 2a. Inference so'rovi — hali ishlaydi, lekin deprecated

| Nima | Holat | O'rniga |
|---|---|---|
| `max_tokens` (Chat Completions) | API Reference: «deprecated, use max_completion_tokens». Parameters sahifasi deprecated demaydi (ziddiyat). **10-29:** endpoint `supported_parameters` da amalda `max_tokens` ustun (deepseek 0/41 da `max_completion_tokens` bor) — `models-and-routing.md` | `max_completion_tokens` (semantika bir xil; reasoning-tokenlar ham shu limitga kiradi) — lekin UzExam uchun hozircha `max_tokens` qolsin |
| `usage: {include: true}`, `stream_options.include_usage` | **Ta'sirsiz** — to'liq `usage` har javobda avtomatik | yubormang |
| `include_reasoning` | `reasoning.exclude` ning deprecated alias'i | `reasoning` obyekti |
| `route` (`"fallback"` / `"sort"`) | alias: `fallback`→`model`, `sort`→`none` | `provider.sort.partition` (spec matnida `providers.sort.partition`) |
| Auto Router `cost_quality_tradeoff` (0–10) | qabul qilinadi; ikkalasi kelsa `cost_tier` yutadi | `cost_tier`: `low`/`medium`/`high`/`xhigh`/`max` |
| Variant `:thinking` | deprecated, «olib tashlanmoqda» | `reasoning` parametri |
| Variant `:online` va web-plagin `plugins:[{id:"web"}]` | deprecated | `tools:[{type:"openrouter:web_search"}]` |
| Variant `:extended` | hech bir model taklif qilmaydi → so'rov yiqiladi | — |
| Top-level `x_search_filter` | legacy, hali X-search'ni yoqadi | web_search tool'ida `parameters.x_search` |
| PDF engine `"pdf-text"` | avtomatik `"cloudflare-ai"` ga yo'naltiriladi | `cloudflare-ai` / `mistral-ocr` / `native` |
| Content-part `type:"input_video"` | `Legacy_ChatContentVideo` | `type:"video_url"` |
| `*-fast` modellar (masalan `anthropic/claude-opus-5-fast`) | deprecated, hali ishlaydi | oddiy model + `service_tier` (`fast` = `priority` alias'i) |
| Sarlavha `X-OpenRouter-Experimental-Metadata` | legacy, qabul qilinadi | `X-OpenRouter-Metadata: enabled` |
| Messages `mismatch_behavior` | legacy alias | `prefix_mismatch_behavior` |
| Fusion oqimida `judge_model` | deprecated alias (07-28) | `analyst_model` |
| `/api/v1/completions` | «legacy text completions» deb ataladi (deprecated belgisi yo'q) | Chat Completions |

Manba: [chat ref](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion),
[parameters](https://openrouter.ai/docs/api_reference/parameters),
[usage-accounting](https://openrouter.ai/docs/cookbook/administration/usage-accounting),
[auto-router](https://openrouter.ai/docs/guides/routing/routers/auto-router),
[model-variants](https://openrouter.ai/docs/guides/routing/model-variants/overview),
[web-search](https://openrouter.ai/docs/guides/features/server-tools/web-search),
[pdfs](https://openrouter.ai/docs/guides/overview/multimodal/pdfs),
[service-tiers](https://openrouter.ai/docs/guides/features/service-tiers),
[router-metadata](https://openrouter.ai/docs/guides/features/router-metadata),
[messages ref](https://openrouter.ai/docs/api/api-reference/anthropic-messages/create-a-message),
[responses ref](https://openrouter.ai/docs/api/api-reference/responses/create-a-response).

### 2b. Boshqaruv API va SDK alias'lari

| Nima | Holat | O'rniga | Sana |
|---|---|---|---|
| SDK `beta.responses`, TS `betaResponsesSend` | deprecated alias; HTTP URL o'zgarmagan (`POST /api/v1/responses`) | `client.responses.send()` (Go `client.Responses.Send()`) | 2026-07-25 (Responses GA); sunset TBD |
| SDK `EndUsers`; REST `/end-users` | REST `/end-users` OpenAPI'dan olib tashlandi, lekin `/external-users` ga **forward** qilinadi (HTTP o'zgarishsiz); Python SDK 1.3.70+ da eski namespace o'chirildi; TS SDK 1.5.0+ da `endUsers` — alias | `externalUsers` / `external_users`; REST `/external-users`; sxemalar `ExternalUser*` | 10-21 (changelog, Breaking) |
| `GET /interns/{id}/daemon-access`, `POST …/daemon-access/sign` | **10-23 da butun Interns API bilan olib tashlandi** | — | 09-28 / 10-07 → 10-23 |
| `PUT /private-endpoints/{id}/pricing` | deprecated, PATCH bilan bir xil ishlaydi, «olib tashlanadi» | `PATCH /private-endpoints/{id}` + `pricing` | 10-29 hujjatida (changelog'da hali yo'q) |
| `PUT /private-endpoints/{id}/parameters` | 10-27 da qo'shilgan, darhol deprecated | `PATCH /private-endpoints/{id}` + `declared_parameters` | 10-27 / 10-29 |
| `GET /key` → `rate_limit` | «deprecated and safe to ignore» | — | — |
| `GET /key` → `is_provisioning_key` | deprecated | `is_management_key` | — |
| Guardrail `enforce_zdr` | deprecated; qiymati aniq berilmagan per-provider maydonlarga ko'chiriladi | `enforce_zdr_anthropic/_openai/_google/_xai/_other` | — |
| Guardrail `label` | deprecated, jim e'tiborsiz | — | — |
| Provider-feed «legacy flat format» | qo'llab-quvvatlanadi, end-of-support sanasi **yo'q** | joriy feed formati | — |

Manba: [changelog](https://openrouter.ai/docs/changelog), [llms.txt](https://openrouter.ai/docs/llms.txt),
[external-users](https://openrouter.ai/docs/api/api-reference/external-users/list-registered-external-users),
[get-current-api-key](https://openrouter.ai/docs/api/api-reference/api-keys/get-current-api-key),
[guardrails](https://openrouter.ai/docs/api/api-reference/guardrails/update-a-guardrail),
[zdr](https://openrouter.ai/docs/guides/features/zdr),
[integration](https://openrouter.ai/docs/guides/providers/integration).

### 2c. Allaqachon olib tashlangan / majburiy migratsiya («Action required»)

| Sana | Nima | Nima qilish kerak |
|---|---|---|
| — | `POST /credits/coinbase` (Coinbase Commerce) | doim `410 Gone`; kreditni web orqali oling ([manba](https://openrouter.ai/docs/api/api-reference/credits/deprecated-coinbase-commerce-charge-endpoint)) |
| 10-27 | Observability S3: `config.accessKeyId` / `secretAccessKey` endi ixtiyoriy (IAM-role rejimi, No action) | destination'larni o'qiydigan kod ularni optional deb olsin; `config.authMode` bo'yicha ajrating |
| 10-23 | **Interns API butunlay olib tashlandi**: barcha `/interns*` endpointlari, `Intern*` sxemalari, `Interns` tegi | integratsiyani olib tashlang; sahifalar 404 |
| 10-21 | `POST /messages` oqimi: oxirgi `data: [DONE]` yuborilmaydi, oqim `message_stop` bilan tugaydi | `message_stop` (yoki `error`/ulanish yopilishi) da to'xtating |
| 10-21 | Guardrail `member_user_ids` (bulk assign/unassign) ≤ 500 | kattaroq ro'yxatni 500 tadan bo'ling (aks holda 400) |
| 10-21 | `EndUser*` sxemalari → `ExternalUser*` | HTTP — o'zgarishsiz; typed SDK — yangi model nomlari |
| 10-14 | `AlignmentRuleRecord`: `number` turi o'zgardi | Alignment plagini natijasini parse qiladigan kodni yangilang |
| 09-18 | Intern javobi camelCase → snake_case (`createdAt`→`created_at`, `stepLabel`→`step_label` …) | parse'ni yangilang |
| 09-10 | `/workspaces/{id}/budgets…` | SDK/Terraform: argument `id` → `workspace_ref` (URL qiymati o'sha) |
| 09-08 | bash/shell tool `sleep_after_seconds` | olib tashlang (o'rnini bosuvchi yo'q) |
| 09-08 | provayder `ncompass` (retired); `prime-intellect` | `ncompass` ni olib tashlang; `prime-intellect` → `primeintellect` |
| 08-24 | `/containers/{session_id}/files…` | `/containers/{container_id}/…` |
| 08-24 | Datadog destination default URL US5 → US1 | US5 bo'lsa `url` ni aniq bering |
| 08-24 | `POST /keys` (Connect client-secret) | bo'sh bo'lmagan `external_user` majburiy |
| 08-19 | Advisor tool `tools`, `max_tool_calls` | olib tashlang |
| 08-18 | `POST /analytics/query` `classifier_dimensions.dimension_names` | ≤ 2 ta |
| 08-07 | BYOK / Guardrail `workspace_id` endi `null` bo'lishi mumkin | `null` ni alohida holat deb o'qing |
| 07-29 | Files API ro'yxat/o'chirish javobi `_shape` bo'yicha union | HTTP — o'zgarishsiz; typed SDK — `_shape` (TS: `shape`) bo'yicha tarmoqlang |
| — | Langfuse/LangSmith broadcast: `*.trace.input/output` endi yuborilmaydi | root/generation observation'ni o'qing ([manba](https://openrouter.ai/docs/guides/features/broadcast/langfuse)) |

### 2d. `expiration_date` bor modellar (`/api/v1/models`; 2026-10-22: 468 modeldan 11 tasi; 2026-10-29: 457 modeldan 14 tasi)

| Sana | Model |
|---|---|
| 2026-10-30 | `upstage/solar-pro-3` — **10-29 yangi** |
| 2026-10-31 | `poolside/laguna-s-2.1`, `poolside/laguna-xs-2.1` (ikkalasi `:free` bilan ham) |
| 2026-11-02 | `nousresearch/hermes-3-llama-3.1-405b`, `nousresearch/hermes-3-llama-3.1-70b` |
| 2026-11-03 | `meta-llama/llama-3.1-70b-instruct` — **10-29 yangi** |
| 2026-11-11 | `bytedance-seed/seed-1.6`, `bytedance-seed/seed-1.6-flash`, `bytedance-seed/seed-2.0-code` |
| 2026-12-31 | `z-ai/glm-4.5`, `z-ai/glm-4.5v` (**10-29 yangi**), `dots-studio/dots-3-note-preview:free` |

UzExam modellari (`anthropic/claude-haiku-5.5`, `deepseek/deepseek-v4.1-flash`, `google/gemini-2.5-flash`,
`google/gemini-2.5-flash-lite`, `google/gemini-3.1-flash-lite`) — `expiration_date: null` (10-29 da ham; `deepseek-v4.1-flash-1017`,
`openai/gpt-6-luna`, `openai/gpt-6.1-terra` ham `null`). `/api/v1/images/models` (61 model)
javobida bunday maydon umuman yo'q; model-endpoint JSON'larida faqat `status`. Manba: https://openrouter.ai/api/v1/models,
https://openrouter.ai/api/v1/images/models.

## 3. API Changelog — sana bo'yicha

### Oktyabr 2026 — 10-29 da qo'shilgan qism (10-10 → 10-27)

10-22 dagi o'qishda bu yozuvlar hali chiqmagan edi. Ko'pchiligining ta'siri esa mavzu-fayllarda 10-22 dan bor edi — hujjat-sahifalar changelog'dan
oldin yangilangan.
- **10-27** — Private endpoints: `PUT /private-endpoints/{id}/parameters` (keyin deprecated), `declared_parameters`, `tested_parameters`,
  `max_completion_tokens`, validate javobida `parameters`. Observability S3 IAM-role (`authMode`, `roleArn`, `externalId`, `provider`), access-key
  maydonlari ixtiyoriy (Breaking, No action). **503** mumkin: `GET /models`, `/models/user`, `/models/{author}/{slug}/endpoints`, `/endpoints/zdr`,
  presets GET'lari, `POST /generation/feedback` (u 403 ham). Decisions `assets`; `primalabs` provayderi (`ProviderOptions`).
- **10-26** — Messages: `AnthropicToolUnion`, `MessagesToolAdditionBlock` ga yangi variant; `VideoModel` enum kengaydi.
- **10-23** — **Interns API olib tashlandi** (Action required). `GET /generation` → 403; `POST /analytics/query` javob-sxemasi yangilandi;
  `ChatStreamChunk.metadata`, `MessagesRequest` (title), observability-webhook `method` yangilandi; `OpenResponsesErrorField` title.
- **10-22** — 403 kodlari (BYOK, observability, SCIM, external-users, presets); `POST /generation/feedback` → 409; `PrivateEndpointPricing` tavsifi.
- **10-21** — `/end-users` → `/external-users` (EndUser* → ExternalUser*, eski yo'l forward); **`/messages` oqimida `[DONE]` yo'q** (Action required);
  guardrail member-bulk ≤ 500 (Action required); guardrail/organization/workspace endpointlarida 403. **`PromptCacheBreakpoint.ttl`**,
  `PromptCacheOptions` tavsifi; `PrivateEndpointPricing.cache_read/cache_write`; `recursive` provayderi; `GET /byok?provider` yangilandi.
- **10-20** — `pareto-alpha` provayderi (BYOK slug, `ProviderOptions`, `ProviderName`).
- **10-19** — Intern `icon`, `created_by_you`; BYOK tavsiflari. **10-18** — `GET /vault/interns/{id}/connections`; daemon-imzo `route`, v2-imzo.
- **10-17** — **Batch**: `BatchSubmitBody.callback_url`.
- **10-16** — **Batch**: `BatchObject`, `BatchListItem`, `BatchPaymentRequiredResponse` ga majburiy `expires_at` va `provider` (No action);
  web search/fetch engine enum tavsiflari.
- **10-15** — Endpoints API: `PublicEndpoint.service_tier` majburiy (`PublicServiceTier`). Responses: `stop`. `GET /models/user?sort`.
  `GET /keys` → 404; Vault 409; WIF `POST /oauth/token` `scope` ga `management`.
- **10-14** — Alignment/Armor: Chat javobida `alignment`, `safeguard_results`; `AlignmentRuleRecord.applicable`, `number` turi o'zgardi
  (Action required); `Armor*` sxemalari. `PublicEndpoint.supports_diarization`. **499** (`ClientClosedRequestResponse`): embeddings, files,
  videos, container-promote; videos 503 va `urls`. Responses/batch xato-kodiga `permission_denied`. Chat/Messages/Responses so'rovida yangi union-variant.
- **10-13** — Observability: barcha destination'larda majburiy `broadcast_generation_cost_allocation` (No action); guardrail
  `allow_safety_retention_google` / `_other`; `OutputArmorBlockedItem`.
- **10-11** — `GET /embeddings/models` javob-sxemasi.
- **10-10** — **`GET /key`**: majburiy `budgets`, `effective_budget` (`KeyBudget`); `deferred_tools` (Chat/Messages/Responses),
  `CustomTool.defer_loading`, deferred tool-search (BM25/regex/custom); video `expires_at`.

Structured outputs (`response_format` / `json_schema`), `provider.require_parameters` / `data_collection` / `allow_fallbacks` va `usage.cost`
bu oraliqda ham **o'zgarmagan**. Chat'ga tegadiganlari: `deferred_tools`, `alignment`, `safeguard_results`, `ChatStreamChunk.metadata`.

### Oktyabr 2026 (10-22 da o'qilgan qism)
- **10-09** — end-user ID uzunligi 256 → 512; NUL dan boshqa boshqaruv belgilari ruxsat (No action).
- **10-08** — `GET /keys?include_expired`; Jev Router plaginiga `cost_tier`; guardrail bulk-assign'ga `maxItems`.
- **10-07** — `POST /interns/{id}/daemon/sign` (+ deprecated alias); Responses: tool-search item'lari; server-tool
  output item'lariga `error`.
- **10-06** — BYOK `declared_region` (`global`/`europe`/`us`/`null`); API-kalit javobida `last_used_at`; TTS `instructions`,
  ko'p-ovozli `SpeechInput`/`SpeechTurn`.
- **10-05** — **Batch**: `BatchProviderPreferences.allow_fallbacks`.
- **10-02** — STT/TTS so'roviga `data_collection` va `zdr`.
- **10-01** — **Activity**: `ActivityItem.cached_tokens`; `GET /generation` va `/generation/content` endi `400` qaytarishi
  mumkin; `ChatDynamicServerTool`; **Images** so'rov enum'i kengaydi (qiymat Changelog'da ko'rsatilmagan).

### Sentyabr 2026
- **09-30** — `/end-users` CRUD (keyinroq `/external-users`), `GET/PATCH /organization/settings`; Chat/Messages/Responses
  so'roviga «Alignment» plagini.
- **09-29** — `GET /tools`, `GET /tools/{name}` (server-tool katalogi, narx bilan); vault `effective-secrets`; STT
  `diarize`, `keyterms`, `entities`; `elevenlabs` provayderi; `service_tier` enum kengaydi (hozirgi ro'yxat: `auto`,
  `default`, `fast`, `flex`, `priority`, `scale`, `ultrafast`); `GET /batches/{id}` → `410`; Jev Router plagini.
- **09-28** — **Private endpoints** API (10 endpoint: draft → validate → activate, narx); Endpoints API'da `native_tools`.
- **09-27** — `POST /embeddings` → `504`.
- **09-25** — **Batch API**: `GET/POST /batches`, `GET/DELETE /batches/{id}`; `FinishReason` sxemasi;
  `supports_image_reference`; `respan` provayderi.
- **09-24** — **Provider routing**: `provider.options` (provayderga xos sozlamalar); `scaledown` provayderi.
- **09-23** — `POST /interns/{id}/invoke` (202); Responses `FunctionCallItem`/`CustomToolCallItem` qayta tuzildi (`async`,
  `namespace`, `status`, subagent maydonlari; No action).
- **09-22** — Messages `safeguards` (+ `safeguard_results`); workspace `disabled_server_tools`; Switchyard router plagini.
- **09-21** — BYOK `declared_zdr`; web-search tool'larida `x_search`; intern xatolarida `retryable`.
- **09-20** — `POST /systemone` (TypeSafe SDK alias'i).
- **09-19** — **`GET /key`** javobiga `organization_id`, `workspace_id`; `DELETE /interns/{id}` body.
- **09-18** — Intern maydonlari snake_case (Action required); `Decisions` tegi → `alpha.decisions`.
- **09-17** — `POST /interns/{id}/chat/completions`; `POST /api/alpha/decisions`; chiqish-modallik enum'iga yangi qiymat.
- **09-16** — Vault API (7 endpoint); **Images**/STT/TTS/video so'roviga `session_id`; `GatewayTimeoutResponse` (504) va
  `FreeModelDailyRequests` sxemalari.
- **09-15** — **Images**/STT/TTS/video so'roviga `user` va `trace`; rasm so'rovida yangi enum qiymati va `maxLength`.
- **09-11** — Responses: function/custom tool'larga `async`.
- **09-10** — workspace budjetlari `{workspace_ref}` (SDK uchun Action required).
- **09-09** — BYOK `is_byok_only`, `is_required`; `near-ai` provayderi.
- **09-08** — `sleep_after_seconds`, `ncompass`, `prime-intellect` olib tashlandi; `ChatDeveloperMessage.configuration_update`.
- **09-05** — observability destination'larga `regions`.
- **09-04** — SCIM sync-jobs; `ChatSystemMessage.configuration_update`; MCP xato sxemalari.
- **09-03** — OAuth workload-identity: `POST /oauth/token`, `GET /oauth/jwks`.
- **09-02** — `openrouter_metadata.generation_time`; video kirishida `processing`; guardrail `allowed_data_regions`;
  audio/embeddings/rerank/video endpointlari `403` qaytarishi mumkin; `CostDetails`/`Usage` tavsifi yangilandi.
- **09-01** — Anthropic Messages: `output_config` (effort), `clear_at`, `input_transformations`, container `skills`.

### Avgust 2026
- **08-31** — **Usage/cost**: `usage.cost_details.server_tool_cost`.
- **08-28** — Endpoints API: `supports_tool_choice`; `GET /models/user?output_modalities`; `ollama`, `cosine`.
- **08-26** — Files API va container-files hujjatda ochildi; **Images**: `ImageGenerationRequest.user`.
- **08-25** — container file → workspace document «promote»; `network_policy`, `file_ids`; rasm narx-yozuvi enum'i kengaydi.
- **08-24** — container files `container_id` bo'yicha; **pricing**: `PricingOverride.utc_days` (narx-override hafta kunlari
  bo'yicha); Datadog default URL; `POST /keys` `external_user`.
- **08-22** — tool-search server tool. **08-21** — BYOK `allowed_api_key_hashes`; `makora`.
- **08-20** — `beta.Analytics` tegi olib tashlandi; `ReasoningFormat` enum.
- **08-19** — Advisor `tools`/`max_tool_calls` olib tashlandi; BYOK cheklovlari (`allowed_models`, `allowed_user_ids`,
  `allowed_api_key_hashes`).
- **08-18** — analytics classifier o'lchami ≤ 2. **08-17** — subagent maydonlari; `amazon-bedrock/claude-on-aws` opsiyasi.
- **08-12** — `GET /datasets/session-cost`. **08-11** — `/generation/content` javobida `error`; `/benchmarks` filtrlari;
  `databricks`. **08-10** — Responses: code-interpreter oqim hodisalari.
- **08-07** — BYOK/guardrail `workspace_id` nullable (Action required); observability `broadcast_generation_cost`,
  `_identity`, `_request_context`; web search `mode`.
- **08-03** — `GenerationResponse.workspace_id`, `ActivityItem.workspace_id`, `GET /activity?group_by&workspace_id`;
  TTS ovoz-klonlash (`input_references`, `supports_voice_cloning`).

### Iyul 2026 (qisqa)
**07-30** SCIM group-mappings; TTS `voice` ixtiyoriy. **07-29** Files API OpenAI/OpenRouter shakllari (`_shape`, `provider`);
`Model.alias_target` (`~…-latest` alias'lari); budjetda `include_byok_in_budgets`; auto-router `excluded_models`.
**07-28** auto-router `cost_tier`; guardrail `enable_free_model_training`/`_publication`, `enable_paid_model_training`;
`blocked_domains`. **07-27** `Quantization`, `ReasoningFormat` enum. **07-25** **Responses API GA** (`beta.responses` →
`responses`); `claude-on-aws`. **07-24** `voyageai`. **07-08** rasm-oqimida `ImageGenTextChunkEvent`. **07-07** `GET /models`
filtrlari (`min_/max_intelligence_index`, `_coding_index`, `_agentic_index`, `_output_price`, `_tool_success_rate`,
`_age_days`); STT `multipart/form-data`; **`POST /images` → `413`**; `ImageGenerationResponse.media_type`.
**07-03** `GET /workspaces/{id}/members` (o'qilgan Changelog shu sanadan boshlanadi).

**Structured outputs** (`response_format` / `json_schema`) va Chat'dagi `provider` maydonlari (`require_parameters`,
`data_collection`, `allow_fallbacks`) bu oraliqda o'zgarmagan — Changelog'da yozuv yo'q; faqat `provider.options` (09-24).

## 4. Mahsulot e'lonlari (blog, 2026-10-29 da olindi)

| Sana | E'lon | Qisqa |
|---|---|---|
| **10-28** | **Provider routing qayta qurildi** | default routing endi faqat narx emas: «Routing Cost» = effektiv narx + TTFT + throughput + ishonchlilik/429/sifat. Tajriba: TTFT p50 −16,9 %, throughput +16,3 %, 429 −67 %, narx +6–7 %. `order`/`sort` — eski xulq; faqat narx — `sort: "price"` yoki `:floor` (`provider-routing.md`) |
| **10-27** | **CSAM-tekshiruv** | barcha so'rovlar (ZDR ham) o'tish paytida tekshiriladi; belgilangan kontent ko'rik va qonuniy saqlash uchun qolishi mumkin; ZDR sahifasi va shartlar yangilanmoqda (`privacy-zdr.md`) |
| 10-14 | Private Endpoints | Enterprise: o'z fine-tune / dedicated deploy'ingiz OpenRouter orqali, faqat tashkilot ichida |
| 10-07 | ElevenLabs | 9 TTS + 2 STT model |
| 10-02 | Model Router Benchmarks | 6 to'plamda router'lar solishtiriladi |
| 09-28 | Security Center | API-kalitlarni ko'rish, xavfini baholash, tozalash, tarmoqqa bog'lash |
| 09-22 | **Batch API** | bitta POST; natija 24 soat ichida; odatda per-token narxning yarmi; beta'da 230k+ batch, median 7 daqiqa |
| 09-09 | In-Region Routing (US) | `us.openrouter.ai` — faqat AQSh ichida; EU avvaldan bor |
| 09-08 | Shell server tool + Files API | hosted Linux shell, beta (Responses/Messages) |
| 08-21 | Image Benchmarks | 39 rasm-model × 15 qiyin prompt, narx va vaqt bilan |
| 08-19 | OpenRouter Stripe'ga qo'shilmoqda | korporativ |
| 08-17 | Activity dashboard + Analytics API | — |
| 08-12 / 08-10 | Web Search Benchmarks / yangi Auto router | — |
| 08-04 / 08-03 | Ori Harness / Ori Eval | — |
| 07-24 / 07-13 | Classifiers / yangi brend | — |

Oldingi oylar: **Iyun** — MCP server (06-25), Unified Image API (06-23), `openrouter:subagent` (06-16), Fusion (06-12),
`openrouter:advisor` (06-10). **May** — Guardrails (05-29), $113M Series B (05-28), web search & fetch (05-07), TTS/STT
(05-01). **Aprel** — Response Caching (04-30), Workspaces (04-22), video (04-15). **Mart** — Auto Exacto (03-12).
**Fevral** — 02-17/19 uzilishlar postmortem'i. Manba: https://openrouter.ai/blog/announcements/

## 5. Ori CLI changelog (qisqa)

Versiyalar sanasiz (0.1.0 → 0.10.1). **0.10.1** — chat TUI: model picker `:nitro`/`:floor` variantlarini taniydi, `:batch`
qatorlarini yashiradi. **0.10.0** — breaking: approval rejimi `self-drive` default, `--approvals bypass`/`auto` endi parse
bo'lmaydi; Eval embedding/rerank modellarini ham solishtiradi. **0.8.0** — Ori'ning o'z agent-loop'i default, Pi bundle'dan
chiqdi. UzExam'ga ta'siri yo'q ([manba](https://openrouter.ai/docs/guides/ori/changelog)).

## 6. UzExam eslatmasi

1. **`max_tokens=12000`** — API Reference'da deprecated (`max_completion_tokens`), lekin ishlaydi va olib tashlash breaking
   jarayonsiz bo'lmaydi → shoshilinch emas. ~~Keyingi tahrirda `max_completion_tokens` ga o'tish mumkin~~ — **10-29: o'tmang.** Endpoint
   `supported_parameters` larida amalda `max_tokens` ustun (deepseek-v4.1-flash 0/41, haiku 2/10), `require_parameters` yoqilsa o'tish routing'ni
   buzishi mumkin (`models-and-routing.md`). ⚠️ ikkalasini birga yuborish xatti-harakati hujjatda yo'q — tekshirilmagan.
2. **`usage.cost`**, `prompt_tokens_details.cached_tokens` — deprecated emas; `usage: {include: true}` yuborish shart emas
   (ta'sirsiz). Yangi maydonlar ogohlantirishsiz qo'shiladi (masalan 08-31 `server_tool_cost`) → hozirgi defensive parse to'g'ri.
3. **`GET /key`**: UzExam o'qiydigan `limit`, `limit_remaining`, `usage`, `is_free_tier` deprecated emas; `rate_limit`
   va `is_provisioning_key` ni o'qimang.
4. **Claude Haiku 5.5** (`/models` da created 2026-10-07): upstream `temperature≠1`, `top_p`, `top_k` va assistant-prefill'ni
   rad etadi; adaptiv thinking default `medium`, thinking-tokenlar `max_tokens` ga kiradi; tokenizer ~30 % ko'proq token
   ([manba](https://openrouter.ai/docs/cookbook/evaluate-and-optimize/model-migrations/claude-5-5)). Haiku 5.5 ning 10 ta
   endpointidan hech birida `temperature` yo'q (jonli JSON). Default routing'da qo'llab-quvvatlanmagan parametr provayder
   tomonidan e'tiborsiz qoldiriladi, `require_parameters: true` da esa bunday provayderga yo'naltirilmaydi
   ([manba](https://openrouter.ai/docs/guides/routing/provider-selection)) — UzExam'ning `temperature=0.4` + `require_parameters`
   → 404 lab-natijasini shu tushuntiradi.
5. **OCR**: `pdf.engine: "native"` deprecated emas (`pdf-text` deprecated).
6. **Model muddati**: UzExam modellarining hech birida `expiration_date` yo'q (10-22). Panelda «Model deprecation alert»
   (email) yoqilganini tekshirish foydali.
7. **Batch API** (09-22/25): odatda ~50 % arzon, 24 soatgacha — AI Slides interaktiv, mos emas; fondagi ommaviy ishlar
   (savol-regen, OCR) uchun nomzod. ⚠️ UzExam'da sinalmagan; `meter_call` qoidasi batch'ga ham tegishli.
8. `route`, `:online`, `:thinking`, web-plagin, Coinbase — UzExam ishlatmaydi.
9. **10-28 yangi default routing** UzExam'ga tegadi (`sort`/`order` yuborilmaydi): tezroq, kamroq 429, lekin ~+7 % narx bo'lishi mumkin.
   Faqat narx kerak bo'lsa `provider.sort: "price"` (`provider-routing.md`, 9-band).
10. 10-10 → 10-27 da UzExam ishlatadigan maydonlar (`response_format`, `provider.data_collection`, `models`, `usage.cost`, `/images`) o'zgarmagan;
    yangi 503 (`GET /models`, `/endpoints`) narx-keshi uchun ahamiyatli (`errors.md`).

## 7. Indeks-fayllar va bizning kuzatuv (2026-10-29)

**llms-indeks ko'chdi.** `https://openrouter.ai/docs/_llms/docs.txt` va `https://openrouter.ai/docs/_llms/api-reference.txt` → **404**
(10-29 da tekshirildi). Endi:
- `https://openrouter.ai/docs/llms.txt` (≈100 KB) — **yagona** to'liq indeks: 519 ta markdown-havola (qo'llanmalar, API-referens 145, cookbook,
  client SDK, Agent SDK) va «OpenAPI Specs» bo'limi (`/docs/openapi/openapi.yaml`, `/docs/assets/provider-monitor-schema-v2.openapi.json`).
  Avvalgi uch faylli tuzilma (llms.txt + `_llms/docs.txt` + `_llms/api-reference.txt`) shu bitta faylga birlashgan.
- `https://openrouter.ai/docs/llms-full.txt` (≈4,7 MB) — butun hujjat bitta faylda (`https://openrouter.ai/llms-full.txt` ham shunga yo'naltiradi).
- `https://openrouter.ai/llms.txt` — sayt-darajasidagi indeks: docs-indeks, `llms-full.txt`, `https://openrouter.ai/pricing.md` (pricing'ning markdown
  egizagi), `https://openrouter.ai/enterprise.md`, per-model `https://openrouter.ai/{author}/{model}/llms.txt`, `https://openrouter.ai/openapi.json`.
- `tools/sync_docs.py` uchun tavsiya (bu yerda tahrir qilinmadi): `INDEXES['openrouter_api']` ni `['https://openrouter.ai/docs/llms.txt']` ga
  qisqartirish. 404 beradigan ikki `_llms/*` indeksni olib tashlash kerak — ular «removed» deb ko'rinadi. Pricing kuzatilsin desa — manifestga
  `https://openrouter.ai/pricing.md` (domen-filtri `openrouter.ai/docs/` uni indeksdan olmaydi). 4 ta oxiri nuqtali soxta havola
  (`…/batch-quickstart.`, `…/typesafe-sdk.`, `…/server-tools.`, `…/ori/vault.`) yangi indeksda ham bor.
- 10-29 sync-hisobotidagi 455 ta «changed» ning ko'pi sayt-bo'ylab umumiy o'zgarish. Masalan, har API-referens sahifasidagi umumiy OpenAPI `tags`
  ro'yxati o'zgargan (Interns olib tashlandi, Private Providers qo'shildi). `credits/get-remaining-credits`, `analytics/meta`, `analytics/activity`,
  `batch/list`, `batch/delete`, `api-keys/get-current-api-key` aynan bir xil miqdorga (−372 belgi) qisqargan — ya'ni ularda faqat shu umumiy blok
  o'zgargan ko'rinadi (xulosa, satrma-satr diff qilinmagan). Mazmunan o'zgarganlari — yuqoridagi changelog yozuvlari va mavzu-fayllardagi «10-29» bo'limlari. ⚠️ Boshqa umumiy elementlar (masalan
  sahifa boshidagi «Documentation Index» bloki) 10-22 dan keyin qo'shilganmi — tekshirilmagan. 25 ta «errors»: 15 interns-sahifa +
  `guides/ori/intern-chat` (404), nomi o'zgargan 2 private-endpoint sahifasi, 3 interns SDK README va 4 soxta havola.

**Bizning kuzatuv (2026-10-29):** 10-22 → 10-29 oralig'ida UzExam'ga tegadigan o'zgarishlar: (1) default routing algoritmi (10-28),
(2) deepseek-v4.1-flash top-narxi 0.30/1.20 → 0.045/0.50 (endpoint narxlari deyarli o'sha), (3) `/models` va `/endpoints` 503 qaytarishi mumkin,
(4) `max_completion_tokens` ga o'tish tavsiyasi bekor qilindi, (5) CSAM-tekshiruv (huquqiy matn uchun). Komissiya (5,5 %/8 %), haiku/gemini/luna
narxlari, seedream ($0.018) va Images API o'zgarmagan.

## Sources
- https://openrouter.ai/docs/api_reference/versioning
- https://openrouter.ai/docs/changelog (10-22; 10-29 qayta o'qildi — `changelog.md`)
- https://openrouter.ai/docs/changelog/rss.xml
- https://openrouter.ai/docs/llms.txt (10-29: yagona indeks), https://openrouter.ai/docs/llms-full.txt, https://openrouter.ai/llms.txt
- https://openrouter.ai/docs/_llms/docs.txt, https://openrouter.ai/docs/_llms/api-reference.txt (10-29: 404)
- https://openrouter.ai/blog/announcements/ (10-22, 10-29)
- https://openrouter.ai/blog/announcements/how-we-rebuilt-provider-routing/ (2026-10-28)
- https://openrouter.ai/blog/announcements/csam-screening/ (2026-10-27)
- https://openrouter.ai/docs/api/api-reference/private-endpoints/set-private-endpoint-pricing-deprecated
- https://openrouter.ai/docs/api/api-reference/private-endpoints/set-private-endpoint-supported-parameters-deprecated
- https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion
- https://openrouter.ai/docs/api/api-reference/responses/create-a-response
- https://openrouter.ai/docs/api/api-reference/anthropic-messages/create-a-message
- https://openrouter.ai/docs/api_reference/parameters
- https://openrouter.ai/docs/cookbook/administration/usage-accounting
- https://openrouter.ai/docs/guides/routing/routers/auto-router
- https://openrouter.ai/docs/guides/routing/model-variants/overview
- https://openrouter.ai/docs/guides/routing/model-variants/thinking
- https://openrouter.ai/docs/guides/features/server-tools/web-search
- https://openrouter.ai/docs/guides/overview/multimodal/pdfs
- https://openrouter.ai/docs/guides/features/service-tiers
- https://openrouter.ai/docs/guides/features/router-metadata
- https://openrouter.ai/docs/guides/routing/provider-selection
- https://openrouter.ai/docs/api/api-reference/api-keys/get-current-api-key
- https://openrouter.ai/docs/api/api-reference/guardrails/update-a-guardrail
- https://openrouter.ai/docs/guides/features/zdr
- https://openrouter.ai/docs/api/api-reference/external-users/list-registered-external-users
- https://openrouter.ai/docs/api/api-reference/credits/deprecated-coinbase-commerce-charge-endpoint
- https://openrouter.ai/docs/api/api-reference/batch/create-a-batch
- https://openrouter.ai/docs/guides/features/broadcast/langfuse
- https://openrouter.ai/docs/guides/providers/integration
- https://openrouter.ai/docs/guides/overview/models
- https://openrouter.ai/docs/guides/features/notifications
- https://openrouter.ai/pricing
- https://openrouter.ai/docs/cookbook/evaluate-and-optimize/model-migrations/claude-5-5
- https://openrouter.ai/docs/guides/ori/changelog
- https://openrouter.ai/api/v1/models
- https://openrouter.ai/api/v1/images/models

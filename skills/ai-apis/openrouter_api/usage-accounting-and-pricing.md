# OpenRouter — Narx modeli, usage va xarajat hisobi

> **2026-11-17:** pastdagi «2026-11-17 tekshiruvi» — komissiya va `usage.cost` semantikasi o'zgarmagan.
> Holat: 2026-10-29 (10-22 dagi o'qishga 10-29 deltalari qo'shildi — pastdagi «2026-10-29 o'zgarishlari»).

## Asosiy qoida (qisqa)

- **Inference ustama-narxsiz**: har bir so'rov provayderning ro'yxat-narxida (list price) hisoblanadi, barcha rejalarda bir xil. OpenRouter pulni **kredit sotib olganda** komissiya bilan oladi: Standard **5,5 %**, Business **8 %**, Enterprise — chegirmali komissiya. Komissiya alohida so'rovlarga **hech qachon** qo'shilmaydi ([pricing](https://openrouter.ai/pricing), [FAQ](https://openrouter.ai/docs/faq)).
- Demak `usage.cost` = kreditdan yechilgan summa = ro'yxat-narx (kesh-chegirmasi va yordamchi xizmatlar bilan), **komissiyasiz**. Haqiqiy dollar xarajat = `usage.cost × (1 + komissiya)` (+ kerak bo'lsa QQS).
- Dalil (UzExam eksporti): haiku-5.5 — 41 205 prompt × $0.10/M + 72 182 completion × $0.50/M = $0.040211 ≈ eksportdagi `cost_total` $0.040202. Ya'ni eksport/`usage.cost` sof ro'yxat-narx, 5,5 % ichida emas.
- Streaming bo'lsa ham narx bir xil (token bo'yicha). Xato bergan urinish model-tokenlari uchun to'lanmaydi; fallback bilan faqat javob bergan urinish to'lanadi. `openrouter/auto` o'zi qo'shimcha haq olmaydi ([pricing](https://openrouter.ai/pricing)).
- Hajm-chegirmasi yo'q; Enterprise faqat komissiyani kamaytiradi, inference'ni emas ([FAQ](https://openrouter.ai/docs/faq), [pricing](https://openrouter.ai/pricing)).

## 2026-10-29 o'zgarishlari

- **Komissiya o'zgarmagan:** Standard 5,5 %, Business 8 %, BYOK — oyiga $25 000 ro'yxat-narx bepul, keyin 5 %. Manba: yangi markdown-egizak
  [pricing.md](https://openrouter.ai/pricing.md) (10-29) — unda foizlar shablonsiz, ochiq yozilgan; HTML [pricing](https://openrouter.ai/pricing)
  matni 10-22 bilan bir xil (sha256 mos). Demak UzExam'ning `usage.cost × 1.055` formulasi to'g'ri qoladi.
- **Yangi default routing (10-28)** tezlik evaziga biroz qimmatroq endpoint tanlashi mumkin: OpenRouter tajribasida narx so'rov boshiga +6,0 %,
  1M token boshiga +7,3 % ([blog](https://openrouter.ai/blog/announcements/how-we-rebuilt-provider-routing/)). Bu `usage.cost` ning o'ziga ta'sir qiladi,
  komissiya formulasiga emas. Eski «faqat narx» xulqi: `provider.sort: "price"` (`provider-routing.md`).
- **`GET /api/v1/generation`** (10-29 OpenAPI): javobda `origin`, `user_agent`, `external_user`, `num_input_audio_prompt` maydonlari ham bor —
  10-22 faylida sanalmagan; qachon qo'shilgani changelog'da ko'rinmaydi ⚠️. **10-23 dan 403** ham qaytaradi: «Forbidden — the management key does not have
  permission for this request», ya'ni Management-kalitning huquqi yetmasa. Oddiy inference-kalit bilan chaqirish 10-22 dagidek ishlaydi deb taxmin
  qilinadi ⚠️ tekshirilmagan.
- **`POST /api/v1/generation/feedback`:** 10-22 dan 409 (shu generatsiyaga feedback allaqachon yuborilgan), 10-27 dan 403 va 503.
- `GET /api/v1/credits` — mazmuni o'zgarmagan (Management key shart). `POST /api/v1/analytics/query` javob-sxemasi yangilandi (10-23).
- Observability/Broadcast: 10-13 dan destination javobida majburiy `broadcast_generation_cost_allocation`; 10-27 dan S3-destination IAM-role
  autentifikatsiyasi (`authMode: "iam_role"`, `roleArn`), `accessKeyId`/`secretAccessKey` ixtiyoriy. UzExam ishlatmaydi.
- Per-model narx endi `https://openrouter.ai/{author}/{model}/llms.txt` da ham bor (markdown).
- Jonli narxlar (10-29): deepseek-v4.1-flash top-narxi 0.30 / 1.20 → **0.045 / 0.50** (top-provayder `wafer/us` ga almashgan, endpoint narxlari
  oralig'i deyarli o'sha). haiku-5.5, gemini ×3, gpt-6-luna va seedream-5-0-flash ($0.018/rasm) o'zgarmagan. Batafsil: `models-and-routing.md`.

## 2026-11-17 tekshiruvi

- `pricing.md` (11-17): komissiya **o'zgarmagan** — Standard 5,5 %, Business 8 %, faqat kredit sotib olinganda; inference'ga ustama yo'q; ovoz/hajm uchun
  faqat Enterprise'da komissiya-chegirmasi. BYOK: oyiga $25 000 list-narx inference komissiyasiz, keyin list-narxning 5 %. Xato/fallback urinishlar
  model-tokenlari uchun to'lanmaydi; ishlab ulgurgan yordamchi xizmatlar (web search, file-parser) to'lanishi mumkin. Narx o'zgarsa routing davom etadi, yangi narxda
  yechiladi. → `openrouter_fee_x100=550` to'g'ri.
- Usage Accounting cookbook (11-17) — semantika o'zgarmagan: `usage.cost` = hisobdan yechilgan summa (komissiyasiz); `cost_details.upstream_inference_cost`
  — provayder narxi (Responses'da input/output bo'linadi). `/generation` orqali olinganda `upstream_inference_cost` faqat BYOK'da. Yangi: `cache_write_tokens`
  faqat explicit-kesh va yozish-narxi bor modellarda qaytadi.
- `ChatUsage.deferred_tools_details` (11-05) — yangi maydon; UzExam'ga ta'sirsiz.

## Rejalar

| | Free | Standard (PAYG) | Business (PAYG) | Enterprise |
|---|---|---|---|---|
| Platforma komissiyasi | — | 5,5 % (kredit xaridida) | 8 % (kredit xaridida) | chegirma mumkin |
| Modellar / provayderlar | 25+ bepul model / 4 provayder | 500+ / 80+ | 500+ / 80+ | 500+ / 80+ |
| Rate limit | 50 so'rov/kun | provayderdan «passthrough» | passthrough | yuqoriroq kvota |
| Prompt caching | Yo'q | Ha | Ha | Ha |
| Budgets & spend controls, Management API key, Admin controls, data-policy routing, auto-routing | Yo'q | Ha | Ha | Ha |
| Advanced notifications, EU/US in-region routing, Workload Identity Federation | Yo'q | Yo'q | Ha | Ha |
| Workspace limiti | 5 | 5 | 1 000 | custom |
| BYOK | Yo'q | oyiga $25 000 ro'yxat-narx bepul, keyin 5 % | xuddi shunday | custom |
| To'lov | — | karta, kripto va b. | karta, kripto va b. | invoys / PO |
| Yordam | community | email | email | maxsus jamoa, SLA |

Manba: https://openrouter.ai/pricing

- Standard va Business orasidagi yagona billing farqi — xarid komissiyasi. Business'ga o'tish self-serve (shartnoma/minimal sarf yo'q), 30 kundan keyin qaytish mumkin.
- Pullik modellarda rejaga bog'liq rate limit **yo'q**; limit odatda provayderdan keladi, fallback boshqa provayderga o'tadi; faqat juda katta «burst»ni DDoS-himoyasi 429 bilan qaytaradi.
- Bepul modellar: 20 so'rov/daqiqa va 50/kun; hisobga jami ≥ $10 kredit sotib olingan bo'lsa — 1 000/kun. Muvaffaqiyatsiz urinishlar ham kunlik limitga kiradi; manfiy balans bepul modellarni ham bloklaydi ([pricing](https://openrouter.ai/pricing), [FAQ](https://openrouter.ai/docs/faq)).
- Pricing-jadvalda «Prompt Caching: Free = No» — qanday mexanizm bilan o'chirilishi hujjatda yozilmagan ⚠️ tekshirilmagan.

## Kredit, komissiya, qaytarish

| Mavzu | Qoida | Manba |
|---|---|---|
| Valyuta | Kreditlar USD; qo'lda yoki auto top-up (chegara ostiga tushsa) | [FAQ](https://openrouter.ai/docs/faq) |
| Bitta xarid | min $5, max $25 000 | [terms §4.1](https://openrouter.ai/terms) |
| To'lov usullari | Karta (Stripe), AliPay, kripto (USDC). PayPal «tez orada» | [FAQ](https://openrouter.ai/docs/faq), [pricing](https://openrouter.ai/pricing) |
| Kripto komissiyasi | FAQ'da `{getTotalFeeString('coinbase', null)}` shablon-satri render bo'lmagan — foiz ko'rinmaydi | ⚠️ tekshirilmagan |
| Minimal (qat'iy) komissiya | Joriy hujjatlarda yo'q; FAQ'dagi karta-komissiyasi ham shablon (`getTotalFeeString('stripe', …)`) — ichida minimal summa bo'lishi mumkin | ⚠️ tekshirilmagan |
| Soliq | Narxlar soliqsiz; kerak joyda invoysga VAT/GST qo'shiladi | [pricing](https://openrouter.ai/pricing) |
| Qaytarish (refund) | Ishlatilmagan kredit — xariddan **24 soat** ichida Credits sahifasidagi tugma bilan; platforma komissiyasi qaytmaydi; kripto to'lov **hech qachon** qaytmaydi; promo-kreditlar qaytmaydi | [FAQ](https://openrouter.ai/docs/faq), [terms](https://openrouter.ai/terms) |
| Muddati | OpenRouter ishlatilmagan kreditni xariddan **365 kun** keyin «yondirish» huquqini saqlaydi | [terms §4.2](https://openrouter.ai/terms) |
| Hisobni o'chirish | Qolgan kredit yo'qoladi (qayta ochilsa ham tiklanmaydi). OpenRouter o'zi (qoidabuzarliksiz) yopsa — 30 kun ichida qaytaradi | [FAQ](https://openrouter.ai/docs/faq), [terms §9](https://openrouter.ai/terms) |
| Ma'lumot-chegirmasi | Privacy sozlamasida OpenRouter'ga kirish/chiqishdan foydalanishga ruxsat bersangiz — barcha LLM'larga **1 %** chegirma (I/O Logging'dan alohida) | [I/O logging](https://openrouter.ai/docs/guides/features/input-output-logging) |
| Narx o'zgarishi | Model yangi narxda xizmat qilaveradi va yangi narx yechiladi; deprecated model → 404 «no endpoints…» | [pricing](https://openrouter.ai/pricing) |

## BYOK (o'z provayder kalitingiz)

- Inference'ni provayder o'zi sizdan oladi. OpenRouter haqi — **shu model/provayderning OpenRouter'dagi narxining 5 %i**, kreditdan yechiladi. Bepul kvota ro'yxat-narx bo'yicha o'lchanadi (so'rovlar soni emas): PAYG (Standard/Business) — oyiga **$25 000**, Enterprise — custom ([BYOK](https://openrouter.ai/docs/guides/overview/auth/byok), [pricing](https://openrouter.ai/pricing)).
- Kalitlar «Prioritized» (OpenRouter endpointlaridan oldin) yoki «Fallback» (keyin); «Shared capacity fallback» bilan kredit-sarfga tushishni taqiqlash mumkin. BYOK sarfi default holatda guardrail/workspace byudjetlariga **kirmaydi** (`include_byok_in_budgets: true`). Activity'da BYOK sarfi bozor narxi bo'yicha **taxminiy** ([activity export](https://openrouter.ai/docs/cookbook/administration/activity-export)).
- BYOK so'rovida: `usage.is_byok: true`, `usage.cost` = faqat OpenRouter haqi, `cost_details.upstream_inference_cost` = provayder narxi. `/generation` orqali `upstream_inference_cost` faqat BYOK'da to'ladi, boshqalarda 0/null ([usage accounting](https://openrouter.ai/docs/cookbook/administration/usage-accounting)).
- API (**Management key**): `GET|POST /api/v1/byok`, `GET|PATCH|DELETE /api/v1/byok/{id}`; xom kalit faqat yoziladi (qaytarilmaydi), `allowed_api_key_hashes` bilan kalitlarga cheklanadi, PATCH `key` = joyida rotatsiya, DELETE = soft-delete ([list](https://openrouter.ai/docs/api/api-reference/byok/list-byok-provider-credentials), [create](https://openrouter.ai/docs/api/api-reference/byok/create-a-byok-provider-credential), [get](https://openrouter.ai/docs/api/api-reference/byok/get-a-byok-provider-credential), [update](https://openrouter.ai/docs/api/api-reference/byok/update-a-byok-provider-credential), [delete](https://openrouter.ai/docs/api/api-reference/byok/delete-a-byok-provider-credential)).

## Zero Completion Insurance

Avtomatik, hamma hisobda, sozlamasiz ([manba](https://openrouter.ai/docs/guides/features/zero-completion-insurance)):
- Javobda **0 completion-token VA bo'sh/null finish_reason** bo'lsa yoki **finish_reason = error** bo'lsa — model-tokenlari (prompt, completion, reasoning) uchun kredit yechilmaydi, provayder prompt uchun OpenRouter'dan pul olgan bo'lsa ham.
- Rasm-generatsiya: kamida bitta bo'sh bo'lmagan, base64 sifatida dekodlanadigan rasm kelmasa — to'lanmaydi (format tekshirilmaydi). TTS: yaroqli audio-kadr kelmasa — to'lanmaydi.
- **Qoplamaydi**: oldin bajarilgan yordamchi xizmatlar — web search, file parsing / PDF OCR, web fetch — haqiqatda bajarilgan ish bo'yicha yechilishi mumkin (ular usage breakdown'da ko'rinadi).
- `finish_reason: length` (token chegarasiga yetish) sug'urtaga **kirmaydi** — tokenlar ishlab chiqarilgan, to'liq to'lanadi.

## `usage` obyekti (har javobda avtomatik)

- Har javobda doim keladi; stream'da — oxirgi SSE xabarida. `usage: {include: true}` va `stream_options: {include_usage: true}` **deprecated, ta'sirsiz** ([usage accounting](https://openrouter.ai/docs/cookbook/administration/usage-accounting)).
- Tokenlar modelning **native tokenizer**i bo'yicha; OpenRouter provayder qaytargan token sonidan narxni hisoblaydi ([FAQ](https://openrouter.ai/docs/faq)).

| Maydon | Ma'nosi |
|---|---|
| `prompt_tokens` | Kirish (rasm, audio, tool'lar ham) |
| `completion_tokens` | Chiqish; **reasoning-tokenlar shu ichida** (billing uchun) |
| `total_tokens` | Yig'indi |
| `prompt_tokens_details.cached_tokens` | Keshdan **o'qilgan** tokenlar |
| `prompt_tokens_details.cache_write_tokens` | Keshga **yozilgan** tokenlar — faqat explicit caching va yozish-narxi bor modellarda |
| `prompt_tokens_details.audio_tokens` / `video_tokens` | Media-kirish |
| `completion_tokens_details.reasoning_tokens` / `image_tokens` / `audio_tokens` | Chiqish tarkibi |
| `cost` | Hisobdan yechilgan jami summa (kredit, USD) |
| `cost_details.upstream_inference_cost` | Provayder olgan narx (BYOK'da muhim) |
| `cost_details.upstream_inference_prompt_cost` / `upstream_inference_completions_cost` | Provayder narxining bo'linishi |
| `cost_details.server_tool_cost` | Metrlangan server-tool (masalan shell-sandbox vaqti) narxi; tool ishlamagan bo'lsa maydon yo'q |
| `is_byok` | BYOK bilan bajarilganmi |
| `server_tool_use.{tool_calls_requested, tool_calls_executed, web_search_requests}` | Server-tool hisoblagichlari (web_search_requests'ni tool_calls bilan qo'shmang) |
| `cache_creation.{ephemeral_5m_input_tokens, ephemeral_1h_input_tokens}` | Anthropic kesh-yozish TTL bo'yicha |
| `service_tier` | Provayder bajargan tier |

Manba: [usage accounting](https://openrouter.ai/docs/cookbook/administration/usage-accounting); kengaytirilgan maydonlar — Batch API OpenAPI'dagi `Usage`/`CostDetails` sxemasidan ([create-a-batch](https://openrouter.ai/docs/api/api-reference/batch/create-a-batch), qisman o'qilgan).

## `GET /api/v1/generation?id=gen-…` — bitta generatsiya metama'lumoti

Oddiy API-kalit bilan ishlaydi (sahifada management-kalit talabi yo'q). `id` — `^gen-[0-9A-Za-z-]+$`, ≤128 belgi ([manba](https://openrouter.ai/docs/api/api-reference/generations/get-request-&-usage-metadata-for-a-generation)).

| Guruh | Maydonlar |
|---|---|
| Narx | `total_cost` (USD), `usage` (USD), `upstream_inference_cost` (faqat BYOK), `cache_discount` (kesh tejagan summa; Anthropic kesh-yozishda **manfiy**), `is_byok` |
| Tokenlar | `tokens_prompt`, `tokens_completion` (OpenRouter yozuvi) va `native_tokens_prompt`, `native_tokens_completion`, `native_tokens_reasoning`, `native_tokens_cached`, `native_tokens_completion_images` («provayder xabar qilgan») |
| Vaqt | `latency` (jami ms), `generation_time` (ms), `moderation_latency` (ms), `created_at` |
| Marshrut | `model`, `provider_name`, `provider_responses` (fallback urinishlari ro'yxati: provayder, HTTP-status, latency), `router` (masalan `openrouter/auto`), `service_tier`, `data_region` (`global`/`europe`/`us`), `upstream_id` |
| Yakun | `finish_reason` (normallashgan), `native_finish_reason` (provayderniki), `cancelled`, `streamed` |
| Kontekst | `api_type` (`completions`, `embeddings`, `image`, `tts`…), `app_id`, `http_referer`, `session_id`, `request_id`, `preset_id`, `workspace_id`, `response_cache_source_id` (javob-keshidan berilgan bo'lsa — asl generatsiya ID) |
| Media/qidiruv | `num_media_prompt`, `num_media_completion`, `num_search_results`, `num_fetches`, `web_search_engine` |

- `tokens_*` va `native_tokens_*` farqi hujjatda batafsil izohlanmagan ⚠️; billing provayder raqamlari bo'yicha ([FAQ](https://openrouter.ai/docs/faq)).
- `GET /api/v1/generation/content?id=` — saqlangan prompt/completion/xato; faqat generatsiya paytida **Input & Output Logging yoqilgan** bo'lsa. OpenAPI 403 misolida «Only management keys can perform this operation» bor — management-kalit kerak bo'lishi ehtimol ⚠️ ([manba](https://openrouter.ai/docs/api/api-reference/generations/get-stored-prompt-completion-and-error-content-for-a-generation)).
- `POST /api/v1/generation/feedback` — `{generation_id, category, comment?}` (`category`: `latency`, `incoherence`, `incorrect_response`, `formatting`, `billing`, `api_error`, `other`); Management key ([manba](https://openrouter.ai/docs/api/api-reference/generations/submit-feedback-for-a-generation)).

## Logs, Activity, eksport, Analytics API

- **Logs** (har generatsiya): tablar Generations / Upstream Requests (har urinish, retry/fallback) / Sessions / Videos / Batches. Detail-sheet «Usage» bo'limida kesh-chegirmasi, BYOK upstream narxi, web search, web fetch, file processing ko'rinadi ([logs](https://openrouter.ai/docs/guides/features/logs)).
- **Input & Output Logging** (beta): Observability sozlamasida yoqiladi, faqat yoqilgandan keyingi generatsiyalar; kalit bo'yicha include/exclude filtri; GCS'da AES-256; saqlash **kamida 3 oy** (o'chirish — support orqali); `eu.`/`us.openrouter.ai` regional endpointlarida ishlamaydi ([manba](https://openrouter.ai/docs/guides/features/input-output-logging)).
- **Activity**: Overview (spend, requests, tokens, blended $/M, **cache hit rate**, BYOK vs credits), Trends, Explore (metric × 2 dimension, rollup, saqlanadigan chartlar), Guardrails. Spend = kredit + taxminiy BYOK. CSV/PDF eksport joriy filtr bo'yicha ([activity](https://openrouter.ai/docs/guides/features/activity), [activity export](https://openrouter.ai/docs/cookbook/administration/activity-export)).
- **Activity CSV ustunlari** (egasining 2026-10-22 faylidan; hujjatda ustun-ro'yxati yo'q — per-generatsiya qatorlar):

| Ustun | Ma'nosi / kuzatuv |
|---|---|
| `cost_total` | Generatsiya narxi = `usage.cost` (komissiyasiz, kesh-chegirmasi **ayirilgan**) |
| `cost_cache` | Kesh-chegirmasi, **manfiy = tejash** (`cost_total` ichida allaqachon hisoblangan). Tekshirildi: deepseek/InferenceNet 640 × ($0.103 − $0.008)/M = $0.0000608 ≈ −0.000060 |
| `cost_web_search`, `cost_file_processing` | Yordamchi xizmatlar (UzExam'da 0; PDF `native` engine kirish-token sifatida hisoblanadi, alohida emas) |
| `byok_usage_inference` | BYOK provayder-narxi (UzExam'da 0) |
| `tokens_prompt`, `tokens_completion`, `tokens_reasoning`, `tokens_cached` | Reasoning completion ichida |
| `model_permaslug`, `provider_name`, `variant` | Sanali slug (masalan `…-20261007`), xizmat qilgan provayder, `standard`/`batch`… |
| `finish_reason_raw`, `finish_reason_normalized` | Masalan haiku `end_turn` → `stop`, Gemini `STOP` → `stop` |
| `generation_time_ms`, `time_to_first_token_ms`, `streamed`, `cancelled` | Vaqt/oqim |
| `app_name`, `api_key_name`, `api_key_disabled`, `user` | Atributsiya (`X-Title` → app) |

- **Analytics API** (hammasi Management key):
  - `GET /api/v1/activity` — oxirgi **30 ta yakunlangan UTC kun**, endpoint bo'yicha kunlik qatorlar: `usage` (kredit USD), `byok_usage_inference`, `requests`, `prompt_tokens`, `completion_tokens`, `reasoning_tokens`, `cached_tokens`, `model`, `model_permaslug`, `provider_name`, `endpoint_id`; filtrlar `date`, `api_key_hash`, `user_id`, `workspace_id`, `group_by=workspace` ([manba](https://openrouter.ai/docs/api/api-reference/analytics/get-user-activity-grouped-by-endpoint)).
  - `GET /api/v1/analytics/meta` — metrika/dimension/operator/granularity (`minute`…`month`) ro'yxati; `POST /api/v1/analytics/query` — Explore'ning API-ekvivalenti: `metrics`, `dimensions` (≤2), `filters` (≤20; `model` = permaslug), `granularity`, `time_range`, `limit` (default 1 000) ([meta](https://openrouter.ai/docs/api/api-reference/analytics/get-available-analytics-metrics-and-dimensions), [query](https://openrouter.ai/docs/api/api-reference/analytics/query-analytics-data)).
- **Kredit API**: `GET /api/v1/credits` → `{data: {total_credits, total_usage}}` — **Management key talab qiladi** (oddiy kalit 403) ([manba](https://openrouter.ai/docs/api/api-reference/credits/get-remaining-credits)). `POST /api/v1/credits/coinbase` — **deprecated**, har doim 410 Gone; kripto faqat web-oqim orqali ([manba](https://openrouter.ai/docs/api/api-reference/credits/deprecated-coinbase-commerce-charge-endpoint)).

## UzExam real sarfi (activity export 2026-10-21/22)

63 generatsiya, 2026-10-21 19:59 → 10-22 08:07, kalit «UzExam Slide Studio», app «UzExam», hammasi `variant=standard`, BYOK = 0, bekor qilingan = 0, nol-narxli (kesh-hit) = 0. **Jami $0.393229** (komissiya bilan ≈ $0.4149).

| Model | So'rov | $ | Ulush | Prompt | Completion (shundan reasoning) | Cached | O'rt. gen / TTFT | $/so'rov |
|---|---|---|---|---|---|---|---|---|
| bytedance-seed/seedream-5-0-flash | 16 | 0.288000 | 73,2 % | 1 285 | 57 600 (0) | 0 | 12,1 s / 0,02 s | 0.0180 |
| deepseek/deepseek-v4.1-flash | 13 | 0.048385 | 12,3 % | 10 728 | 84 206 (48 331 = 57 %) | 1 664 | 39,2 s / 0,74 s | 0.0037 |
| anthropic/claude-haiku-5.5 | 22 | 0.040202 | 10,2 % | 41 205 | 72 182 (27 634 = 38 %) | 0 | 18,5 s / 8,8 s | 0.0018 |
| google/gemini-3.1-flash-lite | 3 | 0.009391 | 2,4 % | 4 366 | 5 533 (0) | 0 | 6,1 s / 0,70 s | 0.0031 |
| google/gemini-2.5-flash-lite | 9 | 0.007251 | 1,8 % | 3 734 | 17 205 (4) | 0 | 6,9 s / 0,61 s | 0.0008 |

| Provayder | So'rov | $ | Izoh |
|---|---|---|---|
| Seed | 16 | 0.288000 | seedream |
| Azure | 19 | 0.033507 | haiku 19/22 |
| Anthropic | 3 | 0.006695 | haiku 3/22 (o'rt. 23,8 s) |
| BaseTen | 2 | 0.015109 | deepseek — eng qimmat ($0.0076/so'rov) |
| InferenceNet | 3 | 0.014902 | deepseek, cached 640 |
| AtlasCloud | 1 | 0.005975 | deepseek, 68,4 s |
| Wafer | 1 | 0.005699 | deepseek, 77,2 s |
| Baidu | 3 | 0.002730 | deepseek, cached 1 024 |
| Morph | 1 | 0.002083 | deepseek |
| Decart | 2 | 0.001887 | deepseek — eng arzon ($0.0009/so'rov) |
| Google (Vertex) | 3 | 0.009391 | gemini-3.1-flash-lite |
| Google AI Studio | 9 | 0.007251 | gemini-2.5-flash-lite |

Saboqlar:
1. **Rasm = 73 % sarf.** Asosiy dastak — rasm-modeli narxi va slayd boshiga rasm soni; prompt caching va Batch API rasmga yordam bermaydi (batch rasm-chiqishni qo'llamaydi). Seedream har rasmni 3 600 completion-token deb ko'rsatadi — bu hisob-artefakti, narx $0.018/rasm qat'iy.
2. **Haiku'da kirish arzon**: 41 205 × $0.10/M = $0.0041 — haiku sarfining ~10 %i; qolgani chiqish, uning 38 %i reasoning. Tejash dastagi — chiqish/reasoning hajmi, prompt caching emas (qarang `caching.md`).
3. **DeepSeek 13 so'rovda 7 xil provayderga** ketdi: so'rov narxi 8× farq qiladi (Decart $0.09/$0.18 vs BaseTen $0.30/$1.20 per M), kechikish 13–77 s, reasoning 57 %. Kesh ham provayderlarga bo'linib ketadi (faqat 1 664 token, −$0.000361).
4. Haiku asosan **Azure**da (19/22) — Anthropic'ning o'zida emas; har provayderning keshi alohida.
5. `cost_total` ro'yxat-narx × token bilan to'g'ri keladi (haiku, Gemini, BaseTen, AtlasCloud, Decart, InferenceNet tekshirildi) — **komissiya ichida emas**. Istisno: **Baidu** qatori joriy endpoint-narxidan ($0.30/$1.20) ~9× arzon chiqdi — o'sha paytdagi aksiya/narx sababi ⚠️ tekshirilmagan.
6. Eksportda barcha 47 matn-so'rov `streamed=1`, holbuki UzExam klienti `stream` yubormaydi — ustun OpenRouter↔provayder oqimini bildirsa kerak ⚠️ tekshirilmagan.

## UzExam formulasi: `usage.cost × 1.055`

Klient (`apps/content_import/openrouter.py`): `usage.cost` × `fee_multiplier()` (LedgerConfig `openrouter_fee_x100=550`) → AIUsageLog; `cost` bo'lmasa `/models` narxidan taxmin; `cached_tokens`/`cache_write_tokens` yoziladi.

- **`usage.cost` — komissiyagacha (pre-fee)** summa: komissiya kredit xaridida olinadi, so'rovga qo'shilmaydi ([pricing](https://openrouter.ai/pricing)); eksport-tekshiruvi ham shuni ko'rsatdi. Shuning uchun ×1.055 **to'g'ri yo'nalish**. 10-29: [pricing.md](https://openrouter.ai/pricing.md) 5,5 % / 8 % ni ochiq yozadi — o'zgarish yo'q.
- 5,5 % — **Standard (PAYG) karta xaridi** uchun to'g'ri. Shartlar:
  - Hisob **Business**ga o'tsa — 8 % → `openrouter_fee_x100=800` qilish kerak. Egasining joriy rejasi ⚠️ tekshirilmagan (kredit sotib olingan, Business-upgrade haqida ma'lumot yo'q → ehtimol Standard).
  - Kripto (USDC) bilan to'lansa — foiz boshqa bo'lishi mumkin ⚠️; karta komissiyasida qat'iy minimal summa bormi — ⚠️; ikkalasini Credits sahifasidagi xarid oynasi / Stripe kvitansiyasi bilan solishtiring.
  - Invoysga **QQS/VAT** qo'shilsa — haqiqiy koeffitsient 1.055 dan yuqori bo'ladi.
  - Komissiya **qaytarilmaydi** (24 soatlik refund'da ham) — ×1.055 sarf bo'yicha taqsimlash uchun to'g'ri, lekin kassa-oqimi xarid paytida.
- Agar kelajakda **BYOK** yoqilsa, formula buziladi: `usage.cost` faqat 5 % BYOK-haqi bo'ladi, haqiqiy narx = `cost_details.upstream_inference_cost` (provayderga) + `usage.cost`.
- Javob-keshi (response caching) hit'ida `usage` nol — narx haqiqatan $0 (hujjatlangan), «noma'lum» emas.
- Balans uchun `GET /api/v1/key` ishlatiladi — to'g'ri; `GET /api/v1/credits` oddiy kalit bilan 403 beradi (Management key kerak).

## Sources

- https://openrouter.ai/pricing
- https://openrouter.ai/pricing.md (markdown-egizak, 2026-10-29)
- https://openrouter.ai/blog/announcements/how-we-rebuilt-provider-routing/ (2026-10-28)
- https://openrouter.ai/docs/changelog (10-13 → 10-27 yozuvlari)
- https://openrouter.ai/docs/faq
- https://openrouter.ai/terms
- https://openrouter.ai/docs/guides/features/zero-completion-insurance
- https://openrouter.ai/docs/cookbook/administration/usage-accounting
- https://openrouter.ai/docs/cookbook/administration/activity-export
- https://openrouter.ai/docs/guides/features/activity
- https://openrouter.ai/docs/guides/features/logs
- https://openrouter.ai/docs/guides/features/input-output-logging
- https://openrouter.ai/docs/guides/overview/auth/byok
- https://openrouter.ai/docs/api/api-reference/byok/list-byok-provider-credentials
- https://openrouter.ai/docs/api/api-reference/byok/create-a-byok-provider-credential
- https://openrouter.ai/docs/api/api-reference/byok/get-a-byok-provider-credential
- https://openrouter.ai/docs/api/api-reference/byok/update-a-byok-provider-credential
- https://openrouter.ai/docs/api/api-reference/byok/delete-a-byok-provider-credential
- https://openrouter.ai/docs/api/api-reference/generations/get-request-&-usage-metadata-for-a-generation
- https://openrouter.ai/docs/api/api-reference/generations/get-stored-prompt-completion-and-error-content-for-a-generation
- https://openrouter.ai/docs/api/api-reference/generations/submit-feedback-for-a-generation
- https://openrouter.ai/docs/api/api-reference/analytics/get-user-activity-grouped-by-endpoint
- https://openrouter.ai/docs/api/api-reference/analytics/get-available-analytics-metrics-and-dimensions
- https://openrouter.ai/docs/api/api-reference/analytics/query-analytics-data
- https://openrouter.ai/docs/api/api-reference/credits/get-remaining-credits
- https://openrouter.ai/docs/api/api-reference/credits/deprecated-coinbase-commerce-charge-endpoint
- https://openrouter.ai/docs/api/api-reference/batch/create-a-batch (Usage/CostDetails sxemasi, qisman)
- https://openrouter.ai/docs/guides/overview/multimodal/pdfs (PDF engine narxi)
- https://openrouter.ai/api/v1/models/anthropic/claude-haiku-5.5/endpoints, https://openrouter.ai/api/v1/models/deepseek/deepseek-v4.1-flash/endpoints (jonli narxlar, 2026-10-22)
- https://openrouter.ai/pricing.md, https://openrouter.ai/pricing (2026-11-17)
- https://openrouter.ai/docs/cookbook/administration/usage-accounting.md (2026-11-17)

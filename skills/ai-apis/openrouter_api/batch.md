# OpenRouter — Batch API

> **2026-11-17:** pastdagi «2026-11-17 o'zgarishlari» (deepseek batch-narxi oshdi, -1017 da `:batch` paydo bo'ldi, provayder-taqsimoti, Vertex `input`).
> Holat: 2026-10-29 (10-22 dagi o'qishga 10-29 qayta o'qilgan batch-sahifalari, changelog va jonli `/models` qo'shildi).

## Asosiy faktlar

| Nima | Qiymat |
|---|---|
| Narx | Odatda sync token-narxining **~50 %i**; manba-haqiqat — model sahifasidagi batch-narx (`:batch` varianti) |
| Modellar | Batch-varianti bor modellar ([ro'yxat](https://openrouter.ai/models?variant=batch)); so'rovda **oddiy slug** (`anthropic/claude-haiku-5.5`), batch-varianti yo'q model → 400 |
| Endpointlar | `/v1/chat/completions`, `/v1/responses`, `/v1/messages`, `/v1/embeddings` — bitta batch = bitta model + bitta endpoint |
| Kirish formati | **Inline JSON** body ichida (`requests` massivi); JSONL fayl yuklash **yo'q** |
| Hajm | ≤ **200 MB** body; so'rovlar soni chegaralangan (raqam e'lon qilinmaydi) |
| Muddat | `completion_window` faqat `"24h"`; ko'p provayderda 24 soat, Google AI Studio 48 soat, Google Vertex 96 soatgacha; ko'pchilik batch daqiqalarda tugaydi |
| Natija | `GET /api/v1/batches/{id}` javobida inline; `custom_id` bo'yicha moslash (tartib saqlanmaydi) |
| Xabarnoma | Ixtiyoriy imzolangan webhook (`callback_url`) |
| Saqlash | Submit'dan **30 kun**, keyin `410 Gone`; yoki DELETE bilan oldinroq. Batch endpointlari ma'lumotda o'qitmaydi |

Manba: [Batch API](https://openrouter.ai/docs/guides/features/batch-api), [quickstart](https://openrouter.ai/docs/batch-quickstart)

Qachon: hech kim javobni kutmayotgan bo'lsa va narx tezlikdan muhimroq (eval, klassifikatsiya, belgilash, backlog-xulosa, embedding). Sync qoladi: foydalanuvchi kutsa, rasm/audio chiqish, OpenRouter web search yoki ZDR kerak bo'lsa.

## Endpointlar

| Metod | Yo'l | Izoh |
|---|---|---|
| POST | `/api/v1/batches` | Yaratish → **202**, `status: "validating"` |
| GET | `/api/v1/batches/{id}` | Holat + `request_counts`; yakuniy statusda `results` |
| GET | `/api/v1/batches` | Ro'yxat (yangisi birinchi), metama'lumot, `results` doim `null` |
| DELETE | `/api/v1/batches/{id}` | Faqat yakunlangan batch; ishlayotgan → 409 |

**Bekor qilish (cancel) endpointi yo'q.** Workspace'dagi barcha API-kalitlar bir xil batch'larni ko'radi. Logs → **Batches** tabida ham ko'rinadi ([logs](https://openrouter.ai/docs/guides/features/logs)).

## So'rov tanasi (POST)

| Maydon | Majburiy | Izoh |
|---|---|---|
| `endpoint` | ha | yuqoridagi 4 tadan biri |
| `model` | ha | hamma so'rov uchun; body'dagi `model` bo'lsa, mos kelishi shart |
| `requests` | ha | `[{custom_id, body}]`, bo'sh emas; `custom_id` batch ichida noyob; `body` = sync endpointga yuboriladigan body |
| `callback_url` | yo'q | ommaviy HTTPS; ichki/xususiy manzil → 400 |
| `provider` | yo'q | faqat `only` va `allow_fallbacks` |
| `completion_window` | yo'q | `"24h"` (yagona qiymat, default) |

- ⚠️ **Maydon tartibi muhim**: `endpoint`, `model`, `provider`, `completion_window`, `callback_url` — `requests`dan **oldin**. Body oqim sifatida o'qiladi; `requests` birinchi kelsa → 400.
- 202 = «saqlandi», «yaroqli» emas: tekshiruv keyin; xato bo'lsa batch `failed` va `error.message` (sabab va `custom_id`) ko'rsatadi.
- Noma'lum parametrlar provayderga yetmasdan tashlanadi (sync'dagidek).
- **Rasm/fayl**: faqat ommaviy URL (base64/data-URI rasm yo'q). Rasm-URL: Anthropic, DeepInfra, Mistral, OpenAI, Vertex, AI Studio, xAI, Together, Sail Research, Alibaba — ha; Fireworks, Parasail, Morph — yo'q. Fayl-URL: Anthropic, DeepInfra, Mistral, OpenAI (faqat Responses-modellar). Inline PDF (`data:application/pdf;base64`, ≤20 MiB) — faqat support yoqgan hisoblarda, Anthropic/DeepInfra'da. URL provayder ishga tushirguncha (soatlar o'tib) ochiq turishi kerak; rasm/fayl bo'lsa `provider.only` bilan provayderni qotiring.
- **Qo'llanmaydi**: `stream: true`, `speed`, `deferred_tools`, Anthropic beta-features, audio kirish, YouTube'dan boshqa video, rasm/audio **chiqish** (`modalities`, `audio`, `image_config`), OpenRouter web search (`:online`, `web` plugin, `web_search_options` — provayderning o'z search-tool'i mumkin; Vertex rad etadi), max-output < 1.

Manba: https://openrouter.ai/docs/batch-quickstart, https://openrouter.ai/docs/api/api-reference/batch/create-a-batch (qisman)

## Provayder tanlash

- Bitta batch = bitta provayder. Default: hisob allowlist'i, data-policy, guardrail va BYOK qo'llangandan keyin **eng arzon** batch-provayder; teng narxlilar yukni bo'lishadi; BYOK kaliti arzonroq platforma-provayderdan ustun.
- Sig'im bo'lmasa — keyingi eng arzon ruxsat etilganiga ko'chiriladi va **o'sha narx** olinadi (`provider` maydoni yangilanadi, `expires_at` yangi provayder oynasiga o'zgaradi, `created_at`dan sanaladi).
- `provider.only` — ruxsat; `provider.allow_fallbacks: false` — tanlangan provayderda qoladi (sig'im bo'lmasa batch `failed`). `provider.order`, `provider.sort` va boshqa sync-preferences **rad etiladi**. `only`dagi hech kim batch-rejimda modelni bermasa → 404. Embeddings batch'lari `provider` qabul qilmaydi.
- Guardrail model-ro'yxatlari bazaviy model bo'yicha mos keladi (`openai/gpt-5-nano` ruxsat → `:batch` ham).

## Statuslar

`validating → in_progress → finalizing → completed`; yakuniy: `completed`, `failed` (tekshiruv yoki provayder rad etdi), `expired` (provayder `expires_at`gacha tugatmadi), `cancelled` (provayder bekor qildi). OpenAPI'da yana `cancelling` bor. Ro'yxat filtri `status` (takrorlanadi) `finalizing`/`cancelling`ni qabul qilmaydi.

- `completed` batch ichida ham xato so'rovlar bo'lishi mumkin → `request_counts.failed`ni tekshiring.
- Google Vertex 72 soatgacha navbatda turishi + 24 soat ishlashi mumkin — 24 soatdan keyin `validating`/`in_progress` bo'lsa ham sog'lom.

## Kutish: webhook yoki polling

- **Webhook**: `callback_url` yoki workspace'dagi «Default batch webhook URL» (batch'dagi ustun). Yakuniy statusda bitta `POST`: `batch.completed`, `batch.failed`, `batch.expired`, `batch.cancelled`. Body: `{id: "evt_…", object: "event", type, created_at, data: {id: "batch_…"}}` — faqat batch ID; natijani GET bilan oling.
- Sarlavhalar: `X-OpenRouter-Signature: t=<unix>,v1=<hex HMAC-SHA256>` (faqat workspace'da signing secret yaratilgan bo'lsa; imzo `"<t>," + xom body` ustidan), `X-OpenRouter-Idempotency-Key: <batch_id>-<status>`. Takroriy yetkazish bir xil `id`/kalit bilan; non-2xx → OpenRouter qayta yuboradi. Webhook GET yakuniy statusni ko'rsatishidan bir necha soniya oldin kelishi mumkin — mos kelmasa kutib qayta so'rang.
- **Polling**: daqiqada bir marta yetarli; 429'da sekinlashing. `completed` bo'lsa-yu `results` hali `null` — kuting. 402/404/410 qayta urinish bilan tuzalmaydi.
- **Ro'yxat**: `limit` 1–100 (default 20), `after` = oldingi sahifaning `last_id` (offset/`before` yo'q), `status`, `created_after`/`created_before` (unix soniya yoki ISO 8601). Javob: `data`, `first_id`, `last_id`, `has_more`.

Manba: https://openrouter.ai/docs/batch-quickstart, https://openrouter.ai/docs/api/api-reference/batch/list-batches

## Natijalar

- Alohida yuklab olish endpointi yo'q — `results` GET javobida. Har element: `{id: "batch_req_…", custom_id, response: {status_code, request_id, body}, error}`; `response` yoki `error`dan biri.
- `body` — sync endpoint javobi bilan bir xil shakl; uning `id`si generatsiya ID (`gen-batch-…`) — Report Feedback'ga yuborish mumkin.
- `error`: `{type, message, param, error_type}` (`error_type` — kanonik enum: `context_length_exceeded`, `max_tokens_exceeded`, `rate_limit_exceeded`, `provider_overloaded`…).
- Batch-darajadagi `usage`: `prompt_tokens`, `completion_tokens`, `total_tokens`, **`cost`** (OpenRouter olgan summa), `is_byok`, `cost_details`… OpenAPI'dagi har-natija `body.usage` sxemasida faqat token-maydonlar bor, **`cost` yo'q** — so'rov-boshi narxni token × batch-narx bilan hisoblash yoki `/generation?id=gen-batch-…` orqali olish kerak ⚠️ (oxirgisi tekshirilmagan).
- `GET` 402: yakuniy batch narxi balansdan oshsa — metama'lumot `results: null` bilan qaytadi; kredit to'ldirib qayta so'rang ([get-a-batch](https://openrouter.ai/docs/api/api-reference/batch/get-a-batch), qisman).

## Narx va billing

- Odatda 50 %; **chegirmasiz**: web search; prompt-caching narxi modelga qarab ([manba](https://openrouter.ai/docs/guides/features/batch-api#pricing)).
- Submit'dan oldin taxminiy narx balans bilan solishtiriladi → oshsa **402** (BYOK va invoysli hisoblar bu tekshiruvdan o'tkazib yuboriladi). YouTube-video kirishida modelning to'liq kirish-limiti balansdan «ushlab turiladi», keyin haqiqiy tokenlar olinadi.
- BYOK: inference'ni provayder oladi, OpenRouter faqat BYOK-haqini; `usage.is_byok: true`, `usage.cost_details.upstream_inference_cost` = provayder taxmini.
- DELETE **pulni qaytarmaydi**; billing/generatsiya/audit yozuvlari qoladi.
- Jonli `/models` JSON (2026-10-22): 75 ta `:batch` model. Misollar:

| Model | Sync (default) $/M kirish / chiqish | Batch $/M | Izoh |
|---|---|---|---|
| anthropic/claude-haiku-5.5 | 0.10 / 0.50 | 0.05 / 0.25 | aniq 50 %; cache read 0.005, write 0.0625 (1h 0.10); ≥100K prompt'da 5× qoida saqlanadi |
| deepseek/deepseek-v4.1-flash | 0.30 / 1.20 (sync endpointlar 0.07–0.60 / 0.18–2.40) | 0.05 / 0.15 | eng arzon sync endpointdan ham arzon |
| google/gemini-3.1-flash-lite | 0.25 / 1.50 | 0.125 / 0.75 | 50 % |

  Hammasi ham 50 % emas: masalan `z-ai/glm-5.3-flash:batch` kirishi ($0.05) default sync-narxdan ($0.0071) qimmat — har model sahifasini tekshiring.
- `haiku-5.5:batch` `supported_parameters`: `response_format`, `structured_outputs`, `reasoning`, `max_tokens`, `tools`… — **`temperature` yo'q** (sync bilan bir xil).

## Batch ichida prompt caching

Anthropic `:batch` endpointlarida `cache_control` ishlaydi, lekin bitta batch qatorlari parallel va ixtiyoriy tartibda bajariladi — bir qator yozgan kesh boshqasiga ko'rinishi kafolatlanmaydi. Ishonchli hit uchun: umumiy prefiksga `"ttl": "1h"` breakpoint va shu prefiksni ketma-ket batch'larda qayta ishlatish (yoki keshni avval sync so'rov bilan «isitish») ([prompt caching](https://openrouter.ai/docs/guides/best-practices/prompt-caching#caching-in-the-batch-api)).

## Limitlar va xatolar

| Status | Sabab | Nima qilish |
|---|---|---|
| 400 | yomon kirish, `requests` oldinda, xususiy `callback_url`, batch-variantsiz model | `error.message`ni o'qing |
| 402 | taxminiy narx > balans (yoki GET'da yakuniy narx > balans) | kredit qo'shing / bo'ling |
| 403 | endpoint hisob-siyosati bilan bloklangan | sozlamalar |
| 404 | `provider.only`/allowlist/guardrail'da batch-provayder yo'q | provayder sozlamasi |
| 409 | ishlayotgan batch'ni o'chirish; BYOK kaliti o'chirilgan batch'ni o'chirish | kuting / kalitni yoqing |
| 410 | 30 kundan eski — natijalar o'chgan | tiklab bo'lmaydi |
| 413 | so'rovlar soni yoki 200 MB oshdi | bo'ling, inline PDF o'rniga URL |
| 422 | `:online` model yoki submit'da rad etiladigan feature | olib tashlang / sync |
| 429 | daqiqalik submit, parallel batch'lar yoki parallel so'rovlar limiti | ishlayotganlar tugashini kuting / 1 daqiqa |

Limit raqamlari upstream provayderlarga bog'liq, hisobga qarab farq qiladi va e'lon qilinmaydi — joriy qiymat `error.message`da ([manba](https://openrouter.ai/docs/guides/features/batch-api#limits)).

## Boshqa cheklovlar va ma'lumot

- Hududiy ma'lumot-rezidentligi yo'q — batch AQSh infratuzilmasida, faqat global `openrouter.ai` orqali.
- ZDR yo'q (30 kun saqlanadi) — ZDR talab qiladigan maxfiylik sozlamasida batch ishlamaydi.
- `session_id` bo'yicha Sessions guruhlash yo'q.
- DELETE javobi: `deletion.openrouter: "deleted"`, `deletion.upstream: {provider, status}` — `deleted` (Anthropic, Fireworks, Google AI Studio, Vertex, Mistral), `unsupported`, `not_applicable`. Provayder-fayllari (OpenAI, Mistral, DeepInfra, Morph, Alibaba, Parasail, xAI, Fireworks, AI Studio, Together-input, Vertex-output) ham o'chiriladi; 5xx → qayta yuboring (davom etadi); keyingi GET → 404 ([delete](https://openrouter.ai/docs/api/api-reference/batch/delete-a-batch)).
- Vertex BYOK: OpenRouter loyihangizda `or-batch-<project>-<region>` bucket yaratadi (30 kunlik lifecycle) yoki o'zingizning `bucket`; `gs://` rasm-URL'lar; ruxsatlar `aiplatform.batchPredictionJobs.*` + storage ([BYOK](https://openrouter.ai/docs/guides/overview/auth/byok)).

## 2026-10-29 o'zgarishlari

Changelog ([manba](https://openrouter.ai/docs/changelog)): **10-16** — `BatchObject`, `BatchListItem`, `BatchPaymentRequiredResponse` ga majburiy
`expires_at` va `provider` (javob-maydonlari, «No action needed»); **10-17** — `BatchSubmitBody.callback_url`; **10-14** — natija/javob xato-kodlariga
`permission_denied`; **10-10** — Messages-batch natijalarida `ORAnthropicToolSearchResult`. Ya'ni 10-22 faylidagi webhook va provayder-ko'chishi
tavsifi endi OpenAPI'da ham rasmiy.

Quickstart va qo'llanma (10-29 qayta o'qildi; 10-22 faylida bo'lmagan tafsilotlar):
- `expires_at` **`null`** bo'lishi mumkin — provayder qat'iy muddat bermasa. U provayder oynasidan olinadi va `created_at + completion_window` dan
  oshishi mumkin: ko'pchilik 24 soat, Google AI Studio 48 soat, Google Vertex 96 soat.
- **Inline fayllar kengaydi** (support orqali yoki «barcha hisoblarga rollout» bilan yoqilgan hisoblarda): PDF — Anthropic, DeepInfra, Google AI Studio,
  Google Vertex, Mistral, OpenAI (dekodlangan holda har fayl va har so'rov ≤ 20 MiB), xAI (≤ 17 MiB). Matn/CSV/Markdown/HTML — AI Studio va OpenAI
  Responses-modellarida, JSON — faqat OpenAI Responses. Rasm/audio/video inline-bayt hamon rad etiladi. Fayl o'zi aytgan turga mos bo'lishi shart
  (PDF `%PDF-` bilan boshlanadi, matn UTF-8). Yoqilmagan hisobda: «Inline base64 files are not enabled for this account in batch».
  (10-22 faylida: faqat Anthropic/DeepInfra, PDF.)
- Google Vertex rasm-URL: HTTPS, `.png/.jpg/.jpeg/.webp/.heic/.heif`, Google API / googleusercontent / Cloud Storage HTTPS hostlari emas.
  AI Studio'da ommaviy YouTube-URL `video_url` sifatida ishlaydi.
- Web search tool'ida `engine` faqat `auto` yoki `native` bo'lishi mumkin.
- `provider` faqat batch'ning **yuqori darajasida** ta'sir qiladi; so'rov `body` ichidagi `provider` batch'ni qotirmaydi (default provayderda ishlaydi).
- **BYOK-only** rejimda batch faqat o'z kalitlaringizda: fallback-only kalitlar ham sanaladi; Fireworks, Mistral, Sail Research va Claude Platform on AWS
  kalitlari batch'ga yaramaydi; mos kalit yo'q bo'lsa 202 emas, **404**. Anthropic US-region kaliti Claude 4.6+ da `inference_geo: "us"` yuboradi;
  Alibaba `endpoint_url` `/v1` bilan tugashi shart (aks holda 400); HTTP-sarlavhaga sig'maydigan belgili kalit → 400 (Vertex JSON-kaliti bundan mustasno).
- 404 ning yangi sababi: model batch-endpointlarining hammasi o'z kalitingizni talab qiladi va mos kalit sozlanmagan (xabar provayderlarni nomlaydi).
- Provayder ko'chishi: quickstart «keyingi eng arzon ruxsat etilgan provayder, **o'sha provayder narxi**» deydi, qo'llanma FAQ'i «o'xshash narxdagi
  keyingisi» deydi ⚠️ — taxmin uchun ko'chish narxni oshirishi mumkin deb hisoblang.
- Natija-sxemasi (`get-a-batch` OpenAPI, 10-29): chat-natijaning `body.usage` ida hamon `cost` yo'q; Responses va embeddings natijalarida `cost`
  (+ `cost_details`) bor. Batch-darajadagi `usage.cost` o'zgarmagan.
- Narxlar (jonli `/models`, 10-29): `:batch` modellar 71 ta (10-22: 75). UzExam modellari o'zgarmagan: `anthropic/claude-haiku-5.5:batch`
  0.05 / 0.25 (kesh 0.005), `deepseek/deepseek-v4.1-flash:batch` 0.05 / 0.15 (kesh 0.004), `google/gemini-3.1-flash-lite:batch` 0.125 / 0.75.
  Yangi: `openai/gpt-6.1-terra:batch` va `openai/gpt-6.1-terra-pro:batch` 0.50 / 2.50 (kesh 0.025). `deepseek-v4.1-flash-1017` da `:batch` yo'q.
- Hududiy domenlar (`eu.`/`us.openrouter.ai`) `:batch` variantlarni qabul qilmaydi — Batch API faqat `openrouter.ai` da
  ([site llms.txt](https://openrouter.ai/llms.txt)).

## 2026-11-17 o'zgarishlari

Qo'llanma (`batch-api.md`) deyarli o'zgarmagan: narx odatda 50 %, 24 soat (Vertex 96 soatgacha), 200 MB, cancel yo'q, ZDR yo'q, rasm/audio chiqish yo'q.
Quickstart ikki baravar kattalashgan. Yangi tafsilotlar:
- **Provayder tanlash:** default — eng arzon batch-provayder. Endi OpenRouter batch'larni narxi eng arzonidan **≤ 2×** bo'lgan provayderlar orasida
  taqsimlashi mumkin. Taqqoslash 5:1 kirish/chiqish aralashmasida qilinadi; arzonroq provayder ko'proq oladi, band provayder kamroq. Muqobil rejim:
  sog'lom bo'lsa hamma batch eng arzon provayderda qoladi. Sog'lom bo'lmasa (eng eski batch bir necha soat kutsa yoki xatolar ulushi katta) — keyingi arzoniga.
  ⚠️ Ya'ni yakuniy narx eng arzon provayder narxidan 2× gacha yuqori bo'lishi mumkin. `provider.only` + `allow_fallbacks: false` narxni qotiradi.
- `provider.sort` rad etiladi: «batch doim narx bo'yicha yo'naltiriladi».
- Rad etilgan provayder-muallif → submit'da 404 (sync bilan bir xil); bo'sh bo'lmagan «allowed authors» ro'yxati ham shunday ishlaydi.
- **Kontent-skrining:** rasm-skrining so'rovni rad etsa, batch 202 dan keyin `failed` bo'ladi («prohibited content»). Batch'dagi hech bir so'rov
  provayderga yuborilmaydi; qayta urinish foydasiz.
- Inline base64 **rasmlar** allowlist bo'yicha yoqiladi va batch-API'si buni o'qiy oladigan provayder kerak (10-29 da: rad etiladi edi).
- **Vertex BYOK `input`**: yoqilgan hisoblar `requests` o'rniga GCS'dagi fayl yoki jadvalni bera oladi (Vertex'ning o'z JSONL formatida). Natija
  `results` ga emas, o'z bucket/jadvalingizga yoziladi. Yangi xatolar: 400 (Vertex BYOK'ga tushmadi) va 403 (`input` yoqilmagan).
- Provayder kamroq natija qaytarsa, `request_counts.total` qabul qilingan sonni ko'rsatadi; yetishmaganlari `failed` deb sanaladi.
- Changelog 11-11: `BatchObject` ga yangi union-variant, `BatchSubmitBody` ga yangi enum qiymati — qaysi biri ekani ko'rsatilmagan ⚠️.

**Narxlar (jonli `/models?output_modalities=all`, 2026-11-17; `:batch` modellar 92 ta, 10-29: 71):**

| Model | Sync top $/M | Batch $/M (11-17) | 10-29 batch |
|---|---|---|---|
| `anthropic/claude-haiku-5.5:batch` | 0.10 / 0.50 | **0.05 / 0.25**, kesh 0.005 | o'sha |
| `deepseek/deepseek-v4.1-flash:batch` | 0.30 / 1.20 | **0.112 / 0.336**, kesh 0.00336 | 0.05 / 0.15 — **≈2,2× qimmatlashdi** |
| `deepseek/deepseek-v4.1-flash-1017:batch` | 0.036 / 0.50 | **0.036 / 0.15**, kesh 0.003 | **yo'q edi — yangi** |
| `google/gemini-3.1-flash-lite:batch` | 0.25 / 1.50 | 0.125 / 0.75 | o'sha |
| `google/gemini-3.5-flash-lite:batch` | 0.30 / 2.50 | 0.15 / 1.25 | — |
| `google/gemini-2.5-flash(-lite)` | — | `:batch` **yo'q** | yo'q |

Deepseek-v4.1-flash batch-narxi endi `deepinfra/fp8/flex` sync-endpointi narxiga teng (0.112/0.336). Batch'ni qaysi provayder bajarishi bu yerda
tekshirilmadi ⚠️. Arzon deepseek batch kerak bo'lsa — `-1017:batch` (0.036/0.15). Unda ham sifat A/B'si kerak.

## UzExam eslatmasi

- **10-29:** `provider` ni faqat batch'ning yuqori darajasiga qo'ying (body ichidagisi e'tiborsiz). Chat-natijada `cost` hamon yo'q — reconcile
  tokenlar × batch-narx bilan, jami esa batch `usage.cost` ga. Fon-OCR uchun batch'ga o'tish rejasi bo'lsa: `gemini-2.5-flash-lite` va
  `gemini-2.5-flash` ning `:batch` varianti **yo'q** (faqat `gemini-3.1-flash-lite:batch`).
- **AI Slides — interaktiv** (foydalanuvchi kutadi) → faqat sync. **Rasmlar** (seedream, eksportda sarfning 73 %) batch'da umuman qo'llanmaydi (rasm-chiqish yo'q). Ya'ni hozirgi OpenRouter sarfining katta qismiga batch tegmaydi.
- **Nomzodlar** (hech kim kutmaydigan ish):
  - Slides **lab**-yurishlari (modellarni sifat/narx bo'yicha solishtirish) — lekin batch kechikishni o'lchamaydi; latency-lab sync'da qoladi.
  - Kelajakdagi ochiq **galereya moderatsiyasi** (v2 yo'l xaritasi, opt-in) — e'lon qilingan dekalarni tungi batch'da klassifikatsiya qilish: `haiku-5.5:batch` (structured output bor) yarim narxda.
  - Ommaviy kontent ishlari (savol-tekshiruv, triaj) — faqat OpenRouter orqali yuritilsa; hozir ular boshqa provayderlarning to'g'ridan-to'g'ri yo'llarida ⚠️ tekshirilmagan (claude_api/openai_api batch fayllari bilan solishtiring).
- **Metering ehtiyoti** (`meter_call` qoidasi — pullik urinish HTTP'dan OLDIN yoziladi):
  - Batch uchun alohida yo'l kerak: submit'dan oldin taxminiy narx bilan yozuv (batch yoki har `custom_id` bo'yicha), yakunda `usage.cost × 1.055` bilan **solishtirish** (reconcile). Narx nol deb yozilmasin.
  - Har-natija `cost` OpenAPI'da yo'q — so'rov-boshi taqsimot tokenlar × batch-narx bilan; jami `usage.cost`ga moslash.
  - Natijalarni **30 kun** ichida (amalda darhol) bazaga yozib, keyin DELETE; 402-GET holatini (balans yetmasa natija yashirinadi) monitoring qiling.
  - Webhook-qabul: ommaviy HTTPS endpoint, imzoni xom body ustida `core.security.safe_compare` bilan tekshirish, `X-OpenRouter-Idempotency-Key`/event `id` bo'yicha idempotent navbat; pullik I/O biznes-tranzaksiya ichida emas.
  - `provider.only` + `allow_fallbacks: false` — natijani qayta ishlab chiqarish va narxni oldindan bilish uchun; `require_parameters` batch'da yo'q.
  - Maxfiylik: batch 30 kun saqlaydi va ZDR bermaydi — foydalanuvchi shaxsiy ma'lumoti bo'lgan matnni yuborishdan oldin baholang.

## Sources

- https://openrouter.ai/docs/guides/features/batch-api (10-22, 10-29, 11-17 qayta o'qildi)
- https://openrouter.ai/docs/batch-quickstart (10-22, 10-29, 11-17 qayta o'qildi)
- https://openrouter.ai/docs/changelog (10-10 → 10-17 batch yozuvlari)
- https://openrouter.ai/llms.txt (hududiy domenlarda `:batch` yo'q)
- https://openrouter.ai/docs/api/api-reference/batch/create-a-batch (qisman — OpenAPI dump, grep)
- https://openrouter.ai/docs/api/api-reference/batch/get-a-batch (qisman — OpenAPI dump, grep)
- https://openrouter.ai/docs/api/api-reference/batch/list-batches
- https://openrouter.ai/docs/api/api-reference/batch/delete-a-batch
- https://openrouter.ai/docs/guides/best-practices/prompt-caching
- https://openrouter.ai/docs/guides/overview/auth/byok
- https://openrouter.ai/docs/guides/features/logs
- https://openrouter.ai/docs/faq (`:batch` varianti)
- https://openrouter.ai/api/v1/models (jonli, 2026-10-22: 75 ta `:batch` model; 2026-10-29: 71 ta)
- https://openrouter.ai/api/v1/models?output_modalities=all (jonli, 2026-11-17: 92 ta `:batch` model)

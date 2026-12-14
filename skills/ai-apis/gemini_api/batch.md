# Gemini — Batch API, Flex va Priority (service tier'lar)

## Taqqoslash
| | Standard | Flex | Priority | Batch |
|---|---|---|---|---|
| Narx | to'liq | **−50%** | +75–100% | **−50%** |
| Kechikish | soniyalar–daqiqalar | daqiqalar (maqsad 1–15 min) | soniyalar | ≤24 soat (SLO) |
| Ishonchlilik | yuqori | best-effort (sheddable) | eng yuqori, non-sheddable | throughput uchun yuqori |
| Interfeys | sync | sync | sync | async |
| Rate limit | umumiy | umumiyga kiradi | alohida, default 0.3× standart | alohida |

## Batch API
- Hozircha **faqat generateContent** API (`models/{model}:batchGenerateContent`, `v1beta`).
- Kirish usullari:
  - **Inline**: `GenerateContentRequest` ro'yxati, umumiy hajm **< 20 MB**; natija `inlineResponses`.
  - **JSONL fayl** (Files API orqali yuklanadi, **≤ 2 GB**): har qator `{"key": "...", "request": {GenerateContentRequest}}`;
    natija JSONL, har qator `GenerateContentResponse` yoki xato-status, `key` bilan moslanadi.
- Har so'rovda odatdagi narsalar ishlaydi: `systemInstruction`, `generationConfig` (structured output),
  `tools` (masalan google_search), multimodal fayllar, `cached_content`.
- SDK: `client.batches.create(model="gemini-3.8-flash", src=<inline list | uploaded_file.name>, config={"display_name": ...})`;
  embeddinglar uchun `client.batches.create_embeddings(...)`.
- Holatlar: `JOB_STATE_PENDING`, `RUNNING`, `SUCCEEDED`, `FAILED`, `CANCELLED`, `EXPIRED`
  (48 soatdan ortiq pending/running → natijasiz tugaydi).
- Polling o'rniga **webhook**: `batch.succeeded` hodisasiga obuna (Webhooks API, imzolangan; signing secret saqlanadi).
- Natijalar **6 hafta** saqlanadi, keyin o'chadi. `list`, `cancel`, `delete` mavjud.
- Yaratish **idempotent emas** — bir xil so'rovni ikki marta yuborsangiz ikki job.
- Xato tekshiruvi: `batchStats.failedRequestCount` + har JSONL qatorini tekshirish.
- OpenAI-compat orqali ham batch yaratish/monitoring mumkin (fayl yuklash/yuklab olish esa genai SDK bilan).
- **Loglash (2026-10-26 dan):** `batchGenerateContent` ham yangi `store` defaultiga kiradi — 10-26 dan keyin yaratilgan paid loyihada
  batch so'rovlari AI Studio Logs'da default saqlanadi (55 kun). `store` — `GenerateContentRequest` maydoni, lekin batch ichida
  ishlatish misoli hujjatda yo'q (tekshirilmagan); ishonchli yo'l — loyiha darajasidagi tugma (safety-and-data.md).

### Batch limitlari
- Bir vaqtdagi batch job'lar: **100**; kirish fayli ≤ 2 GB; fayl saqlash ≤ 20 GB.
- **Enqueued tokens** (barcha faol job'lar bo'yicha, model kesimida):

| Model | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|
| Gemini 3.8 Flash | **3,000,000** | 400,000,000 | 1,000,000,000 |
| Gemini 3.6 Flash | 3,000,000 | 400,000,000 | 1,000,000,000 |
| Gemini 3.5 Flash-Lite | 10,000,000 | 500,000,000 | 1,000,000,000 |
| Gemini 3.1 Flash-Lite | 10,000,000 | 500,000,000 | 1,000,000,000 |
| Gemini 4 Argon | 5,000,000 | 500,000,000 | 1,000,000,000 |
| Gemini 4 Carbon | 5,000,000 | 500,000,000 | 1,000,000,000 |
| Gemini 4 Hydrogen | 3,000,000 | 400,000,000 | 1,000,000,000 |
| Gemini 3.1 Pro Preview | 5,000,000 | 500,000,000 | 1,000,000,000 |
| Gemini Embedding | 500,000 | 5,000,000 | 10,000,000 |

## Flex inference
- Oddiy sync so'rovga `"service_tier": "flex"` (REST body; SDK: `config={"service_tier": "flex"}`) qo'shish kifoya.
  API reference'da maydon `serviceTier`, qiymatlar `standard | flex | priority`. Faqat **v1beta**.
- Narx Batch bilan bir xil (−50%), lekin batch obyekti/polling yo'q — ketma-ket zanjirlar uchun qulay.
- Sheddable: band paytda **503** yoki **429**; **server standartga avtomatik o'tkazmaydi** (kutilmagan
  to'lovdan himoya) — mijoz retry (exponential backoff) qiladi.
- Navbatda turishi mumkin → client timeout **≥ 10 daqiqa**; `X-Server-Timeout` header (default 600 s).
- Umumiy rate limitga kiradi (Batch kabi kengaytirilgan limit bermaydi).
- **Vertex AI'da (Flex PayGo, Preview, hujjat 2026-10-28)** tanadagi `serviceTier` QABUL QILINADI-YU, e'tiborsiz qoladi
  (tier o'zgarmaydi, narx standart). Faqat sarlavha: `X-Vertex-AI-LLM-Request-Type: shared` +
  `X-Vertex-AI-LLM-Shared-Request-Type: flex` (birinchisisiz — avval Provisioned Throughput). Faqat `global` endpoint;
  modellar: 3.8 Flash va eskilari (3.7/3.6/3.5/3.1, 3.1 Pro Preview) — **Gemini 4 Argon YO'Q**; kutish ≤ 30 daq;
  qo'shimcha kvota 3000 QPM/model. Tasdiq: javob `usageMetadata.trafficType` = `ON_DEMAND_FLEX` (standart `ON_DEMAND`).
  UzExam: `content_import/ai_models._chat_gemini(service_tier='flex')`.
  Manba: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/flex-paygo

## Priority inference
- `"service_tier": "priority"`; faqat **Tier 2 va Tier 3** loyihalar.
- Limitdan oshgan trafik xato bermaydi — **standartga yumshoq tushiriladi** (javob `usageMetadata.serviceTier`da ko'rinadi).
- Default limit: modelning standart limitining 0.3×.

## Background execution / webhooks (Interactions API)
- Uzoq vazifalar uchun `background=true` (Deep Research va managed agentlar uchun majburiy); `store=false` bilan mos emas.
- Webhooks API: loyiha darajasida endpoint, imzolangan payload, signing secret rotatsiyasi.

## Gotchas
- Batch 3.8 Flash uchun Tier 1'da 3M enqueued token — katta importni bo'laklarga bo'ling.
- Batch "24 soat" — SLO, kafolat emas; ko'pincha tezroq.
- Flex 503 ni "outage" deb emas, kutilgan holat deb ishlang.

## Sources
- https://aistudio.google.com/docs/rate-limits#batch-api (2026-11-17)
- https://ai.google.dev/gemini-api/docs/batch-api
- https://ai.google.dev/api/batch-api
- https://ai.google.dev/gemini-api/docs/flex-inference
- https://ai.google.dev/gemini-api/docs/generate-content/flex-inference
- https://ai.google.dev/gemini-api/docs/priority-inference
- https://ai.google.dev/gemini-api/docs/generate-content/priority-inference
- https://ai.google.dev/gemini-api/docs/optimization
- https://ai.google.dev/gemini-api/docs/rate-limits
- https://ai.google.dev/gemini-api/docs/webhooks
- https://ai.google.dev/gemini-api/docs/background-execution
- https://ai.google.dev/api/webhooks
- https://ai.google.dev/gemini-api/docs/logs-datasets

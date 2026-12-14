# Batch, Flex, Fast, Ultrafast va background (service tier'lar)

> Holat: **2026-11-17** (11-17: Background 2h/8h chegirmali oynalar; `gpt-6.2-*` — Flex yo'q, Ultrafast 3× promo). Tier `service_tier` parametri bilan tanlanadi (Responses va Chat Completions):
> `auto` (default → loyiha sozlamasi, odatda `default`), `default`, `flex`, `fast` (= `priority`), `ultrafast` (faqat Responses), `scale`.
> Javobdagi `service_tier` — HAQIQATDA ishlatilgan tier (so'ralgandan farq qilishi mumkin; GPT-5.6 va eskida fast so'rov `priority` deb qaytadi).
> 2026-10-21 dan loyiha/tashkilot sozlamasida ruxsat etilgan tierlarni cheklash mumkin (Flex bo'limida).

## Taqqoslash

| Tier | Narx | Tezlik / kafolat | Qachon |
|---|---|---|---|
| Batch (`/v1/batches`) | **−50 %** | asinxron, ≤24 soat oyna | katta offline ishlar: regen, tasniflash, embedding, eval |
| Background `2h` / `8h` (11-17, beta) | **−30 % / −40 %** | asinxron Responses, Standard tier; Batch/Background limit pool | Batch'dan sodda (oddiy `/v1/responses`), 6.2/6.1-terra/6-luna |
| Flex (`service_tier: "flex"`) | **−50 %** (Batch narxida + kesh chegirmasi) | sinxron, lekin sekinroq; ba'zan `429 Resource Unavailable` (**haq olinmaydi**) | past ustuvor, lekin oddiy API oqimida qolishi kerak bo'lgan ishlar |
| Standard (`default`) | 1× | oddiy | |
| Fast (`fast`/`priority`) | **2×** | ≤2.5× tezroq, barqaror latency | foydalanuvchi kutayotgan interaktiv yo'l |
| Ultrafast (`ultrafast`) | **6×** (6.2 uchun 3× — 2027-02-28 gacha) | eng tez; `gpt-6.2-astra`, `gpt-6.2-sol`, `gpt-6-astra`, `gpt-6.1-sol`, Responses (WebSocket tavsiya) va Agents API (10-16) | juda latency-kritik agentlar |

## Batch API
- Kirish: `.jsonl`, har qatorda `custom_id` (unikal), `method`, `url`, `body` (oddiy endpoint parametrlari). **Bitta faylda bitta model.**
- Endpointlar: `/v1/responses`, `/v1/chat/completions`, `/v1/embeddings`, `/v1/completions`, `/v1/moderations`, `/v1/images/generations`, `/v1/images/edits`.
- Oqim: Files API'ga `purpose: "batch"` bilan yuklash → `POST /v1/batches` (`input_file_id`, `endpoint`, `completion_window: "24h"` — yagona qiymat, ixtiyoriy `metadata`) →
  holatni so'rash → `output_file_id` / `error_file_id` ni yuklab olish.
- Holatlar: `validating`, `failed`, `in_progress`, `finalizing`, `completed`, `expired`, `cancelling` (≤10 daq), `cancelled`.
- Natija tartibi kirish tartibiga MOS EMAS — `custom_id` bo'yicha bog'lang. Natija fayli 30 kundan keyin o'chadi.
- Muddat o'tsa (`expired`): bajarilgan so'rovlar uchun haq olinadi, qolganlari error-faylga yoziladi.
- Limitlar: batch'da ≤50 000 so'rov, fayl ≤200 MB (embeddings: ≤50 000 input jami); soatiga ≤2 000 batch yaratish;
  model bo'yicha **navbatdagi prompt-token limiti** (masalan Sol oilasi va `gpt-6.1-terra`: Build 3M, Launch 200M, Grow 15B; Luna: 20M / 1B / 15B).
  Batch limitlari sinxron RPM/TPM'dan **alohida pool** — sinxron limitni yemaydi. Output-token limiti yo'q.
- Narx: Standard'ning 50 % (cached input va ikkala cache write — 30m/12h — ham yarmi). GPT Image 2/2.5 ham batch'da −50 %.
- Natija fayli muddati: `output_expires_after: {anchor: "created_at", seconds}` (3 600 … 2 592 000 s, ya'ni 1 soat … 30 kun) — keraksiz natijani tezroq o'chirish uchun.

## Flex processing
- Faqat `service_tier: "flex"` qo'shish kifoya — kod oqimi o'zgarmaydi (stream ham ishlaydi).
- Beta; qo'llab-quvvatlovchi modellar pricing sahifasining Flex jadvalida (11-17): **`gpt-6.2-*` YO'Q**; `gpt-6-astra`, `gpt-6.1-sol`, `gpt-6.1-terra`, `gpt-6-sol`, `gpt-6-luna`, `gpt-5.6-*`, `gpt-5.5`, `gpt-5.4*`, `gpt-5.x`, `o3`, `o4-mini`.
- Timeout: SDK default 10 daqiqa — ko'paytiring; SDK `408` ni 2 marta o'zi qayta urinadi.
- `429 Resource Unavailable` → haq olinmaydi. Strategiya: eksponensial backoff bilan flex'da qayta urinish YOKI `service_tier: "auto"`/parametrsiz standartga tushish.
- ⚠️ Tier o'zgarishi kesh prefiks mosligini buzadi (`service_tier_changed`) — bir guruh so'rovlarda tierni barqaror tuting.
- Loyiha sozlamasida ruxsat etilgan tierlar cheklangan bo'lsa → `400 Invalid service_tier argument` (`invalid_request_error`, `param: service_tier`).
  2026-10-21 dan: Platform settings'da loyiha qaysi tierlardan foydalanishini tanlash, tashkilot darajasida esa barcha loyihalar uchun bloklash mumkin
  (loyiha tashkilot bloklagan tierni yoqa olmaydi). Cheklov `default`, `flex`, `priority` ga tegishli (`fast` = `priority`); `auto` yoki parametrsiz so'rov ham
  yechilgan tier taqiqlangan bo'lsa 400 oladi. Scale Tier bu siyosatdan tashqarida.

## Fast mode (sobiq Priority, 2026-07-30 dan nom)
- `service_tier: "fast"` yoki `"priority"`; yoki loyiha darajasida «Project Service Tier = Fast».
- Rate limit Standard bilan umumiy. **Ramp-rate**: trafik juda tez o'ssa ba'zi so'rovlar standart tezlik/narxga tushadi (`service_tier: "default"` qaytadi).
  Qoida: 1M TPM dan keyin har 15 daqiqada ≤50 % o'sish. Fast'da katta ETL/batch ishlatmang.
- Kesh chegirmasi Fast'da ham amal qiladi. Fine-tuned model va embeddings'da yo'q. Astra Fast'da latency SLA yo'q.
- Fast + EU data residency: `gpt-6.1-sol`, `gpt-6.1-terra`, `gpt-6-luna` — bor; `gpt-6-astra` va `gpt-6-sol` — **yo'q** (2026-10-29 your-data jadvali va
  `gpt-6-sol` model sahifasi; 10-18 dagi «`gpt-6-sol` da bor» yozuvi endi hujjatga zid).

## Ultrafast
- `gpt-6-astra` (2026-09-29) va `gpt-6.1-sol` (2026-10-08) uchun, Responses API, `service_tier: "ultrafast"`. Narx 6×. `gpt-6.1-terra` uchun yo'q (2026-10-29).
- 2026-10-16 dan Agents API'da ham: `agent.service_tier: "ultrafast"` (qo'llab-quvvatlanadigan model bilan). Chat Completions'da `ultrafast` qiymati yo'q.
- Residency: 6.1 Sol Ultrafast — US, EU va global; Astra Ultrafast — faqat US va global.
- Alohida rate limit: `gpt-6.1-sol` Build 1M / Launch 4M / Grow 40M TPM; Astra 0.5M / 1M / 5M.
- WebSocket rejimi (`/v1/responses` WS, `previous_response_id`) bilan foydasi maksimal.

## Background — chegirmali completion window (2026-11-17, public beta)
- Modellar: `gpt-6.2-astra`, `gpt-6.2-sol`, `gpt-6.1-terra`, `gpt-6-luna` (Responses API). Model token narxi `2h` — Standard'dan −30 %, `8h` — −40 %.
- So'rov: `background: true`, `background_options.completion_window: "2h" | "8h"` (`soonest` yoki yo'q = oddiy background, chegirmasiz), `stream` yo'q/false,
  **`service_tier: "default"`** (Standard shart; `auto` bo'lsa faqat API Standard'ni tanlasa chegirma).
- Rate limit: Batch API bilan umumiy **Batch/Background Rate Limit** (navbatdagi input token, yuborishda sanaladi); `soonest` — oddiy RPM/TPM.
- Ko'p bosqichli oqim: `background_options.continuation_id` (o'zingiz tanlagan ID) — keyingi so'rovlar navbatda ustunlik oladi; `response.completed` webhook'ni
  `webhook-id` bo'yicha dedup qiling; davomida bir xil model/tier/oyna/continuation_id va `previous_response_id`; javob muddati o'tsa tarixni `input`da yuboring.
- Batch'ga nisbatan: JSONL/fayl kerak emas, 2–8 soat (Batch ≤24 soat, −50 %). Flex bilan solishtirish: Flex −50 % lekin 6.2 da yo'q va 429 bo'lishi mumkin.

## Background mode (Responses)
- `background: true` → so'rov asinxron, `GET /v1/responses/{id}` bilan `queued`/`in_progress` tugaguncha so'rash; `POST .../cancel` (idempotent).
- `background` + `stream` → uzilgan oqimni `sequence_number` kursori bilan davom ettirish mumkin. TTFT sinxrondan yuqoriroq.
- ZDR/`store=false` da ham javob ~10 daqiqa diskda turadi (polling uchun). Uzoq reasoning (xhigh/max, deep research) uchun timeout muammosini yechadi.
  Modified Abuse Monitoring loyihalarida background javob polling'dan keyin faqat `store: true` ANIQ berilsa saqlanadi, aks holda ~10 daq da o'chadi.
- Narx — oddiy (`soonest`) background Standard narxida; chegirma faqat `2h`/`8h` oynada (yuqorida) yoki Flex/Batch.

## UzExam uchun xulosa
- **Editorial** (cron, foydalanuvchi kutmaydi): **Flex** eng oson — payload'ga bitta maydon, narx −50 %; 429'da standartga tushish.
  Batch faqat bir martalik katta ishlar uchun (savol-regen 4 688 savol kabi backfill'lar): fayl/polling infratuzilmasi kerak, 24 soat.
- **Mentor chat** (foydalanuvchi kutadi): Standard; Flex YO'Q (sekin + 429). Fast faqat o'lchangan latency muammosi bo'lsa (2× narx).
- Har urinish (flex 429 ham) `meter_call` orqali yozilsin; flex 429 hujjat bo'yicha undirilmaydi — `metadata`da tier va sababini saqlang.
- Loyiha tierlari cheklansa (10-21): mentor (`auto`/`default`) va editorial (`flex`) bitta loyihada bo'lsa, ikkala tier ham ruxsat ro'yxatida bo'lsin;
  `400 service_tier` — konfiguratsiya xatosi, qayta urinish emas.

## Sources
- https://developers.openai.com/api/docs/guides/batch
- https://developers.openai.com/api/docs/guides/flex-processing
- https://developers.openai.com/api/docs/guides/fast-mode
- https://developers.openai.com/api/docs/guides/ultrafast-mode
- https://developers.openai.com/api/docs/guides/background (11-17 «Use discounted completion windows»)
- https://developers.openai.com/api/docs/guides/rate-limits (Batch/Background Rate Limit)
- https://developers.openai.com/api/docs/guides/cost-optimization
- https://developers.openai.com/api/docs/pricing
- https://developers.openai.com/api/reference/resources/batches/methods/create
- https://developers.openai.com/api/reference/resources/chat (service_tier)
- https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create (service_tier qiymatlari)
- https://developers.openai.com/api/docs/guides/error-codes (400 service_tier, 2026-10-21)
- https://developers.openai.com/api/docs/guides/your-data (Fast/Ultrafast residency)
- https://developers.openai.com/api/docs/changelog (10-16 Agents API Ultrafast, 10-21 tier cheklovlari)

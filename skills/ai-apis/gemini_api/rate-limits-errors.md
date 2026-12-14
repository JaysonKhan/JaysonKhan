# Gemini — rate limit, tier, billing, xatolar va retry

## Rate limit o'lchovlari
- **RPM**, **TPM** (input), **RPD**; ba'zi modellarda TPD, rasm modellarida **IPM**. Istalgan biridan oshish → xato.
- Limit **loyiha (project) bo'yicha**, API kalit bo'yicha emas. **RPD Tinch okeani vaqti yarim tunda** (Toshkent bo'yicha
  qishda 13:00, yozda 12:00) yangilanadi.
- Aniq raqamlar hujjatda emas — AI Studio → Rate limit sahifasida (tier va hisob holatiga qarab dinamik).
  Preview/experimental modellarda qattiqroq.
- **Spend-based limit** (aylanma 10 daqiqalik oyna): Tier 1 **$10**, Tier 2 **$200** (2026-11-17 holati; 10-29 da $50 yozilgan edi), Tier 3 $200 → `429 RESOURCE_EXHAUSTED`.
- Hujjatda e'lon qilingan aniq limitlar (2026-11-17): `gemini-decision-1` — Free 200 RPM / 50k TPM / 10k RPD, Tier 1 1,500 / 1M / 50k,
  Tier 2 5,000 / 4M / cheksiz, Tier 3 15,000 / 10M / cheksiz; `gemini-omni-1.2-flash` — Tier 1 8 RPM / 40 RPD, Tier 2 16 / 200, Tier 3 40 / 2,000.
- Priority: alohida limit, default 0.3× standart. Flex: umumiy limitga kiradi. Batch: alohida (batch.md).
- **Built-in tool limitlari** (hujjat, 2026-10-29): Google Search grounding (Gemini 3+, Developer API, barcha paid tier'lar) —
  standart **1,500 RPD / loyiha**, Pacific yarim tunida yangilanadi. Oshirish: AI Studio → Rate limit → `generate_content_search_request_paid`
  yonidagi "Request more quota". Vertex AI'da standart kvota 1,000,000 query/kun.

## Usage tier'lar
| Tier | Shart | Oylik billing cap |
|---|---|---|
| Free | aktiv loyiha | — |
| Tier 1 | billing hisob ulangan (prepay ≥ $5) | **$250** |
| Tier 2 | $100 to'langan + birinchi to'lovdan 3 kun | $2,000 |
| Tier 3 | $1,000 to'langan + 30 kun | $20,000–100,000+ |

Tier 2/3 — billing hisobdagi **barcha Google Cloud** xarajatlari yig'indisi bo'yicha. Yuqoriga o'tish avtomatik (≤10 daqiqa).
Limit oshirish so'rovi — forma orqali, kafolat yo'q.

## Billing
- 2026-03-23 dan **Prepay** (oldindan kredit) va **Postpay** rejalari. Prepay: kredit 12 oyda kuyadi, qaytarilmaydi;
  balans **$0** bo'lsa shu billing hisobiga ulangan **barcha loyihalardagi barcha kalitlar birdan to'xtaydi** → HTTP **402**
  (qayta urinmang — kredit qo'shing yoki auto-reload yoqing).
- Spend cap: billing-hisob darajasida (yuqoridagi jadval) va loyiha darajasida (AI Studio → Spend; eksperimental, ~10 daqiqa kechikish bilan overage bo'lishi mumkin).
- Invoiced hisoblarda spend cap yo'q.

## generateContent xatolari (gRPC uslubi: `error.code`, `error.status`, `error.details[]`)
| HTTP | status | Ma'nosi / harakat |
|---|---|---|
| 400 | `INVALID_ARGUMENT` | noto'g'ri body/param (masalan 3.8 Flash'da `minimal`, prefilled model turn, budget+level birga) — retry qilmang |
| 400 | `FAILED_PRECONDITION` | free tier mamlakatda yo'q / billing o'chiq |
| 402 | `RESOURCE_EXHAUSTED` | Prepay kredit tugagan — retry qilmang |
| 403 | `PERMISSION_DENIED` | kalit noto'g'ri/sizgan/bloklangan, **cheklanmagan (unrestricted) standart kalit**, billing hisobida **to'lanmagan qarz** (AI Studio: "Payment needed"), loyiha suspend — retry qilmang |
| 404 | `NOT_FOUND` | fayl/resurs topilmadi (Files API 48 soatdan keyin o'chadi!) |
| 429 | `RESOURCE_EXHAUSTED` | RPM/TPM/RPD/spend limit — backoff |
| 499 | `CANCELLED` | klient ulanishni yopdi (timeout juda qisqa) |
| 500 | `INTERNAL` | ko'pincha juda uzun kontekst; retry / boshqa model |
| 503 | `UNAVAILABLE` | yuklama (Flex'da kutilgan holat) — backoff |
| 504 | `DEADLINE_EXCEEDED` | timeoutni oshiring |

### 429: kunlik vs daqiqalik
- **Interactions API** buni kod bilan ajratadi: `rate_limit_exceeded` (daqiqa/soniya), `quota_exceeded` (**kunlik** — reset kuting),
  `too_many_requests`; `payment_required` (402).
- **generateContent** hujjatlarida ikkalasi ham bitta `429 RESOURCE_EXHAUSTED`; farqlash usuli hujjatlanmagan.
  Amalda `error.details[]` dagi `google.rpc.QuotaFailure` / `RetryInfo` (quota nomida `PerDay` / `PerMinute`) ni o'qish kerak —
  bu **ushbu hujjatlarda tasdiqlanmagan**, prod javobida tekshiring.

### 403: loyiha cheklangan yoki to'lov kerak (troubleshooting, 2026-10-29)
- Billing hisobida o'tgan muddatli qarz bo'lsa — `403 PERMISSION_DENIED` ("outstanding balance") yoki AI Studio'da "Payment needed";
  qarz to'langach kirish **avtomatik** tiklanadi (yangi kalit kerak emas). Free tier'ga yaroqsiz loyihada yangi kalit yaratish yordam bermaydi
  (yaroqlilik loyiha darajasida) — paid tier'ga o'ting.
- Sizgan/bloklangan kalit → AI Studio'da yangi kalit. Loyiha yoki billing hisobi siyosat bo'yicha suspend qilinsa — Cloud Console xabarlari.
- `models.list` (`GET /v1beta/models`) faqat kalit mavjudligini tekshiradi: 200 qaytishi `generateContent`/`interactions` ishlashini
  kafolatlamaydi — health-check/smoke'ni kichik haqiqiy inference so'rovi bilan qiling.

## Generatsiya bloklari (finishReason / Interactions kodlari)
`SAFETY`, `RECITATION`, `LANGUAGE`, `PROHIBITED_CONTENT`, `SPII`, `BLOCKLIST`, `IMAGE_SAFETY` ..., `MALFORMED_FUNCTION_CALL`,
`UNEXPECTED_TOOL_CALL`, `TOO_MANY_TOOL_CALLS`, `MISSING_THOUGHT_SIGNATURE`, `MAX_TOKENS`.
API reference'dagi to'liq ro'yxatda yana: `CONTINUATION` (long decode: so'rov-cheklovi tugadi, javobdagi `continuationToken` bilan davom
ettiring — xato emas), `MALFORMED_RESPONSE`, `ESCALATION`, `PUP_LIMITED_DISABLED` (hisob Prohibited Use Policy sababli cheklangan —
retry foydasiz), `NO_IMAGE`, `IMAGE_PROHIBITED_CONTENT`, `IMAGE_RECITATION`, `IMAGE_OTHER`.

## Retry siyosati (hujjat tavsiyasi)
- Faqat 429, 408, 5xx ni qayta urining; 400/402/403 ni emas.
- Exponential backoff (1 s, 2 s, 4 s, 8 s …) + jitter + maks. urinishlar soni. Python SDK default: 4 marta, ~1 s → maks 60 s.
- Flex: client timeout ≥ 600 s; Gemini 4 Argon: ≥ 20 daqiqa.
- Yarim tundagi PT reset (Toshkentda kunduzi) — kunlik kvota tugasa retry foydasiz.

## Sources
- https://aistudio.google.com/docs/rate-limits (2026-11-17)
- https://ai.google.dev/gemini-api/docs/rate-limits
- https://ai.google.dev/gemini-api/docs/billing
- https://ai.google.dev/gemini-api/docs/api-errors
- https://ai.google.dev/gemini-api/docs/generate-content/api-errors
- https://ai.google.dev/gemini-api/docs/troubleshooting
- https://ai.google.dev/gemini-api/docs/google-ai-plans
- https://ai.google.dev/gemini-api/docs/available-regions
- https://ai.google.dev/gemini-api/docs/api-key
- https://ai.google.dev/gemini-api/docs/google-search
- https://ai.google.dev/gemini-api/docs/pricing
- https://ai.google.dev/api/generate-content

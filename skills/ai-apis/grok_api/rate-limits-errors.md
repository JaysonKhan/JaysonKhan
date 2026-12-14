# Grok — rate limitlar va xatolar

## Tierlar (2026-01-01 dan beri yig'ma to'lov bo'yicha; hech qachon pasaymaydi)
| Tier | Yig'ma to'lov |
|---|---|
| 0 | $0 |
| 1 | $50 |
| 2 | $250 |
| 3 | $1 000 |
| 4 | $5 000 |
| Enterprise | so'rov bo'yicha |

Hisob — prepaid kredit xaridi yoki to'langan invoyslar. Tierlar matn, embedding va voice modellariga tegishli; Imagine limitlari uchun sales@x.ai.

## Per-model limitlar (RPS / TPM) — 2026-11-17 da qayta tekshirildi, raqamlar o'zgarmagan (faqat `-quality` qatori retire tufayli olib tashlangan)
| Model | T0 | T1 | T2 | T3 | T4 |
|---|---|---|---|---|---|
| grok-4.7 / 4.6 / 4.5 | 150 / 50M | 172 / 53M | 208 / 60M | 312 / 74M | 500 / 100M |
| grok-4.3, 4.20-reasoning/non-reasoning, build-0.1 | 37 / 10M | 50 / 15M | 75 / 25M | 125 / 45M | 208 / 85M |
| grok-4.20-multi-agent | 9 / 2.5M | 12 / 3.7M | 18 / 6.2M | 31 / 11M | 56 / 21M |
| grok-imagine-image(-2.0) | 6 | 12 | 25 | 50 | 100 (RPS) |
| grok-imagine-video* | 10 | 20 | 39 | 79 | 158 (RPS) |
| grok-voice-3.0 (S2S) | 10 | 20 | 50 | 100 | 200 (parallel sessiya) |
| TTS | 50 RPS / 100 sess | 50 / 200 | 100 / 200 | 250 / 300 | 500 / 500 |
| STT | 10 RPS / 100 sess | 10 / 200 | 20 / 200 | 30 / 300 | 40 / 500 |

- RPS = RPM / 48 (kamida 2) — burst himoyasi: bir daqiqalik byudjetni bir soniyada sarflab bo'lmaydi.
- TPM'ga kiradi: prompt (matn/rasm/audio), completion, reasoning va **cached** tokenlar.
- Batch so'rovlar rate limitga kirmaydi; deferred — chat bilan bir xil limit.
- Management API orqali API-kalit darajasida qo'shimcha `qps`/`qpm`/`tpm` cheklov qo'yish mumkin (tpm oshsa yangi so'rovlar rad, jarayondagilar davom etadi).
- Joriy limitlar: console → Models sahifasi.

## Status kodlar
| Kod | Sabab | Nima qilish |
|---|---|---|
| 400 | noto'g'ri body/URL (sxema rad etilsa ham) | so'rovni tuzating; qayta urinmang |
| 401 | header yo'q yoki kalit noto'g'ri | `Authorization: Bearer <XAI_API_KEY>` |
| 403 | ruxsat yo'q (jamoa/kalit ACL, mTLS sertifikati) | admin |
| 404 | endpoint/model yo'q (masalan US endpoint'da mavjud bo'lmagan model; JSON `{"code":"not-found","error":"..."}`) | model nomi va base URL ni tekshiring |
| 405 | noto'g'ri HTTP metod | |
| 415 | noto'g'ri Content-Type (masalan images/edits multipart) | `application/json` |
| 422 | maydon formati noto'g'ri | |
| 429 | rate limit | eksponensial backoff |
| 202 | deferred natija hali tayyor emas (`/v1/chat/deferred-completion/{id}`, `/v1/images/{id}`) | keyinroq poll |
| 5xx | servis | backoff bilan qayta |

- Rasmiy tavsiya: **429 va 5xx ni** eksponensial backoff bilan qayta urining; 4xx (429 dan tashqari) — yo'q.
- WebSocket mode xatolari: `previous_response_not_found`, `websocket_connection_limit_reached` (59 daq).
- Kontekst oshib ketsa: `context_length_exceeded` (compaction sahifasida eslatiladi).
- Status sahifasi: https://status.x.ai (RSS `https://status.x.ai/feed.xml`).
- Har javobda `x-zero-data-retention: true|false` header.
- Usage-guideline buzilishi: generatsiya undiriladi; Responses'da generatsiyadan oldin ushlansa $0.05.
- `guidelines` (custom moderation) xatolari model ishga tushmasdan qaytadi: 422 — noma'lum `category`/`behavior`; 400 — takror kategoriya, `type` ≠ `"policy"`, multi-agent / deferred / (tool'siz so'rovda) `stop` yoki `n > 1`. Qayta urinmang — so'rovni tuzating.

## Sources
- https://docs.x.ai/developers/rate-limits
- https://docs.x.ai/developers/debugging
- https://docs.x.ai/developers/model-capabilities/text/best-practices
- https://docs.x.ai/developers/advanced-api-usage/websocket-mode
- https://docs.x.ai/developers/advanced-api-usage/regions
- https://docs.x.ai/developers/management-api-guide
- https://docs.x.ai/developers/pricing
- https://docs.x.ai/developers/advanced-api-usage/custom-moderation-controls

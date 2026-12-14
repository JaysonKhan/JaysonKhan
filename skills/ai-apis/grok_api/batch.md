# Grok — Batch API (va asinxron alternativalar) — holat: 2026-10-29

## Qisqacha
- Asinxron navbat; "ko'pchiligi 24 soat ichida" (best effort, kafolat yo'q).
- Batch so'rovlar **real-time rate limitlarga kirmaydi**.
- Chegirma **modelga bog'liq** (pricing, 2026-10-29): **−20%** (input, output, cached, reasoning hammasiga) — `grok-4.7`, `grok-4.6`, `grok-4.5`, `grok-4.3`, `grok-4.20-0309-reasoning`, `grok-4.20-0309-non-reasoning`, `grok-4.20-multi-agent-0309`. Ro'yxatda yo'q batch-mos modellar chegirmasiz (detail sahifada N/A).
- **`grok-build-0.1` Batch API'ni qabul qilmaydi** (model sahifasi «Not supported»). Qo'llanmaydigan model `not supported for batch processing` bilan rad etiladi; guide endi model ro'yxatini bermaydi — «har model sahifasiga qarang».
- ⚠️ **grok-4.7 / 4.6 / 4.5 holati o'zgardi:** 10-18 da model sahifalari «Not supported» edi, 10-29 da «Supported» + «20% discount». Lekin sitemap lastmod'i 10-05 bo'lgan ikki cookbook misoli hali «grok-4.7 batch'ni qabul qilmaydi» deydi. Amalda tasdiqlanmagan — dalillar `models-and-pricing.md` «Batch holati»; birinchi ishdan oldin 1 so'rovli sinov batch'i.
- Rasm/video generatsiyasi batch'da ishlaydi, lekin standart narxda; natijadagi media URL'lari **1 soatda** eskiradi.
- Server-side tool'lar va client-side function tool'lar batch'da ishlaydi (client tool → `tool_calls` qaytadi; keyingi qadam = yangi batch so'rovi).
- **ZDR yoqilgan jamoada Batch API ishlamaydi.**

## Endpointlar (`https://api.x.ai/v1`)
| Metod | Yo'l | Izoh |
|---|---|---|
| POST | `/batches` | `{"name": "..."}` yoki `{"name": "...", "input_file_id": "file-..."}` → `batch_id` |
| POST | `/batches/{batch_id}/requests` | `{"batch_requests":[{"batch_request_id":"id1","batch_request":{"responses":{...}}}]}` (yoki `chat_get_completion`) |
| GET | `/batches/{batch_id}` | `state.num_requests/num_pending/num_success/num_error/num_cancelled`, `expire_time` (guide uni `expires_at` deb ataydi; reference va JSON'da `expire_time`). Muddat o'tgach natijalar olinmaydi |
| GET | `/batches/{batch_id}/requests?limit=&pagination_token=` | har so'rov holati: pending/succeeded/failed/cancelled (limit ≤1000) |
| GET | `/batches/{batch_id}/results?limit=&pagination_token=` | natijalar (tartib kafolatlanmaydi → `batch_request_id` bilan moslang); natija tayyor bo'lishi bilan olinadi |
| POST | `/batches/{batch_id}:cancel` | qolgan pending'lar bajarilmaydi, tayyorlari qoladi |
| GET | `/batches?limit=` | ro'yxat |

Narx: `results[].batch_result.response.chat_get_completion.usage.cost_in_usd_ticks`; batch obyektida `cost_breakdown`.

## JSONL fayl rejimi
Har qator: `{"custom_id","method":"POST","url","body"}`; `url` ∈ `/v1/chat/completions`, `/v1/responses`, `/v1/images/generations`, `/v1/images/edits`, `/v1/videos/generations`, `/v1/videos/edits`, `/v1/videos/extensions`. Bitta faylda aralash mumkin. Files API ga yuklab, `input_file_id` bilan batch yarating. Fayl ≤ **200 MB**, ≤ **50 000** so'rov; fayl-batch "sealed" (keyin so'rov qo'shib bo'lmaydi); bitta noto'g'ri qator → butun batch bekor.

## Limitlar
- Batch yaratish: ≤ **2/sek** jamoaga.
- Bitta so'rov payload ≤ **25 MB**.
- add-requests chaqiruvlari: ≤ **1000 / 30 sek** (jamoa bo'yicha, rolling).
- >100 000 so'rovli batch throttling qilinishi mumkin.
- `safety_identifier` batch'da qo'llanadi.

## Cookbook'dan amaliy kuzatuvlar (2026-10)
- Sinov batch'lari ~40 s – 2 daqiqada tugagan; kafolat baribir faqat «ko'pchiligi 24 soatda». Batch rejimi kechikishni o'lchamaydi.
- Batch'ning asosiy foydasi — rate limitga kirmasligi (minglab so'rovda); chegirma ikkinchi darajali.
- JSONL fayl API'ga SDK default'larisiz boradi → `/v1/responses` body'larida `store: false` ni o'zingiz yozing (aks holda javoblar 30 kun saqlanadi).
- Fayldan yaratilgan batch dastlabki bir necha soniyada 0 ta so'rov ko'rsatadi (fayl o'qilmoqda) → SDK `batches.wait()` erta qaytishi mumkin; `num_requests` fayldagi songa yetguncha kuting.
- Natijani tayyor bo'lishi bilan o'qing (3–10 s polling); har natijada `cost_in_usd_ticks` (1e10 tick = $1). Batch natijalari Chat Completions formatida keladi (SDK uni response obyekti emas, oddiy JSON qilib beradi) — sxema bilan o'zingiz validatsiya qiling.
- Batch'ni bekor qilish: hali bajarilmagan so'rovlar undirilmaydi.

## Alternativalar
| Usul | Qachon | Narx |
|---|---|---|
| Deferred Chat Completions (`"deferred": true`) | ulanishni ushlab turmaslik; natija `GET /v1/chat/deferred-completion/{request_id}` (tayyor bo'lmasa **202**), **bir marta**, **24 soat** ichida | standart, chegirma yo'q; rate limit chat bilan bir xil; ZDR'da yo'q |
| Async client (`AsyncOpenAI`, `xai_sdk.AsyncClient`) | parallel real-time | standart; rate limitdan oshmaydi |
| Rasm `deferred: true` | `GET /v1/images/{request_id}` polling (pending=202, done/failed=200) yoki webhook `image.generation.completed` | standart |

## Sources
- https://docs.x.ai/developers/advanced-api-usage/batch-api
- https://docs.x.ai/developers/pricing#batch-api-pricing
- https://docs.x.ai/developers/rest-api-reference/inference/batches
- https://docs.x.ai/developers/models/grok-4.7
- https://docs.x.ai/developers/advanced-api-usage/deferred-chat-completions
- https://docs.x.ai/developers/advanced-api-usage/async
- https://docs.x.ai/developers/faq/security
- https://docs.x.ai/cookbook/examples/reasoning-effort-evals, https://docs.x.ai/cookbook/examples/reviews-to-themes

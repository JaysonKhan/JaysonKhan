# Grok — kechikish va ilg'or rejimlar: streaming, priority, WebSocket, compaction, deferred, custom moderation (holat: 2026-10-29)

## Streaming
- `"stream": true` — SSE; matn chiqaradigan barcha modellarda (rasm-generatsiyada yo'q).
- Reasoning modellarda klient timeout'ini oshiring (hujjat: ≥900 s). Chat Completions'da usage/narx faqat `stream_options.include_usage: true` bilan oxirgi chunk'da. Responses'da yakuniy `response.completed` (yoki `response.incomplete`) event to'liq javob + usage'ni olib keladi.
- Function call streaming'da bitta chunk'da keladi.
- Kesh streaming bilan ishlaydi; birinchi bo'sh token = kesh qidiruvi + prefill.

## Priority Processing
- `service_tier: "priority"` (Chat Completions va Responses; rasm/video/batch'da yo'q). Rezervatsiya kerak emas.
- Narx **2×** (barcha token turlari; kesh chegirmasi oldin). Javobdagi `service_tier` haqiqiy tierni ko'rsatadi — `"default"` qaytsa standart narx.
- Reference'da `"fast"` qiymati ham bor ("Fast va Priority o'zaro almashadi").
- Foydalanuvchi kutayotgan yo'l uchun; fon ishlariga — Batch.

## WebSocket mode (Responses)
- Bitta uzoq ulanish orqali `/v1/responses`; har turda faqat yangi `input` + `previous_response_id`. Agentik ko'p-tool yuklamalarda ~**20%** past end-to-end kechikish (ichki benchmark).
- `store=false` va ZDR bilan ishlaydi (holat ulanish xotirasida).
- Ulanish turlarni **ketma-ket** bajaradi (multiplex yo'q); parallel uchun ko'p ulanish. Maksimal **59 daqiqa**.
- `generate: false` bilan "warmup" (holatni tayyorlash, model ishlamaydi).
- Xatolar: `previous_response_not_found`, `websocket_connection_limit_reached`.

## Context Compaction
- `POST /v1/responses/compact` → `{"id":"cmp_...","object":"response.compaction","output":[{"type":"compaction","encrypted_content":"..."}],"usage":{"input_tokens","output_tokens","dropped_message_count"}}`.
- Siqilgan item'ni keyingi so'rov boshiga **o'zgartirmay** qo'ying, yangi turlarni keyin qo'shing. Blob'ni parse/tahrir qilmang; DB'da saqlash mumkin.
- Kontekst sig'imidan oshgan suhbatni qutqarmaydi; bir chaqiruvda bitta compaction; qayta-compaction mumkin. Compaction ham token sarflaydi — tez-tez qilinsa kichikroq model tavsiya.
- Responses `context_management` maydoni hozircha "parsed but not yet executed".
- xai_sdk: `chat.compact()` (in-place), `client.chat.compact_context(...)`.
- Cookbook o'lchovi (2026-10): qisqa suhbatda compaction tejamdan qimmat (xulosa + reasoning output narxida, keyingi tur keshdan atigi 128 token o'qiydi); item'dan oldingi hamma narsa, shu jumladan `instructions`, tashlab yuboriladi — system prompt'ni item'dan keyin qo'ying. Raqamlar: `caching.md` «Cookbook o'lchovlari».

## Custom Moderation Controls — `guidelines` (2026-10)
- Chat Completions va Responses so'roviga (xai_sdk'da `chat.create`) `guidelines` massivi: har element `{"type": "policy", "category": "<kategoriya>", "behavior": "decline"}`. Hozircha yagona `behavior` — `decline`. Ro'yxatga kiritilmagan kategoriya modelning default moderatsiyasida qoladi.

| `category` | `decline` nima qiladi |
|---|---|
| `nsfw` | jinsiy ishora/jinsiylashtirilgan suhbatdan qochadi; ta'limiy va klinik savollarga javob beradi |
| `violence` | grafik zo'ravonlik tasvirlamaydi; tarix va yangiliklarni grafik tafsilotsiz yoritadi |
| `profanity` | so'kinmaydi; faqat so'kinish so'ralsa yoki so'rov juda haqoratli bo'lsa rad etadi |

- Grok qoidaga yozish jarayonida o'z so'zi bilan amal qiladi; javob shakli o'zgarmaydi (alohida «blocked» maydoni yo'q). SpaceXSI xatti-harakat tafsilotlarini vaqt o'tishi bilan o'zgartirishi mumkin.
- Faqat o'zi yuborilgan so'rovga ta'sir qiladi → butun suhbat uchun har turda yuboring (xai_sdk `chat.create` uni saqlab, har `sample` da yuboradi).
- OpenAI Python SDK'da `extra_body={"guidelines": [...]}`; JS SDK oddiy parametr sifatida yuboradi; Chat Completions'da `messages` bilan bir darajadagi top-level maydon.
- Ishlamaydi (model ishga tushmasdan **400**, xabar model yoki opsiyani aytadi): multi-agent modellar (`grok-4.20-multi-agent`), deferred completions; server-side tool'siz va fayl biriktirmasiz so'rovda `stop` yoki `n > 1` bilan birga.
- Xatolar: **422** — noma'lum `category`/`behavior` (javob to'g'ri qiymatlarni sanaydi); **400** — bir kategoriya ikki marta, `type` ≠ `"policy"`, yoki qo'llab bo'lmaydigan so'rov. xai_sdk noma'lum qiymatda so'rovdan oldin `ValueError`, qolganlarida gRPC `INVALID_ARGUMENT`.
- Narx: hujjatda qo'shimcha to'lov aytilmagan (oddiy token narxi).
- UzExam: hozir ishlatilmaydi. Chat Completions zaxira yo'limizda ham ishlaydi; qo'shilsa `stop` / `n > 1` bilan birga yubormaslik kerak (400).

## Deferred va async
- Deferred Chat Completions (`deferred: true`) — natija 24 soat ichida **bir marta** olinadi; tayyor bo'lmasa 202. Faqat REST va xai_sdk.
- Async parallel so'rovlar (`AsyncOpenAI`, `xai_sdk.AsyncClient`) — rate limit doirasida.

## Multi-agent (beta)
`grok-4.20-multi-agent`: 4 yoki 16 agent (effort orqali), faqat Responses/xai_sdk; client function'lar yo'q; `max_tokens` qo'llanmaydi; barcha sub-agent tokenlari va tool chaqiruvlari undiriladi.

## Sources
- https://docs.x.ai/developers/model-capabilities/text/streaming
- https://docs.x.ai/developers/advanced-api-usage/priority-processing
- https://docs.x.ai/developers/advanced-api-usage/websocket-mode
- https://docs.x.ai/developers/advanced-api-usage/context-compaction
- https://docs.x.ai/developers/advanced-api-usage/deferred-chat-completions
- https://docs.x.ai/developers/advanced-api-usage/async
- https://docs.x.ai/developers/model-capabilities/text/multi-agent
- https://docs.x.ai/developers/cost-tracking
- https://docs.x.ai/developers/advanced-api-usage/custom-moderation-controls
- https://docs.x.ai/developers/rest-api-reference/inference/chat-completions, https://docs.x.ai/developers/rest-api-reference/inference/responses (`guidelines`)
- https://docs.x.ai/developers/release-notes
- https://docs.x.ai/cookbook/examples/prompt-caching

# Responses API va Chat Completions (holat, oqim, WebSocket, compaction, token sanash)

> Holat: **2026-11-17** (migratsiya qo'llanmasi endi `gpt-6.2-astra` misollari bilan; «Chat Completions qo'llab-quvvatlanadi, yangi loyihalar uchun Responses tavsiya» — o'zgarmagan; 11-17: background 2h/8h chegirma faqat Responses). OpenAI yangi loyihalar uchun **Responses API**ni tavsiya qiladi; Chat Completions qo'llab-quvvatlanadi, lekin
> yangi imkoniyatlar (built-in tools, diagnostika, prewarm, 12 soatlik kesh, configuration_update, Ultrafast, multi-agent) asosan Responses'da.
> Assistants API **2026-08-26 da o'chirildi** (→ Responses + Conversations).

## Farqlar (amaliy)
| | Chat Completions (`POST /v1/chat/completions`) | Responses (`POST /v1/responses`) |
|---|---|---|
| Kirish | `messages[]` | `input` (satr yoki typed Items) + top-level `instructions` |
| Chiqish | `choices[].message` | `output[]` Items (`message`, `reasoning`, `function_call`, …); SDK `output_text` |
| Bir nechta variant | `n` | yo'q (alohida so'rovlar) |
| Structured output | `response_format: {type: "json_schema", json_schema: {...}}` | `text.format: {type: "json_schema", strict, schema, name}` |
| Max output | `max_completion_tokens` (`max_tokens` eskirgan) | `max_output_tokens` |
| Reasoning | `reasoning_effort` | `reasoning: {effort, summary, mode, context}` |
| Tool calling + reasoning | GPT-5.4+ da faqat `reasoning_effort: "none"` bilan; Astra / 6.1 Sol / 6.1 Terra'da umuman yo'q | to'liq |
| Built-in tools (web/file search, code interpreter, computer use, MCP, image gen, shell) | yo'q (faqat maxsus search modellari, deprecated) | bor |
| Holat | qo'lda tarix yuborish | `previous_response_id`, Conversations API, yoki qo'lda Items |
| Saqlash | migratsiya qo'llanmasi: «yangi akkauntlarda default saqlanadi»; yangi `create` referensi: `store` default `false` (distillation/evals uchun) → aniq `store: false` bering | default saqlanadi (30 kun); `store: false` |
| Kesh | GPT-5.6+ `prompt_cache_options` bor, `ttl` faqat `"30m"` | + `"12h"` (2026-10-20), prewarm, diagnostika; ichki testda kesh-utilizatsiyasi **40–80 % yaxshiroq** |
| Usage | `prompt_tokens`, `completion_tokens`, `prompt_tokens_details.{cached_tokens, cache_write_tokens}` | `input_tokens`, `output_tokens`, `input_tokens_details.{cached_tokens, cache_write_tokens, cache_write_tokens_details}`, `output_tokens_details.reasoning_tokens` |

Hujjat: reasoning modellari Responses'da yaxshiroq ishlaydi (SWE-bench'da +3 % bir xil promptda).

## Chat Completions `create` referensi (alohida sahifa: 10-18 da 404 edi, 10-29 da bor) — e'tiborli maydonlar
- `model` enum boshida: `gpt-6-astra`, `gpt-6.1-sol`, `gpt-6.1-terra`, `gpt-6-sol`, `gpt-6-luna` … `reasoning_effort`: `none` … `max`, default `medium` (qo'llanishi modelga bog'liq).
- `prompt_cache_options {mode: implicit|explicit, ttl: "30m"}` (GPT-5.6+, ≤4 write, oxirgi 80 breakpoint ko'riladi); `prompt_cache_breakpoint {mode: "explicit", ttl}` —
  developer/system/user text part'larida, rasm/audio/fayl part'larida ham. `ttl` so'rov darajasida faqat `"30m"` (12h — Responses; `prompt-caching.md`).
- `prompt_cache_retention` (`in_memory` | `24h`) — **deprecated** → `prompt_cache_options.ttl` (eskisi maksimal saqlash, yangisi minimal umr; mustaqil).
- `prompt_cache_key` — `user` o'rnini bosadi; `safety_identifier` ≤128 belgi (xesh tavsiya); `user` maydoni almashtirilmoqda.
- `service_tier`: `auto` (default) | `default` | `flex` | `scale` | `priority` | `fast` — `ultrafast` yo'q; `fast` so'rovi javobda `priority` bo'lib qaytadi.
- `store`: default `false` (distillation/evals uchun saqlash). `moderation {model, policy: {input|output: {mode: "score" | "block"}}}` — inline moderatsiya
  (`block` rejimi referensda bor, qo'llanmada hali tavsiflanmagan; Responses referensida ham shunday).
- `verbosity` (`low`/`medium`/`high`, default `medium`), `web_search_options`, `prediction`, `n` (1–128). Eskirgan: `max_tokens` → `max_completion_tokens`,
  `functions`/`function_call` → `tools`/`tool_choice`.
- `stream_options {include_usage, include_obfuscation}`: usage oxirgi chunk'da; oqim uzilsa yakuniy usage kelmasligi mumkin (metering uchun muhim).
- Usage: `prompt_tokens_details {cached_tokens, cache_write_tokens, audio_tokens, image_tokens, text_tokens}`,
  `completion_tokens_details {reasoning_tokens, accepted_prediction_tokens, rejected_prediction_tokens, audio_tokens, text_tokens}`.
- Responses referensida qo'shimcha: `access_programs.cyber` (`standard` | `daybreak_blue` | `daybreak_red`; ruxsatsiz Daybreak → 403).

## Holat (conversation state)
- `previous_response_id`: oldingi javob kontekstini (reasoning bilan) OpenAI tortadi; **top-level `instructions` meros o'tmaydi** — har safar qayta yuboring.
- Conversations API: doimiy suhbat obyekti (itemlar: xabar, tool chaqiriq, natija).
- Stateless (`store: false` yoki ZDR): reasoning itemlari `encrypted_content` bilan qaytadi (default) — keyingi so'rovga **butun `output`ni** o'zgartirmay qaytaring.
- Response obyektlari default 30 kun saqlanadi.
- Function calling'da oxirgi user xabaridan keyingi barcha reasoning + function_call + output itemlarini tegmay qaytaring.

## Streaming
- `stream: true` → SSE. Responses: semantik hodisalar (`response.created`, `response.output_text.delta`, `response.completed`, `error`, …).
- Chat Completions: `stream_options: {"include_usage": true}` → usage oxirgi chunk'da (`choices` bo'sh), so'ng `data: [DONE]`.
- Oqim boshlangandan keyingi xato stream-hodisa sifatida keladi; chiqish iste'mol qilingandan keyin so'rovni avtomatik takrorlamang (ikki marta to'lov).
- Moderation natijalari (inline `moderation`) faqat butun javob tugagach keladi.

## WebSocket mode (Responses)
- Doimiy ulanish `/v1/responses` ga; har navbat `response.create` hodisasi, faqat inkremental input + `previous_response_id`.
- 20+ tool chaqiriqli zanjirlarda ~40 % gacha tezroq. `generate: false` — holatni oldindan isitish.
- `stream_id` bilan bitta ulanishda parallel suhbatlar: ≤16 faol javob, ≤32 nomlangan stream. Ulanish limiti **60 daqiqa** (`websocket_connection_limit_reached`).
- `store=false`/ZDR'da keshdan tushgan id → `previous_response_not_found` (to'liq kontekst bilan qayta yuboring).

## Compaction
- Server-side: `context_management` + `compact_threshold` — kontekst chegaradan oshsa server siqadi. Mustaqil endpoint: `POST /v1/responses/compact` (stateless, ZDR-friendly).
- Compaction prefiksni o'zgartiradi → keyingi so'rovda kesh-reuse kamayadi (umumiy token baribir kamroq bo'lishi mumkin).
- `configuration_update` itemlari bilan avtomatik compaction birga ishlamaydi.

## Token sanash
- `POST /v1/responses/input_tokens` — `responses.create` bilan bir xil payload; aniq `input_tokens` (toollar, sxemalar, rasm, PDF bilan). Kesh minimal 1 024 tokenni tekshirish uchun qulay.
- Output hisobiga ko'rinmas formatlash tokenlari ham kiradi; `max_output_tokens`/`max_completion_tokens` ular bilan birga cheklaydi.
- Reasoning modellarida max output'ni kichik qo'ysangiz `status: incomplete`, `reason: max_output_tokens` — ko'rinadigan matnsiz to'lov bo'lishi mumkin. Boshlashda ≥25 000 zaxira tavsiya.

## Boshqa foydali parametrlar
- `safety_identifier` — oxirgi foydalanuvchining barqaror xesh-id'si (eski `user` o'rniga; `user` → `safety_identifier` + `prompt_cache_key`).
- `text.verbosity` — `low`/`medium`/`high`.
- `moderation: {model: "omni-moderation-latest"}` — generatsiya bilan birga input/output moderatsiya natijalari (2026-06-04 dan).
- Reusable prompt obyektlari (`v1/prompts`) **2026-11-30 da o'chadi** — promptni kodda saqlang.
- So'rov tanasini siqish (gzip) — ≤128 MiB, dekompressiya ≤100×.

## UzExam eslatmasi
Bizning OpenAI chaqiriqlarimiz (`apps/mentor/llm.py` `_complete_openai`/`_stream_openai`, `apps/content_import/ai_bench.py` `_ttt_openai`,
`apps/content_import/ai_models.py` JSON-yo'li — `response_format: json_object` + `reasoning_effort`) — **Chat Completions**, toolsiz.
Bu `gpt-6.1-sol` va `gpt-6.1-terra` uchun ruxsat etilgan yo'l (tool calling yo'qligi sababli). Responses'ga o'tish majburiy emas; kesh uchun
Chat Completions'dagi `prompt_cache_options`/`prompt_cache_breakpoint` (faqat 30m) yetarli. Responses foydasi: 12 soatlik kesh, diagnostika (`comparison_response_id`),
prewarm va hujjatdagi 40–80 % kesh yaxshilanishi — o'lchab ko'rishga arziydi. Shaxsiy kontekst ketadigan mentor so'rovlarida `store: false` ni aniq bering
(hujjatlardagi default ziddiyati sababli).

## Sources
- https://developers.openai.com/api/docs/guides/migrate-to-responses
- https://developers.openai.com/api/docs/guides/conversation-state
- https://developers.openai.com/api/docs/guides/streaming-responses
- https://developers.openai.com/api/docs/guides/websocket-mode
- https://developers.openai.com/api/docs/guides/compaction
- https://developers.openai.com/api/docs/guides/token-counting
- https://developers.openai.com/api/docs/guides/production-best-practices
- https://developers.openai.com/api/reference/resources/responses/methods/create
- https://developers.openai.com/api/reference/resources/chat
- https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create

# Grok — prompt caching (holat: 2026-10-29)

## Asosiy faktlar
- **Avtomatik**: opt-in kerak emas, `cache_control` yo'q, yozish (write) uchun qo'shimcha to'lov yo'q.
- Kesh **xabarlar massivining boshidan** prefiks bo'yicha ishlaydi: boshidagi aynan bir xil xabarlar keshdan, qolgani qayta hisoblanadi.
- Chegirma (grok-4.7): input $2.00 → cached **$0.50** (−75%); long-context (≥200k) da $4.00 → $1.00. grok-4.3/4.20: $1.25 → $0.20 (−84%); grok-4.5: $2.00 → $0.30.
- Kesh **server bo'yicha** saqlanadi; TTL e'lon qilinmagan — yuk yoki restart'da istalgan payt o'chishi mumkin. Kafolat yo'q.
- Barcha `grok` til modellarida mavjud. Streaming va tool/function-calling bilan ishlaydi (prefiksga tool natijalari ham kiradi).
- Chiqish sifatiga ta'sir qilmaydi; faqat prefill tezlashadi (TTFT pastroq).
- Cached tokenlar ham **TPM limitiga kiradi** (faqat arzonroq undiriladi).

## Hit-rate'ni oshirish (eng muhim)
| API | Mexanizm |
|---|---|
| Chat Completions | HTTP header `x-grok-conv-id: <barqaror id>` (yoki body `prompt_cache_key` — reference bo'yicha `x-grok-conv-id` ga uzatiladi) |
| Responses API | body `prompt_cache_key: "<id>"` |
| gRPC (xai_sdk) | metadata `("x-grok-conv-id", "<id>")` |

Bu kalit bir suhbatning so'rovlarini **bitta serverga** yo'naltiradi. Hujjat ochiq aytadi: kalitsiz so'rovlar ko'pincha "cache-cold" serverga tushib, to'liq narx to'lanadi. UUID yoki sessiya ID mos. Reference (2026-10): Chat Completions'dagi body `prompt_cache_key` «best-effort sticky routing» — `x-grok-conv-id` ga uzatiladi, `/v1/responses` dagi bilan bir xil. Cookbook o'lchovi buni yumshatadi: kalit hitni **ehtimolroq** qiladi, kafolat emas (pastga qarang).

## Keshni nima buzadi
- Oldingi xabarni tahrirlash, o'chirish yoki tartibini almashtirish (faqat oxiriga qo'shing).
- **Reasoning modellarda** oldingi javobning reasoning qismini qaytarmaslik — keshning №1 buzuvchisi. Yechim: Responses'da `reasoning.encrypted_content` item'larini o'zgartirmay `input` ga qaytarish yoki `previous_response_id` bilan zanjir. (Chat Completions'da shifrlangan reasoning uchun maydon yo'q.)
- Boshqa endpoint (global ↔ `us.api.x.ai`) — kesh o'tishi kafolatlanmagan.
- Turli `x-grok-conv-id` yoki uni yubormaslik → boshqa server, kesh yo'q (ataylab miss qilish usuli ham shu).
- Statik kontentni (system prompt, few-shot, hujjatlar) boshiga qo'ying; o'zgaruvchan (sana, user nomi) oxiriga.

## Usage'da qanday ko'rinadi
- Chat Completions: `usage.prompt_tokens_details.cached_tokens` (shuningdek `text_tokens`, `image_tokens`, `audio_tokens`); `prompt_tokens` cached'ni **o'z ichiga oladi** (`text_tokens` = cached + non-cached).
- Responses: `usage.input_tokens_details.cached_tokens`; reasoning — `usage.output_tokens_details.reasoning_tokens`.
- Yozish-hisoblagichi (cache_write) yo'q — yozish bepul.
- `cached_tokens == 0` doimiy bo'lsa: conv-id yuborilyaptimi va oldingi xabarlar o'zgarmayaptimi tekshiring. Ko'p turli suhbatda u har turda o'sishi kerak.
- Batch natijalarining `debug_output` bloki `cache_read_count`/`cache_write_count` kabi maydonlarni ko'rsatadi (reference).

## Cookbook o'lchovlari (2026-10; `grok-4.7`, low effort, 30 xabarli suhbat, ~2 100 tokenlik qo'llanma har promptda)
| Kuzatuv | Raqam |
|---|---|
| Kesh birligi | **128 tokenlik bloklar** — cached soni doim 128 ga karrali; promptning oxirgi to'liq bo'lmagan bloki har doim yangi |
| Joriy vaqt **system prompt boshida** | keshdan o'qilgan input 3% (vaqt oxirgi xabar boshida bo'lsa 87%); narx 2.2–2.9× (bir yurishda $0.270 vs $0.117) |
| `prompt_cache_key` bilan | band paytda ham 3 turda miss bo'lgan |
| `prompt_cache_key` siz | baribir inputning 64–95% i keshdan — kalit tasodifiy «sovuq» serverga tushish ehtimolini kamaytiradi xolos |
| Reasoning item'lari qaytarilmasa | keyingi turdagi hit Grok'ning oxirgi javobi boshlangan joyda to'xtaydi (Responses: `toInput()` / `encrypted_content`) |
| TTFT | 2.4k–6.9k tokenli promptda kesh deyarli farq qilmagan (median 0.6–0.7 s); band paytda 80 s gacha |
| Compaction (3 marta) | 1.4 / 1.7 / 3.3 cent, 19 / 29 / 53 s; xulosa 600–1 800 token + 2 600 gacha reasoning token (output narxida), promptdan faqat 600–900 token olib tashlangan; keyingi tur keshdan atigi 128 token o'qigan (~3× qimmat tur) → suhbat 1.4× qimmatga tushgan |

- Hisob-kitob qoidasi: kesh bilan har 10 000 olib tashlangan token har turda ~0.5 cent tejaydi → compaction faqat turlari xulosadan ko'p marta katta uzun suhbatlarda yoki kontekst sig'imiga sig'ish uchun foydali.
- Compaction item'dan **oldingi** hamma narsa (shu jumladan `instructions`) API tomonidan tashlab yuboriladi → statik system prompt'ni item'dan **keyin** qo'ying. Compaction javobida narx maydoni yo'q, uning `output_tokens` reasoning tokenlarni o'z ichiga olmaydi.
- UzExam uchun: insho/mentor promptlarida sana, vaqt, foydalanuvchi ismi kabi o'zgaruvchilar system prompt boshida bo'lmasin — oxirgi user xabariga qo'ying; rubrika va statik qism oldinda.

## Narx formulasi (grok-4.7, <200k)
`cost = (prompt − cached)·$2/1M + cached·$0.50/1M + (completion + reasoning)·$6/1M`

Aniq summani taxmin qilmasdan `usage.cost_in_usd_ticks / 1e10` dan oling.

## Bog'liq: Context Compaction
Uzun suhbatni `POST /v1/responses/compact` bilan bitta shifrlangan `compaction` item'ga siqish — keyingi chaqiruv faqat siqilgan kontekst uchun to'laydi (compaction chaqiruvining o'zi ham token sarflaydi). Batafsil: `latency-and-advanced.md`.

## Sources
- https://docs.x.ai/developers/advanced-api-usage/prompt-caching
- https://docs.x.ai/developers/advanced-api-usage/prompt-caching/how-it-works
- https://docs.x.ai/developers/advanced-api-usage/prompt-caching/maximizing-cache-hits
- https://docs.x.ai/developers/advanced-api-usage/prompt-caching/multi-turn
- https://docs.x.ai/developers/advanced-api-usage/prompt-caching/usage-and-pricing
- https://docs.x.ai/developers/advanced-api-usage/prompt-caching/best-practices
- https://docs.x.ai/developers/model-capabilities/text/best-practices
- https://docs.x.ai/developers/rest-api-reference/inference/chat-completions
- https://docs.x.ai/cookbook/examples/prompt-caching

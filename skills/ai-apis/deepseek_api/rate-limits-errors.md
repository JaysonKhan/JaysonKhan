# DeepSeek — Rate limit, izolyatsiya va xato kodlari

> Holat: 2026-10-18.

## Concurrency (RPM/TPM emas!)

| Model | Bir vaqtdagi so'rovlar (hisob bo'yicha) |
|---|---|
| `deepseek-flash` | 2500 |
| `deepseek-v4-pro` | 500 |

- So'rov yuborilgandan javob tugaguncha bitta «concurrent» hisoblanadi; barcha API kalitlari bitta hisob limitini bo'lishadi. Oshsa — **HTTP 429**.
- Kengaytirish so'rovi bepul (biznes ehtiyojiga qarab).
- Kengaytirilgan hisoblarda har `user_id` uchun ham alohida limit (flash 2500, v4-pro 500; bo'sh id — alohida maxsus id).
- (2024 e'londagi «concurrency/rate limiti yo'q» iborasi eskirgan.)
- Search/Fetch: alohida 5 QPS har biri.

## `user_id`
- Chat Completions: tana maydoni `user_id` (SDK: `extra_body`); Anthropic: `metadata.user_id`; Responses: `user`.
- Format `[a-zA-Z0-9\-_]+`, ≤ 512. Vazifasi: kontent-xavfsizlik, **KV-kesh izolyatsiyasi**, rejalashtirish izolyatsiyasi. Maxfiy ma'lumot qo'ymang (UzExam: `telegram_id` emas, xeshlangan ichki ID).

## Keep-alive
- Javob kutilayotganda server ulanishni ushlab turadi: non-stream — bo'sh qatorlar, stream — `: keep-alive` SSE izohlari. O'z parseringiz bo'lsa ularni o'tkazib yuboring.
- **10 daqiqa ichida inference boshlanmasa server ulanishni yopadi.** HTTP timeout'ni shunga moslang (UzExam gunicorn `--timeout 180`; uzun bulk ishlarni web-so'rovda emas, management command'da qiling).

## Xato kodlari

| Kod | Ma'nosi | Harakat |
|---|---|---|
| 400 | Noto'g'ri format (masalan tools bilan `reasoning_content` qaytarilmagan, `stream_options` `stream`siz, thinking + `tool_choice: required`) | xabarni o'qib so'rovni tuzating |
| 401 | Noto'g'ri API kalit | kalitni tekshiring |
| 402 | Balans tugagan | to'ldiring — qayta urinmang |
| 422 | Noto'g'ri parametr | tuzating |
| 429 | Concurrency/QPS oshdi | backoff bilan qayta urinish, parallelizmni kamaytiring |
| 500 | Server xatosi | qisqa kutib qayta urinish |
| 503 | Server haddan tashqari band | qisqa kutib qayta urinish |

Qo'shimcha: `finish_reason = "insufficient_system_resource"` (resurs yetishmadi) va `"aborted"` — 200 javob ichida keladi; ularni ham qayta urinish/fallback sababi deb oling. Holat sahifasi: https://status.deepseek.com/.

## Sources
- https://api-docs.deepseek.com/quick_start/rate_limit
- https://api-docs.deepseek.com/quick_start/error_codes
- https://api-docs.deepseek.com/api/create-chat-completion
- https://api-docs.deepseek.com/guides/search
- https://api-docs.deepseek.com/news/news0802

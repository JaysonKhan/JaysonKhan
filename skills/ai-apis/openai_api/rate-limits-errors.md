# Rate limitlar, usage tier'lar, spend limitlar va xatolar

> Holat: **2026-11-17**. 2026-10-06 dan usage tier'lar 5 tadan **3 taga** soddalashtirildi: Build, Launch, Grow. RPM/TPM raqamlari 11-17 da o'zgarmagan.

## Usage tier'lar
| Tier | Shart (jami kredit xaridi) | Oylik usage limiti |
|---|---|---|
| Free | ruxsat etilgan geografiya | $100 |
| Build | $5 | $500 |
| Launch | $100 | $5 000 |
| Grow | $500 | $200 000 |
Tier avtomatik ko'tariladi. Limitlar tashkilot VA loyiha darajasida (foydalanuvchi emas); ba'zi oilalar «shared limit»da.

## Standard rate limitlar (yangi modellar)
| Tier | Astra / Sol / Terra (RPM / TPM) | Luna (RPM / TPM) |
|---|---|---|
| Build | 5 000 / 1 000 000 | 5 000 / 2 000 000 |
| Launch | 10 000 / 4 000 000 | 10 000 / 10 000 000 |
| Grow | 15 000 / 40 000 000 | 30 000 / 180 000 000 |
- `gpt-6.1-terra` (10-26) va `gpt-6.2-astra`/`-sol` (11-17) «Astra / Sol / Terra» ustunida (6.1-terra batch queue 3M / 200M / 15B token; 6.2 sahifalarida batch queue ko'rsatilmagan).
- **Batch/Background Rate Limit** (11-17 nomi): model bo'yicha navbatdagi jami input tokenlar; Batch job'lari va `2h`/`8h` background so'rovlarga tegishli,
  yuborishda sanaladi, job tugagach bo'shaydi. `soonest` background — oddiy RPM/TPM.
- Metrikalar: RPM, RPD, TPM, TPD, IPM, audio-daqiqa. Qaysi biri birinchi tugasa.
- TPM hisobiga `max_tokens`/`max_output_tokens` ham kiradi (taxminiy input + max output) — keraksiz katta qo'ymang.
- Keshlangan tokenlar ham TPM'ga hisoblanadi. Muvaffaqiyatsiz so'rovlar ham limitga kiradi.
- Ultrafast — alohida limitlar; Batch — alohida pool (navbatdagi token limiti). Long-context uchun alohida limit bo'lishi mumkin.
- Vector store ingest: 300 so'rov/daq har store'ga.

## Headerlar
`x-ratelimit-limit-requests`, `x-ratelimit-limit-tokens`, `x-ratelimit-remaining-requests`, `x-ratelimit-remaining-tokens`,
`x-ratelimit-reset-requests`, `x-ratelimit-reset-tokens`, loyiha limitida `x-ratelimit-*-project-tokens`; `Retry-After` (soniya) — 429 va 503 da bo'lishi mumkin.

## Spend limitlar (2026-07-22 dan)
- **Spend alert** — faqat xabarnoma. **Hard spend limit** (tashkilot yoki loyiha, oylik) — yetganda so'rovlar `429` qaytaradi
  (`organization_spend_limit_exceeded` / `project_spend_limit_exceeded`). OpenAI tomonidan belgilangan usage limiti alohida (`organization_usage_limit_exceeded`).
- API kalitlarga muddat (expiration) qo'yish va maksimal umr siyosati (2026-09-10), kalit yaratishni cheklash (2026-09-15).

## Xato kodlari
| HTTP | type / code | Ma'nosi | Nima qilish |
|---|---|---|---|
| 400 | `invalid_request_error`, `param: service_tier` | so'ralgan YOKI yechilgan tier loyihada ruxsat etilmagan (2026-10-21 dan loyiha/tashkilot cheklovi; `default`, `flex`, `priority` ga tegishli, `fast` = `priority`; `auto`/parametrsiz so'rov ham tushishi mumkin; Scale Tier tashqarida) | ruxsat etilgan tier yoki loyiha sozlamasi; retry foydasiz |
| 401 | — | noto'g'ri kalit, tashkilot a'zosi emas, **IP allowlist'da yo'q** | kalit/IP |
| 403 | — | qo'llab-quvvatlanmagan mamlakat | — |
| 429 | `credit_balance_exhausted` (type `insufficient_quota` bo'lishi mumkin) | prepaid kredit tugagan (bepul ChatGPT-kreditlar ham, sotib olingani ham) | kredit qo'shish / Auto Recharge; **qayta urinish foydasiz** |
| 429 | `rate_limit_exceeded` | RPM/TPM limit | `Retry-After` + jitter |
| 429 | `rate_limit_error` / **`slow_down`** (2026-09-02 dan) | trafik juda TEZ o'sdi (limit ichida bo'lsa ham) | `Retry-After`, keyin sekin oshirish: 1M TPM dan keyin har 15 daq ≤+50 % |
| 429 | `*_spend_limit_exceeded`, `organization_usage_limit_exceeded` | spend/usage limit | limitni o'zgartirish |
| 429 | Flex «Resource Unavailable» | flex sig'imi yo'q — **undirilmaydi** | backoff yoki standartga |
| 500 | — | server xatosi | qisqa kutib qayta |
| 503 | `service_unavailable_error` / **`server_is_overloaded`** | model vaqtincha band | `Retry-After`, ortib boruvchi kechikish |
WebSocket: `previous_response_not_found`, `websocket_connection_limit_reached` (60 daq).

## Qayta urinish qoidalari (hujjat tavsiyasi)
- `Retry-After` minimal kutish; bo'lmasa eksponensial backoff + jitter; urinishlar soni va umumiy vaqtni cheklang.
- SDK o'zi 429/503 ni qayta uradi — o'z retry'ingiz bo'lsa SDK retry'ni o'chiring (ko'paytirilgan so'rovlar).
- Billing/quota/spend xatolarini qayta urmang. Oqim boshlangandan keyin xato bo'lsa avtomatik replay qilmang.
- 2026-09-02 o'zgarishi: avval 503 `slow_down` bo'lgan holatlar endi 429 `slow_down`; overload — 503 `server_is_overloaded`. Ikkalasini ham ushlang.
- Ramp-rate'ga muntazam tushadigan Enterprise trafigi uchun: GPT-5.6+ — Reserved Tier, eskilari — Scale Tier; `slow_down` ishlovi baribir o'zgarmaydi.

## ChatGPT obunachilari uchun bepul API-kreditlar (2026-10-28)
- Pro: $100 / $200 / $500 tarifiga mos oyiga $100 / $200 / $500. Business: Standard o'rni uchun $20, Premium o'rni uchun $100; workspace bo'yicha ≤ $500/oy
  (yillik oldindan to'lovda ≤ $6 000, bir martada beriladi). Birinchi grant sikl qoldig'iga proporsional.
- Shart: kamida 7 kunlik pullik Pro/Business (trial/bepul obuna emas); obuna egasi = API tashkiloti egasi, bir xil e-mail. ChatGPT yoki Platform Billing'dan bir marta ulanadi.
- Ishlatilmagan kredit billing-sikl oxirida yonadi; avval bepul, keyin sotib olingan kredit sarflanadi; API to'lov usuli shart emas.
  Ikkalasi tugasa — `429 credit_balance_exhausted`. Kredit faqat ulangan tashkilotga; rate limit'lar odatdagidek tashkilot tier'i bo'yicha.
- Qamrov: Responses, Agents API (hosted sandbox ham), Decisions, GPT-Live/Realtime, Images, built-in toollar va ularning saqlash haqi; API-kalit orqali Codex — yo'q.

## UzExam eslatmasi
`apps/mentor/llm.py::_stream_openai` stream ichidagi `error.type/code` ni ajratadi (`_is_quota_error`). `slow_down` (429) va `server_is_overloaded` (503) ni
quota bilan aralashtirmaslik kerak: birinchilari vaqtinchalik → zaxira provayderga o'tish to'g'ri, `credit_balance_exhausted` esa admin alerti.
`400` + `param: service_tier` (10-21 tier cheklovi) ham konfiguratsiya xatosi — retry emas, admin alerti.

## Sources
- https://developers.openai.com/api/docs/guides/rate-limits
- https://developers.openai.com/api/docs/guides/error-codes
- https://developers.openai.com/api/docs/guides/spend-limits
- https://developers.openai.com/api/docs/guides/chatgpt-api-credits
- https://developers.openai.com/api/docs/models/gpt-6.1-terra
- https://developers.openai.com/api/docs/guides/production-best-practices
- https://developers.openai.com/api/docs/guides/fast-mode
- https://developers.openai.com/api/docs/changelog

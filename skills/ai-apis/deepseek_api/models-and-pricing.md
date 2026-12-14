# DeepSeek — modellar va narxlar

> Holat: 2026-11-17. Manba sahifalar 2026-10-18 da o'qilgan; 10-29 va 11-17 da pricing, Change Log va `/models` qayta tekshirildi — model-ID, token narxlari, peak soatlari, concurrency va deprecation o'zgarmagan. 11-13 dan pricing sahifasiga **tool / fayl / ovoz narxlari** qo'shilgan (pastda «Qo'shimcha xizmatlar narxi»).

## Endpoint va model nomlari

| Parametr | Qiymat |
|---|---|
| OpenAI-format base_url | `https://api.deepseek.com` (Chat Completions `/chat/completions`, Responses `/responses`, `/models`, `/files`, `/user/balance`) |
| Beta base_url | `https://api.deepseek.com/beta` — FIM, chat prefix completion, `strict` tool-mode uchun majburiy |
| Anthropic-format base_url | `https://api.deepseek.com/anthropic` (`/v1/messages`, `/v1/files`) |
| Auth | `Authorization: Bearer <key>` (Anthropic yuzasida `x-api-key`) |

Hozir faqat **ikkita** model-ID qabul qilinadi (Chat Completions `model` enum):

| `model` | Ichki versiya (10-18 = 10-29) | Kontekst | Max output | Rasm | Default effort |
|---|---|---|---|---|---|
| `deepseek-flash` | DeepSeek-V4.1-Flash-1017 (552B MoE; kirishda 8B, chiqishda 16B aktiv) | 1 048 576 | 393 216 (384K) | ha (text+image) | `high` |
| `deepseek-v4-pro` | DeepSeek-V4-Pro-0813 (1.6T / 49B aktiv) | 1 048 576 | 393 216 | yo'q | `high` |

- Ikkalasi ham thinking (default) va non-thinking rejimini, JSON Output, tool calls, Responses API, Anthropic API, chat prefix completion'ni qo'llaydi; FIM faqat non-thinking rejimda.
- `deepseek-flash` — barqaror alias: ichidagi model almashsa ham nom o'zgarmaydi (10-17 da V4.1-Flash → V4.1-Flash-1017, narx o'zgarmadi). Ya'ni versiya «muzlatilmagan» — sifat-regressiya testini model almashganda qayta yurgizish kerak (`system_fingerprint` / `model` maydonini log qiling).
- Eski nomlar `deepseek-v4-flash`, `deepseek-v4-flash-vision-exp` hali qabul qilinadi, lekin V4.1-Flash-1017 ga yo'naltiriladi va Flash narxida hisoblanadi.
- `deepseek-chat`, `deepseek-reasoner` — **2026-07-24 15:59 UTC dan butunlay o'chirilgan** (qarang `changelog.md`).
- `GET /models` endi boy metadata qaytaradi: `context_window`, `max_output_tokens`, `input_modalities`, `effort.supported_levels` (`low/high/max`), `effort.default_level`, `api_capabilities.anthropic_messages.system_prompt_update` (`deepseek-flash` = `in-history`, `deepseek-v4-pro` = `leading-only`).

## Token narxlari (USD / 1M token)

| | deepseek-flash peak | flash off-peak | deepseek-v4-pro peak | v4-pro off-peak |
|---|---|---|---|---|
| Input, cache HIT | 0.006 | 0.003 | 0.044 | 0.022 |
| Input, cache MISS | 0.30 | 0.15 | 1.32 | 0.66 |
| Output (reasoning ham shu yerda) | 1.20 | 0.60 | 3.96 | 1.98 |

- **Off-peak = peak'ning aynan yarmi** (2026-08-16 16:00 UTC dan amalda; V4.1 narxlari 2026-09-10 04:00 UTC dan).
- **Peak soatlari:** dushanba–juma, 01:00–04:00 va 06:00–10:00 **UTC** (= Toshkent 06:00–09:00 va 11:00–15:00). Qolgan barcha vaqt, butun dam olish kunlari va Xitoy davlat bayramlari to'liq off-peak. Peak/off-peak so'rov vaqti bo'yicha aniqlanadi deb tushuniladi — hujjat uzun so'rov chegarada qanday hisoblanishini aytmaydi.
- Cache hit narxi miss narxining **2 %** i (flash: 0.006 vs 0.30) — boshqa provayderlarning odatiy 10 %idan ancha arzon. Cache yozish uchun ustama YO'Q, saqlash bepul.
- Rasm tokenlari matn tokenlari bilan bir xil narxda (rasm ≤ 1024 token; `vision-and-files.md`).
- Search / Fetch API: har biri **$0.75 / 1000 muvaffaqiyatli so'rov** (`search-fetch.md`).

### Qo'shimcha xizmatlar narxi (2026-11-13 dan pricing sahifasida; token narxidan TASHQARI)

| Xizmat | Birlik | Narx |
|---|---|---|
| Qidiruv (matn, rasm) — Search API yoki `deepseek_web_search` tool | 1 000 qidiruv | $0.75 |
| Sahifa o'qish — Fetch API, `deepseek_read_url`, chuqur qidiruvda ochilgan sahifa | 1 000 fetch | $0.75 |
| Fayl parsing (Files API `text_recognition` / `rich_layout_recognition`) va OCR API | 1 000 sahifa | $0.225 |
| TTS (`/v1/tools/tts`) | 10 000 belgi | ro'yxat $0.45, **vaqtinchalik −50 % = $0.225** (tugash sanasi aytilmagan) |
| ASR (`/v1/tools/asr`) | 1 soat audio | ro'yxat $0.116, **vaqtinchalik −50 % = $0.058** |

- Web tool'da: bitta search-chaqiruvdagi har query alohida sanaladi; natijasiz/xato qidiruv bepul; rasm-qidiruvda har rasm 1 + model tanlagan har hudud yana 1. Chuqur qidiruvda bir sahifani qayta ochish, ichida yurish, `find_in_page` bepul (`search-fetch.md`).
- `safety_check: high` tekshiruv tokenlari **output narxida** (`safety_tokens`); input rad etilib 400 bo'lsa input tokenlari cache-hit narxida undiriladi (`app-features.md`).
- Suhbat sarlavhasi (`title`) bepul. Oddiy matn/jadval/e-kitob yuklash (`user_data`) bepul.
- Yechish tartibi: avval granted (bonus) balans, keyin to'ldirilgan balans. DeepSeek narxni ogohlantirmasdan o'zgartirish huquqini saqlaydi.
- **10-29 tekshiruvi:** jadval 10-18 dagi bilan aynan bir xil (sahifa matnining sha256'i o'zgarmagan): flash $0.006 / $0.30 / $1.20, v4-pro $0.044 / $1.32 / $3.96 (peak; hit / miss / output), off-peak = 50%, peak — dushanba–juma 01:00–04:00 va 06:00–10:00 UTC (Xitoy davlat bayramlari to'liq off-peak), concurrency 2500 / 500. V4.1-Pro hali chiqmagan.
- ⚠️ **URL tuzog'i (10-29):** slashsiz `https://api-docs.deepseek.com/quick_start/pricing` endi «Your First API Call» sahifasini qaytaradi (canonical = bosh sahifa); narx jadvali faqat `https://api-docs.deepseek.com/quick_start/pricing/` (oxirida `/`) da. `tools/sync_docs.py` dagi «changed» signali shundan — narx o'zgarmagan.

## Token hisoblash

- Taxminiy nisbat: 1 inglizcha belgi ≈ 0.3 token, 1 xitoycha belgi ≈ 0.6 token. O'zbek (lotin) matni uchun rasmiy nisbat yo'q — haqiqiy son faqat javobdagi `usage`dan.
- Offline tokenizer: hujjatdagi `deepseek_tokenizer.zip` demo.
- `usage` maydonlari: `prompt_tokens` (= `prompt_cache_hit_tokens` + `prompt_cache_miss_tokens`), `prompt_tokens_details.cached_tokens` (= hit), `completion_tokens` (reasoning'ni ham o'z ichiga oladi), `completion_tokens_details.reasoning_tokens`, `total_tokens`.

## Balans

`GET /user/balance` → `is_available`, `balance_infos[]{currency (CNY|USD), total_balance, granted_balance, topped_up_balance}` (qiymatlar satr). 402 xatosidan oldin monitoring uchun foydali.

## UzExam eslatmasi

`apps/content_import/ai_bench.py` `TTT_PRICES` dagi `deepseek-flash (0.30, 1.20, 0.006)` va `deepseek-v4-pro (1.32, 3.96, 0.044)` 10-18 va 10-29 holatida ham **peak narxlarga aynan mos** — o'zgartirish kerak emas. Ledger/metering peak'ni «ship» sifatida yozadi (`provider_tariff_basis = peak_list_ceiling; off_peak_half_price`), ya'ni off-peak ishlarda haqiqiy xarajat hisoblanganidan 2× kam bo'ladi.

- **11-17 tekshiruvi:** token jadvali yana aynan bir xil (flash 0.006/0.30/1.20, v4-pro 0.044/1.32/3.96 peak; off-peak 50 %; peak Du–Ju 01:00–04:00 va 06:00–10:00 UTC, Xitoy davlat bayramlari to'liq off-peak; concurrency 2500/500). `GET /models` sxemasi o'zgarmagan (`deepseek-flash` → `name: DeepSeek-V4.1-Flash`, effort `low/high/max`, default `high`). V4.1-Pro hali yo'q. Yangi ilova-imkoniyatlari (web tool, fayl parsing, safety, title) **faqat `deepseek-flash`** da.

## Sources
- https://api-docs.deepseek.com/quick_start/pricing/ (10-29: oxiridagi `/` bilan; slashsiz URL boshqa sahifani beradi)
- https://api-docs.deepseek.com/news/news261113
- https://api-docs.deepseek.com/guides/web_tools
- https://api-docs.deepseek.com/guides/ocr
- https://api-docs.deepseek.com/guides/tts
- https://api-docs.deepseek.com/guides/asr
- https://api-docs.deepseek.com/updates
- https://api-docs.deepseek.com/
- https://api-docs.deepseek.com/api/list-models
- https://api-docs.deepseek.com/quick_start/token_usage
- https://api-docs.deepseek.com/api/get-user-balance
- https://api-docs.deepseek.com/news/news260910
- https://api-docs.deepseek.com/news/news260813

# DeepSeek API — UzExam ichki bilim bazasi

> **Holat: 2026-11-17** (10-18 da barcha sahifalar o'qilgan; 11-17 da barcha 56 sahifa qayta hash'landi, mazmuniy o'zgarganlari va 14 yangi sahifa o'qildi; `manifest.json` — URL + sha256, 70 yozuv).
> Manba: https://api-docs.deepseek.com/ (sitemap 70 URL, `/zh-cn` siz). ⚠️ `tools/sync_docs.py` sitemap'dagi 12 yangi sahifani ko'rmagan — yangilashda sitemap'ni ham solishtiring.
> Matnlar o'z so'zlarimiz bilan qisqartirilgan; aniq raqam/parametr nomlari manbadagidek.

## Fayllar

| Fayl | Mavzu |
|---|---|
| [models-and-pricing.md](models-and-pricing.md) | `deepseek-flash` / `deepseek-v4-pro`, peak/off-peak narxlar, token, balans |
| [caching.md](caching.md) | Avtomatik disk-kesh, hit qoidalari, `prompt_cache_hit_tokens` |
| [json-and-tools.md](json-and-tools.md) | `response_format: json_object`, tool calls, `strict` (Beta) |
| [reasoning.md](reasoning.md) | Thinking mode, `reasoning_effort`, `reasoning_content` qaytarish qoidasi |
| [fim-and-prefix.md](fim-and-prefix.md) | FIM `/completions`, chat prefix completion (Beta) |
| [compatibility.md](compatibility.md) | Chat Completions parametrlari, Anthropic va Responses moslik jadvali, agent integratsiyalari |
| [vision-and-files.md](vision-and-files.md) | Rasm kirishi, limitlar, Files API |
| [search-fetch.md](search-fetch.md) | Search / Fetch API (QPS 100 / 25) + model ichidagi web tool'lar (`deepseek_web_search`, `deepseek_read_url`, 11-13) |
| [app-features.md](app-features.md) | 11-13: `safety_check`, `title`, `latest_reminder`, TTS, ASR (o'zbek yo'q) |
| [rate-limits-errors.md](rate-limits-errors.md) | Concurrency limitlari, `user_id`, keep-alive, xato kodlari |
| [changelog.md](changelog.md) | Relizlar va deprecation jadvali |
| `manifest.json` | O'qilgan har sahifa: url, title, topic_file, fetched_at, sha256 |
| `_fetch_hash.py` | Manifest yordamchisi: `python3 -I _fetch_hash.py URLS_FILE OUT_TXT_DIR OUT_JSON` (main matn → whitespace-collapse → sha256) |

## UzExam uchun eng muhim

**Modellar (10-18):** faqat `deepseek-flash` (= V4.1-Flash-1017, matn+rasm) va `deepseek-v4-pro` (= V4-Pro-0813, faqat matn). Ikkalasida 1M kontekst, max output 384K, thinking **default yoqilgan** (`high`).

**2026-11-17 tekshiruvi:** bizning yo'l uchun narx/model **o'zgarmagan** — `deepseek-flash` = V4.1-Flash-1017 ($0.30 / $1.20 / hit $0.006 peak), `deepseek-v4-pro` = V4-Pro-0813 ($1.32 / $3.96 / $0.044), off-peak −50 %, peak Du–Ju 01:00–04:00 va 06:00–10:00 UTC (Toshkent 06–09, 11–15; Xitoy bayramlari off-peak), concurrency 2500/500, yangi deprecation yo'q, V4.1-Pro chiqmagan. **Yangi (11-13):** «DeepSeek App imkoniyatlari API'da» — faqat `deepseek-flash`: server-tool'lar `deepseek_web_search` / `deepseek_read_url` ($0.75/1000), Files API hujjat parsing va OCR ($0.225/1000 sahifa), `safety_check` (tokenlari output narxida; ommaviy ilovaga «yoqing» deyilgan), `title` (bepul), `latest_reminder` roli, TTS ($0.45→$0.225/10K belgi) va ASR ($0.116→$0.058/soat) — TTS/ASR'da **o'zbek yo'q**. Harness/Claude Code/Codex server-tool chaqiruvlari 10-31 dan pullik. Hammasi ixtiyoriy parametr — mavjud Chat Completions chaqiruvlarimiz o'zgarishsiz ishlaydi.

**2026-10-29 tekshiruvi:** `deepseek-flash` / `deepseek-v4-pro` foydalanishimiz uchun hech narsa o'zgarmadi — versiyalar (V4.1-Flash-1017 / V4-Pro-0813), narxlar, peak soatlari, concurrency va deprecation'lar 10-18 dagidek; V4.1-Pro hali yo'q. Search/Fetch server-tool billing'i 2026-10-31 16:00 UTC (= 11-01 00:00 Pekin) dan boshlanadi; Search/Fetch QPS 100 / 25 ga oshgan. ⚠️ Narx sahifasi endi faqat `.../quick_start/pricing/` (oxirida `/`) da.

**Narx (USD/1M, peak → off-peak):**

| | hit | miss | output |
|---|---|---|---|
| `deepseek-flash` | 0.006 → 0.003 | 0.30 → 0.15 | 1.20 → 0.60 |
| `deepseek-v4-pro` | 0.044 → 0.022 | 1.32 → 0.66 | 3.96 → 1.98 |

Bizning `ai_bench.TTT_PRICES` (`deepseek-flash (0.30, 1.20, 0.006)`, `deepseek-v4-pro (1.32, 3.96, 0.044)`) peak narxga **aynan mos** — o'zgartirish shart emas.

**Xarajat dastaklari (kuchlisidan boshlab):**
1. **Thinking'ni o'chiring** (`thinking: {"type":"disabled"}` yoki `reasoning_effort: "none"`). Default `high` reasoning tokenlarini output narxida ($1.20) sarflaydi — bulk ishda xarajat bir necha baravar oshadi. `provider_protocols.chat_payload` non-quality chaqiruvda buni allaqachon qiladi; yangi kod ham shunday qilsin.
2. **Off-peak'da yurgizing = −50 %.** Peak: Du–Ju 01:00–04:00 va 06:00–10:00 UTC = **Toshkent 06:00–09:00 va 11:00–15:00**. Toshkent kechqurun/tun (15:00–06:00, 09:00–11:00) va butun dam olish kunlari off-peak — bizning tungi bulk oynamiz (23:00–06:00) to'liq off-peak.
3. **Statik prefiks + avtomatik kesh:** hit = miss'ning 2 %i (Claude/OpenAI/Gemini'da odatda 10 %), yozish ustamasi va saqlash puli yo'q. Lekin dastlabki 2 so'rov miss (umumiy prefiks ulardan keyin saqlanadi) — parallel to'lqindan oldin 2 ta «isitish» so'rovi yuboring. `user_id` keshni ajratadi — bulk'da bermang yoki bitta doimiy qiymat.
4. **Model:** `deepseek-v4-pro` flash'dan 4.4× (kirish) / 3.3× (chiqish) qimmat; DeepSeek o'zi V4.1-Flash'ni V4-Pro'dan kuchli deb e'lon qilgan → v4-pro'ni faqat aniq sifat-sabab bilan.
5. JSON uchun `strict` tool-call (Beta `/beta`) — buzuq JSON'ni qayta so'rash xarajatini kamaytiradi.

**Concurrency:** flash 2500, v4-pro 500 bir vaqtdagi so'rov (RPM/TPM yo'q). 10 daqiqada inference boshlanmasa ulanish yopiladi.

### Savol: DeepSeek avtomatik keshi bulk kontent ishlarimizni hozirgi provayderlardan arzonroq qiladimi?

**Qisqa javob: Claude/Gemini yo'llariga nisbatan — ha, keskin arzon; `gpt-6-luna`ga nisbatan — yo'q (taxminan teng yoki qimmatroq). Va arzonlikning asosiy manbai kesh emas, past output narxi va off-peak.**

Namuna-hisob (1000 item; har itemda 3 000 tokenlik umumiy prefiks [system+rubrika+few-shot] keshdan, 1 000 noyob kirish, 1 500 chiqish, reasoning yo'q; narxlar `TTT_PRICES`dan, Anthropic cache-write ustamasi hisobga olinmagan):

| Model | 1000 item narxi |
|---|---|
| `claude-sonnet-5-5` (regen/translate/verify/generate default) | ≈ $17.60 |
| `claude-haiku-4-5` (classify/fix_duplicate_options) | ≈ $8.80 |
| `gemini-3.5-flash-lite` | ≈ $4.14 |
| `deepseek-flash` peak | ≈ $2.12 (keshsiz $3.00) |
| `deepseek-flash` off-peak | ≈ $1.06 |
| `gpt-6-luna` | ≈ $0.88 |

- Sonnet 5.5 dan ~8× (peak) / ~17× (off-peak) arzon; Haiku'dan ~4–8×; Gemini flash-lite'dan ~2–4×.
- Bu stsenariyda kesh DeepSeek narxini faqat ~29 % ga kamaytiradi ($3.00 → $2.12): chiqish narxi ($1.80) jami narxning ~85 % i. Kesh uzun prefiks (uzun o'qish-matni, katta rubrika, ko'p few-shot) bo'lganda ko'proq foyda beradi.
- Agar thinking default (`high`) qolsa, itemiga ~2 000 reasoning token qo'shilishi narxni ~$2.40 ga oshiradi (peak) — kesh tejamidan ancha ko'p.
- ⚠️ Sifat: o'zbek tilidagi savol-generatsiya/tarjima/ko'r-yechish sifati hujjatda yo'q. Almashtirishdan oldin `ai_bench` laboratoriyasida va REPORTS.md import-qoidalari bilan sinang. `deepseek-flash` aliasi ogohlantirishsiz yangi versiyaga o'tadi (10-17 da bo'ldi) — `model`/`system_fingerprint`ni log qiling, regressiya-testini qayta yurgizing.
- Metering: ledger peak narxni «ship» deb yozadi, off-peak ishlarda haqiqiy xarajat hisoblanganidan 2× kam — byudjet uchun xavfsiz yo'nalish.

### Deprecation'lar (10-18 holati; 10-29 da o'zgarmagan)

- `deepseek-chat` / `deepseek-reasoner` — **2026-07-24 15:59 UTC dan o'chirilgan** (koddan qolgan bo'lsa 400/xato beradi; bizning kodda topilmadi).
- `deepseek-v4-flash`, `deepseek-v4-flash-vision-exp` — retired, nomlar hozircha `deepseek-flash` modeliga yo'naltiriladi; o'chish sanasi e'lon qilinmagan → faqat `deepseek-flash` ishlating.
- `deepseek-v4-pro` — 09-10 da «09-14 dan Flash'ga yo'naltiriladi» deyilgan, lekin shu kuni bekor qilindi: xizmatda qoladi, narx o'zgarmaydi; V4.1-Pro kutilmoqda → nom/narx o'zgarishini kuzating.
- `frequency_penalty`, `presence_penalty` — ta'sirsiz. Search/Fetch server-tool chaqiruvlari billing'i 2026-10-31 16:00 UTC dan.

## Muhim gotcha'lar (qisqa)

- Thinking'da: tools bor so'rovda barcha oldingi `reasoning_content` qaytarilmasa → 400; `tool_choice: required`/nomli → 400; `temperature` ta'sirsiz.
- JSON Output: promptda «json» so'zi bo'lmasa model bo'sh joy bilan `max_tokens`gacha «qotadi»; ba'zan bo'sh `content`.
- `finish_reason` da `insufficient_system_resource` va `aborted` bo'lishi mumkin — retry mantiqiga qo'shing.
- Anthropic yuzasida `claude-opus*` nomi `deepseek-v4-pro`ga (qimmat) xaritalanadi; `cache_control`, `document` bloklari qo'llanmaydi.
- Rasm ≤ 1024 token, faqat `deepseek-flash`; PDF/document qabul qilinmaydi.

## Sources
- https://api-docs.deepseek.com/quick_start/pricing
- https://api-docs.deepseek.com/guides/kv_cache
- https://api-docs.deepseek.com/guides/thinking_mode
- https://api-docs.deepseek.com/quick_start/rate_limit
- https://api-docs.deepseek.com/updates
- https://api-docs.deepseek.com/news/news260910
- https://api-docs.deepseek.com/news/news260424
- To'liq ro'yxat: `manifest.json`

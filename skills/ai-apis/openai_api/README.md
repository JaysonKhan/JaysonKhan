# OpenAI API — UzExam ichki bilim bazasi

> **Holat: 2026-11-17** (manba: developers.openai.com/api/docs, rasmiy changelog'ning oxirgi yozuvi 2026-11-17; oldingi to'liq tekshiruv 2026-10-29).
> Matnlar o'z so'zlarimiz bilan qisqartirilgan; aniq qiymatlar har fayl oxiridagi «Sources» havolalarida. Narxlar — USD / 1M token, Standard, ≤272K input.
> Yangilash: `python3 docs/ai_apis/tools/sync_docs.py openai_api` (manifest'dagi `.md` URL'lar xeshlari bilan solishtiradi), so'ng o'zgargan sahifalarni qayta o'qing.

## Indeks
| Fayl | Mavzu |
|---|---|
| [models-and-pricing.md](models-and-pricing.md) | Modellar (`gpt-6.1-terra` ham), Sol/Terra/Luna/Astra ma'nosi, barcha narxlar (30m/12h write ustunlari), ko'paytiruvchilar, asbob narxlari |
| [prompt-caching.md](prompt-caching.md) | GPT-5.6+ kesh: 1 024 minimum, 1.25× / 2.5× (12h) write, 0.1×/0.05× read, implicit/explicit breakpoint, TTL 30m / 12h (faqat Responses), diagnostika |
| [batch-and-flex.md](batch-and-flex.md) | Batch, Flex, Fast, Ultrafast, background, `service_tier` |
| [responses-api.md](responses-api.md) | Responses vs Chat Completions, holat, streaming, WebSocket, compaction, token sanash |
| [structured-outputs.md](structured-outputs.md) | JSON Schema cheklovlari, `text.format` / `response_format` |
| [tools.md](tools.md) | Function calling, tool search, programmatic tool calling, web/file search, code interpreter, shell, computer use, MCP |
| [reasoning.md](reasoning.md) | `reasoning.effort` (model bo'yicha), `mode: pro`, `reasoning.context`, `configuration_update`, summaries |
| [realtime-voice.md](realtime-voice.md) | GPT-Live, Realtime, transkripsiya, TTS |
| [images.md](images.md) | GPT Image 2.6 / 2.5 / 2 (deprecated), parametrlar, narx |
| [embeddings-moderation.md](embeddings-moderation.md) | Embeddings, moderation, Decisions API (GA), Files, vector stores |
| [rate-limits-errors.md](rate-limits-errors.md) | Usage tier'lar, RPM/TPM, spend limit, xato kodlari, retry, ChatGPT obunachilari API-kreditlari |
| [agents-sdk.md](agents-sdk.md) | Agents SDK, Agents API beta, deprecated Agent Builder/Evals |
| [deprecations.md](deprecations.md) | Shutdown sanalari + UzExam kodidagi xavfli ID'lar |
| [changelog.md](changelog.md) | 2025-12 … 2026-11-17 xronologiya + shu bazaning tarixi |
| [manifest.json](manifest.json) | O'qilgan/yuklangan har sahifa: url, title, topic_file, fetched_at, sha256 |
| `_build_manifest.py` | manifest yaratuvchi kichik skript (stdlib) |

## UzExam uchun eng muhim

### 2026-11-17 yangilanish
- **Yangi modellar `gpt-6.2-astra`** ($8 / cached $0.40 / write $10 (12h $20) / out $40) va **`gpt-6.2-sol`** ($2 / $0.10 / $2.50 (12h $5) / $10) — 11-17.
  Matn+rasm kirish, 1.05M / 128K, effort `none` rad etiladi, toollar faqat Responses, Batch −50 %, **Flex yo'q**, Ultrafast 3× (2027-02-28 gacha).
  6.2 Sol = 6.1 Sol narxi; 6.2 Astra `gpt-6-astra`dan arzon (kesh read 1.00 → 0.40). UzExam narx-jadvalida (`AIModelPrice`/`ai_bench`) ikkalasi YO'Q.
- **`gpt-5.6-sol` promo** $4/$20 endi **2026-11-30 gacha** (10-29: «kamida 11-21»); keyingi narx hujjatda yo'q (foizdan hisob: $5/$30).
  `ai_bench.ttt_rates` dagi `date(2026, 11, 21)` sana-tekshiruvi eskirgan — 11-30 ga surish yoki 5.6-sol'ni olib tashlash (EduStats editorial).
- **`gpt-image-2` deprecated → 2027-02-10** (badge-art va B2B assistant zinasi) → `gpt-image-2.6-flare`/`-sunburst` (11-04, narx bir xil, Images API).
- **Background 2h/8h** (Responses beta; `gpt-6-luna`, `gpt-6.1-terra`, 6.2): −30 % / −40 %, Batch'siz — tungi offline baholash/tasnif uchun Flex/Batch alternativasi.
- **gpt-5/o3 to'plami 2026-12-11 da o'chadi** — almashtirish endi `gpt-6.1-sol` / `gpt-6.1-terra` / `gpt-6-luna` (UzExam bu ID'larni ishlatmaydi; `ai_bench`/lab katalogida bo'lsa olib tashlang).
- `gpt-6-luna`, `gpt-6.1-sol`, `gpt-6.1-terra`, `gpt-6-sol`, `gpt-6-astra`, `gpt-5.6-*` — deprecation yo'q (11-17). Narxlar 10-29 dagidek.
- Kesh qoidalari o'zgarmagan (Chat Completions — faqat 30m; explicit breakpoint mentor tuzatishi o'z kuchida); yangi «Keep the prefix unchanged» qo'llanmasi.

### 2026-10-29 yangilanish (tarix)
- **`gpt-6.1-terra`** (10-26; $1 / cached $0.05 / out $5, vision, effort `none`…`max`) — insho/speaking baholash va insho-OCR uchun nomzod:
  hozirgi default `gpt-6-luna`dan baribir **10× qimmat** ($0.10 / $0.50), Sonnet 5.5 zaxirasidan ($2 / $10) 2× arzon. Taxmin (3K in + 1K out, reasoning tokenlarisiz):
  Luna ≈ $0.0008, Terra ≈ $0.008, Sonnet 5.5 ≈ $0.016 / chaqiriq. Chat Completions JSON-yo'lida (`ai_models.py`, toolsiz) ishlaydi; `gpt-6.` prefiksi tufayli
  `reasoning_effort` va metering'ning cache-write qoidasi uni allaqachon qamraydi. OCR uchun qo'llanma `detail: "original"` ni tavsiya qiladi; Terra'ning rasm-token
  o'lchami vision jadvalida hali yo'q — `usage` bilan o'lchang; rasmli so'rovda `cache_write_tokens` kelmasligi mumkin (gpt-6 oilasi, 10-11 probe). Faqat sifat-evali bilan almashtiring.
- **Decisions API GA** (10-22, `gpt-6-luna`): yopiq tasniflar (shikoyat-triaji, marshrutlash, «savol mavzuga mosmi») uchun — so'rovga 400 savolgacha, URL-rasm,
  `input_json`, umumiy input keshlanadi; keshsiz input $0.10/1M, output bepul.
- **12 soatlik kesh** (10-20): write 2.5×, read o'zgarmaydi — **faqat Responses API**. Mentor va editorial Chat Completions'da (`ttl` faqat `"30m"`) → ularga
  bevosita ta'sir qilmaydi; pastdagi 30m breakpoint tuzatishlari o'z kuchida.
- **EduStats editorial** hali `gpt-5.6-sol`da: promo $4/$20 «kamida 2026-11-21 gacha», keyingi narx 10-29 da ham e'lon qilinmagan → promo tugashidan oldin
  `gpt-6.1-sol` ($2/$10, kesh 0.05×) ga o'tish (yoki `benchmark_editorial` bilan `gpt-6.1-terra` sinovi).
- Boshqa: loyiha/tashkilot service tier cheklovlari (10-21; noto'g'ri sozlansa `400 service_tier`); ChatGPT Pro/Business → oyiga ≤ $500 bepul API-kredit (10-28);
  `gpt-image-1` 10-23 da o'chdi (UzExam rasm-zinasidan 10-18 da olingan); Fast + EU residency `gpt-6-sol`da yo'q.

### Bizning ishlatish (egasi bergan raqamlar)
| Oqim | Model | Hajm/oy | Input narxi hozir (Standard) |
|---|---|---|---|
| Editorial maqola (writer → reviewer, cron) | `gpt-6.1-sol` va `gpt-5.6-sol` | ~350 chaqiriq, ~5M input (~14K/chaqiriq), kesh ≈ 0 | 6.1-sol: **$10.0**; 5.6-sol: **$20.0** (+ output $10 / $20 har 1M) |
| Mentor chat | `gpt-6-luna` | ~500 chaqiriq, 3.3M input (~6.6K/chaqiriq), kesh 0 | **$0.33** (+ output $0.50 / 1M) |

### Dastaklar (narx / latency)
1. **Flex** (`service_tier: "flex"`): input, kesh va output **−50 %**, kod o'zgarishi bitta maydon. Faqat foydalanuvchi kutmaydigan oqimlar uchun.
2. **`gpt-5.6-sol` → `gpt-6.1-sol`**: $4/$20 → $2/$10 (**−50 %**), kesh read $0.40 → $0.10. 5.6-sol promo narxi «2026-11-30 gacha» (11-17) — keyin farq kattalashishi mumkin. `gpt-6.2-sol` ham shu narxda, lekin Flex yo'q (11-17).
3. **Reasoning effort**: editorial `high` da; reasoning tokenlari OUTPUT narxida. `medium` ni `benchmark_editorial` bilan sinash — output xarajatining eng katta dastagi bo'lishi mumkin.
4. **Prompt caching (to'g'ri layout bilan)**: writer→reviewer juftligida umumiy DATA prefiksi (~13K token) reviewer'da 0.05× (6.1-sol) narxda → input ≈ **−30 %**; latency (TTFT) ham pasayadi.
5. **Keraksiz cache write'ni to'xtatish**: GPT-5.6+ da implicit rejim o'zgaruvchan kontentgacha 1.25× bilan YOZADI. O'qilmaydigan yozuv = input'ga +25 % ortiqcha.
6. **Batch** (−50 %, ≤24 soat, alohida limit pool): bir martalik katta backfill'lar (savol-regen kabi) uchun; editorial'ning kundalik ~12 chaqirig'i uchun Flex qulayroq.
7. **Fast/Ultrafast** — 2× / 6× narx; mentor uchun faqat o'lchangan latency muammosi bo'lsa.
8. **Decisions API** (GA 10-22, `gpt-6-luna`, ~10× tez, keshsiz input $0.10/1M, output bepul) — yopiq tasniflar (shikoyat-triaji, marshrutlash) uchun nomzod.

### (a) Nega `cached_tokens` ≈ 0 va nima o'zgartirish kerak
**Umumiy sabab — GPT-5.6+ kesh qoidalari** (`prompt-caching.md`): kamida **1 024** tokenli, **aynan bir xil** prefiks; breakpoint faqat *xabar oxirida*
(implicit: oxirgi user xabari, oldingi ≤20 xabar oxiri, boshlang'ich developer-blok oxiri) yoki siz qo'ygan explicit joyda; TTL **30 daqiqa** (Chat Completions'da yagona; 12h faqat Responses).

**Editorial** (`apps/routine/services/editorial_prompt.py` → `ai_bench._ttt_openai`, Chat Completions):
- Butun prompt **bitta `user` xabari**: `VOICE` (~1 500 belgi ≈ 400–500 token) + `Bugun: <sana>` + JSON-kontrakt + `<DATA_ONLY>` (brief + history).
  Statik qism 1 024 dan **kichik**, uning orqasidan darhol kunlik sana keladi, va xabar ichida breakpoint yo'q → yagona implicit breakpoint har safar
  boshqacha bo'lgan xabar oxirida → hech qachon mos kelmaydi (lekin 1.25× write bo'lishi mumkin).
- Writer va reviewer bir xil `brief`+`history` ni yuboradi, lekin turli ko'rsatmalardan KEYIN → umumiy prefiks yo'q.
- Tuzatish (Chat Completions'da ishlaydi): xabarlarni «barqarordan o'zgaruvchanga» tartiblang:
  1) `developer`: umumiy statik qism (ikkala bosqich uchun neytral preambula + JSON-kontraktlar; kerak bo'lsa foydali misollar bilan ≥1 024 token);
  2) `user`: `<DATA_ONLY>` **history → brief** (history bir run ichida kanal bo'yicha bir xil) — content-part'iga `prompt_cache_breakpoint: {"mode":"explicit"}`;
  3) `developer`: bosqich vazifasi (writer VOICE / reviewer ko'rsatmasi) + `Bugun: <sana>` + reviewer uchun `body`.
  So'rovga `"prompt_cache_options": {"mode": "explicit"}` — breakpoint'dan keyingi o'zgaruvchan qism yozilmaydi.
  Reviewer writer'dan soniyalar keyin keladi → 30 daqiqalik TTL ichida. Sifatni `benchmark_editorial` bilan solishtiring (ko'rsatma tartibi o'zgaradi).
- `prompt_cache_key` **kerak emas** (GPT-5.6+ da routing'ni OpenAI o'zi qiladi); qo'yilsa, writer va reviewer'da BIR XIL bo'lsin.

**Mentor** (`apps/mentor/llm.py::_complete_openai/_stream_openai`, Chat Completions):
- `flat_system()` statik `SYSTEM_PROMPT` (~12 000 belgi ≈ 3K token — minimumdan katta) bilan dinamik `FOYDALANUVCHI KONTEKSTI` JSON + RAG bilim-bo'laklari +
  data-access eslatmalarini **bitta system xabariga** yopishtiradi (Anthropic yo'lida esa `anthropic_system_blocks` ularni to'g'ri ajratadi).
  Natija: boshlang'ich developer-blok oxiri har so'rovda boshqa → statik 3K ham, suhbat tarixi ham qayta ishlatilmaydi.
- Tuzatish: `split_system()` natijasini ikki xabarga bo'ling — `{"role":"developer","content":[{"type":"text","text":static,"prompt_cache_breakpoint":{"mode":"explicit"}}]}`,
  keyin `{"role":"developer","content":dynamic}`, so'ng tarix va user. Rejim `implicit` (default) qolsin — suhbat ichida tarix ham keshlanadi.
  Yoki rolni o'zgartirmay: bitta `system` xabari, ikki text-part, birinchisida breakpoint (10-29 referensi system part'larida ham breakpoint qabul qiladi).
- `prompt_cache_key` ni **foydalanuvchi bo'yicha qo'ymang** — alohida kalitlar statik prefiksning foydalanuvchilar aro qayta ishlatilishini bo'lib yuboradi.
  Kerak bo'lsa bitta barqaror kalit (`mentor:v1`) yoki umuman yo'q.
- Real foyda: pul emas (≈ $0.10–0.15/oy tejash), **TTFT**. ~17 chaqiriq/kun bo'lgani uchun foydalanuvchilar aro hit 30 daqiqalik TTL'da cheklangan; suhbat ichidagi navbatlar asosiy foyda.
- Tekshirish: `usage.prompt_tokens_details.cached_tokens` va **`cache_write_tokens`** (`AIUsageLog.cache_read_tokens/cache_write_tokens`, provider=openai).
  Agar `cache_write_tokens ≈ input_tokens` bo'lsa — hozir input uchun ~25 % ortiqcha to'layapmiz (editorial: +$2.5/oy 6.1-sol, +$5/oy 5.6-sol).
  Chuqur tahlil uchun Responses API'dagi `prompt_cache_options.comparison_response_id` diagnostikasi (faqat Responses).

### (b) Batch / Flex editorial'ga mos keladimi
- **Ha — Flex.** Editorial cron'da ishlaydi, foydalanuvchi kutmaydi; `gpt-6.1-sol` va `gpt-5.6-sol` ikkalasi Flex jadvalida. Payload'ga `"service_tier": "flex"`,
  timeout'ni oshirish (≥10 daq), `429 Resource Unavailable` (undirilmaydi) da backoff yoki `service_tier` siz standartga tushish; javobdagi `service_tier` ni `meter_call` metadata'siga yozish.
  Narx: 6.1-sol $1 / cached $0.05 / write $1.25 / out $5; 5.6-sol $2 / $0.20 / $2.50 / $10.
- **Batch** ham −50 %, lekin JSONL yuklash + polling + ≤24 soat; writer→reviewer ketma-ketligi (reviewer writer natijasiga bog'liq) uni ikki batch'ga bo'ladi. Kundalik editorial uchun ortiqcha;
  katta offline ishlar (regen, qayta-baholash) uchun mos.
- Tejash (input, 5M/oy): 6.1-sol $10 → **$5** (Flex) → ~**$3.4** (Flex + to'g'ri kesh); 5.6-sol $20 → **$10** → ~**$7**. Output ham yarmiga tushadi.
  5.6-sol'dan 6.1-sol'ga o'tish + Flex + kesh birgalikda editorial input'ini ~$20 dan ~$3.4 gacha (≈ −83 %) tushiradi. (Kesh foizi — writer/reviewer DATA ≈ 90 % taxmini; o'lchang.)
- ⚠️ Flex va Standard aralashsa kesh mos kelmaydi (`service_tier_changed`) — writer ham reviewer ham bir tierda bo'lsin.

### (c) Bizning model ID'lar uchun deprecation
- `gpt-6.1-sol`, `gpt-5.6-sol`, `gpt-6-luna`: **deprecation e'lon qilinmagan** (2026-11-17; `gpt-6-astra`, `gpt-6.1-terra` ham). **`gpt-image-2` — deprecated, 2027-02-10.** `GET /v1/models` → `shutdown_date` bilan avtomatik kuzatish mumkin.
- `gpt-5.6-sol` uchun xavf — **narx**: promo $4/$20 — 11-17 holatida «2026-11-30 gacha» (10-29 da «kamida 11-21»). `ai_bench.ttt_rates` dagi sana-tekshiruv (`date(2026, 11, 21)`) eskirgan; yangi narxni e'londa yangilang.
- Koddagi boshqa ID'lar (batafsil `deprecations.md`): `gpt-image-1` **2026-10-23 da o'chdi** (`apps/organizations/assistant.py` zinasidan 10-18 da olingan; `OPENAI_IMAGE_MODEL` sozlamasini tekshiring), `tts-1`/`tts-1-hd`/`gpt-4o-mini-tts` 2027-01-06,
  `gpt-4o`/`gpt-4o-mini` snapshot'lari 2027-01-14 (B2B assistant tanlovi), `whisper-1`/`gpt-4o(-mini)-transcribe` 2027-02-26.

### Boshqa muhim gotcha'lar
- `gpt-6.1-sol`/`gpt-6-astra`: `reasoning_effort` `none` → 400 (6.1 Sol'da `minimal` ham); tool calling faqat Responses (`gpt-6.1-terra`da ham, lekin u `none`ni qabul qiladi);
  reasoning `none` bo'lmasa `temperature/top_p/logprobs` yuborilmaydi.
- `gpt-6.2-astra`, `gpt-6.2-sol`, `gpt-6.1-sol` va `gpt-6.1-terra` kesh read **0.05×** (boshqalari 0.1×) — eng «keshga do'st» modellar.
- Chat Completions `store`: yangi referens default `false` deydi, migratsiya qo'llanmasi esa «yangi akkauntlarda saqlanadi» — shaxsiy kontekstli so'rovlarda `store: false` ni aniq bering.
- >272K input → butun so'rov input 2×, output 1.5×.
- 2026-09-02 dan: 429 `slow_down` (tez o'sish) va 503 `server_is_overloaded` — vaqtinchalik; `credit_balance_exhausted` — admin alerti, retry emas.
- Har pullik urinish `meter_call` dan o'tsin (flex 429, retry, stream uzilishi ham) — loyiha qoidasi (`uzexam/CLAUDE.md` «AI xarajat hisobi»).

## Sources (asosiy)
- https://developers.openai.com/llms.txt · https://developers.openai.com/api/docs/llms.txt
- https://developers.openai.com/api/docs/pricing · https://developers.openai.com/api/docs/models
- https://developers.openai.com/api/docs/guides/prompt-caching · https://developers.openai.com/api/docs/guides/flex-processing · https://developers.openai.com/api/docs/guides/batch
- https://developers.openai.com/api/docs/deprecations · https://developers.openai.com/api/docs/changelog
- https://developers.openai.com/api/reference/resources/chat · https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create
- https://developers.openai.com/api/docs/models/gpt-6.1-terra · https://developers.openai.com/api/docs/guides/decisions · https://developers.openai.com/api/docs/guides/chatgpt-api-credits
- https://developers.openai.com/api/docs/guides/images-vision (OCR uchun `detail: "original"`)

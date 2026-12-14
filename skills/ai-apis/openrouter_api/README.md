# OpenRouter API — UzExam ichki bilim bazasi

> **Holat: 2026-11-17.** 10-29 → 11-17 deltalari qayta o'qildi: 53 sahifa (changelog, pricing, batch, kesh, routing, service-tiers, ZDR, structured outputs,
> rasm, migratsiya cookbook'lari, limits, usage-accounting, 7 blog-post, Extractions va boshqa yangi sahifalar) + jonli JSON (`/models?output_modalities=all`,
> `/images/models`, `/endpoints/zdr`, 7 model- va 2 rasm-endpoint). Manifestga 50 yangi sahifa-yozuvi (39 tasi `_llms/*.txt` sub-indekslaridan) va 2 indeks; 2 sahifa `removed_url`.
> Oldingi holat: **2026-10-29.** Barcha sahifalar 10-22 da o'qilgan; 10-22 → 10-29 oralig'ida o'zgarganlari 10-29 da qayta o'qildi
> (`manifest.json` — URL + sha256 + o'qish chuqurligi + `fetched_at`).
> Manba: https://openrouter.ai/docs/llms.txt — 10-29 dan **yagona indeks** (519 havola). 10-22 dagi `_llms/docs.txt` (154 qo'llanma) va
> `_llms/api-reference.txt` (169 API-referens) endi 404 (`changelog.md` §7). Shuningdek https://openrouter.ai/pricing (+ `pricing.md`),
> https://openrouter.ai/docs/faq, https://openrouter.ai/terms, blog «Announcements» va jonli JSON (`/api/v1/models`, `/api/v1/images/models`,
> `/models/<id>/endpoints`, `/endpoints/zdr`).
> Matnlar o'z so'zlarimiz bilan qisqartirilgan; aniq raqam/parametr nomlari manbadagidek. Tasdiqlanmagan joylar `⚠️` bilan belgilangan.

**Sahifalar:** ro'yxatda 526 ta (llms.txt 203 + docs 154 + API-referens 169). O'qilgani — **336**: 174 to'liq,
162 qisman (katta OpenAPI-dump sahifalari `grep` bilan). Bularga 154 qo'llanma, 169 API-referens, 5 cookbook (image-generation,
image-understanding + istisno: Claude 5.5 migratsiyasi, Usage Accounting, Activity Export), pricing, FAQ (HTML), terms, blog va
changelog RSS kiradi. O'qilmagani — 198 ta: client SDK (TS/Python/Go, 119), Agent SDK (21), qolgan cookbook (58). Ular manifestda
«ro'yxat, o'qilmagan» deb turibdi. Bundan tashqari 22 ta jonli JSON snapshot olingan (manifestda `snapshot_url`).

**2026-10-29 yangilanishi:** 59 sahifa yuklandi — 47 tasi qayta o'qildi, 12 tasi yangi (private-providers ×5, private-endpoints update + 2 deprecated,
`guides/ori/cursor`, `pricing.md`, 2 blog-post). Yana 5 ta yangi ro'yxat-yozuvi o'qilmadi (3 ta privateproviders SDK README, 2 ta OpenAPI-spec).
21 sahifa olib tashlangan (404): 15 interns API, `guides/ori/intern-chat`, 3 ta interns SDK README va nomi o'zgargan 2 private-endpoint sahifasi.
Manifestda ular `url` o'rniga `removed_url` + `removed_at` bilan saqlandi, sync ularni kuzatmaydi. Indekslar (`docs/llms.txt`, `docs/llms-full.txt`,
sayt `llms.txt` — `index_url`), 3 ta per-model `llms.txt`, changelog RSS va jonli JSON (models, images, zdr, providers, 10 ta model- va 8 ta
rasm-endpoint) ham olindi. Yangilangan yozuvlarda `fetched_at: 2026-10-29`.

## Fayllar

| Fayl | Mavzu |
|---|---|
| [overview-and-auth.md](overview-and-auth.md) | Base URL, endpointlar (Chat / Responses / Anthropic Messages), auth, app-attribution sarlavhalari, parametrlar, streaming, OAuth/SSO/SCIM, integratsiyalar |
| [models-and-routing.md](models-and-routing.md) | Model ID, `/models` va `/endpoints` maydonlari, `models` fallback, variantlar (`:nitro`, `:floor`, `:online`…), router'lar, UzExam modellari jadvali |
| [provider-routing.md](provider-routing.md) | `provider` obyekti (order, allow_fallbacks, require_parameters, data_collection, zdr, only/ignore, sort, max_price, quantizations…), load balancing, service tier'lar |
| [reasoning.md](reasoning.md) | `reasoning` parametri, reasoning-tokenlar billing'i, Claude 5.5 migratsiyasi, UzExam reasoning-xarajati |
| [structured-outputs-and-tools.md](structured-outputs-and-tools.md) | `response_format` json_schema strict, response-healing, plugins, tool calling, server tools |
| [multimodal.md](multimodal.md) | Rasm/PDF/audio/video kirishi, `file-parser` PDF-engine'lar va narxi, TTS/STT, video, Files API, embeddings |
| [image-generation.md](image-generation.md) | `POST /api/v1/images`, parametrlar, image/megapixel/token narx-birliklari, all-or-nothing billing, rasm-modellar jadvali |
| [web-search.md](web-search.md) | `openrouter:web_search` server tool, legacy `web` plugin / `:online`, engine'lar va narxi, web fetch, datetime |
| [caching.md](caching.md) | Provayderlar bo'yicha prompt caching, `cache_control`, sticky routing, response caching |
| [usage-accounting-and-pricing.md](usage-accounting-and-pricing.md) | Komissiya (5,5 % / 8 %), rejalar, BYOK, `usage` obyekti, `/generation`, activity-eksport, UzExam real sarfi |
| [keys-credits-limits.md](keys-credits-limits.md) | `/api/v1/key`, kredit/402, rate limitlar, Management keys, workspaces, guardrails |
| [errors.md](errors.md) | Xato kodlari, 200 ichidagi xatolar, Retry-After, debugging |
| [privacy-zdr.md](privacy-zdr.md) | OpenRouter nimani saqlaydi, `data_collection`, ZDR, hududiy marshrut, UzExam huquqiy matni tekshiruvi |
| [batch.md](batch.md) | Batch API (~50 % arzon, 24 soat) |
| [platform-and-agents.md](platform-and-agents.md) | Presets, classifiers, broadcast, Ori/Interns/Vault, Decisions — UzExam ishlatmaydi |
| [changelog.md](changelog.md) | Versiyalash siyosati, deprecation jadvali, API changelog (07-03 → 10-27), blog e'lonlari, indeks-ko'chishi (§7) |
| `manifest.json` | O'qilgan har sahifa: url, title, topic_file, fetched_at, sha256, chars, depth (+ o'qilmagan ro'yxat, JSON snapshot'lar). 10-29 dan yana: `index_url` (llms-indekslar), `removed_url` + `removed_at` (404 bo'lgan sahifalar — sync kuzatmaydi) |
| `_fetch_hash.py` | Manifest yordamchisi: `python3 -I _fetch_hash.py URLS_FILE OUT_TXT_DIR OUT_JSON` (`.md`/JSON — butun matn, HTML — `<main>`; whitespace-collapse → sha256) |

**Yangilash:** `python3 tools/sync_docs.py openrouter_api` (indekslar: llms.txt + `_llms/docs.txt` + `_llms/api-reference.txt`,
domen `openrouter.ai/docs/`; baseline 2026-10-22, 535 URL). Har yurishda 4 ta «added/errors» doim chiqadi — bu llms.txt
tavsiflaridagi oxiri nuqtali havolalar (`…/batch-quickstart.`, `…/typesafe-sdk.`, `…/server-tools.`, `…/ori/vault.`). Ularni
e'tiborsiz qoldiring. Jonli JSON (narx, endpointlar) sync'da kuzatilmaydi: narxni tekshirish uchun qo'lda qayta yuklang
(manifestdagi `snapshot_url`).

⚠️ **11-17:** `_llms/*.txt` yana 200 va `docs/llms.txt` ularga havola beradi — `INDEXES` ga ikkalasini qaytaring (changelog §0e). Quyidagi 10-29 eslatmasi eskirgan.
⚠️ **10-29:** `_llms/docs.txt` va `_llms/api-reference.txt` → 404; ularning mazmuni endi `docs/llms.txt` ning o'zida. `tools/sync_docs.py` dagi
`INDEXES['openrouter_api']` ni `['https://openrouter.ai/docs/llms.txt']` ga tuzatish kerak (bu yerda tahrir qilinmadi). Baseline 10-29 da
qayta yozilmadi — hisobot ataylab 10-22 ga nisbatan qoldi.

## UzExam uchun eng muhim

### Biz qanday ishlatamiz (AI Slides, 2026-10-22 dan jonli)

- Klient: `uzexam/backend/apps/content_import/openrouter.py`. Chaqiruv joylari `../USAGE-AUDIT.md` §2.3 da.
- So'rov: `POST /api/v1/chat/completions`, `response_format` json_schema `strict: true`, `models=[asosiy, zaxira]`,
  `provider={'data_collection': 'deny'}`, `temperature` 0.4 (OCR 0.0), `max_tokens` 12000.
- `require_parameters` default **False** — migratsiya `slides.0002`.
- Matn-modeli `anthropic/claude-haiku-5.5`, egasi tanlagan zaxira `deepseek/deepseek-v4.1-flash`.
- Rasm `bytedance-seed/seedream-5-0-flash` (`POST /api/v1/images`). OCR `google/gemini-2.5-flash-lite` + `file-parser` `native`.
- DTM varaqa-OMR: `apps/dtm/omr.py` javob-varaqasi rasmini `google/gemini-2.5-flash` (vision) bilan OpenRouter orqali o'qiydi
  (10-29 holati; kod bu yangilanishda o'qilmadi ⚠️). Bu model ham faqat Google AI Studio'da — provayder-failover yo'q, ZDR endpointi yo'q.
- Hisob: `usage.cost × 1.055` → `AIUsageLog`.

### 2026-11-17 yangilanish (10-29 → 11-17)

1. **Komissiya va `usage.cost` o'zgarmagan.** `pricing.md`: Standard 5,5 %, Business 8 %, faqat kredit sotib olinganda; inference'ga ustama yo'q.
   `usage.cost` = hisobdan yechilgan summa, komissiyasiz → `× 1.055` (`openrouter_fee_x100=550`) to'g'ri ([usage-accounting-and-pricing](usage-accounting-and-pricing.md)).
2. **Narxlar (jonli, 11-17):**
   - haiku-5.5 0.10/0.50 — o'zgarmagan.
   - gemini-2.5-flash-lite 0.10/0.40, 2.5-flash 0.30/2.50, 3.1-flash-lite 0.25/1.50 — o'zgarmagan.
   - seedream $0.018/rasm, flux.2-klein-4b $0.014/MP — o'zgarmagan.
   - **deepseek-v4.1-flash** top 0.045/0.50 → **0.30/1.20**. Endpointlar 41/32 → **37/28**, oralig'i 0.0507–3.00 / 0.20–12.00 (ultrafast/priority).
     `:batch` 0.05/0.15 → **0.112/0.336** (≈2,2×).
   - **-1017**: top 0.036/0.50, 50 endpoint / 39 provayder, `:batch` paydo bo'ldi (0.036/0.15).
   - Hech bir UzExam modelida `expiration_date` yo'q ([models-and-routing](models-and-routing.md)).
3. **Images API `provider` endi `zdr` va `data_collection` ni qabul qiladi** (10-29 da yo'q edi). UzExam'ning `data_collection: deny` rasmga ham amal qiladi.
   Seedream (Seed) ZDR-ro'yxatida. Seedream'ga `output_format` (png/jpeg), `background`, `resolution: 1.5K` qo'shildi. Klient `output_format` yubormaydi —
   xavf yo'q ([image-generation](image-generation.md)).
4. **flux.2-klein-4b «narxi noma'lum»** — narx manbai bor ($0.014/MP; kod `image_output_usd` × 1,05 MP). Ehtimoliy sabab: 2 qator — 10-22 dagi muvaffaqiyatsiz
   lab-so'rovlari (`output_format:'webp'` → 400). Kod xato javobda narxni atayin `None` yozadi; rasm-billing all-or-nothing, ya'ni haqiqiy sarf $0 ⚠️
   (`AIUsageLog.success` bilan tasdiqlash kerak).
5. **Structured outputs:** qo'llanma endi `strict: true` hamma endpointda kafolat emasligini aytadi (ba'zilari sxemani «maslahat» deb oladi). Kafolatli routing
   uchun `require_parameters: true` tavsiya qilinadi → Slides javobini server tomonda validatsiya qilish shart. `require_parameters` ni yoqishdan oldin haiku'dan
   `temperature` ni olib tashlash kerak ([structured-outputs-and-tools](structured-outputs-and-tools.md)).
6. **Safety Retention** (10-26) — ZDR va «Retention and Training» orasidagi daraja. Google **10-18 dan** Vertex'da Gemini uchun Safety Retention talab qiladi:
   belgilangan prompt 90 kungacha saqlanishi mumkin. OCR/DTM gemini-2.5 modellari hamon faqat AI Studio, ZDR 0 ([privacy-zdr](privacy-zdr.md)).
7. **Batch API:** provayder narxi eng arzonidan ≤ 2× bo'lganlar orasida taqsimlanishi mumkin; 202 dan keyin rasm-skrining `failed` qilishi mumkin;
   Vertex BYOK `input`. `:batch` modellar 71 → 92; gemini-2.5'da hamon yo'q ([batch](batch.md)).
8. **Yangi:**
   - **Extractions API** (alpha; `clairic` $0.10/M, `scaledown/extract` $0.04/M PDF, `mercury-decide` $0.02/M) — OCR emas, maydon-ajratish.
   - Auto/Auto Code router'lar; Guardrail Policies; scoped management keys; `POST /credits/purchases`
     ([platform-and-agents](platform-and-agents.md), [keys-credits-limits](keys-credits-limits.md)).
9. **Olib tashlangan (11-04):** `PUT /private-endpoints/{id}/pricing|parameters` → 404. `deferred_tools.scope: "client"` (11-09). UzExam'ga tegmaydi.
   Spec bo'yicha `GET /models` 401/404/408/409/429 (10-28), `/models/{…}/endpoints` va `/endpoints/zdr` 401 (11-11) qaytarishi mumkin — narx-keshi ularni vaqtinchalik deb olsin.
10. **Katalogdan chiqadiganlar:** `openai/gpt-5*`, `o3*` — **2026-12-11**. `openai/gpt-image-1-mini`, `gpt-5-image-mini` — 12-01. `openai/gpt-image-2` — **2027-02-10**
    (OpenRouter katalogi; UzExam badge'i qaysi yo'l bilan chaqirishini tekshiring) ([changelog §0d](changelog.md)).
11. **Indeks:** `docs/llms.txt` yana `_llms/docs.txt` + `_llms/api-reference.txt` ga bo'lingan (ikkalasi 200). Sync faqat `docs/llms.txt` ni ko'radi, shuning uchun
    39 yangi sahifa hisobotdan tushib qolgan. `INDEXES` ga ikkala sub-indeksni qaytarish kerak ([changelog §0e](changelog.md)).

### 2026-10-29 yangilanish (10-22 → 10-29)

1. **Default routing almashdi (10-28).** Endi faqat narx emas, «Routing Cost»: effektiv narx + TTFT + throughput + ishonchlilik/429/sifat.
   OpenRouter tajribasida TTFT −17 %, 429 −67 %, lekin narx +6–7 %. UzExam `sort`/`order` yubormaydi — deepseek (32 provayder) va haiku (5) shu
   algoritmda. Faqat narx kerak bo'lsa `provider.sort: "price"`. Activity-eksportda ta'sirni o'lchang ([provider-routing](provider-routing.md)).
2. **`deepseek/deepseek-v4.1-flash-1017` — Slides zaxirasi uchun «first-party va barqaror» varianti emas** (tekshirildi):
   - 42 endpoint / 35 provayder; DeepSeek ulardan bittasi. Bu DeepSeek'ning `deepseek-flash` API-nomidagi 10-17 snapshot'i, vaznlari ochiq.
   - DeepSeek'ning o'z endpointida `structured_outputs` yo'q → strict `json_schema` so'rov unga **yetmaydi**. Ya'ni zaxira baribir uchinchi
     tomonlarda (fp4/mxfp4 ham) ishlaydi.
   - Top-narx 0.15/0.60 — DeepSeek endpointining off-peak narxi; peak'da (Toshkent Du–Ju 06–09 va 11–15) 0.30/1.20. Strict so'rov DeepSeek'ga
     bormagani uchun amalda uchinchi tomon narxlari (0.0212–0.45 / 0.15–1.80) amal qiladi — v4.1-flash bilan deyarli bir xil.
   - DeepSeek endpointi ZDR emas; `data_collection: deny` ga mosligi noma'lum ⚠️.
   - Yagona aniq afzallik — yangiroq snapshot. Sifat lab'da sinalmagan ⚠️; almashtirishdan oldin A/B qiling. Barqarorlik kerak bo'lsa
     `quantizations` / `max_price` / `sort` ([models-and-routing](models-and-routing.md)).
3. **deepseek-v4.1-flash top-narxi** 0.30/1.20 → **0.045/0.50** (`wafer/us`, mxfp4). Endpointlar 41/32, oralig'i deyarli o'sha (0.0141–0.60 /
   0.18–2.40). `STATIC_PRICES` (0.024/0.375) hamon hech biriga mos emas — `usage.cost` asosiy manba.
4. **`max_completion_tokens` ga o'tmang.** Endpoint `supported_parameters` da amalda `max_tokens` ustun: deepseek 0/41, -1017 1/42, haiku 2/10
   (Azure), gpt-6.1-terra 1/4. `require_parameters` yoqilsa o'tish deepseek zaxirasini o'chirib qo'yishi mumkin. 10-22 dagi tavsiya bekor.
5. **`openai/gpt-6.1-terra`** va **`-pro`** (10-26): 1.00/5.00, kesh-o'qish 0.05, >272K 2.00/7.50, 1.05M kontekst; `:batch` 0.50/2.50.
   `temperature` yo'q; ZDR faqat `azure/eu`; Pro — reasoning majburiy (`reasoning.mode: pro`). Slides uchun haiku'dan 10× qimmat.
6. **Komissiya o'zgarmagan** — `pricing.md` 5,5 % / 8 % ni ochiq yozadi, ×1.055 to'g'ri. Images API (seedream $0.018) va rasm-endpointlar
   10-22 bilan bayt-ma-bayt bir xil. Batch narxlari o'zgarmagan (haiku 0.05/0.25, deepseek 0.05/0.15); `:batch` modellar 75 → 71.
7. **Yangi xato-kodlari:** `GET /models` va `/models/{…}/endpoints` 503 qaytarishi mumkin (10-27) — narx-keshi buni vaqtinchalik deb olsin.
   `GET /generation` 403 (10-23). `/messages` oqimida `[DONE]` yo'q (10-21; biz ishlatmaymiz) ([errors](errors.md)).
8. **CSAM-tekshiruv (10-27)** — barcha so'rovlar, ZDR ham; belgilangan kontent saqlanishi mumkin. Huquqiy matn bo'yicha qaror egasida
   ([privacy-zdr](privacy-zdr.md)).
9. **Indeks ko'chdi:** `docs/llms.txt` yagona indeks; `docs/llms-full.txt` — butun hujjat; sayt `llms.txt` — `pricing.md` va per-model
   `https://openrouter.ai/{author}/{model}/llms.txt` ([changelog §7](changelog.md)). Interns API 10-23 da olib tashlandi; Private Providers API qo'shildi.

### Tekshiruv natijalari (hujjat + jonli JSON + activity-eksport)

1. **`require_parameters=False` to'g'ri, 404 ning sababi aniqlandi.**
   - haiku-5.5 ning 10 endpointidan **birortasida ham `temperature` yo'q**. Claude 5.5 sampling-parametrlarni rad etadi
     ([provider-routing](provider-routing.md), [reasoning](reasoning.md)). `gpt-6-luna` da ham shunday.
   - `require_parameters=true` bo'lsa, so'rovdagi parametrlarning hammasini qo'llaydigan endpoint qolmaydi → 404.
   - `false` bo'lsa `temperature=0.4` jim tashlanadi.
   - Yo'l: modelning `supported_parameters` ida bo'lmagan parametrni payload'dan olib tashlash. Shundan keyin
     `require_parameters` ni xavfsiz yoqish mumkin.
2. **json_schema baribir kafolatli yo'naltiriladi.**
   - `require_parameters=false` bo'lsa ham `tools`, `response_format` va `verbosity` «yumshoq afzallik»: so'rov faqat ularni
     qo'llaydigan endpointlarga boradi ([provider-selection](https://openrouter.ai/docs/guides/routing/provider-selection)).
   - Haiku'ning Bedrock va claude-on-aws endpointlarida `structured_outputs` yo'q. Eksportda haiku Azure'ga 19 marta,
     Anthropic'ka 3 marta tushgan, Bedrock'ka hech qachon.
   - ⚠️ Bizdagi `supports_structured_outputs()` model darajasidagi `/models` ga qaraydi, endpoint darajasini ko'rmaydi.
3. **`usage.cost` komissiyasiz summa — ×1.055 Standard karta-xaridi uchun to'g'ri.**
   - Komissiya kredit sotib olinganda olinadi: Standard 5,5 %, Business 8 %
     ([pricing](https://openrouter.ai/pricing)). Inference'ga ustama yo'q.
   - Eksportdagi arifmetika ham buni tasdiqlaydi: haiku 41 205 × $0.10/M + 72 182 × $0.50/M = $0.040211, `cost_total` esa $0.040202.
   - Business tarifiga o'tilsa — `openrouter_fee_x100=800`.
   - BYOK yoqilsa formula buziladi: `cost` faqat 5 % BYOK-haqi bo'lib qoladi
     ([usage-accounting-and-pricing](usage-accounting-and-pricing.md)).
4. **Rasm sarfning 73 % i.** Seedream qat'iy **$0.018/rasm** turadi. U `aspect_ratio`, `resolution` (1K|2K), `n`=1,
   `input_references` va `seed` ni qabul qiladi; `output_format` parametri yo'q. Eksportdagi 3 600 completion-token faqat axborot uchun: narxni u belgilamaydi.
   Rasm billing'i all-or-nothing: muvaffaqiyatsiz generatsiya to'lanmaydi ([image-generation](image-generation.md)).
5. **flux.2-klein-4b 400 ning ehtimoliy sababi.** Uning `output_format` i faqat `png`/`jpeg`, `resolution` parametri esa umuman
   yo'q. Biz `output_format:'webp'` va `resolution:'1K'` yuboramiz. Tavsiya: `output_format` ni yubormaslik — WEBP'ga baribir
   `_save_webp` da o'zimiz o'giramiz. ⚠️ Bitta sinov so'rovi bilan tasdiqlash kerak.
6. **Narx-zaxira kodida xato bor** (`model_prices` / `estimate_cost`).
   - Seedream uchun `/models?output_modalities=image` `prompt/completion/image = "0"` qaytaradi. Natijada `STATIC_PRICES` dagi
     $0.018 hech qachon ishlatilmaydi va `usage.cost` kelmasa narx «noma'lum» bo'lib qoladi.
   - `pricing.image` — **kirish**-rasm narxi. Chiqish narxi `pricing[]` (`billable: output_image`) ichida, manbasi
     `/images/models/<id>/endpoints`.
   - `STATIC_PRICES` dagi ba'zi narxlar eskirgan:
     - deepseek-v4.1-flash: $0.024/$0.375 yozilgan, `/models` 10-22 da $0.30/$1.20, 10-29 da $0.045/$0.50 ko'rsatadi; endpointlar
       $0.07–$0.60 / $0.18–$2.40 oralig'ida (10-29: $0.0141–$0.60 / $0.18–$2.40).
     - flux: $0.008 yozilgan, jonli narx $0.014/MP.
   - Hozir amaliy zarar yo'q: `usage.cost` 63/63 qatorda keldi.
7. **Reasoning — matn-xarajatining ≈40 % i.** `reasoning` yuborilmaydi, shuning uchun har model o'z default'ida ishlaydi.
   - haiku: adaptive, `medium`; chiqishning 38 % i reasoning.
   - deepseek: `high`; chiqishning 57 % i reasoning, o'rtacha javob 39 s.
   - `reasoning: {"effort": "low"}` ni ikkala model ham qo'llaydi; `"none"` reasoning'ni o'chiradi.
   - Sifatni lab'da qayta tekshirish shart ([reasoning](reasoning.md)).
8. **`data_collection: deny` o'qitishni yopadi, saqlashni (retention) emas.**
   - `deny` = «ma'lumot to'plamaydigan» provayderlar; provayderning saqlash siyosatini faqat ZDR cheklaydi
     ([provider-logging](https://openrouter.ai/docs/guides/privacy/provider-logging), [zdr](https://openrouter.ai/docs/guides/features/zdr)).
   - Bizning trafik ZDR bo'lmagan endpointlarga ham tushgan: Azure, Anthropic, AtlasCloud, Baidu, AI Studio.
   - `zdr: true` yoqilsa OCR butunlay to'xtaydi: gemini-2.5-flash(-lite) da ZDR endpoint yo'q.
   - ⚠️ Images API `provider` obyektida `data_collection` umuman yo'q ([privacy-zdr](privacy-zdr.md)).
9. **Bitta provayderli model 429 da failover qilolmaydi.**
   - gemini-2.5-flash-lite (OCR) va uning zaxirasi gemini-2.5-flash faqat Google AI Studio'da. Provayder 429 qaytarsa,
     faqat `models` fallback boshqa **modelga** o'tkazadi.
   - Lab'dagi 5/10 muvaffaqiyatsizlik shu sababli. OCR zaxirasini boshqa provayder-oilasidan tanlash kerak.
10. **Xatolar va pul** ([errors](errors.md), [keys-credits-limits](keys-credits-limits.md)):
    - 402 `limit_source=openrouter_in_flight_budget` — vaqtinchalik, `Retry-After` bilan keladi. Yangi, kam balansli hisobda
      uchraydi. Klientimiz har 402 ni yakuniy deb oladi.
    - 200 ichida `choices[0].finish_reason:"error"` kelishi mumkin. Klient buni alohida ushlamaydi va hisob-qatoriga
      `success=True` yozadi.
    - Stream bo'lmagan so'rov timeout bilan uzilsa ham **to'liq to'lanadi**. Timeout'dan keyingi retry esa ikki marta to'lashga olib keladi.
    - `GET /api/v1/key` dagi `limit_remaining` — **kalit-limitining** qoldig'i, hisob balansi emas. Haqiqiy balans
      `GET /api/v1/credits` da, u esa faqat Management-kalit bilan ishlaydi.
    - Tavsiya: «UzExam Slide Studio» kalitiga `limit` qo'yish va `limit_reset: monthly`.
11. **Haiku 5.5 uzun-kontekst narxi.** ≥100K prompt-tokenda narx 5× oshadi: $0.50/$2.50 (`pricing.overrides`).
    Slides materiali ≤60K belgi (taxminan 15–30K token ⚠️ o'lchanmagan), shuning uchun xavfsiz. Lekin 100K chegarasi kod-chegarasi sifatida turishi kerak.
12. **Kichik deprecation'lar** ([changelog](changelog.md)):
    - `max_tokens` Chat API-referensida deprecated (`max_completion_tokens`), lekin ishlaydi. 10-29: unda qoling — endpointlar `max_tokens` ni e'lon qiladi.
    - `X-Title` → `X-OpenRouter-Title` (eskisi qabul qilinadi).
    - `web` plugin va `:online` → `openrouter:web_search`.
    - UzExam modellarining birortasida `expiration_date` yo'q.
13. **Tejash dastaklari:**
    - Batch API: `haiku-5.5:batch` $0.05/$0.25, `deepseek-v4.1-flash:batch` $0.05/$0.15. Faqat fon ishlari uchun; per-result
      `usage` da `cost` yo'q, rasm-chiqish yo'q ([batch](batch.md)).
    - Haiku keshi faqat `cache_control` bilan ishlaydi: `supports_implicit_caching: false`, minimum 512 token. Tejash kichik —
      kirish haiku xarajatining atigi ~10 % i ([caching](caching.md)).

### Real sarf (activity-eksport, 2026-10-21 19:59 → 10-22 08:07)

63 generatsiya, kalit «UzExam Slide Studio», jami **$0.393229** (komissiya bilan ≈ $0.415), BYOK 0, bekor qilingan 0.

| Model | So'rov | $ | Ulush | Asosiy provayder(lar) |
|---|---:|---:|---:|---|
| `bytedance-seed/seedream-5-0-flash` | 16 | 0.288000 | 73,2 % | Seed 16 |
| `deepseek/deepseek-v4.1-flash` | 13 | 0.048385 | 12,3 % | 7 xil: InferenceNet 3, Baidu 3, BaseTen 2, Decart 2, AtlasCloud, Wafer, Morph |
| `anthropic/claude-haiku-5.5` | 22 | 0.040202 | 10,2 % | Azure 19, Anthropic 3 |
| `google/gemini-3.1-flash-lite` | 3 | 0.009391 | 2,4 % | Google (Vertex) 3 |
| `google/gemini-2.5-flash-lite` | 9 | 0.007251 | 1,8 % | Google AI Studio 9 |

Tokenlar: prompt 61 318, completion 236 726 (shundan reasoning 75 969), cached 1 664 (faqat deepseek, −$0.000361).
Batafsil: [usage-accounting-and-pricing.md](usage-accounting-and-pricing.md) («UzExam real sarfi» bo'limi).

## Muhim gotcha'lar (qisqa)

- `/models` dagi narxlar **USD/token satr** ko'rinishida (×1 000 000 = $/M). `pricing.overrides` — uzun-kontekst tarifi.
  Endpoint narxi model narxidan farq qilishi mumkin: haqiqiy manba `usage.cost`.
- Model-darajadagi `supported_parameters` — endpointlarning **birlashmasi**. Aniq ro'yxat `/models/<id>/endpoints` da.
- Rasm-modellar oddiy `/models` da yo'q: `?output_modalities=image` yoki `/api/v1/images/models` dan olinadi.
- Ochiq-vaznli modellarda (deepseek) fp4/fp8 kvantlangan endpointlar ham default pool'da turadi. Kerak bo'lsa
  `provider.quantizations` va `max_price` bilan cheklang ([provider-routing](provider-routing.md)).
- Response caching hit'ida `usage` nolga teng va narx haqiqatan $0. Zero Completion Insurance `finish_reason: length` ni qoplamaydi.
- 10-28 dan default routing narx + tezlik + ishonchlilik bo'yicha («Routing Cost»); `provider.order` va aniq `provider.sort` uni chetlab o'tadi,
  `only`/`ignore` esa faqat nomzodlarni filtrlaydi.
- Top-level `/models` narxi «top provayder» narxi va hafta ichida ham o'zgaradi (deepseek: 10-21 0.024 → 10-22 0.30 → 10-29 0.045 kirish).

## Sources

- 2026-11-17: https://openrouter.ai/docs/changelog.md (→ 11-12), https://openrouter.ai/pricing.md, blog 10-26 → 11-16 (`changelog.md` §0c), https://openrouter.ai/api/v1/models?output_modalities=all, `/images/models`, `/endpoints/zdr` (jonli)

- https://openrouter.ai/docs/llms.txt (10-29: yagona indeks), https://openrouter.ai/docs/llms-full.txt, https://openrouter.ai/llms.txt
- https://openrouter.ai/docs/_llms/docs.txt, https://openrouter.ai/docs/_llms/api-reference.txt (10-22 ishlagan, 10-29: 404)
- https://openrouter.ai/pricing, https://openrouter.ai/pricing.md (2026-10-29)
- https://openrouter.ai/docs/changelog (07-03 → 10-27)
- https://openrouter.ai/blog/announcements/how-we-rebuilt-provider-routing/ (2026-10-28)
- https://openrouter.ai/blog/announcements/csam-screening/ (2026-10-27)
- https://openrouter.ai/docs/faq
- https://openrouter.ai/docs/guides/routing/provider-selection
- https://openrouter.ai/docs/guides/privacy/provider-logging
- https://openrouter.ai/docs/guides/features/zdr
- https://openrouter.ai/docs/api_reference/limits
- https://openrouter.ai/docs/api_reference/streaming
- https://openrouter.ai/docs/api_reference/errors-and-debugging
- https://openrouter.ai/docs/guides/overview/multimodal/image-generation
- https://openrouter.ai/docs/guides/best-practices/reasoning-tokens
- https://openrouter.ai/docs/cookbook/evaluate-and-optimize/model-migrations/claude-5-5
- https://openrouter.ai/docs/cookbook/administration/usage-accounting
- https://openrouter.ai/api/v1/models, https://openrouter.ai/api/v1/images/models, `/api/v1/models/<id>/endpoints`,
  `/api/v1/images/models/<id>/endpoints`, https://openrouter.ai/api/v1/endpoints/zdr (jonli, 2026-10-22 va 2026-10-29)
- https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017/llms.txt, https://openrouter.ai/openai/gpt-6.1-terra/llms.txt (per-model, 2026-10-29)
- Egasining activity-eksporti `openrouter_activity_2026-10-22.csv` (faqat yig'indilar)
- To'liq ro'yxat: `manifest.json`

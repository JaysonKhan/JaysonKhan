# OpenRouter — Maxfiylik, loglash va ZDR

> **2026-11-17:** pastdagi «2026-11-17 yangilanishi» (Safety Retention darajasi, Google Vertex 10-18, Images API `zdr`/`data_collection`).
> Holat: 2026-10-29 (10-22 dagi o'qishga 10-27 CSAM-e'loni, ZDR sahifasining 10-29 qayta o'qilishi va 10-29 jonli `/endpoints/zdr` qo'shildi).
> ZDR-taqqoslash jonli `GET /api/v1/endpoints/zdr` va `/api/v1/models/<id>/endpoints` JSON'lari asosida (2026-10-22 va 2026-10-29).

## Qisqacha
- **OpenRouter o'zi** prompt va javobni saqlamaydi, agar siz ikki opt-in'dan birini yoqmagan bo'lsangiz (Private I/O Logging yoki «OpenRouter use of inputs/outputs» — 1 % chegirma evaziga). **Metadata** (token soni, latency, model, narx…) har doim saqlanadi ([manba](https://openrouter.ai/docs/guides/privacy/data-collection)).
- Provayder siyosati **ikki alohida o'q**: *o'qitish (training)* va *saqlash (retention)*. `provider.data_collection: "deny"` — birinchisiga oid (o'qitadigan/to'playdigan provayderlar chiqadi); saqlashni faqat **ZDR** (`provider.zdr: true` yoki hisob/guardrail sozlamasi) kafolatlaydi ([provider-logging](https://openrouter.ai/docs/guides/privacy/provider-logging), [zdr](https://openrouter.ai/docs/guides/features/zdr)).
- ZDR har so'rovda (`provider.zdr`), hisob darajasida 5 model-guruh bo'yicha va guardrail'da yoqiladi; so'rov-parametri faqat **qo'shadi** (OR), o'chira olmaydi.
- Hududiy marshrut (`eu.openrouter.ai`, `us.openrouter.ai`) — Business/Enterprise; prompt/javob hududdan chiqmaydi, lekin hisob/billing/xavfsizlik loglari AQShda bo'lishi mumkin ([manba](https://openrouter.ai/docs/guides/features/in-region-routing)).
- **2026-10-27 dan — CSAM-tekshiruv** ([blog](https://openrouter.ai/blog/announcements/csam-screening/), [zdr](https://openrouter.ai/docs/guides/features/zdr)):
  - OpenRouter barcha inference so'rovlarini, **ZDR trafigini ham**, o'tish paytida CSAM uchun tekshiradi: ma'lum material xesh-bazasi bilan
    solishtiriladi, yangi shubhali material — klassifikator bilan.
  - Potensial CSAM deb belgilangan kontent odam-ko'rigi, xabar berish va qonuniy saqlash uchun **saqlanishi mumkin**. Xabar qilingan material
    1 yil saqlanadi (AQSh, 18 U.S.C. § 2258A); bu har belgilanganga emas, faqat xabar qilinganga tegishli.
  - Bu boshqa maqsadda saqlashga yoki o'qitishga ruxsat emas. [Data collection](https://openrouter.ai/docs/guides/privacy/data-collection) sahifasi
    ham 10-29 da shu istisno bilan yangilangan; ZDR sahifasidagi «OpenRouter's Retention Policy» esa shunday qayta yozilgan:
    ZDR kontenti ishlovdan keyin saqlanmaydi — siz o'zingiz saqlashni tanlasangiz yoki CSAM-ko'rik/xabar/qonuniy saqlash kerak bo'lsa bundan mustasno.
  - Provayderlar o'z avtomatik xavfsizlik-tekshiruvi uchun kontentni belgilanishidan oldin ham bir muddat saqlashi mumkin — bu ularning siyosati.

## OpenRouter o'zi nimani saqlaydi

| Ma'lumot | Default | Izoh |
|---|---|---|
| Prompt va javob | **Saqlanmaydi** | Xato bo'lsa ham loglanmaydi ([FAQ](https://openrouter.ai/docs/faq)). Istisno (10-27 dan): CSAM-shubhali deb belgilangan kontent ko'rik va qonuniy saqlash uchun qolishi mumkin |
| So'rov metadata'si | Saqlanadi | token, latency, model, narx — Logs/Activity va reyting uchun; kontentsiz |
| Anonim kategoriyalash | Kichik namuna | Opt-in bo'lmasa hisob/user-ID'ga bog'lanmaydi; ZDR-siyosatli model bajaradi |
| Private I/O Logging | O'chiq (opt-in, Beta) | Observability'da yoqiladi; faqat sizning ko'rishingiz uchun |
| «OpenRouter use of I/O» | O'chiq (opt-in) | Privacy'da; OpenRouter mahsulotni yaxshilashga ishlatadi, evaziga **1 % chegirma** |
| Response cache | O'chiq (opt-in) | Edge'da TTL (default 300 s, ≤ 86 400 s) davomida; faqat o'sha kalit o'qiydi; o'qitishga ishlatilmaydi; **hisob-darajasidagi ZDR** yoqilsa ishlamaydi ([manba](https://openrouter.ai/docs/guides/features/response-caching)) |

**Private I/O Logging tafsilotlari** ([manba](https://openrouter.ai/docs/guides/features/input-output-logging)):
- Alohida Google Cloud Storage loyihasi, AES-256; saqlash **kamida 3 oy**, undan keyin OpenRouter ixtiyorida — o'chirish faqat support@ ga so'rov bilan.
- Tashkilotda org-admin hammaning kontentini ko'radi; a'zo — faqat o'zi yaratgan kalitlar bo'yicha.
- Kalit filtri: Included/Excluded API Keys (exclude ustun). Workspace API maydonlari: `is_observability_io_logging_enabled`, `io_logging_sampling_rate` (0.0001–1), `io_logging_api_key_ids`, `is_data_discount_logging_enabled` ([manba](https://openrouter.ai/docs/api/api-reference/workspaces/create-a-workspace)).
- `eu.`/`us.` domenlari orqali kelgan so'rovlarda I/O logging **o'tkazib yuboriladi**.
- Saqlangan kontentni o'qish: `GET /api/v1/generation/content` (faqat sarlavha o'qildi — qisman ⚠️).

## Provayder siyosatlari: o'qitish va saqlash

([provider-logging](https://openrouter.ai/docs/guides/privacy/provider-logging), [zdr](https://openrouter.ai/docs/guides/features/zdr))
- OpenRouter har **endpoint** uchun alohida siyosatni tuzilgan ma'lumot sifatida yuritadi (provayder umumiy siyosatidan farq qilishi mumkin; ba'zan provayder bilan maxsus kelishuv). Siyosatni aniqlay olmasa — **«saqlaydi va o'qitadi»** deb belgilaydi.
- Model sahifalarida **Data Policy** tegi — «yakuniy manba emas, eng yaxshi bilimimiz» ([manba](https://openrouter.ai/docs/guides/routing/provider-selection)).
- Hisob Privacy'da «o'qitadigan provayderlarga ruxsat» — **pullik va bepul modellar uchun alohida**. Guardrail maydonlari: `enable_paid_model_training`, `enable_free_model_training`, `enable_free_model_publication` (promptni e'lon qiladigan bepul endpointlar) ([manba](https://openrouter.ai/docs/api/api-reference/guardrails/create-a-guardrail)).
- **Saqlash (retention)** bo'yicha OpenRouter'da alohida marshrut-qoidasi yo'q — faqat ZDR mexanizmi orqali. Ba'zi provayderlar o'qitmaydi, lekin **saqlaydi** (suiiste'molni tekshirish yoki huquqiy sabab).
- Bu siyosatlar faqat **model provayderlariga** tegishli; server-tool va plaginlar (veb-qidiruv, sandbox) o'z siyosatiga ega.

## `provider.data_collection`

| Qiymat | Hujjatdagi ma'no |
|---|---|
| `"allow"` (default) | Ma'lumotni vaqtinchalik bo'lmagan tarzda saqlaydigan va o'qitishi mumkin bo'lgan provayderlar ham ishlatiladi |
| `"deny"` | Faqat foydalanuvchi ma'lumotini «to'plamaydigan» provayderlar |

([manba](https://openrouter.ai/docs/guides/routing/provider-selection))
- Sovereign AI sahifasi `deny` ni aniq «**o'qitishning oldini olish**» deb ta'riflaydi; Privacy'dagi hisob-darajasi ekvivalenti — «kirishni o'qitish uchun saqlaydigan provayderlarni o'chirish» ([manba](https://openrouter.ai/docs/guides/features/sovereign-ai)).
- So'rovdagi routing hisob privacy-darajasiga mos provayder topmasa — xato, so'rov bajarilmaydi ([FAQ](https://openrouter.ai/docs/faq)).
- **Xulosa:** `deny` ≠ «saqlanmaydi». Retention'ni yopish uchun ZDR kerak. Dalil: bizning `deny` bilan yuborilgan so'rovlarimiz ZDR-ro'yxatida **yo'q** endpointlarga ham tushgan (pastda «UzExam eslatmasi»).

## Zero Data Retention (ZDR)

ZDR = provayder ma'lumotni hech qancha vaqt saqlamaydi (demak o'qita ham olmaydi) ([manba](https://openrouter.ai/docs/guides/features/zdr)).

**Yoqish darajalari** (hammasi OR — biri yoqilsa, ZDR amal qiladi):

| Daraja | Qanday |
|---|---|
| So'rov | `"provider": {"zdr": true}`; `false`/yo'q — hisob/guardrail sozlamasini **bekor qilmaydi** |
| Hisob (Settings → Privacy) | 5 model-guruh uchun alohida toggle |
| Guardrail | `enforce_zdr_anthropic`, `enforce_zdr_openai`, `enforce_zdr_google`, `enforce_zdr_xai`, `enforce_zdr_other` (eski `enforce_zdr` — eskirgan, berilmagan maydonlarga nusxalanadi) |
| BYOK kalit | Provayder bilan o'z ZDR-shartnomangiz bo'lsa kalitda e'lon qilinadi (video-generatsiyaga tegishli emas) |
| Private endpoint | «Not declared» / «Declared non-ZDR» → ZDR-hovuzga kirmaydi; «Declared ZDR» → kiradi (OpenRouter override ustun) |

**Model-guruhlar:**

| Guruh | Yoqilganda |
|---|---|
| Anthropic | First-party Anthropic endpointlari chiqadi (Bedrock va Vertex qoladi) |
| OpenAI | First-party OpenAI chiqadi (Azure qoladi) |
| Google | AI Studio chiqadi (Vertex qoladi) |
| SpaceXAI | ZDR bo'lmagan SpaceXAI endpointlari chiqadi |
| All other models | Qolgan barcha ZDR-siz endpointlar chiqadi |

Nozik joylar:
- Implicit (xotiradagi) prompt-kesh «saqlash» hisoblanmaydi — kesh qiladigan endpointlar ZDR'da ruxsat.
- `allow_safety_retention_google` / `allow_safety_retention_other`: ZDR-only so'rovlar **xavfsizlik-monitoringi uchun saqlaydigan** endpointlarga ruxsat beradimi; `false` — faqat sof zero-retention. Hisob sozlamasini meros oladi, guardrail faqat qattiqroq qila oladi ([manba](https://openrouter.ai/docs/api/api-reference/guardrails/create-a-guardrail)).
- ZDR faqat inference-marshrutga; plagin/tool'larga (web search va h.k.) tegmaydi. Hisob yoki guardrail ZDR'ida Web Search/Web Fetch Firecrawl dvigatelini rad etadi. `provider.zdr` Advisor/Subagent ichki generatsiyalariga uzatiladi, tool-backend'lar filtrlanmaydi.
- OpenRouter o'zi ham ZDR-siyosatda (logging opt-in bo'lmasa).

## ZDR ro'yxati: `GET /api/v1/endpoints/zdr`

«ZDR'ning mavjud endpointlarga ta'sirini oldindan ko'rish» — ZDR-siyosatli endpointlar ro'yxati, provayder siyosati o'zgarsa avtomatik yangilanadi ([manba](https://openrouter.ai/docs/api/api-reference/endpoints/preview-the-impact-of-zdr-on-the-available-endpoints)). Element maydonlari `/models/<id>/endpoints` dagidek: `model_id`, `provider_name`, `tag`, `pricing`, `supported_parameters`, `supports_implicit_caching`, `quantization`, `status`, `uptime_*`, `latency_last_30m`… — alohida «data policy» maydoni yo'q; `/models/<id>/endpoints` javobida ham training/retention maydoni yo'q (2026-10-22 JSON'da tekshirildi). Jonli holat (2026-10-22): **1 053 endpoint, 375 model, 64 provayder**; first-party Anthropic provayderi ro'yxatda umuman yo'q. 10-29: **1 087 endpoint, 383 model, 66 provayder**. 10-14/15 dan javobda `supports_diarization` va `service_tier` majburiy maydonlar; 10-27 dan endpoint 503 qaytarishi mumkin ([changelog](https://openrouter.ai/docs/changelog)).

## Hududiy marshrut (In-Region Routing) va Sovereign AI

([in-region](https://openrouter.ai/docs/guides/features/in-region-routing), [sovereign](https://openrouter.ai/docs/guides/features/sovereign-ai))
- **Business va Enterprise** (EU — Business'da self-serve, shartnoma/minimum yo'q). Yoqiladigan sozlama yo'q: so'rovni `https://eu.openrouter.ai` yoki `https://us.openrouter.ai` ga yuborasiz. EU = EU/EEA + UK + Shveytsariya.
- **Fail-closed:** hududda onboard qilingan endpoint bo'lmasa — xato, hududdan tashqariga fallback yo'q. Global/cross-region deploylar (Bedrock `global.`, Vertex `global`) va Auto Router kabi routerlar hech qachon kirmaydi.
- Hududda **mavjud emas**: web search (faqat US'da Exa), `web_fetch`, files/image-generation/Fusion/shell/bash server-tool'lari, Batch API, EU'da `native` dan boshqa PDF-dvigatel (US: `native` + `mistral-ocr`; `cloudflare-ai` faqat global).
- Majburlash: guardrail `allowed_data_regions` — `global` / `europe` / `us` (Models API filtri esa `region=eu`); boshqa domendan kelgan so'rov inferencedan oldin 403. Barcha API yuzalariga amal qiladi.
- Hudud ichida: prompt/javob qayta ishlash, provayder inference, OpenRouter so'rov-ishlovi. AQShda bo'lishi mumkin: hisob, billing, autentifikatsiya, xavfsizlik loglari, abuse-monitoring metadata'si. BYOK deploy va Broadcast manzili — sizning javobgarligingiz.
- GDPR: DPA + SCC; EU-only Exhibit A — yozma tanlansa ([DPA](https://openrouter.ai/data-processing-agreement)).
- Hududiy modellar: `eu.openrouter.ai/api/v1/models`, yoki asosiy domenda `?region=eu|us`; `/api/v1/models/user` hududiy domen orqali.
- Sovereign «stek»: hududiy URL → guardrail region → ZDR → `data_collection: deny` → BYOK/Broadcast'ni ham shu hududda joylash.

## 2026-11-17 yangilanishi

- **Safety Retention — uchinchi daraja** (blog 10-26; ZDR, data-collection va provider-logging sahifalari 11-17 da shunga moslab qayta yozilgan):
  | Daraja | Ma'nosi | O'qitiladimi |
  |---|---|---|
  | ZDR | ishlovdan keyin muntazam saqlash yo'q (CSAM istisnosi bilan) | yo'q |
  | Safety Retention | OpenRouter yoki provayder **istalgan** so'rovni (belgilanmagan bo'lsa ham) faqat suiiste'molni aniqlash/tergov uchun saqlashi mumkin | yo'q |
  | Retention and Training | provayder siyosatiga ko'ra saqlash va o'qitish | bo'lishi mumkin |
- ZDR majburlanganda Safety Retention endpointlariga ruxsat — alohida tanlov, **Google** va **boshqa modellar** uchun alohida. Tanlanmagan bo'lsa:
  self-serve hisoblarda «Allow Safety Retention», enterprise'da «ZDR only». So'rovdagi `zdr: true` ham shu hisob/guardrail tanloviga bo'ysunadi.
- **Google 2026-10-18 dan** Vertex orqali Gemini uchun Safety Retention talab qiladi: default'da prompt saqlanmaydi, lekin klassifikator belgilagani
  90 kungacha saqlanishi mumkin, o'qitilmaydi. Bunday endpoint qat'iy ZDR emas; model sahifasida «ZDR compatible: Only with Safety Retention allowed».
  ⚠️ Jonli `/endpoints/zdr` (11-17) da gemini-3.1/3.5-flash-lite'ning Vertex endpointlari bor — ro'yxat Safety Retention'ni ajratmaydi (tekshirilmadi).
- OpenRouter o'zi: promptni faqat opt-in bo'lsa yoki CSAM-ko'rik uchun saqlaydi; Safety Retention endpointlari istisno (u yerda saqlash mumkin).
  «OpenRouter Use of Inputs/Outputs» opt-in'i — 1 % chegirma evaziga (o'chiq).
- ZDR faqat inference-routingga tegadi; plagin/server-tool'larga (web search va h.k.) tegmaydi. ZDR majburlansa Firecrawl engine rad etiladi.
- **Images API** endi `provider.zdr` va `provider.data_collection` ni qabul qiladi ([image-generation](image-generation.md)). Seedream (Seed) ZDR-ro'yxatida bor.
- **UzExam'ga ta'sir:**
  - OCR (`gemini-2.5-flash-lite`) va DTM varaqa-zaxirasi (`gemini-2.5-flash`) — hamon faqat Google AI Studio, ZDR endpointi **0**.
  - `gemini-3.1-flash-lite` va `gemini-3.5-flash-lite` da Vertex endpointlari ZDR-ro'yxatida, lekin ular Safety Retention bo'lishi mumkin.
  - Haiku-5.5 ZDR'i o'zgarmagan: Vertex ×3 + Bedrock ×3. Bizning trafik (Azure/Anthropic) ZDR emas.
  - `legal_slides.py` matnida «saqlanmaydi» degan va'da bo'lsa, Safety Retention va CSAM-istisnosi bilan solishtiring (qaror egasida).

## UzExam eslatmasi

Klient (`apps/content_import/openrouter.py`) chat so'rovlarida `provider={'data_collection':'deny'}` yuboradi (`SlidesSettings.data_collection_deny`, default True); `zdr` yuborilmaydi. Huquqiy matn (`apps/settings/legal_slides.py`, bo'lim `ai-slides-maxfiylik`): «so'rovlar provayderga **«ma'lumotni o'rgatishga ishlatmaslik»** (data_collection: deny) sharti bilan… biz tomonda so'rov matni saqlanmaydi».

**Huquqiy matn tekshiruvi:**
- ✅ «o'rgatishga ishlatmaslik» — hujjat bilan mos (`deny` = o'qitish/to'plashni istisno qiladi).
- ✅ «biz tomonda saqlanmaydi» — UzExam haqida; OpenRouter tomonida ham to'g'ri, **agar** hisobda Private I/O Logging va «OpenRouter use of I/O» o'chiq bo'lsa ⚠️ tekshirilmagan (dashboard: Observability + Privacy).
- ⚠️ Matnda «provayder saqlamaydi» degan va'da yo'q — va bo'lmasligi kerak: `deny` retention'ni yopmaydi.
- (10-29) CSAM-tekshiruv (10-27) «biz tomonda saqlanmaydi» iborasiga tegmaydi — u UzExam haqida. Lekin OpenRouter tomonida endi ochiq istisno bor:
  belgilangan kontent saqlanishi mumkin. Matnni o'zgartirish-o'zgartirmaslik egasining qarori ⚠️. Modul docstring'idagi qisqa «`data_collection: deny`, saqlanmaydi» iborasi noto'g'ri o'qilishi mumkin; zarur bo'lsa matnga «provayder suiiste'mol-nazorati uchun so'rovni vaqtincha saqlashi mumkin» qo'shish yoki matn-generatsiyaga `zdr: true` yoqish.

**Haqiqiy trafik (activity-eksport, 63 generatsiya) va ZDR-ro'yxat taqqoslovi** (2026-10-22):

| Model | Endpointlar | ZDR'da | ZDR + `structured_outputs` | Trafik qayerga ketgan (ZDR-mi?) |
|---|---|---|---|---|
| `anthropic/claude-haiku-5.5` | 10 | 6: `amazon-bedrock` ×3, `google-vertex` ×3 | faqat Vertex ×3 | Azure 19, Anthropic 3 — **ikkalasi ZDR emas** |
| `deepseek/deepseek-v4.1-flash` | 38 | 33 (ZDR emas: alibaba, atlas-cloud, baidu, gmicloud, streamlake) | 30 | BaseTen, InferenceNet, Wafer, Morph, Decart — ZDR; **AtlasCloud 1, Baidu 3 — ZDR emas** |
| `google/gemini-2.5-flash-lite` (OCR) | 3 (faqat AI Studio) | **0** | — | Google AI Studio 9 — ZDR emas |
| `google/gemini-2.5-flash` (OCR zaxira) | 3 (faqat AI Studio) | **0** | — | — |
| `google/gemini-3.1-flash-lite` | 8 | 5 (Vertex) | 5 | Google (Vertex) 3 — ZDR |
| `bytedance-seed/seedream-5-0-flash` (rasm) | 1 (`seed`) | 1 | — | Seed 16 — ZDR |

**10-29 jonli `/endpoints/zdr` bo'yicha yangilanish:**

| Model | Endpointlar | ZDR'da | ZDR + `structured_outputs` | ZDR emas |
|---|---|---|---|---|
| `anthropic/claude-haiku-5.5` | 10 | 6 | 3 (Vertex) | `azure/global`, `azure/us`, `anthropic`, `claude-on-aws` — o'zgarmagan |
| `deepseek/deepseek-v4.1-flash` | 41 | 36 | 33 | `atlas-cloud/fp8`, `streamlake/fp8`, `gmicloud/fp8`, `baidu/fp8`, `alibaba` |
| `deepseek/deepseek-v4.1-flash-1017` | 42 | 35 | 33 | **`deepseek` (DeepSeek o'zi)**, `streamlake/fp8`, `gmicloud/fp8`, `atlas-cloud/fp8`, `baidu/fp8`, `mistral/fp8`, `alibaba` |
| `google/gemini-2.5-flash-lite` / `-2.5-flash` | 3 / 3 | **0 / 0** | — | hammasi (faqat AI Studio) — o'zgarmagan |
| `google/gemini-3.1-flash-lite` | 8 | 5 (Vertex) | 5 | AI Studio ×3 |
| `openai/gpt-6.1-terra` | 4 | 1 (`azure/eu`) | 1 | OpenAI ×3 |
| `bytedance-seed/seedream-5-0-flash` | 1 | 1 (`seed`) | — | — |

- `zdr: true` hamon OCR'ni (gemini-2.5-flash-lite) va DTM varaqa-OMR'ni (gemini-2.5-flash) butunlay to'xtatadi.
- -1017 ga o'tilsa ham DeepSeek'ning o'z endpointi ZDR emas; `data_collection: deny` unga ruxsat beradimi — ochiq API'da belgi yo'q ⚠️.

Xulosalar:
- `data_collection: deny` bilan ham trafik ZDR bo'lmagan endpointlarga (Azure, first-party Anthropic, AtlasCloud, Baidu, AI Studio) tushgan → «provayder saqlamaydi» deb bo'lmaydi.
- **`zdr: true` yoqilsa:** OCR **butunlay ishlamaydi** (gemini-2.5-flash-lite va 2.5-flash'da ZDR endpoint 0 → «no endpoints»); OCR'ni ZDR'li modelga (masalan `gemini-3.1-flash-lite` — Vertex; lekin u apostroflarni tushiradi) ko'chirish kerak bo'ladi. Haiku faqat Bedrock+Vertex'ga qisqaradi; Bedrock'da `structured_outputs` yo'q → `json_schema strict` faqat Vertex'da kafolatli (`require_parameters` o'chiq paytda Bedrock'ga tushsa sxema qo'llanmasligi mumkin ⚠️ tekshirilmagan). DeepSeek zaxirasiga ta'siri kichik (33/38). Rasm (seedream) — o'zgarmaydi.
- Muqobil: hisob-darajasida faqat «All other models» guruhiga ZDR (deepseek uchun), yoki faqat matn-generatsiya chaqiruvlariga `provider.zdr: true` — OCR'ga emas.
- `POST /api/v1/images` so'roviga `provider.data_collection` qo'llanishi hujjatda ko'rinmadi ⚠️ tekshirilmagan (seedream baribir ZDR-ro'yxatda).
- Hududiy marshrut (EU/US) bizga kerak emas: foydalanuvchilar O'zbekistonda, Business tarifi talab qilinadi, OCR uchun EU'da faqat `native` PDF-dvigatel (bizda ham `native`).
- Tavsiya-tekshiruv ro'yxati (dashboard, egasi): Privacy → paid/free training toggle'lari o'chiq; Observability → I/O Logging o'chiq; Privacy → «OpenRouter use of inputs/outputs» (1 % chegirma) o'chiq; Response caching ishlatilmaydi ⚠️ tekshirilmagan.

## Ziddiyatlar / tekshirilmagan
- FAQ: «log qiladigan yoki siyosati aniqlanmagan provayderlarga privacy'dagi *model training* toggle yoqilmaguncha yo'naltirilmaydi» — logging va training aralashtirilgan; provider-selection esa `data_collection` default `allow` deydi. Hisobimizdagi default toggle holati ⚠️ tekshirilmagan.
- ZDR sahifasidagi provider-logging «to'liq ro'yxati» jadvali yuklangan matnda bo'sh (dinamik) — provayderlarning retention-muddati jadvalini ko'ra olmadik ⚠️.
- `/endpoints/zdr` provayder-default siyosatini aks ettirishi, alohida endpoint farq qilishi mumkinligi hujjatda aytilgan — taqqoslash 10-22 holati, keyin o'zgarishi mumkin.
- Activity-eksportdagi har bir so'rov `deny` bilan ketganini eksport o'zi ko'rsatmaydi; bu klient kodidan (default True) kelib chiqqan xulosa.

## Sources
- https://openrouter.ai/docs/guides/privacy/data-collection (10-22; 10-29 qayta o'qildi — «CSAM deb belgilangan kontent» istisnosi qo'shilgan)
- https://openrouter.ai/docs/guides/privacy/provider-logging
- https://openrouter.ai/docs/guides/features/zdr (10-22, 10-29 qayta o'qildi)
- https://openrouter.ai/blog/announcements/csam-screening/ (2026-10-27)
- https://openrouter.ai/docs/api/api-reference/endpoints/preview-the-impact-of-zdr-on-the-available-endpoints (10-22, 10-29 qayta o'qildi)
- https://openrouter.ai/docs/changelog (10-13 → 10-27)
- https://openrouter.ai/docs/guides/features/in-region-routing
- https://openrouter.ai/docs/guides/features/sovereign-ai
- https://openrouter.ai/docs/guides/features/input-output-logging
- https://openrouter.ai/docs/guides/features/response-caching
- https://openrouter.ai/docs/guides/routing/provider-selection
- https://openrouter.ai/docs/api/api-reference/guardrails/create-a-guardrail
- https://openrouter.ai/docs/api/api-reference/workspaces/create-a-workspace
- https://openrouter.ai/docs/api/api-reference/generations/get-stored-prompt-completion-and-error-content-for-a-generation
- https://openrouter.ai/docs/faq
- https://openrouter.ai/data-processing-agreement
- https://openrouter.ai/api/v1/endpoints/zdr (jonli, 2026-10-22 va 2026-10-29)
- https://openrouter.ai/api/v1/models/deepseek/deepseek-v4.1-flash-1017/endpoints, https://openrouter.ai/api/v1/models/openai/gpt-6.1-terra/endpoints (jonli, 2026-10-29)
- https://openrouter.ai/api/v1/models/anthropic/claude-haiku-5.5/endpoints
- https://openrouter.ai/api/v1/models/deepseek/deepseek-v4.1-flash/endpoints
- https://openrouter.ai/api/v1/models/google/gemini-2.5-flash-lite/endpoints
- https://openrouter.ai/api/v1/models/google/gemini-2.5-flash/endpoints
- https://openrouter.ai/api/v1/models/google/gemini-3.1-flash-lite/endpoints
- https://openrouter.ai/api/v1/images/models/bytedance-seed/seedream-5-0-flash/endpoints
- https://openrouter.ai/blog/announcements/introducing-safety-retention/ (2026-10-26)
- https://openrouter.ai/docs/guides/privacy/data-collection.md, https://openrouter.ai/docs/guides/privacy/provider-logging.md, https://openrouter.ai/docs/guides/features/zdr.md (2026-11-17)
- https://openrouter.ai/api/v1/endpoints/zdr (jonli, 2026-11-17: 1 167 endpoint, 402 model)

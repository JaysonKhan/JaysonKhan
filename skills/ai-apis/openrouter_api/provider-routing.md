# OpenRouter — provayder routing (`provider` obyekti, service tier, load balancing)

> **2026-11-17:** pastdagi «2026-11-17 yangilanishi».
> Holat: 2026-10-29 (10-22 dagi o'qishga 10-28 dagi yangi routing-algoritmi va 10-29 jonli JSON qo'shildi). Endpoint-faktlar — jonli
> `GET /api/v1/models/<id>/endpoints` (2026-10-22 va 2026-10-29).

## `provider` obyekti — to'liq jadval

So'rov tanasiga (`/chat/completions`, Responses, Messages) qo'yiladi ([provider selection](https://openrouter.ai/docs/guides/routing/provider-selection)).

| Maydon | Tur | Default | Ta'siri |
|---|---|---|---|
| `order` | string[] | — | Shu provayderlarni shu tartibda sinash; keyin (agar `allow_fallbacks` true) qolganlari. Load balancing o'chadi. BYOK kalitingiz har nomlangan provayder ichida birinchi |
| `allow_fallbacks` | bool | `true` | `false` → ro'yxatdagilar (yoki eng yaxshi bitta) yiqilsa boshqasiga o'tmaydi |
| `require_parameters` | bool | `false` | So'rovdagi **barcha** parametrni qo'llaydigan endpointlargagina yuborish (pastda) |
| `data_collection` | `"allow"` \| `"deny"` | `"allow"` | `deny` → ma'lumotni saqlab, o'qitishda ishlatishi mumkin bo'lgan provayderlar chiqariladi |
| `zdr` | bool | — | `true` → faqat Zero Data Retention endpointlari. Akkaunt/guardrail ZDR bilan «OR»: so'rov uni faqat yoqa oladi, o'chira olmaydi |
| `enforce_distillable_text` | bool | — | Faqat muallifi matn-distillyatsiyaga ruxsat bergan modellar |
| `only` | string[] | — | Faqat shu provayderlar. Akkauntdagi «allowed providers» — shift; kesishma bo'sh bo'lsa 404 |
| `ignore` | string[] | — | Shu provayderlarni o'tkazib yuborish (akkauntdagi ignore-ro'yxat bilan birlashadi) |
| `quantizations` | string[] | — | `int4`, `int8`, `fp4` (mxfp4/nvfp4 ni ham qamraydi), `mxfp4`, `nvfp4`, `fp6`, `fp8` (mxfp8 ham), `mxfp8`, `fp16`, `bf16`, `fp32`, `unknown` |
| `sort` | string \| object | — | `"price"`, `"throughput"`, `"latency"` yoki `{by, partition: "model"\|"none"}`. Load balancing o'chadi |
| `preferred_min_throughput` | number \| object | — | tok/s; son = p50, obyekt = `{p50, p75, p90, p99}`. Yumshoq: mos kelmaganlar ro'yxat oxiriga suriladi, chiqarilmaydi |
| `preferred_max_latency` | number \| object | — | soniya; xuddi shunday yumshoq |
| `max_price` | object | — | `{prompt, completion}` ($/1M), `request`, `image`. **Qattiq** filtr: mos endpoint bo'lmasa so'rov ishlamaydi |

- Slug shakli: `provider[/variant][/region][/tier]` (masalan `google-vertex/global/priority`, `baseten/fp4/us`). Bazaviy slug (`"google-vertex"`) barcha mintaqa/variantlarni qamraydi, lekin tier-endpointni (flex/priority) o'zi yoqmaydi — open-weight modellarning priority endpointlari bundan mustasno.
- Akkaunt bo'yicha default'lar (privacy settings): allowed/ignored providers, data-policy, ZDR, default sort.
- EU/US in-region routing (Business/Enterprise): `https://eu.openrouter.ai` yoki `https://us.openrouter.ai`ga yuborish — `provider` maydoni emas.

## Default load balancing

### 2026-10-28 dan: yangi default routing («Routing Cost»)

Manba: blog ([how we rebuilt provider routing](https://openrouter.ai/blog/announcements/how-we-rebuilt-provider-routing/)) va provayder-hujjati
([traffic routing](https://openrouter.ai/docs/guides/providers/traffic-routing)).
- **Avval:** `sort`/`order` siz so'rovda provayder deyarli faqat **kirish-token narxi** bo'yicha tanlanardi; yiqilsa — keyingi eng arzoniga.
- **Endi:** har so'rov uchun «Routing Cost» — yaxshi javob foydalanuvchiga necha pulga tushishi:
  - bitta urinish narxi — **effektiv narx** (oxirgi 30 daqiqadagi real kesh-hit ulushi va kirish/chiqish nisbati bilan, ro'yxat-narx emas);
  - kutish — **throughput** (end-to-end tok/s, model bo'yicha konversiya stavkasi bilan pulga aylanadi) va alohida **TTFT**;
  - qayta urinish — **ishonchlilik** (provayder xatosi og'ir jarima: misol 1 % xato × 8 ≈ +8 %), **429** (kutish + jarima), **sifat**
    (buzuq tool-call; benchmark-aniqligi past provayder faqat oz «sinov» trafigi oladi). Misol: 5 urinishdan 1 tasi yiqilsa — 1,25 urinish to'lanadi.
- Trafik «raqobat chegarasi» ichidagilarga bo'linadi (eng yaxshisidan biroz orqada — biroz kam ulush; chegaradan tashqarida keskin tushadi), har so'rov
  shu ulushlar bo'yicha tasodifiy tanlanadi. Ustidan: **floor** (har endpointga oz trafik; yangi endpoint model o'rtachasidan boshlaydi), **breaker**
  (xato/sifat/429 tengdoshlardan ancha yomon — trafik to'xtaydi), **traffic cap** (429 boshlanadigan yuklamani o'rganadi), qisqa **back-off**.
- Xatolar hisobi: 5xx, javobsiz uzilish, 401/402/404/405/408/410/421/423/424/426/498, yarim yo'lda uzilish — **hisoblanadi**; 400/413/422, 403/451,
  499 (klient uzdi) va 429 — ishonchlilik xatosi **emas** (429 alohida).
- **Natija** (bir haftalik switchback-tajriba, 24 mln+ so'rov, ochiq modellar): TTFT p50 1 007 → 837 ms (−16,9 %), throughput p50 +16,3 %,
  kamida bitta 429 olgan so'rovlar 7,1 % → 3,8 %, retry 10,4 % → 6,9 %, lekin **narx +6,0 % (so'rov boshiga) / +7,3 % (1M token boshiga)**.
- **O'zgarmaganlar:** `provider.order` — yangi algoritm chetlab o'tiladi, tartib siz bergandek. `only`/`ignore` — nomzodlarni filtrlaydi, qolganlar
  ichidan yangi algoritm tanlaydi (provayder-hujjati «nomlangan provayder»ni umuman istisno deydi — ⚠️ farq). Aniq `provider.sort` va BYOK — algoritmsiz.
  Suhbatda provayder faqat **birinchi** so'rovda algoritm bilan tanlanadi, keyingilari kesh uchun o'sha provayderga «pin» (u ishlamasa — fallback).
  Urinish yiqilsa — reytingdagi keyingi provayder.
- **Eski «faqat narx» xulqi kerak bo'lsa:** `provider.sort: "price"`, slug'ga `:floor` (flex-endpointlarni ham qo'shadi) yoki akkaunt sozlamasida
  default sort = price. Yangi router «yoqilgan modellarda» ishlaydi — ro'yxati berilmagan ⚠️.
- ⚠️ Foydalanuvchi-hujjati ([provider selection](https://openrouter.ai/docs/guides/routing/provider-selection), 10-29 da qayta o'qildi) hamon pastdagi
  eski «narx kvadratiga teskari» strategiyani yozadi — blog va provayder-hujjatiga tayaning.

### Eski tasvir (foydalanuvchi-hujjati, 10-29 da ham o'zgarmagan)

Foydalanuvchi-hujjati bo'yicha ([provider selection](https://openrouter.ai/docs/guides/routing/provider-selection)):
1. So'nggi 30 soniyada jiddiy uzilish ko'rmagan provayderlar ustun.
2. Barqarorlar orasidan eng arzonlari **narx kvadratiga teskari** og'irlik bilan tanlanadi ($1 vs $3 → 9× ehtimolroq).
3. Qolganlari fallback. `sort` yoki `order` qo'yilsa load balancing o'chadi.

Provayder-hujjati batafsilroq va yangiroq tasvirlaydi ([traffic routing](https://openrouter.ai/docs/guides/providers/traffic-routing)): har endpointga «adjusted price» (keshni hisobga olgan effektiv narx, TTFT, ishonchlilik/sifat jarimasi, 429 jarimasi) va end-to-end tezlik bo'yicha trafik ulushi beriladi; har so'rov shu ulushlar bilan **tasodifiy** tanlanadi, yiqilsa qolganlardan xuddi shunday. Ustiga: **breaker** (xatolar tengdoshlardan ancha yomon bo'lsa trafik to'xtatiladi), **traffic cap** (429 boshlanadigan yuklamani o'rganadi), qisqa **backoff**. Foydalanuvchi provayderni nomlasa, BYOK ishlatsa yoki `sort` qo'ysa bu mexanizm o'tkazib yuboriladi. ⚠️ Ikki hujjat tafsilotda farq qiladi («inverse-square» vs «adjusted price + speed»); provayder-sahifa amaldagi tizimni aniqroq aytadi deb taxmin — tasdiqlanmagan. **10-28 blog** buni tasdiqladi: «adjusted price + speed» tizimi default routing sifatida yoqildi (yuqoriga qarang).

Uptime: muvaffaqiyatli ÷ jami (foydalanuvchi xatolari — 400, 413, 403, 429 — hisobga kirmaydi; 401/402/404, 5xx, oqim ichidagi uzilish kiradi); ≥100 so'rovdan keyin hisoblanadi; ≥95 % normal, 80–94 % past ustuvorlik, <80 % faqat fallback ([integration](https://openrouter.ai/docs/guides/providers/integration)).

Qo'shimcha avtomatik filtrlar: `tools`/`tool_choice` bo'lsa tool qo'llaydigan provayderlarga «best effort»; `max_tokens` berilsa shuncha javob bera oladigan provayderlargagina.

## `sort`, `partition`, variantlar, Auto Exacto

- `sort: "price" | "throughput" | "latency"` — load balancing'siz qat'iy tartib.
- `sort: {by, partition}` — `partition: "model"` (default): `models` fallback'ida birinchi modelning endpointlari doim oldin. `"none"`: barcha modellar endpointlari umumiy saralanadi (eng tez/eng arzon qaysi model bo'lsa o'sha).
- `:nitro` = `sort: "throughput"` + priority endpointlarni qo'shadi; `:floor` = `sort: "price"` + flex endpointlarni qo'shadi.
- **Auto Exacto**: `tools` bor har so'rovda default ishlaydi — provayderlarni throughput, tool-call xato-ulushi (JSON Schema Draft 7 validatsiya) va benchmark (GPQA Diamond, Tau2-Bench Airline, 32 kunlik oyna) bo'yicha qayta tartiblaydi. O'chirish: `sort: "price"`, `:floor` yoki akkaunt default sort = price. Prompt-kesh sticky-routing bilan to'qnashishi mumkin ([auto exacto](https://openrouter.ai/docs/guides/routing/auto-exacto)). Aniq `sort` doim ustun.

## `require_parameters` — moslik qanday aniqlanadi

- `false` (default): parametrni qo'llamaydigan provayder ham so'rovni oladi va **noma'lum parametrni e'tiborsiz qoldiradi**. `true`: bunday endpointga umuman yuborilmaydi ([provider selection](https://openrouter.ai/docs/guides/routing/provider-selection)).
- Mezon — endpointning `supported_parameters` ro'yxati (`/models/{id}/endpoints`). Model darajasidagi ro'yxat endpointlar birlashmasi — har endpoint hammasini qo'llashini kafolatlamaydi.
- **Default yumshoq afzallik** (`require_parameters=false` bo'lsa ham): `tools`, `response_format` (structured outputs bilan), `verbosity`. Modelning ba'zi provayderlari qo'llasa — faqat ularga; hech biri qo'llamasa parametr tashlab yuboriladi; bu qoida modelni nomzodlar ro'yxatidan **o'chirmaydi**.

**haiku-5.5 + `temperature` + `require_parameters=true` → 404 — TASDIQLANDI (hujjat + jonli JSON):**
1. Jonli JSON: `anthropic/claude-haiku-5.5` ning 10 ta endpointining **birortasida** `temperature` (shuningdek `top_p`, `top_k`, `seed`) yo'q.
2. Claude 5.5 migratsiya qo'llanmasi: Haiku 5.5 `1` dan boshqa `temperature`, default'dan boshqa `top_p`, har qanday `top_k`ni rad etadi ([claude 5.5](https://openrouter.ai/docs/cookbook/evaluate-and-optimize/model-migrations/claude-5-5)).
3. Demak `require_parameters=true` + `temperature: 0.4` → mos endpoint qolmaydi → 404. `false` da esa `temperature` jimgina tashlanadi — lab'dagi 10/10 muvaffaqiyat shu sababli (UzExam'ning 0.4 qiymati haiku'ga hech qachon yetib bormaydi).
- Xuddi shu tuzoq `openai/gpt-6-luna` da ham bor: 7 endpointning hech birida `temperature` va `stop` yo'q; Azure endpointlarida `max_tokens` ham yo'q (faqat `max_completion_tokens`).
- ⚠️ Xato matni «No endpoints found that can handle the requested parameters» o'qilgan hujjatlarda yo'q (faqat lab'dan). `models=[haiku, deepseek]` bilan require_parameters=true bo'lsa haiku o'tkazib yuborilib deepseek ishlaydimi — tekshirilmagan.

## Service tier'lar

| Tier | Boshqa nomi | Ma'nosi |
|---|---|---|
| `default` | `standard` | oddiy quvvat va narx |
| `flex` | — | arzonroq, past ustuvorlik |
| `priority` | `fast` (endpoint yorliqlari: `fast`, `turbo`, `highspeed`, `prime`) | ustuvor, qimmatroq |
| `ultrafast` | — | ba'zi OpenAI modellari; faqat aniq so'ralganda |

- Har tier — modelning alohida endpointi (`service_tier`, tier-suffiksli `tag`). Flex, ultrafast va yopiq-vaznli modellarning hamma tier-endpointlari **opt-in**; open-weight modellarning priority endpointlari esa default routing'da qatnashadi ([service tiers](https://openrouter.ai/docs/guides/features/service-tiers)).
- Tanlash usullari: `:nitro`/`:floor` (tier faqat saralashda yutsa ishlaydi — tavsiya etilgan), top-level `service_tier` parametri, yoki `provider.order/only` da tier-slug.
- `service_tier: "priority"` — priority oldin, keyin default'ga fallback. `"flex"` — flex oldin; fallback faqat kirish **va** chiqish narxi flex'dan oshmaydigan endpointlarga; bitta provayderning flex'i eng arzon bo'lsa — flex capacity xatosi qaytadi. `"ultrafast"` → ultrafast → priority → default. Anthropic `speed: "fast"` = priority.
- **Billing doim haqiqatda xizmat qilgan tier narxida**; javobda top-level `service_tier` (Messages API'da `usage` ichida, `standard`).
- Jonli narx misollari ($/1M kirish/chiqish): gemini-2.5-flash-lite 0.10/0.40 → flex 0.05/0.20, priority 0.18/0.72; gpt-6-luna 0.10/0.50 → flex 0.05/0.25, `openai/fast` 0.20/1.00; deepseek-v4.1-flash `deepinfra/fp8/flex` 0.112/0.336, `baseten/fast` 0.60/2.40. 10-29 da ham shunday; yangi `openai/gpt-6.1-terra` 1.00/5.00 → flex 0.50/2.50, `openai/fast` 2.00/10.00.
- 10-15 dan endpoint javobida `service_tier` majburiy maydon (`PublicServiceTier`: `flex` / `priority` / `ultrafast` / `null`); `priority` provayderlarning `fast`, `turbo`, `highspeed`, `prime` yozilishlarini ham qamraydi ([endpoints ref](https://openrouter.ai/docs/api/api-reference/endpoints/list-all-endpoints-for-a-model)).

## Router metadata (`X-OpenRouter-Metadata: enabled`)

Per-so'rov opt-in sarlavha; javobga `openrouter_metadata` qo'shadi (stream'da oxirgi chunk'da). Maydonlar: `requested`, `strategy` (`direct`, `auto`, `free`, `latest`, `alias`, `fallback`, `pareto`, `bodybuilder`, `fusion`), `region`, `summary`, `attempt` (>1 = fallback bo'lgan), `is_byok`, `endpoints` (nomzodlar va `selected`), `attempts[]` (provider/model/status), `pipeline[]` (guardrail, `file-parser`/`web-search` plugin, `response-healing`, `context-compression`...). Xatolarda (404, 403, 502/503/504/529) ham keladi; `attempt: 0` — hech bir provayderga yetmagan (filtrlar hammasini chiqargan). 500, auth/rate-limit xatolari va kesh-hit'larda yo'q. Eski nomi `X-OpenRouter-Experimental-Metadata` ([router metadata](https://openrouter.ai/docs/guides/features/router-metadata)).

## Latency va uptime retseptlari

| Maqsad | Sozlama |
|---|---|
| Peak-soat navbatini chegaralash | `preferred_max_latency: {p90: 2.5}` (5 daqiqalik oyna, yumshoq — 404 xavfi yo'q) |
| Arzon, lekin sekin emas | `sort: "price"` + `preferred_min_throughput: {p90: 40}` |
| Agent/uzun kontekst | barqaror `session_id` (≈10 daq. pin), statik prefiks, slug o'zgarmasin, `order` qo'ymang |
| Bir nechta model, eng tezi | `models: [...]` + `sort: {by: "throughput", partition: "none"}` |

Kredit balansi past (bir xonali dollar) yoki kalit limitiga yaqin bo'lsa OpenRouter qo'shimcha DB-tekshiruv qiladi — latency oshadi ([latency](https://openrouter.ai/docs/guides/best-practices/latency-and-performance), [uptime](https://openrouter.ai/docs/guides/best-practices/uptime-optimization)).

## Boshqa

- `GET /api/v1/providers` → `name`, `slug`, `privacy_policy_url`, `terms_of_service_url`, `status_page_url`, `headquarters`, `datacenters` ([providers](https://openrouter.ai/docs/api/api-reference/providers/list-all-providers)).
- Provayder-integratsiya sahifasi (skim): endpoint narxidagi `discount` = provayderning `discount_to_user` (foydalanuvchi narxi = base × (1 − discount)); throughput = chiqish tokeni ÷ (fetch + TTFT + stream) ([integration](https://openrouter.ai/docs/guides/providers/integration)).
- `x-anthropic-beta` sarlavhasi orqali Anthropic beta'lari; `response_format: json_schema` uchun structured-outputs beta'si avtomatik qo'yiladi; tool'larda `strict: true` uchun `structured-outputs-2025-11-13` ni o'zingiz yuborasiz, aks holda `strict` olib tashlanadi.

## 2026-11-17 yangilanishi

- Provider-selection sahifasi: default routing narx + throughput + latency + ishonchlilik (10-28 algoritmi) — o'zgarmagan. `sort` (yoki hisob sozlamasidagi
  default sort), `:floor`/`:nitro`, `order` yoki BYOK uni chetlab o'tadi; `only`/`ignore` dan keyin 2+ provayder qolsa, default routing ular orasidan tanlaydi.
- Yangi aniq qoida: `max_tokens` (Chat) yoki `max_output_tokens` (Responses) berilsa, so'rov faqat **shuncha uzunlikdagi javobni** qo'llaydigan
  provayderlarga boradi. UzExam `max_tokens=12000` — deepseek/haiku endpointlarining max-chiqishi bundan katta, ta'sir kutilmaydi ⚠️ (endpoint bo'yicha sanalmadi).
- `tools`/`tool_choice` bilan — tool qo'llaydigan provayderlarga «best effort».
- Service tiers sahifasi kengaygan, mazmun o'sha: open-weight modellarning priority endpointlari default routing'da; flex, ultrafast va yopiq-vaznli
  modellarning tier-endpointlari opt-in. `service_tier: "default"` priority endpointlarni pool'dan chiqaradi.
- HF e'loni (11-16): yangi routing jonli tajribada sig'im-xatolarini 46 % ga kamaytirgan (10-28 blogida 429 −67 % deyilgan edi — boshqa metrika).

## UzExam eslatmasi

Activity-eksport (63 generatsiya, 10-21 → 10-22): haiku-5.5 → Azure 19, Anthropic 3 (Google Vertex/Bedrock/claude-on-aws — 0); deepseek-v4.1-flash 13 chaqiruv → 7 provayder (InferenceNet 3, Baidu 3, BaseTen 2, Decart 2, AtlasCloud, Wafer, Morph); gemini-2.5-flash-lite → Google AI Studio 9.

1. **`data_collection: "deny"` ni saqlang.** Bu zarur maxfiylik chegarasi; deepseek uchun 30 provayderdan ham yetarli tanlov qoldi.
2. **`temperature` muammosi.** haiku-5.5 va gpt-6-luna'ga `temperature` yubormang (ular uni hech qayerda qo'llamaydi). Shunda `require_parameters=true` xavfsiz bo'ladi. Klient `/models` dan `supported_parameters` ni keshlaydi — model ro'yxatida yo'q parametrni payload'dan olib tashlash yetarli. deepseek va gemini'larda `temperature` bor.
3. **Structured output allaqachon kafolatlangan.** `response_format` yumshoq afzallik tufayli `require_parameters=false` da ham json_schema so'rovi `structured_outputs` li endpointlarga boradi. Activity buni tasdiqlaydi: haiku hech qachon Bedrock/claude-on-aws'ga (structured_outputs yo'q) tushmagan. ⚠️ Google Vertex ham 0 marta tanlangan — sababi (data-policy? routing ulushi?) tekshirilmagan.
4. **deepseek kvantizatsiya.** UzExam'ga fp4 (Decart) va mxfp4 (Wafer) endpointlari ham xizmat qilgan; hujjat kvantlangan modellarda sifat tushishi mumkinligini ogohlantiradi. Variant: `quantizations: ["fp8", "bf16", "fp16", "unknown"]` (5 ta fp4/mxfp4 endpointni chiqaradi, 33 qoladi). O'zbek tilidagi sifatga ta'siri lab'da tekshirilmagan — avval A/B qiling.
5. **deepseek tezligi.** O'rtacha 39 s; Wafer 77 s, AtlasCloud 68 s. `preferred_min_throughput` (masalan `{p50: 50}`) yumshoq va 404 bermaydi — sinab ko'rishga arziydi. Open-weight priority endpointlari (`baseten/fast` 0.60/2.40) default pool'da; kerak bo'lsa `max_price: {prompt: 0.35, completion: 1.25}` bilan to'sing (activity'da priority ishlatilmagan).
6. **gemini-2.5-flash-lite 429 nega failover qilmaydi.** Uni faqat Google AI Studio xizmat qiladi; flex va priority endpointlari yopiq-vaznli model uchun opt-in — default routing'da bitta standart endpoint qoladi. U 429 qaytarsa provayder ichida boradigan joy yo'q; faqat `models` fallback keyingi **modelga** o'tkazadi. OCR zaxirasi `google/gemini-2.5-flash` ham faqat AI Studio'da — ⚠️ kvota umumiymi, tekshirilmagan. Variantlar: `service_tier: "priority"` (0.18/0.72, yiqilsa default'ga), yoki zaxirani boshqa provayder-oilasidagi modeldan tanlash.
7. Debug uchun vaqtincha `X-OpenRouter-Metadata: enabled` — qaysi endpoint, nechanchi urinish, qaysi plugin (`file-parser`) ishlaganini ko'rsatadi.
8. ⚠️ Baidu qatorlari (3 ta) bugungi ro'yxat narxidan ancha arzon chiqqan ($0.00273, bugungi 0.30/1.20 da ≈ $0.024 bo'lardi) — narx o'zgargan bo'lishi mumkin; endpoint narxlari snapshot, `usage.cost` asosiy manba.

### 2026-10-29 qo'shimchasi

9. **Yangi routing (10-28) UzExam'ga to'g'ridan-to'g'ri tegadi.** `openrouter.py` `sort`/`order`/`only` yubormaydi — demak ko'p-provayderli modellar
   (deepseek 32 provayder, haiku 5, gemini-3.1-flash-lite 2) endi «Routing Cost» bilan tanlanadi. Kutilgan ta'sir: tezroq va kamroq 429/retry
   (deepseek'dagi 39 s o'rtacha va 13–77 s tarqoqlikka ijobiy), lekin token boshiga ~+7 % qimmatroq bo'lishi mumkin. `usage.cost × 1.055` formulasi
   o'zgarmaydi (cost baribir haqiqiy endpoint narxi). Narx muhimroq bo'lsa — `provider.sort: "price"` (Auto Exacto bizga tegmaydi: `tools` yo'q).
   Haqiqiy ta'sirni keyingi activity-eksportda 10-21/22 bilan solishtiring ⚠️ o'lchanmagan.
10. **deepseek-v4.1-flash-1017 zaxira sifatida.** DeepSeek'ning o'z endpointida `structured_outputs` yo'q → strict `json_schema` so'rov unga
    yo'naltirilmaydi; `structured_outputs` li 38 endpoint (DeepSeek, Novita, BaseTen, Alibaba'siz) v4.1-flash dagidek tarqoq (ular orasida
    fp4 5, mxfp4 2). Ya'ni -1017 ga o'tish provayder-barqarorligini o'z-o'zidan
    oshirmaydi; buning uchun `quantizations` / `max_price` / `sort` kerak (4–5-bandlar). Batafsil: `models-and-routing.md`.
11. **ZDR (10-29 jonli `/endpoints/zdr`)**: deepseek-v4.1-flash 36/41 ZDR (ZDR emas: StreamLake, GMICloud, AtlasCloud, Baidu, Alibaba),
    -1017 35/42 (ZDR emas: DeepSeek o'zi, StreamLake, GMICloud, AtlasCloud, Baidu, Mistral, Alibaba); haiku — Vertex ×3 + Bedrock ×3 (o'zgarmagan);
    gemini-2.5-flash(-lite) — 0 (o'zgarmagan). Batafsil: `privacy-zdr.md`.

## Sources
- https://openrouter.ai/blog/announcements/how-we-rebuilt-provider-routing/ (2026-10-28)
- https://openrouter.ai/docs/guides/routing/provider-selection
- https://openrouter.ai/docs/guides/routing/auto-exacto
- https://openrouter.ai/docs/guides/features/service-tiers
- https://openrouter.ai/docs/guides/features/router-metadata
- https://openrouter.ai/docs/guides/best-practices/latency-and-performance
- https://openrouter.ai/docs/guides/best-practices/uptime-optimization
- https://openrouter.ai/docs/guides/providers/integration
- https://openrouter.ai/docs/guides/providers/traffic-routing
- https://openrouter.ai/docs/api/api-reference/providers/list-all-providers
- https://openrouter.ai/docs/cookbook/evaluate-and-optimize/model-migrations/claude-5-5
- https://openrouter.ai/api/v1/models/anthropic/claude-haiku-5.5/endpoints (jonli)
- https://openrouter.ai/api/v1/models/deepseek/deepseek-v4.1-flash/endpoints (jonli)
- https://openrouter.ai/api/v1/models/google/gemini-2.5-flash-lite/endpoints (jonli)
- https://openrouter.ai/api/v1/models/google/gemini-2.5-flash/endpoints (jonli)
- https://openrouter.ai/api/v1/models/openai/gpt-6-luna/endpoints (jonli)
- https://openrouter.ai/api/v1/models/deepseek/deepseek-v4.1-flash-1017/endpoints, https://openrouter.ai/api/v1/models/openai/gpt-6.1-terra/endpoints, https://openrouter.ai/api/v1/endpoints/zdr (jonli, 2026-10-29)
- https://openrouter.ai/docs/api/api-reference/endpoints/list-all-endpoints-for-a-model
- https://openrouter.ai/docs/guides/routing/provider-selection.md, https://openrouter.ai/docs/guides/features/service-tiers.md (2026-11-17)
- https://openrouter.ai/blog/announcements/hugging-face-inference-providers/ (2026-11-16)

# OpenRouter — modellar katalogi, variantlar, fallback va router'lar

> **2026-11-17:** pastdagi «UzExam modellari — jonli JSON (2026-11-17)».
> Holat: 2026-10-29 (sahifalar 10-22 da o'qilgan; o'zgarganlari 10-29 da qayta o'qildi). Jonli raqamlar — `GET /api/v1/models`
> (10-29: 457 matn-model; 10-22: 468) va `GET /api/v1/models/<id>/endpoints` javoblari (2026-10-29).

## Model ID formati

| Shakl | Misol | Ma'nosi |
|---|---|---|
| `author/slug` | `anthropic/claude-haiku-5.5` | So'rovdagi `model`. Muallif nomi, provayder emas — bitta modelni ko'p provayder xizmat qiladi |
| `canonical_slug` | `anthropic/claude-haiku-5.5-20261007` | Hech qachon o'zgarmaydigan doimiy slug (sanali). Activity-eksport va `links.details` shuni ko'rsatadi |
| Alias | `anthropic/claude-3-5-sonnet` → `anthropic/claude-3.5-sonnet` | Eski yozilish avtomatik kanonikka yo'naltiriladi ([models](https://openrouter.ai/docs/guides/overview/models)) |
| `~author/family-latest` | `~anthropic/claude-haiku-latest` | Oiladagi eng yangi modelga yo'naltiriladi (pastda) |
| `:variant` | `openai/gpt-5.2:nitro`, `x/y:free:nitro` | Katalog-varianti (≤1 ta) + istalgancha routing-varianti ([variants](https://openrouter.ai/docs/guides/routing/model-variants/overview)) |

## Katalog API'lari

| Endpoint | Nima beradi |
|---|---|
| `GET /api/v1/models` | Modellar ro'yxati. Default — faqat matn chiqaradiganlar; `?output_modalities=image\|video\|audio\|speech\|transcription\|embeddings\|rerank\|decisions\|all` (vergul bilan bir nechta). `?supported_parameters=tools`, `?category=`, `?sort=pricing-low-to-high\|pricing-high-to-low\|context-high-to-low\|throughput-high-to-low\|latency-low-to-high\|most-popular\|top-weekly\|newest`. Paginatsiya ixtiyoriy: `offset`+`limit` (default 500, max 1000), `links.next`. Javob: `data`, `total_count`, `links`. RSS: `?use_rss=true` |
| `GET /api/v1/models/count` | Son (xuddi shu `output_modalities` filtri bilan) |
| `GET /api/v1/model/{author}/{slug}` | Bitta model; alias va variant-suffiksni o'zi hal qiladi; yo'q bo'lsa `404` |
| `GET /api/v1/models/{author}/{slug}/endpoints` | Shu modelni xizmat qiladigan har bir provayder-endpoint (narx, parametrlar, uptime) |
| `GET /api/v1/models/user` | Akkauntning provayder/maxfiylik sozlamalari va guardrail'lar bilan filtrlangan ro'yxat |

Manba: [models](https://openrouter.ai/docs/guides/overview/models), [list models](https://openrouter.ai/docs/api/api-reference/models/list-all-models-and-their-properties), [get by slug](https://openrouter.ai/docs/api/api-reference/models/get-a-model-by-its-slug), [count](https://openrouter.ai/docs/api/api-reference/models/get-total-count-of-available-models).

10-29 qo'shimchalari:
- 10-27 changelog: `GET /models`, `GET /models/user`, `GET /models/{author}/{slug}/endpoints` va `GET /endpoints/zdr` endi **503**
  qaytarishi mumkin — narx-keshini yangilaydigan kod buni vaqtinchalik xato deb ushlasin ([changelog](https://openrouter.ai/docs/changelog)).
- 10-15: `GET /models/user` ga `sort` parametri qo'shildi.
- Per-model qo'llanma: `https://openrouter.ai/{author}/{model}/llms.txt` — narx, kontekst, EU in-region mavjudligi va «qabul qilinadigan»
  maydonlar. Bu maydonlar ro'yxati model-darajadagi **birlashma**: masalan `deepseek-v4.1-flash-1017` uchun `max_completion_tokens`
  ko'rsatilgan, holbuki uni 42 endpointdan faqat bittasi qo'llaydi ([site llms.txt](https://openrouter.ai/llms.txt)).
- `GET /models` sahifasidagi qo'shimcha filtrlar (`q`, `input_modalities`, `context`, `min_price`/`max_price`, `providers`, `zdr`, `region`,
  `distillable`, `model_authors`…) 10-22 faylida sanalmagan edi; changelog bo'yicha ular 10-22 dan oldin qo'shilgan.

## Model obyekti (`/models` → `data[]`)

| Maydon | Izoh |
|---|---|
| `id`, `canonical_slug`, `name`, `created` (unix), `description` | identifikatsiya |
| `context_length` | kontekst oynasi (token) |
| `architecture` | `input_modalities`, `output_modalities`, `modality` (`text+image->text`), `tokenizer`, `instruct_type` |
| `pricing` | **eng yaxshi (top) provayderning** narxi — modelning yagona narxi EMAS (pastda) |
| `top_provider` | `context_length`, `max_completion_tokens` (bu `max_tokens` uchun shift; kirish ham shu kontekstni yeydi), `is_moderated` |
| `per_request_limits` | odatda `null` |
| `supported_parameters` | qo'llanadigan parametrlar ro'yxati (`tools`, `tool_choice`, `max_tokens`, `temperature`, `top_p`, `reasoning`, `include_reasoning`, `structured_outputs`, `response_format`, `stop`, `frequency_penalty`, `presence_penalty`, `seed`, `verbosity`...) |
| `default_parameters` | default qiymatlar yoki `null` |
| `expiration_date` | deprecation sanasi yoki `null` (10-22 da 11 ta, 10-29 da 14 ta modelda; masalan `upstage/solar-pro-3` → `2026-10-30`, `poolside/laguna-s-2.1` → `2026-10-31`; to'liq ro'yxat — `changelog.md` §2d) |
| `benchmarks` | `design_arena[]` (arena, category, elo, win_rate, rank) va jonli JSON'da `artificial_analysis` (`intelligence_index`...); ma'lumot bo'lmasa maydon yo'q |
| `reasoning` | `mandatory`, `supported_efforts`, `default_effort`, `default_enabled`, `supports_max_tokens` — batafsil `reasoning.md`. 468 modeldan 336 tasida bor, 134 tasida `mandatory: true` (10-29: 457 dan 334 / 129) |
| Jonli JSON'da qo'shimcha | `hugging_face_id`, `knowledge_cutoff`, `supported_voices`, `links.details` (endpoints yo'li), `alias_target` (faqat `~...-latest` yozuvlarida) |

### Narx satrlari

- Hamma narx **satr** va **USD / bitta token** (yoki so'rov/rasm/qidiruv). 1M token narxi = qiymat × 1 000 000. `"0"` — bepul ([models](https://openrouter.ai/docs/guides/overview/models)).
- Kalitlar: `prompt`, `completion`, `request`, `image`, `web_search` (bitta qidiruv uchun; haiku-5.5 da `0.01` = $10/1000), `internal_reasoning`, `input_cache_read`, `input_cache_write`; jonli JSON'da yana `input_cache_write_1h`, `audio`, `input_audio_cache`, `image_output`, `audio_output`.
- `pricing.overrides[]` — shartli narx. Shartlar: `min_prompt_tokens` (hujjat: promptdagi tokenlar shu chegaradan **qat'iy katta** bo'lsa), `utc_start`/`utc_end` (HHMM, yarim tundan o'tishi mumkin), `utc_days`. Hamma shart mos kelsa qo'llanadi; bir nechtasi mos kelsa keyingisi kalit bo'yicha yutadi; yozuvda yo'q kalit — bazaviy narx. Noma'lum shart-maydonli yozuvni **o'tkazib yuborish** kerak. Yuqori darajadagi narx doim «hozirgi default» narx.
- Provayder-hujjatiga ko'ra hozir faqat ikki shart haqiqatda billing'da: uzun-kontekst pog'onasi (≤2 pog'ona) va vaqt oynasi; boshqa shartlar e'lon qilinsa ham bazaviy narx olinadi ([integration](https://openrouter.ai/docs/guides/providers/integration)). ⚠️ Provayder-hujjati chegarani `prompt_tokens.gte` (≥) deb yozadi, foydalanuvchi-hujjati «qat'iy katta» — ziddiyat, chegara-tokenida tekshirilmagan.
- **Yuqori darajadagi `pricing` top provayderniki va o'zgarib turadi.** Masalan `deepseek/deepseek-v4.1-flash`: 10-21 snapshotda $0.024 / $0.375 per 1M, 10-22 da $0.30 / $1.20 — model o'sha, endpointlar narxi esa $0.07–$0.60 kirish, $0.18–$2.40 chiqish. Haqiqiy narx = xizmat qilgan endpoint narxi (`usage.cost`). 10-29 da yana boshqacha: $0.045 / $0.50 — bu `wafer/us` (mxfp4) endpointining narxi. -1017 da top — DeepSeek'ning o'zi (0.15 / 0.60, peak-override'lar bilan), `google/gemini-3.8-flash` da — `google-vertex/us` (regional +10 %). ⚠️ 10-28 dagi yangi routing algoritmidan keyin «top provayder» qanday tanlanishi hujjatda yozilmagan.

## Endpoint obyekti (`/models/{id}/endpoints` → `data.endpoints[]`)

| Maydon | Izoh |
|---|---|
| `name`, `model_id`, `model_name`, `provider_name` | masalan `Azure \| anthropic/claude-haiku-5.5-20261007` |
| `tag` | routing-slug: `provider[/variant][/region][/tier]` (`azure/global`, `deepinfra/fp8/flex`, `baseten/fast`) — `provider.order/only/ignore` da ishlatiladi |
| `pricing` | shu endpoint narxi (+ `overrides`, `discount` — narx `(1 - discount)` ga ko'paytiriladi) |
| `service_tier` | `null` (standart), `flex`, `priority`, `ultrafast` |
| `quantization` | `fp4`, `fp8`, `mxfp4`, `bf16`, `unknown`... |
| `context_length`, `max_completion_tokens`, `max_prompt_tokens` | endpoint chegaralari (modelnikidan kichik bo'lishi mumkin) |
| `supported_parameters` | **shu endpoint** nimani qo'llaydi — `require_parameters` aynan shunga qaraydi |
| `supports_tool_choice` | `{none, auto, required, function}` bool'lari |
| `status` | enum `0, -1, -2, -3, -5, -10`; ⚠️ qiymatlar ma'nosi hujjatda yo'q (10-22 da uptime past endpointlarda `-5`) |
| `uptime_last_5m/30m/1d` | foiz |
| `latency_last_30m`, `throughput_last_30m` | p50/p75/p90/p99 (ko'pincha `null`); `perf_last_30m_by_workload` |
| `supports_implicit_caching`, `native_tools` | avtomatik kesh; `openrouter:web_search` va h.k. server-tool versiyalari |

Manba: [endpoints API](https://openrouter.ai/docs/api/api-reference/endpoints/list-all-endpoints-for-a-model), jonli `https://openrouter.ai/api/v1/models/<id>/endpoints`.

## Model fallback (`models` massivi)

- `models: ["asosiy", "zaxira", ...]` — ustuvorlik tartibida. Asosiy model xato bersa keyingisi sinaladi; oxirgisi ham yiqilsa **o'sha** xato qaytadi ([fallbacks](https://openrouter.ai/docs/guides/routing/model-fallbacks)).
- Default holatda **har qanday xato** fallback'ni ishga tushiradi: kontekst-uzunligi validatsiyasi, moderatsiya bayrog'i, rate-limit, downtime.
- **Billing:** oxir-oqibat ishlagan model narxida; u javobning `model` maydonida. `:free` dan keyin pullik model tursa — pullik narxda to'lanadi ([free](https://openrouter.ai/docs/guides/routing/model-variants/free)).
- Default'da birinchi modelning BARCHA endpointlari (provayder-fallback) tugagach ikkinchi modelga o'tiladi; `provider.sort = {by, partition: "none"}` endpointlarni modellar bo'ylab umumiy saralaydi (`provider-routing.md`).
- Anthropic Messages API (`/api/v1/messages`): `fallbacks: [{model}]` — ≤3 ta, faqat `model` maydoni, `models` bilan birga 400. OpenAI SDK'da `models` → `extra_body`.

## Variantlar (suffikslar)

| Suffiks | Turi | Holat | Ta'siri | Narx |
|---|---|---|---|---|
| `:free` | katalog | faol | alohida bepul yozuv, o'z limitlari/konteksti; faqat ro'yxatda borlariga | 0; pullik fallback'ga o'tsa to'lanadi |
| `:batch` | katalog | faol | Batch API narxi (jonli: `anthropic/claude-haiku-5.5:batch` $0.05/$0.25 — yarim narx) | batch-narx |
| `:thinking` | katalog | **deprecated** | reasoning'ni default yoqardi → `reasoning` parametri ishlating | — |
| `:extended` | katalog | **deprecated** | katta kontekst edi; hozir hech bir modelda yo'q → so'rov yiqiladi | — |
| `:nitro` | routing | faol | throughput bo'yicha saralash + **priority** tier endpointlarini qo'shadi | priority endpoint xizmat qilsa — priority narx |
| `:floor` | routing | faol | narx bo'yicha saralash + **flex** tier endpointlarini qo'shadi | flex xizmat qilsa — flex narx |
| `:exacto` | routing | faol | tool-calling sifat signallari bo'yicha saralash (Auto Exacto bilan bir xil signal) | o'zgarmaydi |
| `:online` | routing | **deprecated** | web-qidiruv natijasi qo'shardi → `openrouter:web_search` server-tool | — |

- Katalog-varianti yo'q modelga qo'yilsa base'ga **qaytmaydi**: `/model/...` 404, `/endpoints` 200 + bo'sh ro'yxat, inferens yiqiladi.
- Routing-variantlari har qanday modelga qo'yiladi va `/models` da alohida yozuv emas; bir nechta saralovchi (`:nitro`, `:floor`, `:exacto`) bo'lsa **oxirgisi** hal qiladi.
- Metadata o'qish qoidasi: `:` bo'yicha bo'l → katalog-variantni qoldir, routing-variantlarni tashla. `:free` ni olib tashlash xato (pullik yozuvni o'qiysiz).

Manba: [variants overview](https://openrouter.ai/docs/guides/routing/model-variants/overview), [nitro](https://openrouter.ai/docs/guides/routing/model-variants/nitro), [floor](https://openrouter.ai/docs/guides/routing/model-variants/floor), [exacto](https://openrouter.ai/docs/guides/routing/model-variants/exacto), [thinking](https://openrouter.ai/docs/guides/routing/model-variants/thinking), [extended](https://openrouter.ai/docs/guides/routing/model-variants/extended).

## Router-modellar

| Slug | Nima qiladi | Narx |
|---|---|---|
| `openrouter/auto` (+ `openrouter/auto-beta`) | Prompt ~30 vazifa-turiga klassifikatsiya → 7 kunlik «spend share» bo'yicha model; plugin `auto-router` (beta: `auto-beta-router`): `allowed_models`/`excluded_models`, `cost_tier` `low…max` (default ≈ `low`) | to'lov yo'q, tanlangan model narxi; `provider.max_price` amal qiladi |
| `openrouter/free` | Tasodifiy bepul model (kerakli imkoniyat bo'yicha filtr) | bepul |
| `openrouter/pareto-code` | `min_coding_score` 0–1 bo'yicha eng arzon kod-model | to'lov yo'q |
| `openrouter/fusion` | Model-panel + analist-model | ~4–5× bitta javob narxi |
| `openrouter/bodybuilder` | Tabiiy tildan parallel so'rov-body'lar yasaydi | bepul (bajarish — model narxi) |
| `nvidia/switchyard` | 2–3 nomzod narx bo'yicha «efficient/capable»; algoritm `stage` (default) va b. | to'lov yo'q; judge-chaqiruvlari alohida to'lanadi |
| `typesafe/jev-router` | Jev qaror-modeli model va effort tanlaydi | ⚠️ narx sahifada aytilmagan |

Manba: [auto](https://openrouter.ai/docs/guides/routing/routers/auto-router), [free](https://openrouter.ai/docs/guides/routing/routers/free-router), [pareto](https://openrouter.ai/docs/guides/routing/routers/pareto-router), [fusion](https://openrouter.ai/docs/guides/routing/routers/fusion-router), [body builder](https://openrouter.ai/docs/guides/routing/routers/body-builder), [switchyard](https://openrouter.ai/docs/guides/routing/routers/switchyard-router), [jev](https://openrouter.ai/docs/guides/routing/routers/jev-router).

## `~author/family-latest` (latest resolution)

- Oiladagi eng yangi ko'rinadigan modelga yo'naltiradi; javob `model` maydonida aniq versiya. Yangi versiya chiqsa kod o'zgarmasdan unga o'tadi; oilada model qolmasa — xato (boshqa oilaga o'tmaydi) ([latest](https://openrouter.ai/docs/guides/routing/routers/latest-resolution)).
- `/models` dagi alias-yozuvi narx/kontekst/parametrlarni hozirgi target'dan ko'rsatadi; jonli JSON'da `alias_target: {name, slug}`. 10-22 da 19 ta alias (masalan `~anthropic/claude-haiku-latest` → `anthropic/claude-haiku-5.5`, `~deepseek/deepseek-flash-latest` → `deepseek/deepseek-v4.1-flash-1017`). 10-29 da ham 19 ta; `~openai/gpt-terra-latest` → `openai/gpt-6.1-terra` (10-26 da chiqqan model).
- **Moslik shartnomasi (faqat `~latest`):** target reasoning'ni majburiy qilsa `effort: "none"` / `enabled: false` / `max_tokens: 0` eng past qo'llanadigan effortga ko'tariladi. Aniq slug'da esa majburiy-reasoning modelga `none` → 400. Qo'llanmaydigan non-`none` effort har qanday slug'da eng yaqin darajaga tushiriladi (`xhigh` → `high`).
- Reproduktivlik kerak bo'lsa (regressiya testlari) — aniq slug.

## Private endpoints (qisqa)

Enterprise add-on: o'z dedicated/fine-tuned deploy'ingiz (BYOK-provayderda, OpenAI-mos) katalogdagi model slug'iga yangi provayder sifatida qo'shiladi, faqat ruxsat berilganlarga ko'rinadi; tashkilotga default ≤10 ta ([private endpoints](https://openrouter.ai/docs/guides/routing/private-endpoints)). API (Management key): `POST /api/v1/private-endpoints` (draft; `activate: {workspace_id}` bilan bir yo'la) → `POST .../{id}/validate` → `.../activate`; `PATCH` faqat draft, `PUT .../{id}/pricing`, `.../disable`, `.../enable`, `DELETE` (`draft_only=true` → 409). `Idempotency-Key` (boshqa body → 422). UzExam'ga aloqasi yo'q.

**10-29 yangilanishi** (changelog 10-21 → 10-27 va yangi API-sahifalar):
- `PATCH /api/v1/private-endpoints/{id}` endi «Update a private endpoint»: draft **va** active endpointda `pricing`, `declared_parameters`,
  `settings` (`max_prompt_tokens`, `excluded_parameters`…) o'zgaradi. Upstream-maydonlar (`upstream_model_id`, `base_url`, `declared_zdr`,
  `declared_region`) faqat draft'da; active'da → 409 `already_active`. Xatolar: 400 `parameters_invalid` / `settings_invalid`, 422 `pricing_invalid`.
- `PUT …/{id}/pricing` va 10-27 da qo'shilgan `PUT …/{id}/parameters` — **deprecated**: PATCH bilan bir xil ishlaydi va olib tashlanadi.
  Narxda `cache_read` / `cache_write` (10-21); endpoint obyektida `declared_parameters`, `tested_parameters`, `max_completion_tokens` (10-27).
- **Private providers** — yangi API, alohida add-on: `GET/POST /api/v1/private-providers`, `GET/PATCH/DELETE /api/v1/private-providers/{slug}`.
  Provayder: nom, slug, OpenAI-mos HTTPS `base_url`, `data_policy`. Slug'ni `provider_slug`, BYOK va `provider.order/only/ignore` da ishlatish mumkin.
  Tashkilotga ≤ 5 ta. Endpointi bor provayderni o'chirish → 409 `provider_has_endpoints`; `data_policy` endpointga «pin» qilingach o'zgarmaydi (409).
  Manba: [private endpoints](https://openrouter.ai/docs/guides/routing/private-endpoints),
  [update](https://openrouter.ai/docs/api/api-reference/private-endpoints/update-a-private-endpoint),
  [private providers](https://openrouter.ai/docs/api/api-reference/private-providers/list-private-providers).

## Benchmark / dataset / klassifikatsiya API'lari (bir qatorda)

- `GET /api/v1/benchmarks` — AA, Design Arena va OpenRouter'ning tau-bench/GPQA/web-search ballari; filtr `source`, `task_type`, `benchmark_type`; 30 so'rov/daq, 500/kun per kalit ([benchmarks](https://openrouter.ai/docs/api/api-reference/benchmarks/list-benchmarks)).
- `GET /api/v1/classifications/task?window=` — trafikning vazifa-turi bo'yicha `usage_share`/`token_share` ([classifications](https://openrouter.ai/docs/api/api-reference/classifications/task-classification-market-share)).
- `GET /api/v1/datasets/app-rankings` — token bo'yicha top ilovalar ([top apps](https://openrouter.ai/docs/api/api-reference/datasets/top-apps-by-token-usage)).
- `GET /api/v1/datasets/rankings-daily` — kunlik top-50 model + `other` ([daily totals](https://openrouter.ai/docs/api/api-reference/datasets/daily-token-totals-for-top-50-models)).
- `GET /api/v1/datasets/session-cost` — harness × model bo'yicha sessiya narxi medianasi, haftalik ([session cost](https://openrouter.ai/docs/api/api-reference/datasets/cost-per-session-by-harness-and-model)).

## UzExam modellari — jonli JSON (2026-10-29)

USD / 1M token. «Narx» — `/models` yuqori darajasi (top provayder); qavsda endpointlar oralig'i. Kontekst / max chiqish — `top_provider`.
«mct» — endpoint `supported_parameters` ida `max_completion_tokens` bor endpointlar soni.

| Model (`canonical_slug`) | Kirish / chiqish / kesh-o'qish | Kontekst / max out | Endpoint / provayder | E'tiborli bo'shliqlar | Reasoning (default) |
|---|---|---|---|---|---|
| `anthropic/claude-haiku-5.5` (`-20261007`) | 0.10 / 0.50 / 0.01 (mintaqaviy `*/us`, `*/europe`, `*/eu-west-1`: 0.11/0.55); kesh-yozish 0.125 (1h: 0.20); **>100K prompt: 0.50 / 2.50 / 0.05 (5×)** — o'zgarmagan | 1 000 000 / 128 000 | 10 / 5 (Google Vertex 3, Amazon Bedrock 3, Azure 2, Anthropic 1, Claude Platform on AWS 1) | `temperature`, `top_p`, `top_k`, `seed` hech bir endpointda yo'q; `structured_outputs` Bedrock ×3 va `claude-on-aws` da yo'q; mct **2/10** (faqat Azure) | `mandatory: false`, effort `max…none`, default `medium` |
| `deepseek/deepseek-v4.1-flash` (`-20260910`) | **0.045 / 0.50 / 0.006** (top = `wafer/us`, mxfp4); endpointlar 0.0141–0.60 / 0.18–2.40 | 1 048 576 / 943 718 (endpointlarda 131 072–943 718) | **41 / 32** (yangilari orasida `google-vertex/global` 0.30/1.20, CoreWeave, Mancer 2, Cohere) | fp8 19, fp4 4, mxfp4 2, unknown 16; `structured_outputs` 6 endpointda yo'q (StreamLake, GMICloud, Novita, Phala, SiliconFlow, Alibaba); `response_format` `baseten` va `mancer/fp8` da yo'q; **mct 0/41** (model ro'yxatida ham yo'q); tier: `deepinfra/fp8/flex` 0.112/0.336, priority `deepinfra/fp8/priority` 0.21/0.63 va `baseten/fast` 0.60/2.40 | `default_enabled: true`, effort `max/high/low/none` (`medium` yo'q), default `high` |
| `deepseek/deepseek-v4.1-flash-1017` (`-20261017`) | **0.15 / 0.60 / 0.003** (top = `deepseek`, ya'ni DeepSeek'ning o'zi; Du–Ju 01:00–04:00 va 06:00–10:00 UTC peak: 0.30 / 1.20 / 0.006 — `utc_days` + `utc_start/utc_end` override'lari); endpointlar 0.0212–0.45 / 0.15–1.80 | 1 048 576 / 393 216 (endpointlarda 131 072–943 718) | **42 / 35** — DeepSeek ulardan faqat bittasi | fp8 18, fp4 5, mxfp4 2, unknown 17; **DeepSeek endpointida `structured_outputs`, `max_completion_tokens`, `seed`, `top_k` yo'q**; `structured_outputs` yana Novita, BaseTen, Alibaba'da yo'q; mct **1/42** (`primeintellect`), lekin model ro'yxatida bor; `hugging_face_id: deepseek-ai/DeepSeek-V4.1-Flash-1017` (ochiq vaznlar); `:batch` varianti yo'q | v4.1-flash bilan bir xil |
| `google/gemini-3.1-flash-lite` (`-20260507`) | 0.25 / 1.50 / 0.025; `internal_reasoning` 1.50 — o'zgarmagan | 1 048 576 / 65 536 | 8 / 2 (Vertex 5, AI Studio 3) — flex 0.125/0.75, priority 0.45/2.70 | `stop` AI Studio'da yo'q; mct 0 | `default_enabled: true`, default `minimal` |
| `google/gemini-2.5-flash-lite` | 0.10 / 0.40 / 0.01; `internal_reasoning` 0.40 — o'zgarmagan | 1 048 576 / 65 535 | 3 / **1** (faqat Google AI Studio: standart, flex 0.05/0.20, priority 0.18/0.72) | provayder-fallback yo'q; mct 0 | faqat `mandatory: false` (effort ro'yxati yo'q) |
| `google/gemini-2.5-flash` | 0.30 / 2.50 / 0.03; `internal_reasoning` 2.50 — o'zgarmagan | 1 048 576 / 65 535 | 3 / **1** (AI Studio: flex 0.15/1.25, priority 0.54/4.50) | provayder-fallback yo'q; mct 0 | faqat `mandatory: false` |
| `openai/gpt-6-luna` (`-20260922`) | 0.10 / 0.50 / 0.01; **>272K prompt: 0.20 / 0.75** — o'zgarmagan | 1 050 000 / 128 000 | 7 / 3 (OpenAI 3: standart, flex 0.05/0.25, `openai/fast` 0.20/1.00; Azure 3; Bedrock 1) | `temperature`, `top_p`, `stop` hech bir endpointda yo'q; mct **3/7** (faqat Azure ×3, ularda esa `max_tokens` yo'q) | `default_enabled: true`, default `medium` |
| `openai/gpt-6.1-terra` (`-20261026`) — **yangi** | **1.00 / 5.00 / 0.05**; kesh-yozish 1.25; **>272K prompt: 2.00 / 7.50** | 1 050 000 / 128 000 (OpenAI endpointlarida `max_prompt_tokens` 922 000) | 4 / 2: `openai` 1.00/5.00, `openai/flex` 0.50/2.50, `openai/fast` (priority) 2.00/10.00, `azure/eu` 1.20/6.00 | `temperature`, `top_p`, `stop` yo'q; mct **1/4** (faqat `azure/eu`, unda `max_tokens` yo'q); ZDR — faqat `azure/eu`; `:batch` 0.50/2.50 | `mandatory: false`, effort `max…none`, default `medium` |
| `openai/gpt-6.1-terra-pro` (`-20261026`) — **yangi** | Terra bilan bir xil narx-jadval | 1 050 000 / 128 000 | 4 / 2 (Terra'dagi endpointlar) | Terra modelining o'zi, `reasoning.mode: "pro"` bilan; tavsifda «pro rejim ancha ko'p token sarflaydi» ogohlantirishi bor; `:batch` 0.50/2.50 | **`mandatory: true`**, effort `max…low` (`none` yo'q), default `medium` |
| `google/gemini-3.8-flash` (`-20260902`) — solishtirish uchun; UzExam uni OpenRouter orqali ishlatmaydi | **0.825 / 4.125 / 0.0825** (top = `google-vertex/us`, Google'ning $0.75/$3.75 intro-narxidan +10 %); `google-vertex/global` va AI Studio 0.75/3.75; flex 0.375/1.875; priority 1.35/6.75 | 1 048 576 / 65 536 | 7 / 2 | Vertex endpointlarida `temperature`, `top_p` yo'q; AI Studio'da `stop` yo'q; 7 endpointning hammasida `discount: 0.5` ⚠️ (talqin pastda) | **`mandatory: true`**, effort `high/medium/low`, default `medium` |

Barcha qatorlar uchun `expiration_date: null`.

**10-22 bilan farq.** O'sha kuni deepseek-v4.1-flash top-narxi 0.30 / 1.20 / 0.006 edi (10-21 da 0.024 / 0.375): 38 endpoint / 30 provayder,
fp8 18 · fp4 4 · mxfp4 1 · unknown 15, endpointlar 0.07–0.60 / 0.18–2.40. haiku-5.5, uchala gemini va gpt-6-luna da narx ham, endpoint soni
ham o'zgarmagan. -1017 10-22 da faqat tilga olingan edi (endpointlari o'qilmagan); gpt-6.1-terra(-pro) 10-26 da chiqdi.

**`max_completion_tokens` qo'llanishi (10-29).** Chat API-referensi hamon `max_tokens` ni «deprecated, use max_completion_tokens» deydi
([chat ref](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion)). Lekin endpoint-darajadagi `supported_parameters` da
amalda `max_tokens` ustun: deepseek-v4.1-flash 0/41, -1017 1/42, haiku 2/10, gpt-6.1-terra 1/4, gpt-6-luna 3/7, gemini'lar 0.
OpenAI-modellarning Azure endpointlari esa teskari: faqat `max_completion_tokens`, `max_tokens` yo'q. Endpointlar `Parameter` enum'ida ikkala nom ham bor
([endpoints ref](https://openrouter.ai/docs/api/api-reference/endpoints/list-all-endpoints-for-a-model)).
- Model-darajadagi ro'yxat va per-model `llms.txt` birlashma bo'lgani uchun -1017 «`max_completion_tokens` qabul qiladi» deb ko'rinadi — bitta endpoint hisobiga.
- `require_parameters: true` + `max_completion_tokens` deepseek'da barcha endpointni chiqarib tashlashi mumkin. Filtr bu ikki nomni alias deb
  hisoblaydimi — hujjatda yo'q ⚠️ tekshirilmagan.
- `require_parameters: false` (UzExam'ning hozirgi holati) da ikkalasi ham qabul qilinadi.

**`discount` maydoni.** gemini-3.8-flash ning barcha endpointida `discount: 0.5`, ko'rsatilgan narx esa Google'ning joriy intro-narxiga teng
(Google 2027-01-01 dan narxni 2× qiladi — `../gemini_api/models-and-pricing.md`). Demak bu yerda `discount` ro'yxat-narxga nisbatan ma'lumot bo'lishi mumkin.
Hujjatdagi «narx × (1 − discount)» formulasi esa ikki baravar arzon (0.375 / 1.875) chiqaradi. Qaysi talqin to'g'ri — ⚠️ tekshirilmagan; manba `usage.cost`.

## UzExam modellari — jonli JSON (2026-11-17)

USD / 1M token. «Top» — `/models?output_modalities=all` yuqori darajasi; qavsda endpointlar oralig'i. Hammasida `expiration_date: null`.

| Model | Top kirish / chiqish (10-29 bilan) | Endpoint / provayder (10-29) | `structured_outputs` | ZDR endpointlar | Izoh |
|---|---|---|---|---|---|
| `anthropic/claude-haiku-5.5` | 0.10 / 0.50, kesh 0.01 / yozish 0.125; >100K: 0.50 / 2.50 — **o'zgarmagan** | 10 / 5 (o'sha) | 6/10 | 6 (Vertex ×3, Bedrock ×3) | `temperature` 0/10; mct 2/10; reasoning default `medium` |
| `deepseek/deepseek-v4.1-flash` | **0.30 / 1.20** (10-29: 0.045 / 0.50; 10-22: 0.30 / 1.20) — top hamon suzadi | **37 / 28** (41 / 32) | 33/37 | 32 | endpointlar **0.0507–3.00 / 0.2028–12.00** — yuqori chegara `venice/ultrafast`; eng arzon `baidu/fp8` 0.0507/0.2028; tier: flex 1, priority 2, ultrafast 1; mct 0/37 |
| `deepseek/deepseek-v4.1-flash-1017` | **0.036 / 0.50** (top `wafer/us`; 10-29: 0.15 / 0.60) | **50 / 39** (42 / 35) | 46/50 (DeepSeek'ning o'zida yo'q) | 43 (DeepSeek emas) | endpointlar 0.036–0.60 / 0.07–2.40; DeepSeek endpointi 0.15/0.60, peak 0.30/1.20 (UTC override'lar o'zgarmagan); `:batch` endi bor 0.036/0.15 |
| `google/gemini-3.1-flash-lite` | 0.25 / 1.50 — o'zgarmagan | 8 / 2 (o'sha) | 8/8 | 5 (Vertex) | flex 0.125/0.75, priority 0.45/2.70; `google-vertex/global/flex` 11-17 da status −2, uptime 1d ≈77 % |
| `google/gemini-3.5-flash-lite` | 0.30 / 2.50, kesh 0.03 | 8 / 2 (Vertex 5, AI Studio 3) | 8/8 | 5 (Vertex) | reasoning **majburiy** (`minimal…high`, default `minimal`); `temperature` faqat 3/8; flex 0.15/1.25, priority 0.54/4.50; `:batch` 0.15/1.25 |
| `google/gemini-2.5-flash-lite` | 0.10 / 0.40 — o'zgarmagan | 3 / **1** (AI Studio) | 3/3 | **0** | flex 0.05/0.20, priority 0.18/0.72; `:batch` yo'q |
| `google/gemini-2.5-flash` | 0.30 / 2.50 — o'zgarmagan | 3 / **1** (AI Studio) | 3/3 | **0** | flex 0.15/1.25, priority 0.54/4.50 (11-17: priority status −2, uptime 30m ≈91 %) |
| `bytedance-seed/seedream-5-0-flash` (rasm) | **$0.018 / rasm** — o'zgarmagan | 1 / 1 (Seed) | — | Seed ZDR-ro'yxatida | yangi parametrlar: `output_format` png/jpeg, `background`, `resolution` 1.5K |
| `black-forest-labs/flux.2-klein-4b` (rasm) | **$0.014 / MP** — o'zgarmagan | 1 / 1 (BFL) | — | yo'q | `output_format` png/jpeg, `resolution` yo'q |

Katalog: `/models` 474 qator, `?output_modalities=all` 736, rasm-modellar 70, `:batch` 92, ZDR-ro'yxati 1 167 endpoint / 402 model.

**Xulosalar (11-17):**
- deepseek-v4.1-flash provayderlari kamaydi (32 → 28). Endpoint oralig'ining yuqori chegarasi ultrafast/priority tufayli 3.00/12.00 gacha ko'tarildi.
  Open-weight priority endpointlari default routing'da qatnashadi (service-tiers sahifasi). Ultrafast esa opt-in. Kutilmagan qimmat endpointni to'sish
  uchun `provider.max_price` (masalan `{prompt: 0.35, completion: 1.25}`) hamon o'rinli ⚠️ (sinalmagan).
- `-1017` endi top-narx bo'yicha v4.1-flash'dan arzon (0.036 vs 0.30 kirish) va 39 provayderli. Lekin sifat A/B qilinmagan; DeepSeek'ning o'zida strict-sxema yo'q.
- Gemini 2.5 (OCR va DTM varaqa-zaxirasi) — hamon bitta provayder, ZDR yo'q, `:batch` yo'q. 3.1/3.5-flash-lite — 2 provayder (Vertex + AI Studio), ZDR'li
  Vertex endpointlari bor, lekin 2,5–6× qimmat.

## UzExam eslatmasi

- **Narx-taxmini xavfi.** `openrouter.py` `STATIC_PRICES` da `deepseek/deepseek-v4.1-flash` = 0.024 / 0.375 — bu 10-21 dagi top-provayder narxi; 10-22 da `/models` 0.30 / 1.20, 10-29 da 0.045 / 0.50 ko'rsatadi. Bir hafta ichida uch xil top-narx. Ko'p-provayderli modelda `/models` narxi haqiqiy to'lov emas — `usage.cost` asosiy manba bo'lib qolishi to'g'ri. Taxmin yo'li uchun endpointlarning eng yuqori narxini «ship» qilib olish (deepseek: 0.60 / 2.40) xarajatni kam ko'rsatmaydi ⚠️ taklif, kodda tekshirilmagan.
- **Fallback billing to'g'ri tushunilgan:** `models=[haiku, deepseek]` da zaxira ishlasa, deepseek narxi, javob `model` da g'olib — UzExam `model_returned` ni allaqachon yozadi.
- **haiku-5.5 5× pog'onasi** faqat >100K prompt-tokenda. Activity'da 22 haiku chaqiruvi jami 41 205 prompt-token (o'rtacha ≈1 900) — chegaradan ancha uzoq.
- **Canonical slug:** activity-eksportda `anthropic/claude-haiku-5.5-20261007`, `deepseek/deepseek-v4.1-flash-20260910` ko'rinadi — hisobotlarni `id` va `canonical_slug` bo'yicha moslashtiring.
- **`deepseek/deepseek-v4.1-flash` ≠ DeepSeek'ning o'zi.** Uni 32 ta uchinchi tomon provayderi xizmat qiladi (ro'yxatda DeepSeek yo'q).
- **`deepseek-v4.1-flash-1017` ham «first-party» model emas** (10-29 da endpointlari tekshirildi). U DeepSeek API'dagi `deepseek-flash` ning 10-17 snapshot'i; vaznlari ochiq, shuning uchun 35 provayder beradi, DeepSeek — ulardan bittasi. `~deepseek/deepseek-flash-latest` unga ishora qiladi. Slides zaxirasi sifatida:
  - DeepSeek endpointida `structured_outputs` yo'q. `json_schema` yumshoq afzallik bo'lgani uchun UzExam'ning strict-sxemali so'rovi DeepSeek'ga **umuman yetmaydi** — -1017 ham amalda uchinchi tomon endpointlarida ishlaydi, fp4/mxfp4 va tezlik-tarqoqligi o'sha-o'sha.
  - DeepSeek endpointi ZDR-ro'yxatida yo'q. `data_collection: deny` unga ruxsat beradimi — ochiq API'da bunday belgi yo'q ⚠️ tekshirilmagan.
  - Narx: top 0.15 / 0.60 — DeepSeek endpointining off-peak narxi; peak'da (Toshkent bo'yicha Du–Ju 06:00–09:00 va 11:00–15:00, ya'ni Slides'ning kunduzgi vaqti) 0.30 / 1.20. Strict so'rovlar DeepSeek'ga bormagani uchun bu faqat uni qotirilgan holatda ahamiyatli. Uchinchi tomon endpointlari 0.0212–0.45 / 0.15–1.80 (v4.1-flash: 0.0141–0.60 / 0.18–2.40).
  - Yagona aniq afzallik — yangiroq snapshot (10-17). Sifat-farqi o'lchanmagan ⚠️, lab'da A/B kerak. `:batch` varianti yo'q (v4.1-flash'da bor: 0.05 / 0.15).
  - `provider.only: ["deepseek"]` bilan qotirilsa, `json_schema` so'rovi DeepSeek'ga boradi, lekin hujjat qoidasiga ko'ra hech bir nomzod qo'llamagan parametr tashlanadi — strict-sxema kafolati yo'qoladi ⚠️ tekshirilmagan. Bu hozirgi Slides dizayniga zid.
- **`max_tokens=12000` ni saqlang.** 10-22 da `max_completion_tokens` ga o'tish taklif qilingan edi; 10-29 dagi endpoint-ro'yxatlar buni qo'llamaydi (yuqoridagi «`max_completion_tokens` qo'llanishi»). Ayniqsa `require_parameters` yoqilsa, deepseek zaxirasi butunlay yo'qolishi mumkin.
- **`openai/gpt-6.1-terra`** (10-26): haiku'dan 10× qimmat (1.00 / 5.00), Slides uchun nomzod emas. U ham `temperature` ni qo'llamaydi; ZDR endpointi faqat `azure/eu`.
- **`:batch`**: `anthropic/claude-haiku-5.5:batch` va `openai/gpt-6-luna:batch` yarim narxda — shoshilinch bo'lmagan ommaviy ishlar uchun (Batch API boshqa faylda).
- `~anthropic/claude-haiku-latest` prod'da ishlatmang: versiya ogohlantirishsiz almashadi va reasoning-parametrlari remap qilinadi.

## Sources
- https://openrouter.ai/docs/guides/overview/models
- https://openrouter.ai/docs/guides/routing/model-fallbacks
- https://openrouter.ai/docs/guides/routing/model-variants/overview
- https://openrouter.ai/docs/guides/routing/model-variants/free
- https://openrouter.ai/docs/guides/routing/model-variants/extended
- https://openrouter.ai/docs/guides/routing/model-variants/exacto
- https://openrouter.ai/docs/guides/routing/model-variants/thinking
- https://openrouter.ai/docs/guides/routing/model-variants/nitro
- https://openrouter.ai/docs/guides/routing/model-variants/floor
- https://openrouter.ai/docs/guides/routing/routers/auto-router
- https://openrouter.ai/docs/guides/routing/routers/body-builder
- https://openrouter.ai/docs/guides/routing/routers/free-router
- https://openrouter.ai/docs/guides/routing/routers/latest-resolution
- https://openrouter.ai/docs/guides/routing/routers/pareto-router
- https://openrouter.ai/docs/guides/routing/routers/fusion-router
- https://openrouter.ai/docs/guides/routing/routers/jev-router
- https://openrouter.ai/docs/guides/routing/routers/switchyard-router
- https://openrouter.ai/docs/guides/routing/private-endpoints
- https://openrouter.ai/docs/guides/providers/integration
- https://openrouter.ai/docs/api/api-reference/models/list-all-models-and-their-properties
- https://openrouter.ai/docs/api/api-reference/models/get-a-model-by-its-slug
- https://openrouter.ai/docs/api/api-reference/models/get-total-count-of-available-models
- https://openrouter.ai/docs/api/api-reference/models/list-models-filtered-by-user-provider-preferences-privacy-settings-and-guardrails
- https://openrouter.ai/docs/api/api-reference/endpoints/list-all-endpoints-for-a-model
- https://openrouter.ai/docs/api/api-reference/private-endpoints/list-private-endpoints
- https://openrouter.ai/docs/api/api-reference/private-endpoints/create-a-private-endpoint
- https://openrouter.ai/docs/api/api-reference/private-endpoints/get-a-private-endpoint
- https://openrouter.ai/docs/api/api-reference/private-endpoints/update-a-private-endpoint (10-29; eski `update-a-draft-private-endpoint` → 404)
- https://openrouter.ai/docs/api/api-reference/private-endpoints/validate-a-draft-private-endpoint
- https://openrouter.ai/docs/api/api-reference/private-endpoints/activate-a-validated-private-endpoint
- https://openrouter.ai/docs/api/api-reference/private-endpoints/disable-a-private-endpoint
- https://openrouter.ai/docs/api/api-reference/private-endpoints/enable-a-private-endpoint
- https://openrouter.ai/docs/api/api-reference/private-endpoints/set-private-endpoint-pricing-deprecated (10-29; eski `set-private-endpoint-pricing` → 404)
- https://openrouter.ai/docs/api/api-reference/private-endpoints/set-private-endpoint-supported-parameters-deprecated
- https://openrouter.ai/docs/api/api-reference/private-providers/list-private-providers (+ create / get / update / delete, 10-29)
- https://openrouter.ai/docs/api/api-reference/private-endpoints/delete-a-private-endpoint
- https://openrouter.ai/docs/api/api-reference/benchmarks/list-benchmarks
- https://openrouter.ai/docs/api/api-reference/classifications/task-classification-market-share
- https://openrouter.ai/docs/api/api-reference/datasets/top-apps-by-token-usage
- https://openrouter.ai/docs/api/api-reference/datasets/daily-token-totals-for-top-50-models
- https://openrouter.ai/docs/api/api-reference/datasets/cost-per-session-by-harness-and-model
- https://openrouter.ai/docs/changelog (10-10 → 10-27 yozuvlari)
- https://openrouter.ai/llms.txt, https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017/llms.txt, https://openrouter.ai/openai/gpt-6.1-terra/llms.txt (per-model qo'llanma, 10-29)
- https://openrouter.ai/api/v1/models (jonli, 2026-10-22 va 2026-10-29)
- https://openrouter.ai/api/v1/models/anthropic/claude-haiku-5.5/endpoints (va qolgan 5 model, jonli 10-22 va 10-29)
- https://openrouter.ai/api/v1/models/deepseek/deepseek-v4.1-flash-1017/endpoints, `…/openai/gpt-6.1-terra/endpoints`, `…/openai/gpt-6.1-terra-pro/endpoints`, `…/google/gemini-3.8-flash/endpoints` (jonli, 2026-10-29)
- `../deepseek_api/models-and-pricing.md` (DeepSeek peak/off-peak soatlari), `../gemini_api/models-and-pricing.md` (Gemini 3.8 Flash narx-jadvali)
- https://openrouter.ai/api/v1/models?output_modalities=all, `/api/v1/models/<id>/endpoints` ×7, https://openrouter.ai/api/v1/endpoints/zdr (jonli, 2026-11-17)
- https://openrouter.ai/docs/guides/features/service-tiers.md (2026-11-17)

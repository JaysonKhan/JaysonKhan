# OpenRouter — Rasm generatsiyasi (Images API)

> **2026-11-17:** pastdagi «2026-11-17 yangilanishi» — Images API `provider` ga `zdr` va `data_collection` qo'shildi (avvalgi «Diqqat» bekor),
> seedream-5-0-flash'ga `output_format` / `background` / `resolution: 1.5K` qo'shildi, narxlar o'zgarmagan.
> Holat: 2026-10-29. Sahifalar 10-22 da o'qilgan, qo'llanma va API-referens 10-29 da qayta o'qildi. Jonli JSON: `/api/v1/images/models` (61 model),
> `/api/v1/images/models/<id>/endpoints` (10-22 manifestida 12 ta snapshot; 10-29 da 8 tasi olindi) va `/api/v1/models?output_modalities=image` (63 qator).
> **10-29:** `/images/models` hamda seedream-5-0-flash, seedream-5-0-lite, flux.2-klein-4b, gemini-3.1-flash-lite-image, gemini-3.1-flash-image,
> gpt-image-2 endpoint-JSON'lari 10-22 nusxasi bilan **bayt-ma-bayt bir xil** — narx ham, parametrlar ham o'zgarmagan.

## Uch yo'l

| Yo'l | Qachon | Natija |
|---|---|---|
| **`POST /api/v1/images`** (asosiy, alohida Image API) | to'g'ridan-to'g'ri rasm kerak | `data[].b64_json` |
| `POST /api/v1/chat/completions` + `modalities:["image","text"]` (eski/umumiy) | Gemini/GPT-5-image kabi matn+rasm modellar | `choices[0].message.images[].image_url.url` |
| `openrouter:image_generation` server tool (beta) | LLM o'zi qachon rasm chizishni hal qilsin | tool natijasi `imageUrl` (vaqtinchalik URL) |

## `POST /api/v1/images` — so'rov parametrlari

Manba: [image-generation guide](https://openrouter.ai/docs/guides/overview/multimodal/image-generation), [API ref](https://openrouter.ai/docs/api/api-reference/images/generate-an-image).

| Parametr | Qiymat | Izoh |
|---|---|---|
| `model` | satr, **majburiy** | masalan `bytedance-seed/seedream-5-0-flash` |
| `prompt` | satr, **majburiy**, minLength 1 | |
| `n` | 1–10 | yuqori chegara; provayder kamroq qaytarishi mumkin; faqat 1 rasm qiladigan provayder `n>1`ni **rad etadi** |
| `resolution` | `512, 768, 1K, 1.5K, 2K, 4K` | normallashtirilgan tier; aniq piksel provayderda hisoblanadi |
| `aspect_ratio` | `1:1, 1:2, 1:4, 1:8, 2:1, 2:3, 2.35:1, 3:2, 3:4, 4:1, 4:3, 4:5, 5:2, 5:4, 5:7, 7:5, 8:1, 9:16, 16:9, 9:19.5, 19.5:9, 9:20, 20:9, 9:21, 21:9, auto` | «provayderlar o'z qo'llagan to'plamiga **clamp** qiladi» |
| `size` | tier (`"2K"`) yoki piksel (`"2048x2048"`) | tier = `resolution` (+`aspect_ratio` bilan birlashadi); piksel — ustun; mos kelmagan `resolution`/`aspect_ratio` bilan → **400** |
| `quality` | `auto, low, medium, high, xhigh, max` | sifat-tutqichi yo'q provayder e'tiborsiz qoldiradi (qo'llanmada faqat auto…high) |
| `output_format` | `png, jpeg, webp, svg` | berilmasa — provayder defaulti; `svg` — faqat vektor modellar (b64 ichida UTF-8 SVG) |
| `background` | `auto, transparent, opaque` | `transparent` alfa-formatni talab qiladi (png/webp) |
| `output_compression` | 0–100 | webp/jpeg uchun; png va tutqichsiz provayderda e'tiborsiz |
| `input_references` | ≤16 ta `{type:"image_url", image_url:{url}}` | image-to-image; HTTP(S) yoki base64 data-URL; soni provayderga bog'liq |
| `seed` | butun son | determinizm kafolatlanmaydi |
| `stream` | bool | faqat native-streaming provayder (hozir OpenAI); boshqalari e'tiborsiz → buferlangan javob |
| `provider` | `only, order, ignore, sort (price/throughput/latency/exacto), allow_fallbacks, options{<slug>:{…}}` | `options` — faqat mos provayderniki uzatiladi, noma'lum kalitlar **jim tashlanadi** |
| `user`, `session_id` (≤256), `trace` | | `user` provayderga xom ketmaydi (hash) |

~~**Diqqat:** Image API'ning `provider` sxemasida **`data_collection`, `zdr`, `require_parameters` YO'Q** (chat/embeddings/TTS'da bor).~~
**11-17 dan eskirgan:** `zdr` va `data_collection` endi bor (pastga qarang); `require_parameters` hamon yo'q.
Ular yuborilsa nima bo'lishi hujjatlanmagan ⚠️ (UzExam ularni yuboradi va seedream 16/16 muvaffaqiyatli — demak rad etilmaydi, lekin
qo'llanishi ham kafolatlanmagan).

### Qo'llanmagan parametrlar qanday ko'riladi
- Hujjatdagi aniq qoidalar: endpoint-yozuvdagi `supported_parameters` — «shu endpoint qabul qiladigan **definitive** to'plam»,
  «kalit yo'q = parametr qo'llanmaydi»; `quality`, `output_compression`, `stream` — qo'llamaydigan provayderda **e'tiborsiz**;
  `aspect_ratio` — **clamp**; `n>1` — yagona-rasm provayderida **rad**; `size` ziddiyati — **400**.
- Yo'q kalit uchun umumiy qoida (e'tiborsiz yoki 400) va enum'dan tashqari qiymat uchun xulq **hujjatlanmagan** ⚠️.
  Empirik (UzExam lab/prod, 10-22): seedream-5-0-flash'da `output_format` kaliti yo'q, lekin `output_format:'webp'` bilan 16/16 OK →
  **yo'q kalit amalda tashlanadi**; flux.2-klein-4b'da `output_format` enum `[png, jpeg]` bo'lib, `webp` yuborilganda 2/2 HTTP 400
  «No provider … supports» → **enum'dan tashqari qiymat routing bosqichida endpointni chiqarib tashlaydi** (eng ehtimoliy sabab; `resolution`
  ham u yerda yo'q, lekin seedream tajribasiga ko'ra yo'q kalit yiqitmaydi) ⚠️ xulosa — tekshirib tasdiqlash: bitta so'rov `output_format:'png'` bilan.
- Xavfsiz amaliyot: payload'ni `/images/models/<id>/endpoints`dagi `supported_parameters`dan quring — faqat bor kalitlarni, faqat enum ichidagi qiymat bilan.

### 2026-10-29 qayta o'qish
- Qo'llanmada alohida «Provider Routing» bo'limi bor: Image API faqat `only`, `order`, `ignore`, `sort` (`price`/`throughput`/`latency`) va
  `allow_fallbacks` ni qo'llaydi; bazaviy slug sifatida endpoint-yozuvdagi `provider_tag` ishlatiladi. `data_collection`, `zdr`, `require_parameters`
  hamon ro'yxatda yo'q (yuqoridagi «Diqqat» o'z kuchida) ([guide](https://openrouter.ai/docs/guides/overview/multimodal/image-generation)).
- Qo'llanma misoli: `openai/gpt-image-2`, `quality: "high"`, 16:9 → 1536×864 PNG, 94 s, **$0.13** — token-narxli modelda rasm boshiga summa ancha katta.
- `/images/models` ro'yxatida `pricing` maydoni umuman yo'q (10-22 da ham yo'q edi) — narx faqat `/images/models/<id>/endpoints` → `pricing[]` da.
- `/models?output_modalities=image` da seedream-5-0-flash hamon `prompt/completion/image = "0"`, `image_output` = 0.00000431… — pastdagi 5-banddagi
  narx-zaxira muammosi o'z kuchida.

## Javob shakli

```json
{"created": 1748372400,
 "data": [{"b64_json": "<base64>", "media_type": "image/png"}],
 "usage": {"prompt_tokens": 0, "completion_tokens": 4175, "total_tokens": 4175, "cost": 0.04}}
```
- `data[]` sxemasida faqat `b64_json` (majburiy) va `media_type` (aniqlansa; `image/png|jpeg|webp|svg+xml`) — **`url` maydoni yo'q**.
- `usage` (bo'lsa): `prompt_tokens`, `completion_tokens`, `total_tokens`, `cost` (USD), `cost_details{upstream_inference_*}`, `is_byok`,
  `completion_tokens_details.image_tokens`, `prompt_tokens_details{cached_tokens, file_tokens, …}`.
- Streaming (`stream:true`): SSE hodisalari `image_generation.partial_image` (`partial_image_index`, `b64_json`),
  `image_generation.completed` (`b64_json`, `media_type`, `usage` — `cost` bilan), SVG uchun `image_generation.text_chunk`
  (`phase: content|reasoning|draft`), xato `{"type":"error","error":{message, code,…}}`; oxiri `data: [DONE]`.
- Xato kodlari: 400, 401, 402 (kredit), 403, 404, 413, 429, 500, 502 (provayder / generatsiya tugamadi), 524 (edge timeout), 529 (overload).

## Model kashfiyoti

**`GET /api/v1/images/models`** ([API ref](https://openrouter.ai/docs/api/api-reference/images/list-image-generation-models)) —
har model: `id, name, description, created, architecture{input_modalities, output_modalities}`, `supported_parameters`
(barcha endpointlar **birlashmasi** — taxminiy), `supports_streaming` (biror endpointda bo'lsa true), `endpoints` (nisbiy URL).

**`GET /api/v1/images/models/{author}/{slug}/endpoints`** ([API ref](https://openrouter.ai/docs/api/api-reference/images/list-endpoints-for-an-image-model)) —
har endpoint: `provider_name`, `provider_slug` (→ `provider.options[slug]`), `provider_tag` (→ `only/order`; `null` — provayder-routing yo'q),
`supported_parameters` (**definitive**), `allowed_passthrough_parameters` (`provider.options[slug]` ichida ruxsat etilgan kalitlar),
`supports_streaming`, `pricing[]`.

- Capability-deskriptorlar: `{type:"enum", values:[…]}`, `{type:"range", min, max}`, `{type:"boolean"}` (bor = qo'llanadi).
- `pricing[]` qatori: `billable` ∈ `output_image | input_image | input_font | input_reference | input_text`;
  `unit` ∈ `request | image | megapixel | token` (qo'llanmada faqat image/megapixel/token); `cost_usd`; ixtiyoriy `variant` (masalan `2k`, `4k`, `high_resolution`).
- Umumiy `GET /api/v1/models?output_modalities=image` ham bor, lekin seedream/flux kabi faqat-rasm modellar **oddiy `/models`da yo'q**
  (jonli: 468 qatorli `/models`da yo'q, filtrli ro'yxatda bor).

### `/models` narx maydonlari rasm modellarida (jonli JSON tahlili)
- `pricing.image` — hujjatda «per input image». Jonli: seedream-5-0-flash `"0"`, seedream-5-0-pro `"0.003"` (= endpoint'dagi
  `input_image` $0.003/rasm), Gemini'da esa per-token qiymat. Ya'ni bu **kirish**-rasm narxi, chiqish emas.
- `pricing.image_output` / `image_token` — **chiqish**, token boshiga **normallashtirilgan**: rasm boshiga narxlangan seedream'lar uchun
  `cost_usd / 4175` (5-0-flash: 0.018/4175 = 0.00000431137…; 4.5, 5-0-lite, 5-0-pro ham aynan 4175), megapiksel boshiga narxlangan
  flux.2-klein-4b uchun `0.014/4096` (1 MP = 4096 token; agar 1 MP = 2^20 piksel bo'lsa, 1 token = 256 piksel). Hujjatda bu normallashtirish yozilmagan — jonli
  raqamlardan hisoblangan ⚠️.
- Xulosa: rasm narxini **`/images/models/<id>/endpoints` → `pricing[]`** dan oling (birligi bilan); `/models`dagi `image`/`image_output`ni
  «USD/rasm» deb o'qimang.

## Billing semantikasi

([guide → Billing and Cancellation](https://openrouter.ai/docs/guides/overview/multimodal/image-generation))
- **All-or-nothing**: generatsiya yo tugaydi va to'liq to'lanadi, yo yiqiladi va **to'lanmaydi**; qisman/fraksion to'lov yo'q.
  Tugamagan generatsiya qisman natija emas, **502** qaytaradi.
- Klient uzilsa ham provayder rasmni tugatib OpenRouter'dan pul olishi mumkin, lekin foydalanuvchiga faqat ikki natija: to'liq
  to'langan rasm yoki xato. Streaming'da oraliq preview'lar to'lanmaydi; oqim erta uzilsa — to'lanmagan yiqilish kabi.
- `n>1` va provayder **kamroq** rasm qaytarganda qancha olinishi hujjatda yo'q ⚠️ (birlik `image` bo'lsa, qaytgan rasm soni bo'yicha
  bo'lishi mantiqiy — tekshirilmagan).
- **Usage-tokenlari ma'lumot uchun, narx emas** (rasm/megapiksel boshiga modellarda). UzExam activity-eksporti: seedream-5-0-flash
  16 rasm × **$0.018** = **$0.288** (aniq mos), har biri **3 600 completion-token** va 25–102 prompt-token. 3 600 × `image_output`
  (0.00000431) = $0.0155 ≠ $0.018 → narx tokendan hisoblanmaydi, `pricing[].unit=image` bo'yicha qat'iy. 3 600 = 1280×720/256 —
  ya'ni token soni chiqish o'lchamini 256-piksellik bo'laklarda ko'rsatayotgan bo'lishi mumkin (16:9 1K ≈ 1280×720 bo'lsa) — hujjatda
  yo'q, gipoteza ⚠️. API ref misoli (seedream-4.5: `completion_tokens: 4175, cost: 0.04`) normallashtirish soniga teng.
- Prompt-tokenlar per-image modellarda alohida to'lanmaydi (seedream'da `input_text` qatori yo'q, `input_image` $0).

## Eski yo'l: chat completions bilan rasm chiqarish

([chat API ref](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion) — `modalities`, `image_config`, `ChatAssistantImages`; qisman o'qildi)
- So'rov: `modalities: ["image","text"]` (enum `text | image | audio`), ixtiyoriy `image_config` — provayderga xos erkin obyekt
  (masalan `{aspect_ratio:"16:9", quality:"high"}`; sxemada qat'iy kalitlar yo'q).
- Javob: `choices[0].message.images = [{image_url:{url:"data:image/png;base64,…"}}]` (+ matn `content`da).
- Faqat `/models`da `output_modalities` ichida `image` bo'lgan matn+rasm modellar (jonli: 12 ta, `openrouter/auto` bilan birga; masalan `google/gemini-2.5-flash-image`,
  `google/gemini-3.1-flash-lite-image`, `openai/gpt-5-image`, `openai/gpt-5.4-image-2`) — narx token bo'yicha (`image_output`).
  Yangi kod uchun `/api/v1/images` afzal: aniq parametr-deskriptorlari, `pricing[]`, all-or-nothing billing hujjatlangan.

## Server tool `openrouter:image_generation` (beta)

([server-tools/image-generation](https://openrouter.ai/docs/guides/features/server-tools/image-generation))
- `tools: [{"type":"openrouter:image_generation","parameters":{"model":"openai/gpt-5-image","aspect_ratio":"16:9", …}}]` — model kerak deb topsa
  promptni o'zi yozadi, OpenRouter rasmni yaratadi va modelga `{status:"ok", imageUrl}` (yoki `{status:"error", error}`) qaytaradi;
  bir so'rovda bir nechta rasm bo'lishi mumkin. Chat Completions va Responses'da ishlaydi.
- Default model `openai/gpt-5-image`; `parameters`: `model, quality, size, aspect_ratio, background, output_format, output_compression, moderation`
  (modeldan tashqari hammasi to'g'ridan-to'g'ri image API'ga uzatiladi).
- Narx = rasm modeli narxi **+** LLM tokenlari.

### Cookbook: preset bilan prompt-kuchaytirish
([preset-enhanced-images](https://openrouter.ai/docs/cookbook/image-generation/preset-enhanced-images))
`POST /api/v1/presets/<slug>/chat/completions` bilan preset yaratiladi: matn-model (orkestrator) + system-prompt («qisqa so'rovni
batafsil vizual promptga kengaytir») + `tools:[openrouter:image_generation {model:"google/gemini-3.1-flash-image"}]` + `tool_choice:"required"`.
Keyin `model: "@preset/<slug>"` bilan oddiy chat so'rovi. Har so'rov = 2 chaqiruv (arzon matn + rasm). Qaytgan rasm URL **vaqtinchalik** — saqlab oling.
Preset'ni dashboard/API orqali deploysiz yangilash mumkin; rasm modeli preset ichida qat'iy.

## UzExam uchun mos modellar (jonli JSON, 2026-10-22)

| Model | `resolution` | 16:9 | `output_format` | n | ref | Boshqa | Narx (`pricing[]`) |
|---|---|---|---|---|---|---|---|
| `bytedance-seed/seedream-5-0-flash` (provayder `seed`) | 1K, 2K | ✓ | **yo'q** | 1 | 0–14 | seed | **$0.018 / rasm**; input_image $0 |
| `bytedance-seed/seedream-5-0-lite` | **2K, 4K** (1K yo'q) | ✓ | yo'q | 1–4 | 0–14 | seed | $0.035 / rasm |
| `bytedance-seed/seedream-5-0-pro` | 1K, 2K | ✓ | yo'q | 1 | 0–14 | seed | $0.045 / rasm; `high_resolution` $0.09; input_image $0.003 |
| `bytedance-seed/seedream-4.5` | 1K, 2K, 4K | ✓ | yo'q | 1–10 | 0–14 | seed | $0.04 / rasm |
| `black-forest-labs/flux.2-klein-4b` | **yo'q** | ✓ | **png, jpeg** | 1 | 0–4 | seed; passthrough `steps, guidance, safety_tolerance` | **$0.014 / megapiksel** |
| `black-forest-labs/flux.2-pro` | yo'q | ✓ | png, jpeg | 1 | 0–8 | seed; o'sha passthrough | $0.03 / megapiksel |
| `google/gemini-3.1-flash-lite-image` (Vertex global + AI Studio) | 1K | ✓ | yo'q | 1 | 0–14 | passthrough `cachedContent` | $0.00003 / chiqish-token ($30/M) |
| `google/gemini-3.1-flash-image` | 512, 1K, 2K, 4K | ✓ | yo'q | 1 | 0–14 | `cachedContent` | $0.00006 / token (Vertex us $0.000066) |
| `google/gemini-2.5-flash-image` | yo'q | ✓ | yo'q | 1 | 0–3 | `cachedContent` | chiqish $0.00003 / token; kirish-rasm $0.0000003 / token |
| `openai/gpt-image-1` | yo'q | **✗** (1:1, 3:2, 2:3, auto) | yo'q | 1–10 | 0–16 | quality, background (transparent ✓), stream | token: matn $5/M, kirish-rasm $10/M, chiqish $40/M |
| `openai/gpt-image-1-mini` | yo'q | ✗ | yo'q | 1–10 | 0–16 | o'sha | $2 / $2.5 / $8 per M |
| `openai/gpt-image-2` | yo'q | ✓ | yo'q | 1–10 | 0–16 | quality, background (transparent yo'q), stream | $5 / $8 / $30 per M |
| `google/gemini-nano-banana-2.1` (faqat AI Studio; 10-29 qo'shildi) | 1K, 2K, 4K | ✓ | yo'q | 1 | 0–14 | passthrough `cachedContent` | chiqish $0.00003 / token ($30/M) |
| `openai/gpt-image-2.5-flare` (10-29 qo'shildi) | yo'q | ✓ (1:1, 3:2, 2:3, 4:3, 3:4, 16:9, 9:16, 21:9, auto) | yo'q | 1–10 | 0–16 | quality `auto…max`, background (transparent ✓), output_compression, stream; passthrough `moderation` | matn $5/M, kirish-rasm $8/M, chiqish $30/M |

Ikki qo'shilgan qator 10-22 dan oldin ham bor edi (created 10-06 va 09-09), jadvalga 10-29 da kiritildi. Gemini KB'ga ko'ra Google tomonida
`gemini-3.1-flash-image` deprecated, o'rinbosari `gemini-nano-banana-2.1` (`../gemini_api/README.md`); OpenRouter'da ikkalasi ham ro'yxatda.
Diqqat: `openai/gpt-image-*` qo'llanma misolida `output_format` ishlatilgan, lekin jonli endpointda bu kalit yo'q. Token-narxli modellarda
rasm boshiga summa token soniga bog'liq — `usage.cost`dan o'lchang ⚠️. Manba: `https://openrouter.ai/api/v1/images/models` va
`…/images/models/<id>/endpoints`.

## UzExam eslatmasi

Klient: `apps/content_import/openrouter.py::generate_image` → `{model, prompt, aspect_ratio:'16:9', resolution:'1K', output_format:'webp'}`
(+ `provider` = `settings.provider_prefs`, ya'ni `{'data_collection':'deny'}` va yoqilsa `require_parameters`), javobdan `data[0].b64_json`.
Saqlashda `apps/slides/services.py::_save_webp` rasmni o'zi RGB → **WEBP q80, ≤1280×720** ga qayta kodlaydi.

1. ✅ seedream-5-0-flash: 16:9 ✓, 1K ✓; `output_format` kaliti yo'q → amalda tashlanadi (prod 16/16 OK, har biri $0.018). Rasm provayder
   default formatida keladi (`media_type`ni o'qish to'g'ri). **Tavsiya:** `output_format`ni umuman yubormang — WEBP'ni baribir o'zimiz qilamiz.
2. ❌ flux.2-klein-4b lab 0/2 HTTP 400: endpointda `output_format` faqat `png|jpeg`, `resolution` umuman yo'q. Eng ehtimoliy sabab — `webp`
   (enum'dan tashqari). Tuzatish: flux uchun `resolution`ni olib tashlash va `output_format:'jpeg'` (yoki bermaslik). Narx megapikselda:
   16:9 1K ≈ 0.88 MP ≈ **$0.012** (taxmin ⚠️). `STATIC_PRICES`dagi $0.008 jonli narxdan past.
3. ⚠️ seedream-5-0-lite'ga o'tilsa `resolution:'1K'` enum'da yo'q (faqat 2K/4K) — ehtimol 400; gpt-image-1/1-mini'da 16:9 yo'q (hujjatga ko'ra clamp,
   lekin tekshirilmagan). Model almashtirilganda payload'ni endpoint `supported_parameters`dan qurish kerak (jk-panel validatsiyasi faqat model-id borligini tekshiradi).
4. ⚠️ `provider.data_collection:'deny'` / `require_parameters` Image API sxemasida yo'q — maxfiylik siyosati rasm so'rovlariga **qo'llanmasligi**
   mumkin (hujjatlanmagan). Seedream'ning yagona provayderi `seed` (ByteDance). Akkaunt darajasidagi data-policy sozlamasi rasmga ta'sirini tekshirish kerak ⚠️.
5. ⚠️ Narx-zaxira xatosi (`model_prices`/`estimate_cost`): `pricing.image` — **kirish**-rasm narxi. seedream-5-0-flash uchun `/models?output_modalities=image`
   `prompt:"0", completion:"0", image:"0"` qaytaradi → `model_prices` `live` natijani `image`siz qaytaradi (prompt/completion 0 «bor» deb hisoblanadi) →
   `STATIC_PRICES` ($0.018) **hech qachon ishlamaydi** → `usage.cost` yo'q bo'lsa narx «noma'lum». seedream-5-0-pro'da esa `image:"0.003"` chiqish narxi
   ($0.045) o'rniga olinib, ~15× kam taxmin bo'ladi. To'g'ri manba — `/images/models/<id>/endpoints` → `pricing[]` (`billable:"output_image"`, `unit`).
   (Hozir `usage.cost` har doim kelgani uchun amaliy zarar yo'q — 16/16 qatorda cost bor.)
6. `usage.completion_tokens` (3 600) ni narx yoki «chiqish-token» sifatida talqin qilmang — AIUsageLog'da `unit=image, quantity=1` to'g'ri.
7. Javobda `url` yo'q — klientdagi `url` data-URL zaxirasi zararsiz, lekin hujjatga ko'ra kerak emas.

## 2026-11-17 yangilanishi

**Qo'llanma va API-referens** (`generate-an-image`, 11-17 da qayta o'qildi):
- `provider` routing-maydonlari endi: `only`, `order`, `ignore`, `sort`, `allow_fallbacks`, **`zdr`** (faqat ZDR endpointlar; mos endpoint
  bo'lmasa so'rov yiqiladi) va **`data_collection`** (`allow` default / `deny` — o'qitmaydigan endpointlar; ular baribir saqlashi mumkin, saqlashni
  `zdr` yopadi). `require_parameters` hamon ro'yxatda yo'q. Qo'shilgan sana changelog'da yozilmagan ⚠️.
- Yangi parametrlar (changelog 11-05): `output_format` ga `gif` (faqat animatsiya modellari, masalan `openai/gpt-image-2.6`) va `svg` (vektor modellar);
  `frame_count` (2–64) va `frame_duration_ms` (20–2000) — GIF uchun; `markup` — image-to-image tahrirda shaffof PNG-niqob.
- Billing qoidasi o'zgarmagan: **all-or-nothing** — tugamagan/bekor qilingan generatsiya to'lanmaydi, 502 qaytadi. Stream'dagi oraliq preview'lar ham to'lanmaydi.

**Jonli JSON (2026-11-17):**
- `/api/v1/images/models` — 70 model (10-29: 61). Ro'yxatda `pricing` hamon yo'q.
- `bytedance-seed/seedream-5-0-flash` → bitta endpoint (Seed). Narx o'zgarmagan: **$0.018 / chiqish-rasm**, kirish-rasm $0.
  Parametrlar o'zgardi: `resolution` `1K | 1.5K | 2K`, **`output_format` `png | jpeg`** (10-29 da kalit yo'q edi), **`background`** `auto | transparent | opaque`,
  `input_references` 0–14, `n` = 1, `seed`, 18 ta `aspect_ratio` (`16:9` bor).
- `black-forest-labs/flux.2-klein-4b` → o'zgarmagan: **$0.014 / megapiksel**, `output_format` `png | jpeg`, `resolution` kaliti yo'q,
  passthrough `steps`, `guidance`, `safety_tolerance`.
- `/models?output_modalities=all` da ikkala rasm-modelida `prompt`/`completion` = 0 (seedream `image` = 0, flux `image` yo'q). Ya'ni `/models` dan
  rasm narxini olib bo'lmaydi; manba faqat `/images/models/<id>/endpoints` → `pricing[]`.

**UzExam bilan solishtirish** (`apps/content_import/openrouter.py`, 11-17 da faqat o'qildi):
1. Klient `output_format` ni allaqachon yubormaydi va `aspect_ratio`/`resolution` ni endpoint-deskriptoridan tekshiradi (`_supports`). Shuning uchun
   seedream'ga yangi `output_format` enum'i (png/jpeg) xavf tug'dirmaydi. Yuqoridagi 1- va 2-bandlardagi «webp yuboriladi» tavsifi eskirgan.
2. Narx-zaxira tuzatilgan: `image_output_usd()` `/images/models/<id>/endpoints` → `pricing[] billable=output_image` ni o'qiydi, `unit=megapixel` ni
   × 1,05 MP ga ko'paytiradi. `STATIC_PRICES`: seedream $0.018, flux $0.0147 — jonli narxga mos. Yuqoridagi 5-band (narx-zaxira xatosi) kodda yopilgan.
3. **flux.2-klein-4b «narxi noma'lum» — ehtimoliy sabab.** Kodda `usage.cost` kelmasa narx endpoint-pricing'dan taxmin qilinadi. «Noma'lum» qator faqat
   ikki holatda chiqadi: (a) so'rov xato bilan tugaganda — `record_usage(None, None, usage_known=False, success=False)`, ya'ni narx atayin yozilmaydi
   (all-or-nothing: muvaffaqiyatsiz rasm to'lanmaydi); (b) `usage.cost` ham, endpoint-narx ham, static ham bo'lmaganda. 10-22 dagi flux lab-yurishi
   (`output_format:'webp'` → 2/2 HTTP 400) 30 kunlik oynaga tushadi. Shuning uchun bu 2 qator ehtimol o'sha **muvaffaqiyatsiz** so'rovlar va haqiqiy sarf
   $0 ⚠️. `AIUsageLog` da shu 2 qatorning `success` va `http_status` maydonlarini ko'rib tasdiqlash kerak. Narx manbai bor: $0.014/MP.
4. `data_collection: 'deny'` endi rasm so'rovlarida ham hujjatlashgan. Seedream'ning yagona provayderi Seed **jonli `/endpoints/zdr` ro'yxatida bor**
   (`bytedance-seed/seedream-5-0-flash` → `seed`, 2026-11-17). Ya'ni rasm so'rovlariga `zdr: true` qo'shish seedream'ni to'xtatmaydi ⚠️ (sinov so'rovi bilan
   tasdiqlanmagan). flux.2-klein-4b ZDR-ro'yxatida yo'q.

## Sources
- https://openrouter.ai/docs/guides/overview/multimodal/image-generation (10-22, 10-29, 11-17 qayta o'qildi)
- https://openrouter.ai/docs/api/api-reference/images/generate-an-image (10-22, 10-29, 11-17 qayta o'qildi)
- https://openrouter.ai/docs/api/api-reference/images/list-image-generation-models
- https://openrouter.ai/docs/api/api-reference/images/list-endpoints-for-an-image-model
- https://openrouter.ai/docs/guides/features/server-tools/image-generation
- https://openrouter.ai/docs/cookbook/image-generation/preset-enhanced-images
- https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion
- https://openrouter.ai/docs/guides/overview/models
- https://openrouter.ai/docs/api/api-reference/models/list-all-models-and-their-properties
- https://openrouter.ai/api/v1/images/models
- https://openrouter.ai/api/v1/images/models/bytedance-seed/seedream-5-0-flash/endpoints
- https://openrouter.ai/api/v1/images/models/bytedance-seed/seedream-5-0-lite/endpoints
- https://openrouter.ai/api/v1/images/models/bytedance-seed/seedream-5-0-pro/endpoints
- https://openrouter.ai/api/v1/images/models/bytedance-seed/seedream-4.5/endpoints
- https://openrouter.ai/api/v1/images/models/black-forest-labs/flux.2-klein-4b/endpoints
- https://openrouter.ai/api/v1/images/models/black-forest-labs/flux.2-pro/endpoints
- https://openrouter.ai/api/v1/images/models/google/gemini-3.1-flash-lite-image/endpoints
- https://openrouter.ai/api/v1/images/models/google/gemini-3.1-flash-image/endpoints
- https://openrouter.ai/api/v1/images/models/google/gemini-2.5-flash-image/endpoints
- https://openrouter.ai/api/v1/images/models/openai/gpt-image-1/endpoints
- https://openrouter.ai/api/v1/images/models/openai/gpt-image-1-mini/endpoints
- https://openrouter.ai/api/v1/images/models/openai/gpt-image-2/endpoints
- https://openrouter.ai/api/v1/models?output_modalities=image
- https://openrouter.ai/api/v1/images/models/google/gemini-nano-banana-2.1/endpoints, https://openrouter.ai/api/v1/images/models/openai/gpt-image-2.5-flare/endpoints (jonli, 2026-10-29)
- https://openrouter.ai/api/v1/images/models, `/images/models/bytedance-seed/seedream-5-0-flash/endpoints`, `/images/models/black-forest-labs/flux.2-klein-4b/endpoints` (jonli, 2026-11-17)

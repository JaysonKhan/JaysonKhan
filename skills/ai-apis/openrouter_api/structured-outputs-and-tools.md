# OpenRouter — Structured outputs, plugins va tool calling

> **2026-11-17:** pastdagi «2026-11-17 yangilanishi» (strict kafolat emas, endpoint-darajadagi qo'llab-quvvatlash, `require_parameters` tavsiyasi).
> Holat: 2026-10-22. Manba sahifalar shu kuni o'qildi. Jonli JSON (shu kun): `GET /api/v1/models` (468 model) va
> `GET /api/v1/models/<id>/endpoints` (haiku-5.5, deepseek-v4.1-flash, gemini-2.5-flash(-lite), gemini-3.1-flash-lite, gpt-6-luna).
> Web search / web fetch / datetime — [web-search.md](web-search.md); rasm server-tool'i — image-generation.md.

## 1. `response_format` — ikki rejim

| Rejim | So'rov | Nima kafolatlanadi | `supported_parameters` kaliti |
|---|---|---|---|
| JSON mode | `{"type": "json_object"}` | Yaroqli JSON (sxemasiz). Prompt'da ham «JSON qaytar» deb yozish shart | `response_format` |
| Structured outputs | `{"type": "json_schema", "json_schema": {"name", "strict": true, "schema": {...}}}` | Sxemaga mos JSON — lekin provayderga bog'liq (pastga qarang) | `structured_outputs` |

([manba](https://openrouter.ai/docs/api_reference/parameters), [manba](https://openrouter.ai/docs/api_reference/overview))

- `strict: true` — native strict rejimi bor provayderlarda sxema aniq majburlanadi; boshqalari sxemani o'z formatiga
  o'giradi yoki «kuchli maslahat» sifatida ishlatadi → **har endpointda 100 % moslik kafolatlanmaydi**. Strict rejim ba'zi
  JSON Schema imkoniyatlarini cheklashi mumkin (provayder hujjatiga qarang). Tavsiya: har property'ga `description`; hujjat
  misolida `required` + `additionalProperties: false` ([manba](https://openrouter.ai/docs/guides/features/structured-outputs)).
- Streaming bilan ham ishlaydi (`stream: true`): qisman JSON oqadi, tugaganda to'liq yaroqli bo'ladi (o'sha manba).
- Xato holatlari (hujjat bo'yicha): model qo'llamasa — xato; sxema yaroqsiz — xato (o'sha manba; §3 dagi ziddiyatga qarang).
- Anthropic: `json_schema` uchun `structured-outputs-2025-11-13` beta-header'ini OpenRouter **o'zi** qo'yadi. Lekin
  **tool'lardagi** `strict: true` uchun `x-anthropic-beta: structured-outputs-2025-11-13` ni o'zingiz yuborishingiz kerak —
  aks holda `strict` jim olib tashlanadi ([manba](https://openrouter.ai/docs/guides/routing/provider-selection)).

## 2. Qaysi model/endpoint qo'llaydi — qanday tekshiriladi

- Qo'llash **endpoint (provayder) darajasida**, model darajasida emas; vaqt o'tib o'zgaradi
  ([manba](https://openrouter.ai/docs/guides/features/structured-outputs)).
- Tekshirish: (1) `GET /api/v1/models` → `supported_parameters` (sayt filtri `openrouter.ai/models?supported_parameters=structured_outputs`);
  (2) **aniqrog'i** `GET /api/v1/models/{author}/{slug}/endpoints` → har endpointning o'z `supported_parameters` ro'yxati.
- Jonli kuzatuv (10-22, `/models`): 468 modeldan `structured_outputs` — 389, `response_format` — 402, `tools` — 399.
- **Model darajasidagi ro'yxat endpointlar kesishmasi EMAS** (kuzatuv): haiku-5.5 `/models` da `structured_outputs` bor,
  lekin 10 endpointdan 4 tasida yo'q. Demak faqat `/models` bo'yicha tekshiruv optimistik.

Jonli endpoint-jadval (2026-10-22, [haiku](https://openrouter.ai/api/v1/models/anthropic/claude-haiku-5.5/endpoints),
[deepseek](https://openrouter.ai/api/v1/models/deepseek/deepseek-v4.1-flash/endpoints)):

| Model | Endpointlar | `structured_outputs` | `response_format` | `temperature` |
|---|---|---|---|---|
| `anthropic/claude-haiku-5.5` | 10 | 6 — `anthropic`, `azure/global`, `azure/us`, `google-vertex/global\|us\|europe`. **YO'Q:** `amazon-bedrock`, `amazon-bedrock/us-east-1`, `amazon-bedrock/eu-west-1`, `claude-on-aws` | 10/10 | **0/10** |
| `deepseek/deepseek-v4.1-flash` | 38 | 32. YO'Q: `streamlake/fp8`, `gmicloud/fp8`, `novita/fp8`, `phala`, `siliconflow/fp8`, `alibaba` | 37 (`baseten` da yo'q, lekin SO bor — g'alati) | 38/38 |
| `google/gemini-2.5-flash-lite` / `-flash` | 3 / 3 | 3 / 3 | 3 / 3 | 3 / 3 |
| `google/gemini-3.1-flash-lite` | 8 | 8 | 8 | 8 |
| `openai/gpt-6-luna` | 7 | 7 | 7 | 0/7 |

## 3. Endpoint qo'llamasa nima bo'ladi — `require_parameters` bilan o'zaro ta'sir

| Holat | Natija |
|---|---|
| `require_parameters: false` (default), modelning **ba'zi** endpointlari qo'llaydi | `tools`, `response_format` (**structured outputs ham**) va `verbosity` — «yumshoq afzallik»: so'rov faqat qo'llovchi endpointlarga yo'naltiriladi |
| default, modelning **hech bir** endpointi qo'llamaydi | so'rov baribir o'sha modelga boradi, parametr **jim e'tiborsiz** qoldiriladi; bu afzallik modelni `models` fallback ro'yxatidan olib tashlamaydi |
| default, boshqa (afzallik ro'yxatida bo'lmagan) parametr | provayder noma'lum parametrni e'tiborsiz qoldiradi |
| `require_parameters: true` | faqat so'rovdagi **BARCHA** parametrlarni qo'llovchi endpointlar; hech biri qolmasa — 404 (UzExam lab matni: «No endpoints found that can handle the requested parameters») |

([manba](https://openrouter.ai/docs/guides/routing/provider-selection))

- Structured Outputs sahifasi «faqat SO endpointiga yuborish» uchun `require_parameters: true` ni tavsiya qiladi
  ([manba](https://openrouter.ai/docs/guides/features/structured-outputs)) — lekin u `temperature` ni ham tekshiradi →
  haiku-5.5 da `temperature` hech bir endpointda yo'q, shuning uchun `require_parameters: true` + `temperature` = 0 endpoint = 404.
- ⚠️ Ziddiyat: Structured Outputs sahifasi «model qo'llamasa so'rov xato bilan yiqiladi» deydi; Provider Selection
  sahifasi «hech bir provayder qo'llamasa parametr e'tiborsiz qoldiriladi» deydi. Ikkalasiga tayyor turing: javobni
  `json.loads` + sxema-tekshiruvidan o'tkazing.

## 4. Response Healing plugin

- Yoqish: `plugins: [{"id": "response-healing"}]` + `response_format` (`json_schema` **yoki** `json_object`).
  **Faqat non-streaming** so'rovlarda ishlaydi ([manba](https://openrouter.ai/docs/guides/features/plugins/response-healing)).
- Tuzatadi: yopilmagan qavs/qo'shtirnoq, trailing comma, qo'shtirnoqsiz (JS-uslub) kalitlar; ```` ```json ```` blokidan va
  «Here's the data:» kabi matn ichidan JSON'ni ajratib oladi.
- Tuzatmaydi: `max_tokens` bilan kesilgan javob; ba'zi buzuq JSON'lar. Mazmunni tekshirmaydi — faqat sintaksis (Alignment
  sahifasi buni «without checking its content» deb ta'riflaydi, [manba](https://openrouter.ai/docs/guides/features/plugins/alignment)).
- Narx: sahifada ko'rsatilmagan — ⚠️ tekshirilmagan. OpenAPI'da pipeline bosqichi turi `response_healing` sifatida
  ko'rinadi ([manba](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion)).

## 5. Plugins tizimi

- Shakl: `plugins: [{"id": "...", "enabled"?: bool, ...sozlamalar}]`. Plugin har so'rovda **bir marta** ishlaydi
  (server tool esa 0..N marta, model qaror qiladi) ([manba](https://openrouter.ai/docs/guides/features/plugins)).
- Akkaunt defaultlari: Settings → Plugins; «Prevent overrides» yoqilsa so'rov uni o'zgartira olmaydi. Ustuvorlik: so'rov >
  akkaunt-default. Defaultni bitta so'rovda o'chirish: `{"id": "web", "enabled": false}`. Tashkilotda sahifa faqat adminlarga.
- ZDR plugin backend'larini filtrlamaydi (istisno: ZDR'da `web` plugin Firecrawl'ni rad etadi).

| `id` | Nima qiladi | Narx | Holat |
|---|---|---|---|
| `web` | Web-qidiruv natijalarini promptga qo'shadi (har so'rovda 1 marta) | engine bo'yicha — [web-search.md](web-search.md) | **deprecated** → `openrouter:web_search` |
| `file-parser` | PDF parsing; `pdf.engine`: `native` / `mistral-ocr` / `cloudflare-ai` (`pdf-text` → `cloudflare-ai` ga yo'naltiriladi) | `mistral-ocr` $2/1000 bet (US-mintaqa $2.2); `cloudflare-ai` bepul; `native` — input-token sifatida. Engine berilmasa: native, bo'lmasa `mistral-ocr`. OCR haqi BYOK'da ham OpenRouter hisobidan ([manba](https://openrouter.ai/docs/guides/overview/multimodal/pdfs)) | — |
| `response-healing` | JSON sintaksisini tuzatish (§4) | ⚠️ ko'rsatilmagan | — |
| `alignment` | Har assistant xabarini so'rovdagi qoidalarga tekshiradi; `audit`/`enforce` | evaluator **bepul**; bloklangan xabar va retry'lar ham to'liq model narxida | beta (2026-10) |
| `armor` | Tool-call xavfsizlik klassifikatori: hard-deny / soft-deny / allow qoidalari | beta davomida **bepul**, GA'dan oldin e'lon qilinadi; +279 ms p50 / +334 ms p90 | beta (2026-10) |
| `context-compression` | Kontekstga sig'magan promptni o'rtadan qisqartirish (`engine: "middle-out"`); ≤8 192 kontekstli endpointlarda default yoqiq | alohida narx aytilmagan | — ([manba](https://openrouter.ai/docs/guides/features/message-transforms)) |
| `pareto-router` | Pareto code-router: `min_coding_score`, `max_price`, `price_source` | tanlangan model narxi | — |
| `auto-router` | `openrouter/auto` sozlamalari: `allowed_models`, `excluded_models`, `pin_model` | qo'shimcha haq yo'q ([FAQ](https://openrouter.ai/docs/faq)) | — |
| `fusion` | `openrouter/fusion` sozlamalari (`analysis_models`, `model`) | ichki generatsiyalar | — |
| `web-fetch`, `moderation`, `auto-beta-router`, `switchyard-router`, `jev-router` | faqat OpenAPI sxemasida bor | ⚠️ guide'da hujjat yo'q | ⚠️ |

Plugin ro'yxati: guide jadvali (7 ta) + OpenAPI `ChatRequest.plugins` sxemasi (14 ta `id`)
([manba](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion)).

**Alignment**: `rules` 1–128 (`rule` ≤200 belgi, `watch` ⊂ `content`/`tool_calls`/`refusal`/`images`/`audio`), `threshold` 0.7,
`max_retries` 1 (0–3), `mode` `audit`(default)/`enforce`, `instruct` true; javobda `alignment.calls[].outcome` =
`allowed`/`blocked`/`unavailable`; mintaqaviy hostname/beta'siz workspace → 400, HIPAA → 403
([manba](https://openrouter.ai/docs/guides/features/plugins/alignment)). **Armor**: `classifier_context`, `mode`
`enforce`(default)/`audit`, `on_error` `block`/`log`, `output_mode`, `evaluate_native_tools`; HIPAA/data-region → 403
([manba](https://openrouter.ai/docs/guides/features/plugins/armor)).

## 6. Client tool calling (Chat Completions)

([manba](https://openrouter.ai/docs/guides/features/tool-calling), [parametrlar](https://openrouter.ai/docs/api_reference/parameters))

1. So'rov: `tools: [{"type": "function", "function": {"name", "description", "parameters": <JSON Schema>}}]` (OpenAI shakli;
   boshqa provayderlarga OpenRouter o'giradi).
2. Javob: `finish_reason: "tool_calls"`, `message.tool_calls[]` = `{id, type: "function", function: {name, arguments}}`
   (`arguments` — JSON **satr**), `content: null`. Tool'ni ilova o'zi bajaradi.
3. Keyingi so'rov: assistant xabari (`tool_calls` bilan) + `{"role": "tool", "tool_call_id": "<id>", "content": "<satr>"}`.
   **`tools` har so'rovda qayta yuboriladi** — router sxemani har chaqiruvda validatsiya qiladi.

- `tool_choice`: `"auto"` (default) / `"none"` / `"required"` / `{"type": "function", "function": {"name": "..."}}`.
- `parallel_tool_calls`: default `true`; `false` → bir vaqtda bitta tool-call.
- Streaming: `choices[0].delta.tool_calls` bo'laklari keladi, oxirida `finish_reason: "tool_calls"`. Anthropic'da `stream: true`
  + user tools bo'lsa OpenRouter har tool'ga `eager_input_streaming: true` qo'yadi — argumentlar bo'lak-bo'lak oqadi
  ([manba](https://openrouter.ai/docs/guides/routing/provider-selection)).
- Interleaved thinking: model tool natijalari orasida reasoning qiladi — token va kechikish oshadi.
- Model tanlash: `?supported_parameters=tools`; endpoint JSON'ida `supports_tool_choice` maydoni bor. Har model sahifasida
  «Tool Call Error Rate» — Auto Exacto shu signal bo'yicha tool-calling so'rovlarida provayderlarni tartiblaydi.
- Ko'p tool (~10+ yoki ~10K+ token ta'rif) bo'lsa — `defer_loading` + `openrouter:tool_search` (§7).

## 7. Server tools (beta)

`tools` ichida `{"type": "openrouter:<nom>", "parameters": {...}}`; model chaqirsa OpenRouter bajaradi va natijani modelga
qaytaradi; function tool'lar bilan aralash ishlatsa bo'ladi ([manba](https://openrouter.ai/docs/guides/features/server-tools)).

- Byudjet: `max_tool_calls` (top-level) default **30**, maksimum 30 — barcha server tool'lar uchun umumiy;
  `stop_server_tools_when` (qadam soni, xarajat-qopqog'i va h.k.) berilsa `max_tool_calls` ni bekor qiladi.
- Native ijro: endpoint obyektidagi `native_tools` xaritasi (`openrouter:web_search` → `{type: "web_search_20260209"}` kabi).
  Bash istisno — Anthropic native bash buyruqni ilovaga qaytaradi.
- Usage: guide misoli `usage.server_tool_use.web_search_requests`; Chat Completions OpenAPI'da
  `usage.server_tool_use_details` = `tool_calls_executed`, `tool_calls_requested` (provayder-native tool'lar sanalmaydi),
  `web_search_requests` («ikkalasini qo'shmang») ([manba](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion)).
  Chat Completions'da server-tool chaqiruvi `reasoning_details[].type` sifatida ko'rinadi (Tools API `output_names`).

| Tool (`type`) | API | Nima | Narx | Ijro |
|---|---|---|---|---|
| Web Search `openrouter:web_search` | CC, Responses | → [web-search.md](web-search.md) | engine bo'yicha | provayder-native yoki Exa/Parallel/Perplexity/Firecrawl |
| Web Fetch `openrouter:web_fetch` | CC, Responses | → [web-search.md](web-search.md) | engine bo'yicha | native yoki Exa/Parallel/Firecrawl/OpenRouter fetcher |
| Datetime `openrouter:datetime` | CC (misolda); boshqalari aytilmagan | → [web-search.md](web-search.md) | bepul | OpenRouter in-process |
| Image Generation `openrouter:image_generation` | — | → image-generation.md | tanlangan rasm-model narxi (default `openai/gpt-5-image`) | OpenRouter ichki generatsiya |
| Apply Patch `openrouter:apply_patch` | **faqat Responses** | V4A diff taklif qiladi; OpenRouter faqat sintaksisni tekshiradi, ilova o'zi qo'llaydi | bepul (faqat tokenlar) | OpenAI'da native, boshqasida HITL-validator |
| Shell `openrouter:shell` | Responses, Messages (CC → 400) | Hosted sandbox shell | **$0.0001/s**, yangi/uxlagan konteyner min 30 s | OpenRouter sandbox (OpenAI'da native); faqat global |
| Bash `openrouter:bash` | **faqat Messages** | Anthropic-uslub bash; default — **ilova bajaradi**, `engine: "openrouter"` — sandbox | sandbox $0.0001/s | client / sandbox |
| Fusion `openrouter:fusion` | CC (sekinroq), Responses | Model-panel (1–8, web_search+web_fetch bilan) + analyst | ichki generatsiyalar; alohida jadval yo'q ⚠️ | OpenRouter |
| Advisor `openrouter:advisor` | CC, Responses, Messages (`advisor_20260301`) | Kuchliroq modeldan maslahat | advisor-model tokenlari ⚠️ | native passthrough / OpenRouter |
| Subagent `openrouter:subagent` | CC, Responses | Vazifani arzon worker-modelga topshirish | worker xarajati usage'ga qo'shiladi | OpenRouter |
| Search Models `openrouter:experimental__search_models` | — | Model katalogidan qidirish (`max_results` 5, 1–20) | hozircha bepul | in-process; nom o'zgarishi mumkin |
| Tool Search `openrouter:tool_search` | Responses, Messages (CC → 400) | `defer_loading` tool'larni regex bilan ochadi (`max_results` 5, ≤50) | aytilmagan ⚠️ | in-process |
| Files `openrouter:files` | — | Workspace fayllarini o'qish/yozish/tahrirlash | ⚠️ sahifa o'qilmagan | Files API storage |

(Manba: har tool'ning `server-tools/<nom>` sahifasi — Sources ro'yxatida.)

Muhim tafsilotlar:
- **Maxfiylik:** ZDR faqat inference'ga; tool-darajasidagi yagona ZDR qoidasi — Web Search/Web Fetch/`web` plugin Firecrawl'ni
  rad etadi. Advisor va Subagent ichki generatsiyasiga so'rovning `provider` sozlamalari (`zdr`, `data_collection`) **uzatiladi**;
  Fusion va Image Generation'ga **uzatilmaydi**. Sandbox/Files ichidagi ma'lumotga ZDR tatbiq etilmaydi. `eu.`/`us.openrouter.ai`
  da ko'p tool yo'q (server tool → 403) ([manba](https://openrouter.ai/docs/guides/features/server-tools)).
- **Advisor:** `name`, `model`, `instructions`, `forward_transcript` (default false — faqat `prompt`), `stream` (faqat Responses).
  **Subagent:** worker faqat `task_description` ni ko'radi, ichki `tools` faqat server tool'lar (function → 400).
  **Fusion:** `analysis_models`, `model` (analyst), `max_tool_calls` 4 (1–16), `max_completion_tokens` 16 000.
- **Tool Search:** `defer_loading: true` tool'lar yashirin; `tool_choice` faqat `auto`/omit yoki `{"type": "allowed_tools"}`
  (boshqasi → 400); prompt-kesh buzilmaydi; CC'da o'rniga `deferred_tools: {protocol: "v1", ...}` (Batch API'da yo'q).

## 8. Tools API (`/api/v1/tools`)

([list](https://openrouter.ai/docs/api/api-reference/tools/list-server-tools), [get](https://openrouter.ai/docs/api/api-reference/tools/get-a-server-tool))

- `GET /api/v1/tools` — query: `offset`, `limit` (default 50, ≤100; ikkalasi ham berilmasa — to'liq ro'yxat), `api_format` =
  `responses` | `chat-completions` | `anthropic-messages`. Javob: `data[]`, `total_count`, `links.next`.
- `GET /api/v1/tools/{name}` — kanonik nom yoki alias (alias → **308** + `Location` kanonik URL); qo'shimcha
  `native_support.models[]` (`slug`, `providers`).
- `ServerTool` asosiy maydonlari: `id`, `status` (`active`/`deprecated`), `aliases[]`, `supported_api_formats`, `default_engine`,
  `fallback_engine`, `parameters_schema`, `native_support` (`endpoint_count`, `model_count`) va `engines[]` — `executed_by`
  (`provider`/`openrouter`/`client`), `data_regions`, `byok`, `pricing_source` (`openrouter`/`provider`/`byok`/`none`),
  `pricing[]` = `{mode, unit, price (USD satr), max_units_per_call}`.
- Auth talab qiladi: 2026-10-22 da kalitsiz `curl https://openrouter.ai/api/v1/tools` → 401 «No cookie auth credentials found».
  Shuning uchun bu fayldagi narxlar hujjat sahifalaridan; aniq jonli narx uchun kalit bilan shu endpointni o'qing.

## 9. Containers (qisqa)

- Shell/Bash buyruqlari izolyatsiyalangan Linux konteynerda (faqat global endpoint). `environment`: `container_auto` (default;
  id `session_id`/`x-session-id`/`prompt_cache_key` dan) yoki `container_reference` (`container_id` 1–40 belgi).
- 5 daqiqa bo'sh → uxlaydi; `/workspace/home` fayllari 30 kun saqlanadi; tarmoq default o'chiq (`network_policy` allowlist).
- API: `GET /api/v1/containers/{id}/files` (`limit` ≤1000, `after`), `.../files/{file_id}`, `.../files/{file_id}/content`,
  `POST .../files/{file_id}/promote` (workspace hujjatiga; >100 MiB → 413)
  ([manba](https://openrouter.ai/docs/guides/features/containers),
  [API](https://openrouter.ai/docs/api/api-reference/containers/list-container-files)).

## 10. Responses API'da tool calling — farqlar

([manba](https://openrouter.ai/docs/api_reference/responses/tool-calling))

| | Chat Completions | Responses (`/api/v1/responses`) |
|---|---|---|
| Tool ta'rifi | `{type: "function", function: {name, description, parameters}}` | yassi: `{type: "function", name, description, strict, parameters}` |
| Majburlash | `{type: "function", function: {name}}` | `{type: "function", name}` |
| Chaqiruv | `message.tool_calls[]` (`id`) | `output[]` ichida `{type: "function_call", id, call_id, name, arguments}` |
| Natija | `{role: "tool", tool_call_id, content}` | input item `{type: "function_call_output", call_id, output}` (`id` ixtiyoriy) |
| Multimodal natija | — | `output` satr yoki `input_text`/`input_image`/`input_file` qismlari massivi |
| Streaming | `delta.tool_calls` | `response.output_item.added` (item.type `function_call`), `response.function_call_arguments.done` |

Faqat Responses (yoki Responses+Messages) imkoniyatlari: `openrouter:apply_patch`, `openrouter:shell`, `openrouter:tool_search`,
Subagent `inherit_functions`, Advisor `stream`; Fusion Responses'da tezroq.

## 2026-11-17 yangilanishi (structured-outputs qo'llanmasi qayta yozilgan)

- Responses API'da sxema `text.format` (`type: json_schema`, `name`, `strict`, `schema`); Chat Completions'da avvalgidek `response_format`.
- **Qo'llab-quvvatlash endpoint bo'yicha** — bitta modelning ba'zi provayderlari qo'llaydi, ba'zilari yo'q, va bu vaqt o'tib o'zgaradi.
- **`strict: true` kafolat emas:** ba'zi provayderlar sxemani aniq bajaradi, boshqalari o'z formatiga o'giradi yoki «kuchli maslahat» deb oladi.
  Strict-rejim JSON Schema imkoniyatlarini ham cheklashi mumkin.
- Faqat qo'llaydigan endpointga borish uchun qo'llanma uch qadamni tavsiya qiladi: model sahifasidagi parametrlarni tekshirish, **`require_parameters: true`**,
  va `response_format` / `text.format` yuborish.
- Provider-selection sahifasi hamon aytadi: `require_parameters: false` bo'lsa ham `tools`, `response_format` va `verbosity` «yumshoq afzallik» —
  qo'llaydigan provayder bo'lsa, so'rov faqat ularga boradi. Hech biri qo'llamasa, parametr tashlanadi va model nomzodlardan **chiqarilmaydi**.
- **UzExam:** strict-sxemali Slides javobini baribir server tomonda validatsiya qilish kerak (endpoint «maslahat» rejimida bo'lishi mumkin).
  `require_parameters: true` ni yoqish uchun avval modelda yo'q parametrlarni (haiku: `temperature`) payload'dan olib tashlash shart, aks holda 404
  (10-22 dagi xulosa o'z kuchida). Jonli 11-17: haiku 6/10 endpointda `structured_outputs` (Bedrock ×3 va `claude-on-aws` da yo'q); deepseek-v4.1-flash 33/37
  (yo'q: alibaba, streamlake, gmicloud, siliconflow); -1017 46/50 (yo'q: alibaba, **deepseek**, baseten ×2); gemini'larning hammasida bor.

## UzExam eslatmasi

Klient: `backend/apps/content_import/openrouter.py` — `response_format` = `json_schema` + `strict: True`, `models=[asosiy, zaxira]`,
`provider={'data_collection': 'deny'}` (`require_parameters` faqat jk-panel'dan), plugin faqat OCR'da (`file-parser`, `pdf.engine: native`).

- ✅ To'g'ri: `json_schema`+`strict` va javobni `json.loads` + `dict` tekshiruvi; `finish_reason == 'length'` → qayta urinmaslik
  (healing ham kesilgan JSON'ni tuzatmaydi). OCR'da `native` engine — alohida OCR haqi yo'q (input-token).
- ✅ `require_parameters` default **False** — to'g'ri tanlov: SO baribir «yumshoq afzallik» bilan SO-endpointlarga yo'naltiriladi
  (provider-selection). Activity-eksport ham mos: haiku 22 chaqiruv → Azure 19 + Anthropic 3 (ikkalasi SO bor), deepseek
  13 chaqiruv → 7 provayder, hammasi SO bor; Bedrock/claude-on-aws'ga tushmagan (kichik namuna, kafolat emas).
- ⚠️ `require_parameters: True` yoqilsa haiku-5.5 bilan **har doim 404**: `temperature` 0/10 endpointda (gpt-6-luna ham 0/7).
  Yechim: shu holatda `temperature` ni yubormaslik yoki `require_parameters` ni o'chiq qoldirish.
- ⚠️ `supports_structured_outputs()` `/models` ga qaraydi — model darajasi optimistik (haiku: model «bor», 4/10 endpoint yo'q).
  Aniq tekshiruv uchun `/models/{id}/endpoints`.
- ⚠️ Zaxira-model xavfi: agar egasi tanlagan zaxira modelning **hech bir** endpointida SO bo'lmasa, `response_format` jim
  tashlanadi → model erkin matn qaytarishi mumkin → «yaroqli JSON qaytarmadi» xatosi. Hozirgi zaxira `deepseek-v4.1-flash`
  32/38 SO — xavf past; yangi zaxira tanlanganda endpointlarni tekshiring.
- ⚠️ `data_collection: deny` endpoint to'plamini toraytiradi; u SO-afzallik bilan kesishib 0 endpoint qoldirishi mumkinmi —
  ⚠️ tekshirilmagan (hozircha bunday xato ko'rilmagan).
- Ixtiyoriy: `plugins: [{'id': 'response-healing'}]` — non-streaming JSON uchun arzon sug'urta bo'lishi mumkin, lekin narxi
  hujjatda yo'q ⚠️ va semantik/sxema xatosini tuzatmaydi. Hozir kerak emas (lab'da haiku 10/10, deepseek 10/10).
- Server tool / client tool / Armor / Alignment UzExam'da ishlatilmaydi.

## Sources
- https://openrouter.ai/docs/guides/features/structured-outputs
- https://openrouter.ai/docs/api_reference/parameters
- https://openrouter.ai/docs/api_reference/overview
- https://openrouter.ai/docs/guides/routing/provider-selection
- https://openrouter.ai/docs/guides/features/plugins
- https://openrouter.ai/docs/guides/features/plugins/response-healing
- https://openrouter.ai/docs/guides/features/plugins/alignment
- https://openrouter.ai/docs/guides/features/plugins/armor
- https://openrouter.ai/docs/guides/overview/multimodal/pdfs
- https://openrouter.ai/docs/guides/features/message-transforms
- https://openrouter.ai/docs/faq
- https://openrouter.ai/docs/guides/features/tool-calling
- https://openrouter.ai/docs/guides/features/server-tools
- https://openrouter.ai/docs/guides/features/server-tools/apply-patch
- https://openrouter.ai/docs/guides/features/server-tools/shell
- https://openrouter.ai/docs/guides/features/server-tools/bash
- https://openrouter.ai/docs/guides/features/server-tools/search-models
- https://openrouter.ai/docs/guides/features/server-tools/tool-search
- https://openrouter.ai/docs/guides/features/server-tools/fusion
- https://openrouter.ai/docs/guides/features/server-tools/advisor
- https://openrouter.ai/docs/guides/features/server-tools/subagent
- https://openrouter.ai/docs/guides/features/containers
- https://openrouter.ai/docs/api/api-reference/containers/list-container-files
- https://openrouter.ai/docs/api/api-reference/containers/retrieve-a-container-file
- https://openrouter.ai/docs/api/api-reference/containers/download-container-file-content
- https://openrouter.ai/docs/api/api-reference/containers/promote-a-container-file-into-workspace-documents
- https://openrouter.ai/docs/api/api-reference/tools/list-server-tools
- https://openrouter.ai/docs/api/api-reference/tools/get-a-server-tool
- https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion (qisman: plugin/usage sxemalari grep bilan)
- https://openrouter.ai/docs/api_reference/responses/tool-calling
- https://openrouter.ai/api/v1/models (jonli, 2026-10-22)
- https://openrouter.ai/api/v1/models/anthropic/claude-haiku-5.5/endpoints (jonli)
- https://openrouter.ai/api/v1/models/deepseek/deepseek-v4.1-flash/endpoints (jonli)
- https://openrouter.ai/api/v1/models/google/gemini-2.5-flash-lite/endpoints (jonli)
- https://openrouter.ai/api/v1/models/openai/gpt-6-luna/endpoints (jonli)
- https://openrouter.ai/docs/guides/features/structured-outputs.md (2026-11-17)
- https://openrouter.ai/docs/guides/routing/provider-selection.md (2026-11-17)

# OpenRouter — Umumiy ko'rinish, autentifikatsiya va asosiy API

> Holat: 2026-10-22; 10-29 da qisqa delta qo'shildi (pastda «2026-10-29 deltalari»). Narx/komissiya — `pricing` fayli; routing (`provider`, `models`) — routing fayli; kalit/limit/`/key` — limits fayli.

## Nima u (tamoyillar)

- **Bitta API — ko'p provayder va model.** Bitta endpoint orqali yuzlab model; OpenRouter fallback'ni o'zi qiladi va eng arzon/tez provayderni tanlaydi ([quickstart](https://openrouter.ai/docs/quickstart)). Jonli `https://openrouter.ai/api/v1/models` 2026-10-22 da 468 model qaytardi.
- Tamoyillar ([principles](https://openrouter.ai/docs/guides/overview/principles)): narx/latency/throughput bo'yicha provayder tanlash, standart API (model almashtirish = kod o'zgarmaydi), real foydalanish statistikasi (rankings), yagona billing, yuqori mavjudlik (fallback provayderlar), provayderlar bilan kelishilgan yuqoriroq rate-limit.
- Inference narxi provayder narxi bilan bir xil, **markup yo'q**; pul kredit sotib olishdagi komissiyadan ([FAQ](https://openrouter.ai/docs/faq)). Komissiya foizi FAQ'da shablon (`{getTotalFeeString(...)}`) bo'lib render bo'lmagan — ⚠️ tekshirilmagan, pricing faylida.
- Integratsiya yo'llari ([quickstart](https://openrouter.ai/docs/quickstart)):

| Yo'l | Paket | Qachon |
|---|---|---|
| To'g'ridan-to'g'ri HTTP | — | to'liq nazorat, istalgan til |
| Client SDK | `@openrouter/sdk`, `pip install openrouter` | OpenAPI'dan generatsiya qilingan tipli yupqa qatlam |
| Agent SDK | `@openrouter/agent` (`callModel`) | tool-loop, ko'p-qadamli agent |
| OpenAI SDK | `base_url="https://openrouter.ai/api/v1"` | mavjud OpenAI-kodni ko'chirish (drop-in) |

## Base URL va endpointlar

- Base: `https://openrouter.ai/api/v1`. EU in-region (Business/Enterprise): `https://eu.openrouter.ai/api/v1` — so'rov EU'da ochiladi va faqat Yevropa provayder-endpointlariga boradi ([quickstart](https://openrouter.ai/docs/quickstart), [FAQ](https://openrouter.ai/docs/faq)).
- To'liq spetsifikatsiya: `https://openrouter.ai/openapi.yaml` / `.json` ([api overview](https://openrouter.ai/docs/api_reference/overview)).
- Model slug `vendor/model`; `~openai/gpt-sol-latest` kabi «latest alias» oiladagi eng yangi modelga resolve bo'ladi. `model` berilmasa — foydalanuvchi/to'lovchining default modeli ([quickstart](https://openrouter.ai/docs/quickstart), [api overview](https://openrouter.ai/docs/api_reference/overview)).

| Endpoint | Vazifa |
|---|---|
| `POST /chat/completions` | asosiy, OpenAI Chat formatida |
| `POST /responses` | OpenAI Responses formatida (stateless) |
| `POST /messages` | Anthropic Messages formatida |
| `POST /embeddings`, `POST /rerank`, `POST /images`, `POST /audio/speech`, `POST /audio/transcriptions`, `POST /videos` | boshqa modalliklar |
| `GET /models`, `GET /models/{author}/{slug}/endpoints`, `GET /images/models`, `GET /providers` | katalog, endpointlar va ularning `supported_parameters` |
| `GET /key`, `GET /credits` | joriy kalit limiti / balans |
| `GET /generation?id=` | generatsiya statistikasi (token, narx) keyinroq |
| `/keys`, `/workspaces`, `/guardrails`, `/byok`, `/presets`, `/batches`, `/files`, `/observability/...`, `/scim/...` | boshqaruv (ko'pchiligi management key) |
| `POST /auth/keys`, `POST /auth/keys/code`, `POST /oauth/token`, `GET /oauth/jwks` | OAuth PKCE va WIF |

Manba: yuklangan API-reference sahifalarining OpenAPI `paths` qatorlari ([chat](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion), [scim](https://openrouter.ai/docs/api/api-reference/scim/list-scim-group-mappings) va b.). FAQ `/completions` (eski prompt-format) ham borligini aytadi — alohida sahifa o'qilmadi, ⚠️ tekshirilmagan.

## Autentifikatsiya

- `Authorization: Bearer <OPENROUTER_API_KEY>` ([authentication](https://openrouter.ai/docs/api_reference/authentication)). Kalit prefiksi `sk-or-v1-` ([stripe-projects](https://openrouter.ai/docs/guides/overview/stripe-projects), [replit](https://openrouter.ai/docs/guides/community/replit)); management key `sk-or-mgmt-...` — resurslarni boshqaradi, inference krediti sarflay **olmaydi** ([terraform](https://openrouter.ai/docs/guides/overview/terraform), [infisical](https://openrouter.ai/docs/guides/community/infisical)).
- Har kalitga kredit-limit (yoki limitsiz) va reset (`daily`/`weekly`/`monthly`) qo'yiladi; limit tugasa so'rovlar rad etiladi. Onboarding'da yaratilgan kalit: $100 limit, 180 kunda tugaydi. Tavsiya: **har kalitga limit** (sizgan kalit avto-top-up'gacha butun balansni yeyishi mumkin) ([authentication](https://openrouter.ai/docs/api_reference/authentication)).
- OpenRouter — GitHub secret-scanning hamkori; sizgan kalit topilsa email keladi → `settings/keys` da o'chirib yangisini yarating.
- FAQ: 3 usul — cookie (web/chatroom), API key (Bearer), Management API key ([FAQ](https://openrouter.ai/docs/faq)).

## App-attribution sarlavhalari

Ixtiyoriy; ilovani openrouter.ai reytinglari, model sahifasidagi «Apps» tab va `openrouter.ai/apps?url=<url>` analitikasida ko'rsatadi ([app-attribution](https://openrouter.ai/docs/app-attribution)).

| Sarlavha | Nima qiladi |
|---|---|
| `HTTP-Referer` | ilova URL'i = yagona identifikator. **Attribution uchun majburiy**: yo'q bo'lsa app-sahifa yaratilmaydi |
| `X-OpenRouter-Title` | ko'rinadigan nom. `X-Title` **orqaga moslik uchun hali qabul qilinadi**. Yolg'iz o'zi app yaratmaydi; `localhost` URL bo'lsa title shart |
| `X-OpenRouter-Categories` | vergul bilan ≤2 kategoriya/so'rov (jami ≤10, har biri ≤30 belgi, kichik harf-defis); noma'lumi **jim** tashlanadi |
| `X-OpenRouter-App-Visibility: hidden` | faqat **yangi** app yaratilayotganda ta'sir qiladi (reytinglarda ko'rinmaydi, analitika ishlaydi). Mavjud app'ga keyin yuborilsa e'tiborsiz; o'zgartirish faqat support orqali |

Boshqa sarlavhalar: `X-OpenRouter-Metadata: enabled` (eski `X-OpenRouter-Experimental-Metadata`) — javobga `openrouter_metadata` (routing konteksti) qo'shadi ([chat OpenAPI](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion)); `x-session-id` (body'dagi `session_id` ustun); javobda `X-Generation-Id` — barcha endpointlarda ([streaming](https://openrouter.ai/docs/api_reference/streaming)).

## OpenAI-moslik va so'rov parametrlari

- So'rov/javob OpenAI Chat'ga juda yaqin; OpenRouter sxemani modellar bo'ylab **normallashtiradi**: `choices` doim massiv, stream'da `delta`, aks holda `message` ([api overview](https://openrouter.ai/docs/api_reference/overview)).
- **Qo'llanmaydigan parametr** (masalan OpenAI bo'lmagan modelda `logit_bias`, OpenAI'da `top_k`) — **jim e'tiborsiz** qoldiriladi, qolganlari yuboriladi ([api overview](https://openrouter.ai/docs/api_reference/overview)).
- So'rovda yo'q sampling-parametrni OpenRouter **qo'shmaydi** — provayder o'z defaultini qo'llaydi; jadvaldagi «default» faqat konvensional qiymat. Default qiymatni aniq yuborish ham upstream'ga ketadi va natijaga (masalan provayder kesh-kalitiga) ta'sir qilishi mumkin. Provayderga xos parametrlar (`safe_prompt` Mistral, `raw_mode` Hyperbolic) to'g'ridan-to'g'ri o'tkaziladi ([parameters](https://openrouter.ai/docs/api_reference/parameters)).
- `provider.require_parameters` (default `false`): `true` bo'lsa so'rovdagi **barcha** parametrni qo'llaydigan provayderga yuboriladi. `false` bo'lsa ham `tools`, `response_format` (structured outputs bilan) va `verbosity` «yumshoq afzallik»: modelning qo'llaydigan provayderlari bo'lsa faqat ularga boradi, hech biri qo'llamasa parametr tashlanadi ([provider-selection](https://openrouter.ai/docs/guides/routing/provider-selection)).

| Parametr | Tur / oraliq | Konvensional default | Izoh |
|---|---|---|---|
| `temperature` | float 0–2 | 1.0 | |
| `top_p` | float 0–1 | 1.0 | |
| `top_k` | int ≥0 | 0 (o'chiq) | OpenAI'da yo'q |
| `frequency_penalty`, `presence_penalty` | −2…2 | 0 | |
| `repetition_penalty` | 0–2 | 1.0 | |
| `min_p`, `top_a` | 0–1 | 0 | |
| `seed` | int | — | determinizm kafolatlanmaydi |
| `max_tokens` | int ≥1 | — | OpenAPI'da **deprecated** → `max_completion_tokens`; ba'zi provayderlarda min 16; reasoning-modellarda reasoning + javobni birga qoplaydi |
| `max_completion_tokens` | int ≥1 | — | `max_tokens` semantikasi |
| `logit_bias`, `logprobs`, `top_logprobs` (0–20) | | | |
| `response_format` | `json_object` / `json_schema` (+ OpenAPI'da `text`, `grammar`, `python`) | | json_object'da promptda ham JSON so'rang |
| `structured_outputs` | bool | | model json_schema'ni qo'llaydimi (endpoint `supported_parameters` da) |
| `stop` | massiv (≤4) | | |
| `tools`, `tool_choice` (`none`/`auto`/`required`/aniq funksiya), `parallel_tool_calls` | | `parallel_tool_calls: true` | OpenAI'ga o'xshamagan provayderga o'giriladi |
| `reasoning` (obyekt), `reasoning_effort` | enum `max`*, `xhigh`, `high`, `medium`, `low`, `minimal`, `none` | | *`max` faqat OpenAPI'da; `include_reasoning` — deprecated |
| `verbosity` | `low`…`max` | `medium` | Anthropic'da `output_config.effort` ga map |
| `web_search_options` | obyekt | | |

Manba: [parameters](https://openrouter.ai/docs/api_reference/parameters), [chat OpenAPI](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion) (qisman).

**OpenRouter'ga xos `ChatRequest` maydonlari** (chat OpenAPI, qisman o'qilgan): `models` (fallback ro'yxati), `provider` (routing afzalliklari), `plugins` (`web`, `file-parser`, `response-healing`, `context-compression` va b.), `route` (deprecated → `provider.sort.partition`), `user` (end-user ID — provayderga xeshlab yuboriladi; berilmasa hisob-darajasidagi identitet ishlatiladi va provayder bloki **butun hisobga** ta'sir qilishi mumkin), `session_id` (≤256 belgi, sticky routing → kesh-hit), `metadata` (≤16 juft, kalit ≤64, qiymat ≤512), `service_tier` (`auto`/`default`/`fast`=`priority`/`flex`/`priority`/`scale`/`ultrafast`), `modalities` (`text`/`image`/`audio`), `image_config`, `prompt_cache_key`, `prompt_cache_options`, `cache_control`, `prediction`, `debug`, `trace`, `stop_server_tools_when`, `deferred_tools`. `stream_options.include_usage` — deprecated, ta'siri yo'q (usage doim keladi). Majburiy maydon faqat `messages` (overview'dagi TS-tip `prompt` ni ham ko'rsatadi — ⚠️ ziddiyat).

**Assistant prefill:** `messages` oxiriga `role: "assistant"` qo'shilsa model davom ettiradi ([api overview](https://openrouter.ai/docs/api_reference/overview)).

**Javob:** `finish_reason` normallashtirilgan: `tool_calls`, `stop`, `length`, `content_filter`, `error`; xom qiymat `native_finish_reason` da. Tokenlar modelning **native tokenizer**i bilan sanaladi va narx shunga asoslanadi ([api overview](https://openrouter.ai/docs/api_reference/overview)).

`usage` (Chat Completions): `prompt_tokens`, `completion_tokens`, `total_tokens`, `prompt_tokens_details{cached_tokens, cache_write_tokens, audio_tokens, video_tokens}`, `completion_tokens_details{reasoning_tokens, audio_tokens, image_tokens, accepted/rejected_prediction_tokens}`, `cost` (kredit, USD), `is_byok`, `cost_details{upstream_inference_cost, upstream_inference_prompt_cost, upstream_inference_completions_cost, server_tool_cost}`, `server_tool_use(_details)`. `cache_write_tokens` faqat aniq keshlash narxi bor modellarda ([api overview](https://openrouter.ai/docs/api_reference/overview), [chat OpenAPI](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion)).

## Streaming (SSE)

- `stream: true` — **barcha** modellar uchun ([streaming](https://openrouter.ai/docs/api_reference/streaming)).
- Ulanish uzilmasligi uchun vaqti-vaqti bilan SSE-izoh keladi: `: OPENROUTER PROCESSING`. Qo'lda parse qilsangiz `:` bilan boshlangan qatorni `JSON.parse` dan oldin tashlang (aks holda loop yiqiladi). Tavsiya etilgan klientlar: `eventsource-parser`, OpenAI SDK, Vercel AI SDK.
- **Oxirgi usage-chunk (faqat Chat Completions):** `[DONE]` dan oldin `usage` bilan chunk; OpenAI spec'dan farqli `choices` bo'sh emas — kontentsiz `delta` va `finish_reason` takrorlanadi. Ya'ni yakuniy `finish_reason` ikki marta keladi; usage-chunk'ni «hisob-kadri» deb qarang. Responses API'da usage `response.completed` event'ida, Messages API'da `message_stop` dan oldingi `message_delta` da.
- Xato oqim boshlanishidan oldin → oddiy JSON + HTTP status; keyin → `finish_reason: "error"` li SSE event (batafsil `errors.md`).
- **Bekor qilish:** ulanishni uzish. Qo'llaydigan provayderlarda model ishi va **billing darhol to'xtaydi** (OpenAI, Azure, Anthropic, Fireworks, Together, DeepInfra, Novita, Cohere, XAI, Cloudflare, Chutes, DeepSeek va b.). Qo'llamaydi: AWS Bedrock, Groq, Modal, **Google, Google AI Studio**, Minimax, Mistral, Perplexity, Alibaba, Nebius, SambaNova, InferenceNet va b. **Non-streaming so'rov yoki qo'llamaydigan provayderda uzish foydasiz — to'liq javob uchun to'lanadi** ([streaming](https://openrouter.ai/docs/api_reference/streaming)).

## Responses API vs Chat Completions

| | Chat Completions | Responses (`/api/v1/responses`) |
|---|---|---|
| Kirish | `messages` | `input` (satr yoki `type: message` massivi, `input_text`), `instructions` |
| Chiqish limiti | `max_tokens` / `max_completion_tokens` | `max_output_tokens`, `max_tool_calls`, `truncation` |
| Holat | — | **Faqat stateless**: `store: true` yoki `previous_response_id` ≠ null → **400**; butun tarixni har safar yuboring |
| End-user ID | `user` | `safety_identifier` (tavsiya), `user` |
| Format | `response_format` | `text` |
| Usage | `prompt_tokens/completion_tokens` | `input_tokens/output_tokens/total_tokens`, `input_tokens_details.cached_tokens`, `output_tokens_details.reasoning_tokens`, `cost`, `cost_details.upstream_inference_input_cost/_output_cost` |
| Stream event'lari | `chat.completion.chunk` | `response.created`, `response.output_item.added`, `response.content_part.delta`, … , oxiri `response.completed`/`response.done`, `[DONE]` |
| Xato | `error.code` (raqam) | `error.code` (satr, qisqartirilgan to'plam) + `error_type`; uzunlik-xatolari `finish_reason: "length"` li muvaffaqiyatga aylanadi |

OpenRouter-qo'shimchalari ikkalasida bir xil: `models`, `provider`, `plugins`, `session_id`, `debug`, `trace`, `service_tier`, `prompt_cache_key`. Manba: [responses overview](https://openrouter.ai/docs/api_reference/responses/overview), [basic-usage](https://openrouter.ai/docs/api_reference/responses/basic-usage), [responses OpenAPI](https://openrouter.ai/docs/api/api-reference/responses/create-a-response) (qisman). Basic-usage misoli oqimni `response.done` bilan tugatadi, streaming sahifasi usage'ni `response.completed` da deydi — ⚠️ ikkalasini ham kuting.

## Anthropic Messages endpoint (`POST /api/v1/messages`)

- Anthropic formatida (matn, rasm, PDF, tools, extended thinking). Anthropic SDK / Claude Agent SDK: `ANTHROPIC_BASE_URL=https://openrouter.ai/api`, `ANTHROPIC_AUTH_TOKEN=$OPENROUTER_API_KEY`, `ANTHROPIC_API_KEY=""` (aniq bo'sh bo'lishi shart) ([anthropic-agent-sdk](https://openrouter.ai/docs/guides/community/anthropic-agent-sdk)).
- Native maydonlar (`max_tokens`, `system`, `thinking`, `output_config`, `stop_sequences`, `top_k`, `context_management`, …) + OpenRouter-qo'shimchalari: `models`, `provider`, `plugins`, `session_id`, `user`, `trace`, `safeguards`, `speed` (`fast` = qimmatroq tezkor konfiguratsiya, default `standard`), `fallbacks` (≤3, faqat `model`; `models` bilan birga ishlatilmaydi — OpenRouter multi-model routing bilan, Anthropic server-fallback emas).
- `usage`: Anthropic-native (`input_tokens`, `output_tokens`, `cache_creation_input_tokens`, `cache_read_input_tokens`, `cache_creation`, `service_tier`, `inference_geo`, `server_tool_use`) + OpenRouter `cost`, `cost_details`, `is_byok`, `iterations`, `speed`. Javobda `provider`, `openrouter_metadata`.
- Xatolar Anthropic konvertida (`type: "error"`, `error.type` + kanonik `error.error_type`, `request_id`); statuslar 400/401/403/404/429/500/503/529.

Manba: [messages OpenAPI](https://openrouter.ai/docs/api/api-reference/anthropic-messages/create-a-message) (qisman).

## FAQ: umumiy faktlar (narxdan tashqari)

Manba: [FAQ](https://openrouter.ai/docs/faq).
- Kredit = USD-depozit; auto-top-up bor. To'lov: karta, AliPay, USDC kripto. Hajm-chegirmasi yo'q. Kreditlar sotib olingandan 1 yil o'tib eskirishi mumkin. Refund faqat 24 soat ichida (platforma komissiyasi qaytmaydi, kripto hech qachon).
- Bepul modellar (`:free`): <10 kredit sotib olinganda 50 so'rov/kun, ≥10 bo'lsa 1000/kun (+20 RPM — [limits](https://openrouter.ai/docs/api_reference/limits)). `openrouter/free` — bepul model-router.
- Variantlar: katalog — `:free`, `:batch`; routing — `:nitro` (throughput), `:floor` (narx), `:exacto` (tool-calling sifati), `:online` (deprecated → `openrouter:web_search` server-tool).
- Loglash: faqat metadata (vaqt, model, tokenlar); prompt/completion default **loglanmaydi** (xatoda ham). Opt-in loglash = 1 % chegirma. Loglaydigan yoki siyosati noma'lum provayderga faqat privacy-sozlamada ruxsat berilsa boriladi; `provider` talablari privacy-sozlama bilan mos kelmasa so'rov xato bilan to'xtaydi.
- BYOK: pay-as-you-go'da oyiga $25 000 gacha komissiyasiz, undan yuqori — OpenRouter narxining 5 %.
- Fallback: provayder xato bersa keyingisiga avtomatik o'tadi (5xx yoki rate-limit — [api overview](https://openrouter.ai/docs/api_reference/overview)).
- Rasm va PDF URL yoki base64 bilan; PDF har qanday modelda ishlaydi. Support: Discord #help, billing — support@openrouter.ai. Muammoli generatsiyani Logs sahifasida `gen-...` id bo'yicha «Report Feedback» qilsa bo'ladi (kategoriya: Latency, Incoherence, Incorrect response, Formatting, Billing, API Error, Other) ([report-feedback](https://openrouter.ai/docs/guides/overview/report-feedback)).

## Korporativ auth va xavfsizlik (qisqa)

| Mexanizm | Mohiyati | Muhim raqam/qoida | Reja |
|---|---|---|---|
| OAuth PKCE | foydalanuvchi o'z OpenRouter hisobini ulaydi, ilova uning kaliti bilan ishlaydi (to'lovni u qiladi) | `https://openrouter.ai/auth?callback_url=…&code_challenge=…&code_challenge_method=S256` → `POST /api/v1/auth/keys {code, code_verifier, code_challenge_method}` → `{key, user_id}`. Kod bir martalik, **10 daqiqa**. Localhost istalgan port; headless rejim (`callback_url` siz, `code_challenge` majburiy). Ixtiyoriy: `key_label`, `workspace_id`, `required_workspace_id`, `state`. Server tomonda `POST /auth/keys/code` (`limit`, `usage_limit_type`, `expires_at`) | hamma |
| Workload Identity Federation | IdP JWT'ni qisqa muddatli tokenga almashtirish (RFC 8693), uzoq yashovchi kalitsiz | `POST /api/v1/oauth/token` (form-urlencoded ≤32 KB, `subject_token` ≤16 KB, `federation_policy_id` majburiy); token **≤15 daq**, ES256, JWKS `/api/v1/oauth/jwks`; scope `inference` yoki `management`; policy o'chirilsa ham berilgan token muddati tugaguncha ishlaydi — tezda kesish uchun target-kalitni o'chiring | Business/Enterprise |
| SSO | Okta / Entra ID / Google Workspace / SAML | domen DNS TXT bilan tasdiqlanadi; yoqish bir tomonlama | Enterprise |
| SCIM | IdP guruhlari → workspace roli (Member/Admin) | admin-guruh majburiy; IdP'da deaktivatsiya → org-a'zolik va kalitlar o'chadi (qayta yoqilmaydi); boshqaruv API `/scim/group-mappings`, `/scim/groups`, `/scim/sync-jobs` (management key) | Enterprise + SSO |
| Security settings | risk-kalitlar (limitsiz, muddatsiz, 90+ kun ishlatilmagan), max key lifetime | ≥$1 000 limit yoki >365 kun muddat ham «risk»; mavjud kalit muddatini o'zgartirib bo'lmaydi; disable — qaytariladi, archive — yo'q | hamma |
| IP allowlist | faqat ro'yxatdagi IP/CIDR inference qila oladi, boshqasiga **403** | management key'larga hozircha ta'sir qilmaydi; bo'sh ro'yxat = hammasi ruxsat | Enterprise |

Manba: [oauth](https://openrouter.ai/docs/guides/overview/auth/oauth), [create-authorization-code](https://openrouter.ai/docs/api/api-reference/oauth/create-authorization-code), [exchange-code](https://openrouter.ai/docs/api/api-reference/oauth/exchange-authorization-code-for-api-key), [WIF](https://openrouter.ai/docs/guides/overview/auth/workload-identity-federation), [WIF API](https://openrouter.ai/docs/api/api-reference/oauth/exchange-a-workload-identity-token), [jwks](https://openrouter.ai/docs/api/api-reference/oauth/openrouter-access-token-signing-keys), [sso](https://openrouter.ai/docs/guides/features/sso), [scim-mappings](https://openrouter.ai/docs/guides/features/scim-mappings), [security-settings](https://openrouter.ai/docs/guides/overview/auth/security-settings).

## MCP, Terraform, Stripe Projects va framework-integratsiyalar

| Vosita | Bir qatorda |
|---|---|
| OpenRouter MCP | `https://mcp.openrouter.ai/mcp` (remote, OAuth). Ulanish alohida kalit yaratadi: **7 kun**, $10 default limit. Toollar: `list-models`, `get-model`, `list-model-endpoints`, `get-credits`, `get-generation`, `search-docs`, `send-message`/`generate-image` (pullik) va b. Faqat dev uchun; ilovada API'ni to'g'ridan-to'g'ri chaqiring |
| Terraform | provider `OpenRouterTeam/openrouter`, management key bilan; resurslar `openrouter_api_key`, `_byok_key`, `_guardrail`, `_observability_destination`, `_private_endpoint`, `_scim_group_mapping`, `_workspace` |
| Stripe Projects | `stripe projects add openrouter/api` — hisob + `sk-or-v1-` kalit («Provisioned by Stripe») → `.env`; `rotate`/`remove` buyruqlari |
| OpenAI SDK | `base_url` almashtirish (Python/TS) |
| Vercel AI SDK / Mastra | `@openrouter/ai-sdk-provider` |
| LangChain | `langchain-openrouter` (PyPI), `@langchain/openrouter` (`ChatOpenRouter`) |
| PydanticAI | `pydantic-ai-slim[openai]`, OpenAI-mos `base_url` |
| Effect AI | `@effect/ai-openrouter` |
| TanStack AI | `@tanstack/ai-openrouter` (React/Solid/Preact) |
| LlamaIndex | o'z OpenRouter LLM-klassi (tashqi hujjat) |
| LiveKit Agents | `openai.LLM.with_openrouter(...)` (ovozli agent) |
| Anthropic Agent SDK | `ANTHROPIC_BASE_URL=https://openrouter.ai/api` |
| Langfuse / Arize AX | OpenAI SDK auto-instrumentatsiyasi (yoki OpenRouter Broadcast) |
| Infisical | management key bilan kalitlarni jadval bo'yicha avto-rotatsiya |
| Render / Replit / Zapier / Xcode | workflow-retry; Replit Agent kalitni Secret'ga qo'yadi; Zapier avtomatizatsiya; Xcode Apple Intelligence (URL `https://openrouter.ai/api`) |
| Coding-agentlar | Aider, Cline, Kilo Code, Roo Code, VSCode Copilot BYOK, Junie, Deep Agents CLI; ro'yxat: awesome-openrouter |

Manba: [mcp-server](https://openrouter.ai/docs/guides/overview/mcp-server), [terraform](https://openrouter.ai/docs/guides/overview/terraform), [stripe-projects](https://openrouter.ai/docs/guides/overview/stripe-projects), [frameworks overview](https://openrouter.ai/docs/guides/community/frameworks-and-integrations-overview) va community-sahifalar (Sources).

## 2026-10-29 deltalari

Uch asosiy endpointning OpenAPI-sahifalari 10-29 da qayta yuklandi (grep bilan qisman o'qildi); o'zgarishlar changelog bo'yicha
([changelog](https://openrouter.ai/docs/changelog), batafsil `changelog.md` §3):
- **Chat Completions:** javobda va stream-chunk'da `alignment`, `safeguard_results` (Alignment/Armor plaginlari, 10-14); `ChatStreamChunk.metadata`
  yangilandi (10-23); so'rovga yangi union-variant (10-14) va `deferred_tools` (10-10). `plugins` ro'yxatida `armor` (10-14) ham bor (`alignment` — 09-30 dan).
  `max_tokens` hamon «deprecated» deb belgilangan, lekin endpointlar amalda aynan uni e'lon qiladi — o'tmang (`models-and-routing.md`).
- **Responses:** so'rovga `stop` qo'shildi (10-15); xato-kodlariga `permission_denied` (10-14).
- **Anthropic Messages:** 10-21 dan oqim `message_stop` bilan tugaydi, oxirgi `data: [DONE]` **yuborilmaydi** (Action required — `[DONE]`
  kutgan klientlar `message_stop`, `error` yoki ulanish yopilishida to'xtasin; Anthropic SDK'lari shunday ishlaydi). 10-26: `AnthropicToolUnion`,
  `MessagesToolAdditionBlock` ga yangi variant; 10-10: `deferred_tools`.
- UzExam ishlatadigan maydonlar (`model`, `models`, `messages`, `response_format`, `provider`, `temperature`, `max_tokens`, `usage`) o'zgarmagan.

## UzExam eslatmasi

Klient: `uzexam/backend/apps/content_import/openrouter.py` (faqat o'qildi).
- **To'g'ri:** `POST /api/v1/chat/completions`, Bearer, `HTTP-Referer: https://uzexam.uz` + `X-Title: UzExam`. `X-Title` hali qabul qilinadi — activity-eksportda 63/63 generatsiya «UzExam» app'iga yozilgan. Yangi nom `X-OpenRouter-Title`; keyingi tahrirda almashtirgan ma'qul (shoshilinch emas).
- **App ommaviy bo'lishi mumkin:** `X-OpenRouter-App-Visibility: hidden` yuborilmagan, app allaqachon yaratilgan → endi sarlavha e'tiborsiz; yashirish faqat support orqali. Ommaviy reytingda ko'rinishi muammo bo'lsa — supportga yozish. ⚠️ app sahifasi public ekani tekshirilmagan.
- **`temperature` haiku-5.5 da ishlamaydi:** jonli `/endpoints` JSON'ida haiku-5.5 ning 10 endpointining **birortasida** `temperature` yo'q (gpt-6-luna da ham yo'q). `require_parameters=false` (default) da `temperature: 0.4` jim tashlanadi; `true` bo'lsa endpoint qolmaydi → lab'dagi 3/3 404 shunga mos (hujjat mantig'i bilan tasdiqlanadi, aniq xato matni hujjatda yo'q).
- **Structured outputs yumshoq afzallik:** `response_format: json_schema` tufayli `require_parameters` siz ham haiku so'rovlari `structured_outputs` siz endpointlarga (Bedrock, Claude on AWS) bormasligi kerak; eksportda haiku = Azure 19 + Anthropic 3.
- **`user` yuborilmaydi** → hisob-darajasidagi identitet; bitta foydalanuvchi sabab provayder bloki butun hisobga tegishi mumkin. Xeshlangan ichki ID yuborish tavsiya (deepseek_api eslatmasidagi kabi, `telegram_id` emas).
- **Non-streaming + timeout:** UzExam stream ishlatmaydi (`timeout` 90 s, slides deck 120 s). Klient timeout bilan uzsa OpenRouter baribir oxirigacha hisoblaydi, UzExam esa narxni «noma'lum» deb yozadi va qayta urinadi → ikki marta to'lash xavfi. Eksportda deepseek generatsiyasi o'rtacha 39 s, eng sekin provayder (Wafer) 77 s — 90 s chegaraga yaqin.
- `usage` doim keladi (`stream_options` kerak emas); `max_tokens` OpenAPI'da deprecated alias, ishlaydi. Eksportda 47/63 generatsiya `streamed` deb belgilangan, klient esa `stream` yubormaydi — ⚠️ sababi tekshirilmagan (ehtimol upstream'ga OpenRouter o'zi stream qiladi).

## Sources

- https://openrouter.ai/docs/quickstart
- https://openrouter.ai/docs/guides/overview/principles
- https://openrouter.ai/docs/faq
- https://openrouter.ai/docs/guides/overview/report-feedback
- https://openrouter.ai/docs/app-attribution
- https://openrouter.ai/docs/api_reference/overview
- https://openrouter.ai/docs/api_reference/authentication
- https://openrouter.ai/docs/api_reference/parameters
- https://openrouter.ai/docs/api_reference/streaming
- https://openrouter.ai/docs/api_reference/limits
- https://openrouter.ai/docs/api_reference/responses/overview
- https://openrouter.ai/docs/api_reference/responses/basic-usage
- https://openrouter.ai/docs/guides/routing/provider-selection
- https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion (10-22; 10-29 qayta yuklandi)
- https://openrouter.ai/docs/api/api-reference/anthropic-messages/create-a-message (10-22; 10-29 qayta yuklandi)
- https://openrouter.ai/docs/api/api-reference/responses/create-a-response (10-22; 10-29 qayta yuklandi)
- https://openrouter.ai/docs/changelog (10-10 → 10-27 yozuvlari)
- https://openrouter.ai/docs/guides/overview/auth/oauth
- https://openrouter.ai/docs/api/api-reference/oauth/exchange-authorization-code-for-api-key
- https://openrouter.ai/docs/api/api-reference/oauth/create-authorization-code
- https://openrouter.ai/docs/api/api-reference/oauth/openrouter-access-token-signing-keys
- https://openrouter.ai/docs/api/api-reference/oauth/exchange-a-workload-identity-token
- https://openrouter.ai/docs/guides/overview/auth/workload-identity-federation
- https://openrouter.ai/docs/guides/overview/auth/security-settings
- https://openrouter.ai/docs/guides/features/sso
- https://openrouter.ai/docs/guides/features/scim-mappings
- https://openrouter.ai/docs/api/api-reference/scim/list-scim-group-mappings
- https://openrouter.ai/docs/api/api-reference/scim/create-a-scim-group-mapping
- https://openrouter.ai/docs/api/api-reference/scim/get-a-scim-group-mapping
- https://openrouter.ai/docs/api/api-reference/scim/delete-a-scim-group-mapping
- https://openrouter.ai/docs/api/api-reference/scim/update-a-scim-group-mapping
- https://openrouter.ai/docs/api/api-reference/scim/list-scim-groups
- https://openrouter.ai/docs/api/api-reference/scim/start-a-scim-directory-sync
- https://openrouter.ai/docs/api/api-reference/scim/get-scim-directory-sync-status
- https://openrouter.ai/docs/guides/overview/mcp-server
- https://openrouter.ai/docs/guides/overview/terraform
- https://openrouter.ai/docs/guides/overview/stripe-projects
- https://openrouter.ai/docs/guides/community/frameworks-and-integrations-overview
- https://openrouter.ai/docs/guides/community/awesome-openrouter
- https://openrouter.ai/docs/guides/community/effect-ai-sdk
- https://openrouter.ai/docs/guides/community/arize
- https://openrouter.ai/docs/guides/community/langchain
- https://openrouter.ai/docs/guides/community/livekit
- https://openrouter.ai/docs/guides/community/langfuse
- https://openrouter.ai/docs/guides/community/mastra
- https://openrouter.ai/docs/guides/community/openai-sdk
- https://openrouter.ai/docs/guides/community/anthropic-agent-sdk
- https://openrouter.ai/docs/guides/community/pydantic-ai
- https://openrouter.ai/docs/guides/community/render
- https://openrouter.ai/docs/guides/community/replit
- https://openrouter.ai/docs/guides/community/tanstack-ai
- https://openrouter.ai/docs/guides/community/vercel-ai-sdk
- https://openrouter.ai/docs/guides/community/xcode
- https://openrouter.ai/docs/guides/community/zapier
- https://openrouter.ai/docs/guides/community/infisical
- https://openrouter.ai/api/v1/models (jonli JSON, 2026-10-22)
- https://openrouter.ai/api/v1/models/anthropic/claude-haiku-5.5/endpoints (jonli JSON, 2026-10-22)
- https://openrouter.ai/api/v1/models/openai/gpt-6-luna/endpoints (jonli JSON, 2026-10-22)

# Grok — OpenAI/Anthropic mosligi, SDK'lar, platformalar

## OpenAI mosligi
- REST API "OpenAI REST API bilan mos": rasmiy OpenAI SDK'da `base_url="https://api.x.ai/v1"` + xAI kaliti.
- **Responses API** (`POST /v1/responses`) — tavsiya etilgan asosiy interfeys; **Chat Completions** (`POST /v1/chat/completions`) — "legacy / deprecated", ishlaydi, lekin yangi imkoniyatlar kelmaydi.

| Chat Completions | Responses |
|---|---|
| `messages` | `input` (string yoki item massivi) |
| `max_tokens` (deprecated) / `max_completion_tokens` | `max_output_tokens` |
| `response_format` | `text.format` |
| `reasoning_effort` | `reasoning.effort` |
| header `x-grok-conv-id` (yoki body `prompt_cache_key`) | `prompt_cache_key` |
| — | `previous_response_id`, `store` (default `true`, 30 kun), `include`, `instructions` (`previous_response_id` bilan birga bo'lmaydi), `max_turns` |
| `choices[0].message.content` | `output[]` (typed items: `message`, `reasoning`, `function_call`, `web_search_call`, …), SDK `output_text` |
| usage `prompt_tokens` / `completion_tokens` | `input_tokens` / `output_tokens` |

- Responses'da saqlangan javob 30 kun: `GET /v1/responses/{id}`, `DELETE /v1/responses/{id}`.
- Responses'da faqat moslik uchun (ishlamaydi): `background`, `metadata`, `truncation`, `reasoning.summary`/`generate_summary`, `message.output_text.logprobs` (jim). Qo'shimcha xAI maydonlari: `min_p`, `top_k`, `guidelines`, `safety_identifier`, `service_tier` (`default`/`priority`/`fast`).
- Chat Completions'da `n`, `seed` (best-effort), `logit_bias` (unsupported), `stop` ≤4 (reasoning modellarda yo'q), `deferred`, `web_search_options` (faqat moslik).
- 2026-10 reference: Chat Completions — «stateless, OpenAI-mos, Responses'ning o'tmishdoshi; yangi integratsiyalar Responses'dan foydalansin» (sunset sanasi yo'q). `max_tokens` hamon qabul qilinadi ([DEPRECATED] → `max_completion_tokens`, default 128 000). Ikkala API'ga `guidelines` (custom moderation, `latency-and-advanced.md`) va sampling cheklovi (temperature ≤ 1, top_p ≤ model default 0.95 — `reasoning.md`) qo'shilgan.
- `safety_identifier` = OpenAI'dagi bilan bir xil (user ID xeshini yuboring; email/ism emas). Eski `user` hali qabul qilinadi.
- OpenAI `images.edit()` (multipart) **ishlamaydi** — xAI JSON talab qiladi.
- Realtime/voice: OpenAI Realtime API protokoliga mos (base URL + kalit + model almashadi).
- OpenAI Responses'dagi MCP `require_approval`, `connector_id` qo'llanmaydi.

## Anthropic mosligi — TO'LIQ DEPRECATED
`POST /v1/messages` va `POST /v1/complete` (Anthropic SDK formati) hujjatda "fully deprecated" — Responses yoki gRPC ga o'ting. (`cache_creation_input_tokens` u yerda "unsupported", `input_tokens` = keshdan tashqari qism, Anthropic semantikasi.)
`POST /v1/completions` (OpenAI legacy text completion) ham legacy, reasoning modellarda ishlamaydi.

## SDK'lar
- **xai_sdk** (Python, gRPC) — to'liq imkoniyat (Collections, voice, compaction, batch). Host: `api.x.ai` (US: `api_host="us.api.x.ai"`), metadata orqali `x-grok-conv-id`. `cost_usd` qulaylik xossasi.
- OpenAI SDK (Python/JS) — Responses va Chat.
- Vercel AI SDK `@ai-sdk/xai` (`xai.responses('grok-4.7')`) — `cost_in_usd_ticks` ni ko'rsatmaydi; `enableImageSearch`, image_generation tool, advanced tool patternlari yo'q.
- LiteLLM, LangChain — community.
- Kod misollari uchun hujjat: `.md` qo'shimchasi yoki `Accept: text/markdown`; `Accept-Language: en, python-openai` faqat kerakli tilni qaytaradi. Docs MCP server: `https://docs.x.ai/api/mcp` (Streamable HTTP, JSON-RPC; oddiy GET → 406 «Client must accept text/event-stream» — MCP-klient bilan ulaning; metadata `https://docs.x.ai/.well-known/mcp/server-card.json`). OpenAPI: `https://docs.x.ai/openapi.json`; API katalog (RFC 9727): `https://docs.x.ai/.well-known/api-catalog`. 2026-10 dan docs'da **Cookbook** bo'limi (28 ishlaydigan misol, `https://docs.x.ai/cookbook.md`).

## Bulut platformalari
- **Google Cloud Vertex AI** (Model Garden, partner model, `xai/grok-4.7` kabi ID), OpenAI-mos Responses/Chat; billing va ZDR Google siyosati bo'yicha; committed-use chegirmalari.
- **Microsoft Foundry** (Azure AI Foundry) — deployment nomi = `model`; Serverless yoki PTU; Entra ID; Azure Marketplace billing.
- Gateway'lar: OpenRouter, Vercel, Cloudflare (grok-4.7 uchun sanab o'tilgan).

## Boshqa endpointlar
| Base URL | Maqsad |
|---|---|
| `https://api.x.ai` | inference (global, region kafolatsiz) |
| `https://us.api.x.ai/v1` | US-only inference (grok-4.7/4.6), +10% |
| `https://mtls.api.x.ai` | mTLS (enterprise, support orqali yoqiladi; API kalit baribir kerak) |
| `https://management-api.x.ai` | Management API (alohida management key): API kalitlar, ACL (`api-key:model:<name>`, `api-key:endpoint:chat|image`), kalit-darajasida `qps`/`qpm`/`tpm`, billing, audit, collections |

## Sources
- https://docs.x.ai/developers/rest-api-reference/inference
- https://docs.x.ai/developers/model-capabilities/text/comparison
- https://docs.x.ai/developers/model-capabilities/legacy/chat-completions
- https://docs.x.ai/developers/rest-api-reference/inference/responses
- https://docs.x.ai/developers/rest-api-reference/inference/chat-completions
- https://docs.x.ai/developers/rest-api-reference/inference/legacy
- https://docs.x.ai/developers/community, /community/google-cloud-vertex-ai, /community/microsoft-foundry
- https://docs.x.ai/developers/docs-mcp
- https://docs.x.ai/developers/management-api-guide, https://docs.x.ai/developers/rest-api-reference/management (+ /auth, /billing, /audit)
- https://docs.x.ai/developers/advanced-api-usage/mtls
- https://docs.x.ai/llms.txt
- https://docs.x.ai/api/mcp, https://docs.x.ai/cookbook

# Grok — server-side tool'lar: Web Search, X Search, Code Execution, Collections, MCP

Server-side ("agentic") tool'lar faqat **Responses API** (va xai_sdk gRPC) orqali; `tools` massiviga qo'shiladi, model o'zi qachon va necha marta chaqirishni hal qiladi, SpaceXSI serverida bajariladi. Real vaqt ma'lumoti uchun **yagona yo'l** shu tool'lar (modelning o'zida joriy voqealar yo'q).

## Tool nomlari va narxlari
| Tool | Responses nomi | xai_sdk nomi | Narx |
|---|---|---|---|
| Web Search | `web_search` | `web_search` | $5/1k muvaffaqiyatli chaqiruv |
| X Search | `x_search` | `x_search` | $5/1k post + $10/1k profil |
| Code Execution | `code_interpreter` | `code_execution` | $5/1k |
| Collections (RAG) | `file_search` | `collections_search` | $2.50/1k |
| Fayl biriktirish qidiruvi | (avtomatik) `attachment_search` | | $5/1k |
| Image generation | `image_generation` | `image_generation` | Imagine narxi |
| Remote MCP | `mcp` | `mcp` | faqat token |

Token xarajati alohida: agentik so'rovda `prompt_tokens` **barcha ichki qadamlar bo'yicha yig'indi** (har qadam to'liq tarixni qayta yuboradi) — shuning uchun prompt keshi bu yerda katta rol o'ynaydi. `completion_tokens` faqat yakuniy matn.

**2026-10-29 tekshiruvi:** tool narxlari o'zgarmagan (yuqoridagi jadval = pricing sahifasi); tool sahifalari (`/developers/tools/*.md`) 10-18 dan beri o'zgarmagan. Pricing izohlari: X Search'da qidiruv yoki thread-fetch qaytargan **har** post — parent va quoted postlar ham — post narxida, user-search qaytargan har profil profil narxida; gRPC (xai_sdk) da `code_interpreter` va `file_search` nomlari ishlamaydi (`code_execution`, `collections_search`). Batch JSONL'da ham server-side tool'lar (web/x search, `mcp`) ishlaydi. `guidelines` (custom moderation, `latency-and-advanced.md`) tool'li so'rovlarda ham qo'llanadi; tool'siz va faylsiz so'rovda `stop` yoki `n > 1` bilan birga — 400.

## Web Search parametrlari (`{"type":"web_search", ...}`)
| Parametr | Izoh |
|---|---|
| `allowed_domains` | faqat shu domenlar (≤5) |
| `excluded_domains` | chiqarib tashlash (≤5); `allowed_domains` bilan birga bo'lmaydi |
| `enable_image_understanding` | `view_image` (token narxida); X Search'da ham yoqiladi |
| `enable_image_search` | rasm natijalari `![alt](url)` sifatida javobga qo'shiladi; web_search narxida |

Chat Completions'dagi `web_search_options` faqat OpenAI-mos "dekoratsiya" (`search_context_size` → `max_search`).

## X Search parametrlari (`{"type":"x_search", ...}`)
`allowed_x_handles` / `excluded_x_handles` (≤20, `@` siz, birga emas), `from_date` / `to_date` (`YYYY-MM-DD`, to_date istisno; boshqa format jim e'tiborsiz), `enable_image_understanding`, `enable_video_understanding` (default false). Ichki funksiyalar: `x_keyword_search`, `x_semantic_search`, `x_user_search` (profil narxi), `x_thread_fetch` (thread'ning har posti sanaladi). Hisoblagichlar: `usage.server_side_tool_usage_details.x_posts_fetched` / `x_users_fetched` — deduplikatsiyasiz. Narxni pasaytirish: handle/sana toraytiring, `max_turns` qo'ying.

## Code Execution
Izolyatsiyalangan Python sandbox (NumPy, Pandas, Matplotlib, SciPy), tarmoqqa chiqish yo'q, so'rovlar orasida holat saqlanmaydi; vaqt/xotira cheklovlari bor (raqam berilmagan).

## Collections Search / Files
- Collections: `https://management-api.x.ai` (Management key, `AddFileToCollection` huquqi) orqali boshqariladi; qidiruv `api.x.ai` da. Rejimlar `retrieval_mode`: `hybrid` (default), `keyword`, `semantic`. Metadata maydonlari (`required`, `unique`, `inject_into_chunk`), AIP-160 filtr (`author="X" AND year>=2020`). Fayl ≤100 MB. Citation URI: `collections://<collection_id>/files/<file_id>`.
- Chatga fayl biriktirish (`file_id` / `file_url`) avtomatik `attachment_search` tool'ini yoqadi → so'rov agentikka aylanadi, har qidiruv $5/1k. Fayl ≤512 MB; `n>1` yo'q.

## Remote MCP
`{"type":"mcp","server_url":..., "server_label":..., "server_description", "allowed_tools", "authorization", "headers"}`; faqat Streamable HTTP/SSE. OpenAI'dagi `require_approval`, `connector_id` qo'llanmaydi. `allowed_tools` bermasangiz server'ning barcha tool ta'riflari kontekstga qo'shiladi (token!).

## Boshqaruv va kuzatish
- `max_turns` — agentik sikl turlari (bitta turda bir nechta parallel tool bo'lishi mumkin). Tavsiya: tez qidiruv 1–2, balans 3–5, chuqur 10+. Berilmasa server global cheklovi.
- `tool_calls` — barcha urinishlar; `server_side_tool_usage` — muvaffaqiyatlilari (billing shu bo'yicha; xato chaqiruv undirilmaydi).
- Responses usage: `num_server_side_tools_used`, `server_side_tool_usage_details.{web_search_calls, x_search_calls, code_interpreter_calls, file_search_calls, mcp_calls, image_generation_calls, document_search_calls, x_posts_fetched, x_users_fetched}`.
- Tool chiqishlari default qaytarilmaydi; Responses `include`: `web_search_call.action.sources`, `code_interpreter_call.outputs`, `file_search_call.results` (MCP doim). xai_sdk: `web_search_call_output`, `x_search_call_output`, … .
- Streaming tavsiya etiladi (uzoq agentik so'rovlar).

## Citations
- `citations` — barcha ko'rilgan URL'lar ro'yxati (doim, hatto javobda ishlatilmaganlar ham).
- Inline `[[N]](url)` — Responses API'da **default yoqiq** (`include: ["no_inline_citations"]` bilan o'chiriladi); xai_sdk'da default o'chiq (`include=["inline_citations"]`). Strukturali: `output_text.annotations[]` — `type:"url_citation"`, `url`, `start_index`, `end_index` (Python slice), `title`.

## Eski "Live Search" (`search_parameters`)
Chat Completions/Responses/Batch reference'larida `search_parameters` (`mode` off/on/auto, `sources`, `from_date`, `to_date`, `max_search_results`, `return_citations`) hamon sxemada bor, lekin uning uchun hech qanday guide sahifasi yo'q va FAQ jonli ma'lumot uchun faqat Web/X Search tool'larini ko'rsatadi. Yangi kodda ishlatmang; holati ("deprecated"mi) hujjatda aniq aytilmagan.

## Sources
- https://docs.x.ai/developers/tools/overview
- https://docs.x.ai/developers/tools/web-search
- https://docs.x.ai/developers/tools/x-search
- https://docs.x.ai/developers/tools/code-execution
- https://docs.x.ai/developers/tools/collections-search
- https://docs.x.ai/developers/tools/remote-mcp
- https://docs.x.ai/developers/tools/citations
- https://docs.x.ai/developers/tools/streaming-and-sync
- https://docs.x.ai/developers/tools/tool-usage-details
- https://docs.x.ai/developers/tools/advanced-usage
- https://docs.x.ai/developers/tools/image-generation
- https://docs.x.ai/developers/files, https://docs.x.ai/developers/model-capabilities/files/chat-with-files
- https://docs.x.ai/developers/files/collections, /collections/api, /collections/metadata
- https://docs.x.ai/developers/pricing#tools-pricing
- https://docs.x.ai/developers/faq/general

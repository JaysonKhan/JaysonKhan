# Tool'lar: function calling va built-in tool'lar

> Holat: **2026-10-29**. Built-in tool'lar faqat **Responses API**da (Chat Completions — faqat function tools va maxsus search modellari).
> Holat yangilandi **2026-11-17**: `gpt-6.2-astra` / `gpt-6.2-sol` ham toollarni faqat Responses'da chaqiradi (tool ro'yxati 6.1 bilan bir xil + Multi-agent beta).
> `guides/deep-research` endi Web search sahifasiga, `guides/tools-local-shell` Shell sahifasiga yo'naltiriladi (alohida sahifa sifatida olib tashlangan; RFT sahifalari ham).
> `gpt-6-astra` / `gpt-6.1-sol` / `gpt-6.1-terra` bilan har qanday tool calling faqat Responses'da (Terra'ni Chat Completions'dan toollar bilan ko'chirsangiz — Responses'ga).

## Function calling
- Ta'rif: `{type: "function", name, description, parameters (JSON Schema), strict}`. Toollar system xabariga in'eksiya qilinadi → **input token sifatida to'lanadi** va kontekstni egallaydi.
- Javobda `output[]` ichida `function_call` itemlari (`call_id`, `name`, JSON `arguments`); natijani `{type: "function_call_output", call_id, output}` bilan qaytaring. Bir nechta chaqiriq bo'lishi mumkin deb hisoblang.
- `tool_choice`: `"auto"` (default), `"required"`, `{"type":"function","name":"..."}`, `"none"`, yoki `allowed_tools` (ro'yxatni o'zgartirmasdan cheklash — kesh uchun yaxshi).
- `parallel_tool_calls: false` → 0 yoki 1 chaqiriq.
- **Strict**: `strict: true` tavsiya. Responses'da `strict` berilmasa API sxemani strict'ga keltirishga urinadi, bo'lmasa best-effort (`strict: false` ko'rinadi); Chat Completions'da default non-strict.
- **Namespaces** — toollarni domen bo'yicha guruhlash (`crm`, `billing`).
- **Custom tools** — erkin matn input; `grammar` bilan cheklash: `lark` yoki `regex` (LLGuidance; lookaround va lazy kvantifikatorlar yo'q).
- **Async tool calling** (GPT-6): `async: true` — model tool natijasini kutmay davom etadi, natija keyin `call_id` bilan qaytariladi.
- **Programmatic Tool Calling** (GPT-5.6+): `programmatic_tool_calling` hosted tool + toolda `allowed_callers: ["programmatic"]` — model V8 sandbox'da JS dastur yozib toollaringizni chaqiradi
  (filtrlash/join/aggregatsiya). Yozuvchi/tasdiq talab qiladigan amallar uchun to'g'ridan-to'g'ri chaqiriq tavsiya.
- **Tool search** (`gpt-5.4`+): `{type: "tool_search"}` + funksiyalarda `defer_loading: true` — kerak bo'lganda yuklanadi; yuklanganlar kontekst **oxiriga** qo'shiladi (kesh saqlanadi).
  Hosted va client-executed variantlari bor; `additional_tools` input itemi bilan aniq joyga qo'shish.

## Web search (`{type: "web_search"}`)
- Narx: $10 / 1K chaqiriq + qidiruv-kontent tokenlari model narxida (preview non-reasoning: $25/1K, kontent bepul).
- `filters.allowed_domains` / `blocked_domains` — har biri ≤100 domen (sxemasiz).
- `search_context_size`: `low` | `medium` | `high`. `user_location` (deep research modellarida yo'q).
- `external_web_access: false` — offline/kesh-only rejim (default `true`).
- `return_token_budget`: `default` | `unlimited` (GPT-5+ reasoning, uzoq tadqiqot; `background: true` bilan).
- Rasm natijalari: `search_content_types: ["image","text"]`, `max_results`.
- Javobda inline sitatalar + `url_citation` annotatsiyalar; `sources` ro'yxati (citatalardan ko'p; `oai-sports/weather/finance` feedlar).
- `web_search_preview` — legacy, yangi boshqaruvlarsiz. Chat Completions'dagi `gpt-4o(-mini)-search-preview` 2026-07-23 da o'chdi; kerak bo'lsa `gpt-5-search-api` ($1.25/$10).

## File search (`{type: "file_search", vector_store_ids: [...]}`)
- Narx: $2.50 / 1K chaqiriq (faqat Responses); vector store saqlash $0.10/GB/kun, 1 GB bepul.
- `max_num_results` (natijalar soni; Retrieval API'da default 10, ≤50), `include: ["file_search_call.results"]` bilan natijalarni olish, atribut-filtrlar, `ranking_options`.
- Vector store: fayl ≤512 MB va ≤5 000 000 token; default chunk 800 token, overlap 400 (`max_chunk_size_tokens` 100–4096, overlap ≤ yarmi); `expires_after` siyosati;
  `/files` va `/file_batches` bitta store uchun 300 so'rov/daq (katta ingest — `file_batches`).

## Code Interpreter / Hosted Shell (konteynerlar)
- Konteyner: `container: {type: "auto", memory_limit: "4g", file_ids: [...]}` yoki `/v1/containers` bilan aniq yaratish. Xotira: `1g` (default), `4g`, `16g`, `64g`.
- Narx: $0.03 / $0.12 / $0.48 / $1.92 har 20 daqiqalik sessiya; 2026-06-02 dan daqiqalab, min 5 daqiqa.
- 20 daqiqa faolsizlikdan keyin konteyner o'chadi (ma'lumot yo'qoladi) — natijalarni o'zingizda saqlang. Yaratilgan fayllar `container_file_citation` annotatsiyalari bilan.
- Hosted shell: `/mnt/data` ishchi papka, TTY yo'q, tarmoq default o'chiq (`network_policy` + tashkilot allowlist'i; `domain_secrets`).
- **Skills**: bitta `SKILL.md` majburiy, zip ≤50 MB, ≤500 fayl, fayl ≤25 MB; versiyalash (`default_version`).

## Computer use
- GPT-6 Astra uchun «code execution» yondashuvi tavsiya, `computer` tool ham qo'llanadi; SDK driver modeli (brauzer/desktop).
- Skrinshotlar image input sifatida to'lanadi; izolyatsiyalangan brauzer/VM, allowlist, qadam/vaqt/narx limitlari.
- `computer-use-preview` 2026-07-23 da o'chdi.
- `gpt-6.1-terra` (2026-10-26, $1/$5) — natijasi aniq belgilangan computer-use vazifalari uchun arzonroq variant; OpenAI uni 6.1 Sol bilan bir xil vazifada
  solishtirishni va saqlangan natija hamda yakuniy hisobotni qayta ochib tekshirishni tavsiya qiladi. Skrinshotlarga `detail: "original"` (koordinata aniqligi).
- Cheklangan tanlov (barcha amallar va argumentlar oldindan ma'lum) uchun **Decisions API** (GA 2026-10-22) tezroq/arzonroq.

## MCP (`{type: "mcp", server_url | tunnel_id, allowed_tools, require_approval, authorization}`)
- Streamable HTTP yoki HTTP/SSE. Default — har chaqiriqqa tasdiq (`mcp_approval_request`); ishonchli toollar uchun `require_approval` bilan o'chirish.
- `authorization` (OAuth token) saqlanmaydi — har so'rovda qayta yuborish kerak. Secure MCP Tunnel — xususiy serverlar uchun.
- `connector_id` (Gmail, Drive, Dropbox, Calendar …) 2026-09-01 dan keyingi modellarda deprecated.

## Image generation tool
`{type: "image_generation", model: "gpt-image-2.5-flare" | "gpt-image-2.5-sunburst", quality, size, background, action: "auto"|"generate"|"edit", partial_images}` — qarang `images.md`.
Top-level `model` sifatida rasmiy ro'yxatda GPT-5.2 … GPT-6 oilasi, jumladan `gpt-6.1-sol` va `gpt-6.1-terra` (10-29).

## Sources
- https://developers.openai.com/api/docs/guides/tools
- https://developers.openai.com/api/docs/guides/function-calling
- https://developers.openai.com/api/docs/guides/tools-programmatic-tool-calling
- https://developers.openai.com/api/docs/guides/tools-tool-search
- https://developers.openai.com/api/docs/guides/tools-web-search
- https://developers.openai.com/api/docs/guides/tools-file-search
- https://developers.openai.com/api/docs/guides/retrieval
- https://developers.openai.com/api/docs/guides/tools-code-interpreter
- https://developers.openai.com/api/docs/guides/tools-shell
- https://developers.openai.com/api/docs/guides/tools-skills
- https://developers.openai.com/api/docs/guides/tools-computer-use
- https://developers.openai.com/api/docs/guides/tools-connectors-mcp
- https://developers.openai.com/api/docs/guides/tools-image-generation
- https://developers.openai.com/api/docs/models/gpt-6.1-terra
- https://developers.openai.com/api/docs/guides/model-selection (6.1 Terra: computer use)
- https://developers.openai.com/api/docs/guides/images-vision (`detail: "original"` — computer use va OCR)
- https://developers.openai.com/api/docs/pricing

# Gemini — tool'lar: Search/Maps grounding, URL context, code execution, function calling, file search

## Google Search grounding
- Tool: `{"google_search": {}}` (eski `google_search_retrieval` — faqat eski modellar uchun).
- Model o'zi query yaratadi, qidiradi, javobni manbalar bilan qaytaradi. `groundingMetadata`:
  `webSearchQueries`, `searchEntryPoint` (Search Suggestions HTML/CSS — ko'rsatish ToS bo'yicha talab),
  `groundingChunks` (uri, title), `groundingSupports` (matn segmenti `startIndex/endIndex` → chunk indekslari; inline iqtibos uchun).
- Narx (Gemini 3+): 5,000 search query/oy bepul (barcha 3+ modellar uchun umumiy), keyin **$14 / 1,000 query** —
  bitta prompt bir nechta query bersa har biri hisoblanadi; bo'sh query sanalmaydi. 2.5: 1,500 RPD bepul, keyin $35/1,000 prompt.
- Free tier'da 3.x Flash uchun "Not available" (AI Studio'da sinab ko'rish mumkin).
- **Kunlik limit** (hujjat, 2026-10-29): Gemini 3+ da Developer API paid tier'da standart **1,500 RPD / loyiha** (Pacific yarim tunida
  yangilanadi); oshirish — AI Studio rate-limit sahifasida `generate_content_search_request_paid` kvota so'rovi. Vertex'da 1M/kun.
- Search'dan olingan kontekst (matn/rasm) input token sifatida hisoblanmaydi — URL context va File Search'da topilgan tokenlar esa hisoblanadi.
- Rasm generatsiyasida ham (Nano Banana 2/2.1 — Image Search turi).

## Google Maps grounding
- Tool `googleMaps`; narx 5,000/oy bepul (Gemini 3+), keyin $14/1,000. File Search bilan birlashtirib bo'lmaydi.

## URL context
- Tool `{"url_context": {}}`; promptdagi URL'larni o'qiydi. Natija `url_context_metadata` (har URL uchun `url_retrieval_status`,
  masalan `URL_RETRIEVAL_STATUS_UNSAFE`).
- Limit: **20 URL / so'rov**, bitta URL kontenti ≤ **34 MB**; faqat ommaviy URL (localhost, private tarmoq, ngrok — yo'q),
  login/paywall kontenti yo'q. O'qilgan kontent **input token** sifatida to'lanadi.

## Code execution
- Tool `{"code_execution": {}}`; Python sandbox, maks. ishlash vaqti **30 s**; xatoda model kodni **5 martagacha** qayta yozishi mumkin.
- CSV/matn fayl kiritish, Matplotlib grafik chiqarish (inline rasm). Gemini 3: rasm ustida kod (zoom, aylantirish, sanash).
- Alohida narx yo'q — kod va natija tokenlari oddiy token narxida.

## Function calling
- `tools: [{"functionDeclarations": [{name, description, parameters | parametersJsonSchema, response | responseJsonSchema, behavior}]}]`.
- `toolConfig.functionCallingConfig.mode`:
  - `AUTO` — faqat function declaration bo'lsa default; model matn yoki chaqiruv tanlaydi.
  - `ANY` — har doim chaqiruv; `allowed_function_names` bilan cheklash.
  - `NONE` — chaqiruv taqiqlangan.
  - `VALIDATED` — built-in tool yoki structured output ham yoqilganda default; sxemaga mos chaqiruv yoki matn.
- Gemini 3 har `functionCall`ga unikal **`id`** qaytaradi — `functionResponse`da aynan shu `id` (+ `name`) bo'lsin.
- Parallel (bir turnda bir nechta) va compositional (ketma-ket) chaqiruvlar; multimodal function response; MCP serverlar (v1beta).
- **Thought signature**'lar: Gemini 3+ da function-call turnlarida qaytarish majburiy (SDK o'zi qiladi; REST'da to'liq javobni qaytaring,
  imzoli qismlarni birlashtirmang).
- Best practice: aktiv tool'lar ≤ 10–20; aniq description; enum. Automatic function calling — faqat Python SDK.
- Gotcha: tool chaqiruvidan oldin XML/JSON matn talab qilish `MALFORMED_FUNCTION_CALL` ga olib kelishi mumkin — yechim:
  eslatmalarni alohida `update()` funksiyasi chaqiruviga o'rash yoki Markdown sarlavha ishlatish.

## Built-in + custom tool kombinatsiyasi (Preview, Gemini 3+)
- `include_server_side_tool_invocations: true` + `function_declarations` + built-in tool'lar. Javobda built-in uchun
  `toolCall`/`toolResponse`, custom uchun `functionCall` qismlari aralash keladi.

## File search (boshqariladigan RAG)
- File Search store'ga yuklash (`uploadToFileSearchStore` yoki `importFile`), avtomatik chunking (`chunking_config`), embedding
  (`gemini-embedding-001` matn, `gemini-embedding-2` multimodal).
- Limit: hujjat ≤ 100 MB; loyiha store hajmi Free 1 GB / Tier1 10 GB / Tier2 100 GB / Tier3 1 TB (≈ kirish × 3); store < 20 GB tavsiya.
- Narx: indekslash embeddingi ($0.15/1M), saqlash va query embedding bepul, topilgan chunklar — input token.
- Live API'da va boshqa tool'lar (Search, URL context) bilan birga ishlamaydi.

## Computer use
- **2026-10-30 dan GA** (Interactions va generateContent). Avval 3.x Flash'larda preview tool edi; `MEDIA_RESOLUTION_ULTRA_HIGH` talab qilinadi; oddiy token narxida.
  Alohida `gemini-2.5-computer-use-preview-10-2025` 2026-07-28 da o'chirilgan.

## Multimodal function responses (2026-11-05)
- generateContent: `functionResponse` part'lari endi audio, video, Office/OpenDocument fayllarni ham qabul qiladi (avval rasm, PDF,
  matn); inline o'rniga `fileData` (Files API URI) ham mumkin; `inlineData`/`fileData`da `displayName`; video part'da `mediaProcessing`
  (`STATIC`/`AGENTIC`). Interactions: `function_result` step'larida `document`, `audio`, `video` bloklari.

## Sources
- https://aistudio.google.com/docs/changelog (2026-11-17)
- https://ai.google.dev/gemini-api/docs/tools
- https://ai.google.dev/gemini-api/docs/google-search
- https://ai.google.dev/gemini-api/docs/generate-content/google-search
- https://ai.google.dev/gemini-api/docs/maps-grounding
- https://ai.google.dev/gemini-api/docs/url-context
- https://ai.google.dev/gemini-api/docs/generate-content/url-context
- https://ai.google.dev/gemini-api/docs/code-execution
- https://ai.google.dev/gemini-api/docs/generate-content/code-execution
- https://ai.google.dev/gemini-api/docs/function-calling
- https://ai.google.dev/gemini-api/docs/generate-content/function-calling
- https://ai.google.dev/gemini-api/docs/tool-combination
- https://ai.google.dev/gemini-api/docs/file-search
- https://ai.google.dev/gemini-api/docs/generate-content/file-search
- https://ai.google.dev/gemini-api/docs/computer-use
- https://ai.google.dev/gemini-api/docs/pricing

# Files API, Citations, Search Results, Vision, Coordinates, PDF

> As of 2026-10-18. Source: platform.claude.com/docs (EN).

Six related pages: how to get bytes (images, PDFs, text) into a Messages request, what they cost, and how to get
grounded citations back.

---

## 1. Files API

**Status: GA. You don't need a beta header.** Not ZDR-eligible. GA on Claude API and Claude Platform on AWS. On
Microsoft Foundry it works only with a "Hosted on Anthropic" deployment. **Not available on Bedrock / Google Cloud**:
those platforms accept only base64 sources for images and PDFs.

### Endpoints

| Op | Method / path | SDK (Python ≥ 1.2.0) | Notes |
|---|---|---|---|
| Upload | `POST /v1/files` (multipart `file=@…`) | `client.files.upload(file=(name, fh, mime))` | Optional form field `expires_in_seconds` (3,600–7,776,000 = 1 h–90 d). The part's `Content-Type` is optional; the type is detected if omitted |
| List | `GET /v1/files` | `client.files.list()` (auto-paginates) | `limit` defaults to 20, max 1,000. Newest first. Cursor is `page` ← `next_page`. Or pass up to 100 `ids[]` (single page; IDs that don't resolve are **silently omitted**; can't combine with `page`/`limit`) |
| Metadata | `GET /v1/files/{file_id}` | `client.files.retrieve_metadata(id)` | |
| Download | `GET /v1/files/{file_id}/content` | `client.files.download(id).write_to_file(p)` | **Only** files created by skills or code execution (`downloadable: true`). Downloading a file you uploaded returns 400 |
| Delete | `DELETE /v1/files/{file_id}` | `client.files.delete(id)` | Can't be recovered |

Upload response fields: `id` (`file_…`), `type:"file"`, `filename`, `mime_type`, `size_bytes`, `created_at`,
`downloadable` (false for uploads), `expires_at` (RFC 3339 or `null`).

### Which content block references which file type

| File type | MIME | Block | Reference shape |
|---|---|---|---|
| PDF | `application/pdf` | `document` | `{"type":"document","source":{"type":"file","file_id":"file_…"}}` |
| Plain text (.txt/.csv/.md uploaded as `text/plain`) | `text/plain` | `document` | same |
| Images | `image/jpeg`, `image/png`, `image/gif`, `image/webp` | `image` | `{"type":"image","source":{"type":"file","file_id":"…"}}` |
| Datasets/other (for code execution) | varies | `container_upload` | `{"type":"container_upload","file_id":"…"}` |

- A `document` block also accepts the optional `title`, `context` and `citations: {"enabled": true}`.
- .docx/.xlsx are **not** supported in `document` blocks. Convert them to text, or to PDF if they contain images.
- If the file type doesn't match the block type (e.g. an image in a `document` block), you get a 400.

### Limits and lifecycle

| Item | Value |
|---|---|
| Max file size | **500 MB** per file (413 if exceeded) |
| Storage | **1 TB per organization** (400 if exceeded) |
| Rate limit | ~**500 requests/min** for file endpoints |
| Filename | 1–255 chars. Forbidden: `< > : " \| ? * \ /` and chars 0–31 |
| Retention | Files stay until you DELETE them or they reach `expires_at`. You can't modify or rename a file (upload a new one instead) |
| Expiry behaviour | After `expires_at`: content download → 404. A Messages request that references the file **fails before inference**. Metadata stays visible and listed for up to 30 days. DELETE removes the metadata immediately. The expiry is set once at upload and can't be changed |
| Context | A file still has to fit the model's context window. A huge text file returns 400 "exceeds context window" |

- **Scope = workspace**, not user or session. Any key in the workspace can read any file in it. **Never accept a
  `file_id` from end users.** Keep the user→file mapping on the server. Use one workspace per tenant if you need hard
  isolation (limit: 100 workspaces per org).
- Audit: with the Compliance API on, upload, download and delete are logged
  (`platform_file_uploaded` / `_content_downloaded` / `_deleted`). List and metadata calls are not logged.

### Pricing

All Files API operations (upload, download, list, metadata, delete) are **free**. File content used in a Messages
request is billed as ordinary **input tokens** (images and PDF pages use the token formulas below).

### Migrating off `files-api-2025-04-14` (optional)

Old requests that still send the beta header keep working and keep the old response shapes. Differences:

| | With `files-api-2025-04-14` | Without |
|---|---|---|
| List response | `{data, has_more, first_id, last_id}` | `{data, next_page}` |
| Cursors | `before_id` / `after_id` | `page` or `ids[]` (`before_id`/`after_id` → 400) |
| `expires_at` | not returned | always present (`null` if no expiry) |
| Upload part `Content-Type` | required | optional |

Python SDK ≥ **1.2.0**: `client.beta.files` no longer sends the header and returns the same shapes as `client.files`.
Requests that send `managed-agents-2026-04-01` still get `before_id`/`after_id` plus `has_more` on list.

---

## 2. Citations

**GA on all active models and all platforms. ZDR-eligible** (except "Covered Models").

### Enabling

- Set `"citations": {"enabled": true}` on **each** `document` block. It's **all-or-nothing per request**: either
  every document has citations enabled or none does.
- Only **text** can be cited. Image citations aren't supported, so a **scanned PDF with no extractable text can't be
  cited**.
- `title` and `context` are passed to the model but are never cited. `title` has a length limit, so put metadata in
  `context` (text or stringified JSON).

### Document types → chunking → location type

| Document `source.type` | Chunking | Citation object `type` | Location fields |
|---|---|---|---|
| `text` (`media_type:"text/plain"`, `data`) | sentence | `char_location` | `start_char_index` (0-based), `end_char_index` (exclusive) |
| PDF (`base64` / `url` / `file`) | sentence (extracted text) | `page_location` | `start_page_number` (**1-based**), `end_page_number` (exclusive) |
| `content` (array of `text` blocks) | none, your blocks are used as-is | `content_block_location` | `start_block_index` (0-based), `end_block_index` (exclusive) |
| `search_result` block (see §3) | none, block = unit | `search_result_location` | `search_result_index`, `start_block_index`, `end_block_index` |

Every citation also has `cited_text`, `document_index` (0-based across **all** document blocks in all messages) and
`document_title`.

**Response shape:** `content` is split into several `text` blocks. The blocks that make claims carry a `citations: [...]`
list. **Streaming:** each citation arrives as a `content_block_delta` with `delta.type = "citations_delta"` (one
citation per delta), and you append it to the current text block's `citations`.

### Cost

- Input tokens go up **slightly** (extra system prompt plus chunking).
- **`cited_text` doesn't count toward output tokens.** If you send it back in later turns, it doesn't count as input
  either. This makes citations cheaper than prompting Claude to quote passages.

### Compatibility and gotchas

- **Citations + structured outputs are incompatible.** If citations are enabled on any `document` or `search_result`
  block and you also pass `output_config.format` (or the deprecated `output_format`), you get a **400**.
- Works with prompt caching (put `cache_control` on the document block; the citation blocks in the response can't be
  cached), token counting and batches.
- Bedrock Converse API: you get visual PDF understanding only when citations are enabled. Without them, Converse falls
  back to text-only extraction.

---

## 3. Search result blocks (`search_result`)

Use these for RAG when you want Claude to cite your own content like it cites web results. **No beta header.**
Supported on all active models except Claude Haiku 3. Available on Claude API, Bedrock and Google Cloud.

```json
{"type": "search_result",
 "source": "kb://question-1234",          // required, any stable string or URL
 "title": "Algebra – quadratic formula",   // required
 "content": [{"type": "text", "text": "..."}],   // required, text blocks only, each non-empty
 "citations": {"enabled": true},           // optional; DEFAULT IS DISABLED
 "cache_control": {"type": "ephemeral"}}  // optional
```

- Two ways to supply them: (1) return them from **your tool** in `tool_result.content`, or (2) put them at the
  **top level** of a user message.
- The citable unit is the **whole text block**. Claude never cites a substring, so split content into small blocks if
  you want finer citations. `cited_text` is the joined text of `content[start:end]`.
- `search_result_index` counts every `search_result` block in request order, across messages and tool results.
- Rules: they're allowed **only in user messages** (including tool results). If a `tool_result` contains any
  `search_result`, **every** block in it must be a `search_result` (put extra text inside one result's `content`).
  Citations must be on for all of them or off for all (mixing → error). If the **web_search tool** is in the same
  request, citations must be enabled on every `search_result`.
- Text only: images and other media aren't allowed inside `content`.
- When nothing is found, return a plain `{"type":"text","text":"No results found."}` instead of raising an error.
- These are subject to the same structured-outputs incompatibility when citations are enabled.

---

## 4. Vision (images)

### Sources

| `source.type` | Fields | Notes |
|---|---|---|
| `base64` | `media_type`, `data` | The only option on Bedrock / Google Cloud. The bytes are resent on **every** turn of a conversation |
| `url` | `url` | Anthropic fetches the image |
| `file` | `file_id` | Upload once and reuse. Keeps multi-turn payloads small |

- Put **image(s) before the text** for the best results. With several images, label them (`Image 1:`, `Image 2:` …).
- Images from earlier turns stay visible to the model. Claude doesn't read image metadata (EXIF).
- Formats: **JPEG, PNG, GIF, WebP**. Animated images: only the first frame is used.
- Images sent inline in a request are ephemeral (not stored after the request). That's separate from Files API
  storage.

### Limits

| Limit | Value |
|---|---|
| Images per request (API) | **600**; **100** for models with a 200k context window (e.g. Haiku 4.5) |
| Images per message (claude.ai) | 20 |
| Max dimensions | **8000×8000 px** (hard rejection) |
| Many-image rule | If a request has **more than 20 image blocks** (counting resent history images and images nested in `tool_result`; on Bedrock/Vertex PDFs count too), a stricter per-image limit applies. Safe choice: keep **both sides ≤ 2000 px**, or ≤ 20 blocks. Error is `invalid_request_error` mentioning "many-image requests" |
| Max size per image | **10 MB** base64 (Claude API), **5 MB** (Bedrock / Google Cloud) |
| Request size | **32 MB** on standard endpoints (lower on partner platforms). With many images this is usually the first limit you hit, so use the Files API |

### Token cost

Each 28×28 px patch is one visual token: **`tokens = ⌈W/28⌉ × ⌈H/28⌉`**.

| Tier | Models | Max long edge | Max visual tokens |
|---|---|---|---|
| High-resolution | **Claude 4.7 and later** (incl. Sonnet 5.5, Opus 5, Opus 5.5). Automatic, no beta | 2576 px | 4784 |
| Standard | all older models (incl. **Sonnet 4.6, Haiku 4.5**) | 1568 px | 1568 |

Images above either limit are **downscaled** to the largest size that keeps the aspect ratio. In practice the
token budget is what triggers this, not the edge length. Doc examples:

| Image | Standard: resized → tokens | High-res: resized → tokens |
|---|---|---|
| 200×200 | — → 64 | — → 64 |
| 1000×1000 | — → 1296 | — → 1296 |
| 1920×1080 | 1456×819 → 1560 | — → 2691 |
| 2000×1500 | 1269×952 → 1564 | — → 3888 |
| 3840×2160 | 1456×819 → 1560 | 2576×1449 → 4784 |

- High-res can cost **about 3×** the tokens of the same image on a standard-tier model. Downsample if you don't need the
  extra detail (computer use, dense documents).
- Cost = tokens × the model's input price. Doc example: 1000×1000 on Haiku 4.5 ($1/MTok) ≈ $1.30 per 1k images. On
  Opus 5.5 ($4/MTok) it's ≈ $5.18 per 1k, and a 4K image ≈ $19.14 per 1k.
- Images that the computer-use / browser-use tools return in `tool_result` are **rejected** if oversized, not
  downscaled.
- The token-counting endpoint estimates from dimensions only. If it succeeds, the image can still fail the request limits.

### Quality guidance and limitations

- Use clear, legible, upright images. Very small images (< 200 px), rotated or low-quality ones make the model
  hallucinate more. Repeated or heavy JPEG compression hurts text reading, so check the bytes you actually send.
- If a downscale would make small text illegible, crop the image.
- Limits: it won't identify people, counting and spatial output are approximate, it can't detect AI-generated
  images, it isn't for diagnostic medical scans, and it can't generate or edit images.

---

## 5. Coordinates and bounding boxes

- Ask for **absolute pixel coordinates**, e.g. `[x1, y1, x2, y2]`. Claude does poorly with normalized 0–1000 coordinates,
  so normalize in your own code. Use structured outputs if you want JSON.
- Origin is (0,0) at the top-left; y grows downward. Coordinates are relative to the **resized** image Claude saw.
- **Resize rule:** the largest aspect-preserving size where both sides (rounded up to a multiple of 28) are ≤ the
  max edge **and** the token count is ≤ the token budget. Example: 1920×1080 on standard becomes **1456×819**, not
  1568×882. An A4 scan at 130 DPI (1075×1520) is **2145 tokens**, so on the standard tier it's resized to 924×1307,
  while on the high-res tier it isn't resized.
- Then it **pads** the bottom and right edges up to a multiple of 28 (924×1307 → 924×1316). Padding has no content.
  **Normalize by the resized size, never the padded size.**
- **Best practice:** pre-resize the image yourself with the reference `resized_size(w, h, max_edge, max_tokens)` (binary
  search; standard defaults 1568/1568, high-res 2576/4784). Then coordinates map 1:1 onto the image you sent. Don't
  pad it yourself.
- **Fail loudly:** set `"transformations": {"oversized_image": "error"}` on an `image` block. A request that would
  resize that image returns 400 with the target size, checked against every model named in the request. The default
  is `"downsize"`. This only controls the downscale: padding, orientation fixes and the hard limits (8000 px,
  many-image rule) still apply. URL/file images are checked after fetch, and those errors don't give the image's
  position. `document` blocks don't accept this field. Token counting honours it only for base64 images.
- If you can't pre-resize, recompute the resized size with the **correct tier's** limits (the wrong tier shifts every
  coordinate), divide by it, clamp, then multiply by the original size.
- **PDFs:** pages are rasterized server-side at sizes you don't control, so coordinates can't be mapped reliably.
  Rasterize the pages yourself and send them as images.
- For small targets: crop the region (and add the crop offset back), or use a high-res-tier model.

---

## 6. PDF support

**GA on all active models and platforms. ZDR-eligible** (except Covered Models).

| Requirement | Limit |
|---|---|
| Request size | **32 MB** (lower on some platforms). The limit covers the whole payload |
| Pages per request | **600**; **100** when the request's context window is **< 1M tokens** (e.g. Haiku 4.5 at 200k) |
| Format | Standard PDF, **no password or encryption** |

- Sources: `{"type":"document","source":{"type":"url","url":…}}`, `{"type":"base64","media_type":"application/pdf","data":…}`
  or `{"type":"file","file_id":…}`. Bedrock and Google Cloud accept base64 only. Azure-hosted Foundry has no Files API.
- **How it works:** every page is turned into an **image** and its **extracted text** is sent alongside, so the model
  reads text, charts, tables and figures together.
- **Cost per page = text tokens (typically 1,500–3,000/page) + image tokens** for the page at the vision rate
  (capped at ~1,568 tokens on the standard tier and ~4,784 on high-res). There's **no extra PDF fee**. Dense PDFs can
  fill the context before the page limit, so split them. Use `count_tokens` to estimate. Bedrock reference point:
  ≈1,000 tokens for 3 pages text-only vs ≈7,000 tokens with full visual mode.
- Best practices: put the PDF before the question, keep pages upright, ask using the page numbers a PDF viewer shows,
  split large PDFs, downsample embedded images in large files.
- **Caching:** put `cache_control: {"type":"ephemeral"}` on the `document` block to reuse it across questions.
  **Batches:** send many PDFs through the Message Batches API (async).
- Citations on PDFs give `page_location`. Scanned (image-only) pages can't be cited.

---

## UzExam notes

**Essay-photo OCR** (`apps/essay_checker/transcribe.py`: 1–4 photos, `MAX_SIDE=1600` thumbnail, JPEG/PNG/WebP,
`IMAGE_MAX_BYTES=6 MB`; the Claude fallback is `claude-sonnet-5-5`):

- A typical 3:4 notebook photo after our thumbnail is 1200×1600. Its cost depends on the tier:
  - **Sonnet 5.5 / Opus 5 (high-res):** not resized, **2,494 tokens/photo**. 4 photos ≈ 10k input tokens ≈ **$0.02**
    at $2/MTok (plus output).
  - **Haiku 4.5 / Sonnet 4.6 (standard):** downscaled to 952×1270, ~1,564 tokens.
  - A 1600×1600 photo costs 3,364 tokens on high-res.
  - The "≈ $0.001" in the module docstring is the primary (non-Claude) model's figure. The Claude fallback costs about
    10–20× more per essay. That's fine for a fallback, but keep `meter_call` honest.
- Our 1600 px long edge is inside the high-res limits (2576 / 4784 tokens), so Claude 4.7+ reads the photo at full
  detail with no hidden server-side resize. If handwriting is small, the high-res tier is the better reader. Don't
  route essay OCR to Haiku 4.5 / Sonnet 4.6 just to save money: those models downscale to ~1.2 MP.
- 6 MB raw is under the 10 MB base64 cap only if the base64-encoded size (raw × 4/3 ≈ 8 MB) stays below 10 MB. It does,
  but don't raise `IMAGE_MAX_BYTES` above ~7.5 MB. In practice we re-encode after the thumbnail anyway.
- The ≤ 20-image rule doesn't affect us (max 4). For speed, prefer JPEG quality ≥ 85: heavy compression hurts
  handwriting.
- Privacy (inv. 60b: we don't store images): send **base64, not the Files API**. Files persist in the workspace until
  they're deleted and the Files API isn't ZDR-eligible. Inline images are ephemeral.

**Exam question images / math formulas** (`convert_images_to_latex`, `ai_triage_reports`, vision QC in imports):

- Formula crops are small: 800×300 ≈ **319 tokens**, 600×200 ≈ 176. At Sonnet 5.5 rates that is ≈ $0.0004–0.0006
  input per image, which matches the "~$0.002/image" budget once output is included.
- Don't upscale tiny crops. Under ~200 px the error rate goes up. If an image is too small, re-crop it from the
  source scan.
- For bounding-box work (cutting figures out of exam-page scans): pre-resize with `resized_size` for the right tier,
  or set `"oversized_image": "error"`. Rasterize PDF pages ourselves, because PDF coordinates can't be mapped.
- A full A4 page at 150 DPI (1240×1754) costs **2,835 tokens** on high-res and 1,551 on standard. A 300 DPI scan
  (2480×3508) gets downscaled even on high-res (to 1623×2296 ≈ 4,756 tokens), so the extra DPI is wasted cost.

**PDF imports:** a 20-page test booklet ≈ 20 × (1.5–3k text + ≤ 4.8k image) ≈ **60–150k input tokens** on Sonnet 5.5
(≈ $0.12–0.30, or **$0.006–0.015 per re-read** with a cache hit at 0.05×). Cache the `document` block when asking
several questions about the same booklet. Use the Batches API for bulk imports.

**Citations vs our structured outputs:** our content regeneration uses `output_config.format` json_schema, so
**citations / cited `search_result` blocks can't go in the same call** (400). If we want grounded answers (mentor
RAG over our question bank), use a separate non-structured call, or `search_result` blocks with citations in mentor
chat (Sonnet 4.6, streaming → handle `citations_delta`). `cited_text` is free on output, so it's cheaper than asking
for quotes.

**Files API in general:** it's GA (drop any `files-api-2025-04-14` header) and free apart from input tokens. Useful
only for content we reuse across many calls (e.g. a reference PDF used across a regen batch). Never expose `file_id`s
to clients.

---

## Sources

- https://platform.claude.com/docs/en/build-with-claude/files
- https://platform.claude.com/docs/en/build-with-claude/citations
- https://platform.claude.com/docs/en/build-with-claude/search-results
- https://platform.claude.com/docs/en/build-with-claude/vision
- https://platform.claude.com/docs/en/build-with-claude/vision-coordinates
- https://platform.claude.com/docs/en/build-with-claude/pdf-support
- https://platform.claude.com/docs/en/about-claude/pricing (per-model input prices, used for the cost examples)
- https://platform.claude.com/docs/en/models/overview (context windows / tiers)

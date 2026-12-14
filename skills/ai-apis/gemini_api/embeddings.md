# Gemini — embeddinglar

| Model ID | Holat | Input limit | O'lcham | Narx (Standard / Batch, /1M) |
|---|---|---|---|---|
| `gemini-embedding-2` | GA 2026-04-22, multimodal (matn, rasm, video, audio, PDF bitta fazoda) | 8,192 token (barcha modallik uchun umumiy; ortig'i **jimgina kesiladi**) | 128–3072, tavsiya 768 / 1536 / 3072 (default 3072) | matn $0.20 / $0.10; rasm $0.45 ($0.00012/rasm); audio $6.50 ($0.00016/s); video $12 ($0.00079/kadr) |
| `gemini-embedding-001` | faqat matn, **shutdown 2028-05-14** | 2,048 | 128–3072 | (pricing sahifasida alohida qator yo'q) |
| `gemini-embedding-2-preview` | deprecated; **2026-11-06 dan** so'rovlar `gemini-embedding-2`ga yo'naltiriladi (bir xil sxema, narx va vektor fazosi — qayta indekslash shart emas) | | | |
| `text-embedding-004` | 2026-01-14 da o'chgan | | | |

## Parametrlar
- `embedContent` / `batchEmbedContents`; `output_dimensionality` — MRL (Matryoshka): prefiksni kesish sifatni kam yo'qotadi.
- `gemini-embedding-2` kesilgan o'lchamlarni (768, 1536) **avtomatik normallashtiradi**; 001 da o'zingiz normallang.
- `task_type` faqat `gemini-embedding-001` da: `SEMANTIC_SIMILARITY`, `CLASSIFICATION`, `CLUSTERING`, `RETRIEVAL_DOCUMENT`,
  `RETRIEVAL_QUERY`, `CODE_RETRIEVAL_QUERY`, `QUESTION_ANSWERING`, `FACT_VERIFICATION`.
- `gemini-embedding-2` da `task_type` **yo'q** — vazifani matn prefiksi sifatida yozasiz, masalan so'rov uchun
  `task: question answering | query: {matn}`, hujjat uchun `title: {sarlavha} | text: {matn}`.
- `gemini-embedding-2` bir nechta inputdan **bitta agregat** vektor qaytaradi (001 esa ro'yxatdagi har satr uchun alohida);
  ko'p alohida vektor kerak bo'lsa — alohida so'rovlar yoki Batch API (`batches.create_embeddings`).
- Batch: 50% arzon; enqueued limit Tier 1 da atigi 500k token.
- File Search (boshqariladigan RAG) ham shu modellarga tayanadi (tools-grounding.md).

## UzExam izohi
Loyiha invariant 4: semantik dedup yo'q (pg_trgm). Embedding faqat yangi qaror bilan qo'shiladi.

## Sources
- https://ai.google.dev/gemini-api/docs/embeddings
- https://ai.google.dev/api/embeddings
- https://ai.google.dev/gemini-api/docs/models/gemini-embedding-2
- https://ai.google.dev/gemini-api/docs/models/gemini-embedding-001
- https://ai.google.dev/gemini-api/docs/models/gemini-embedding-2-preview
- https://ai.google.dev/gemini-api/docs/pricing
- https://ai.google.dev/gemini-api/docs/deprecations
- https://ai.google.dev/gemini-api/docs/rate-limits

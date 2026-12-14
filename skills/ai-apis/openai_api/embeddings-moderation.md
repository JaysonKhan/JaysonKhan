# Embeddings, Moderation, Decisions, Files / Vector stores

> Holat: **2026-10-29** (Decisions API GA 10-22; embeddings/moderation/fayllar o'zgarmagan).

## Embeddings (`POST /v1/embeddings`)
| Model | Narx (1M token) | Default o'lcham | MTEB | Max input |
|---|---:|---:|---:|---:|
| `text-embedding-3-small` | $0.02 | 1536 | 62.3 % | 8 192 token |
| `text-embedding-3-large` | $0.13 | 3072 | 64.6 % | 8 192 |
| `text-embedding-ada-002` | $0.10 | 1536 | 61.0 % | 8 192 |
- `dimensions` parametri bilan vektorni qisqartirish (Matryoshka); qo'lda kesilsa qayta normallashtiring. Masofa — cosine.
- Batch API −50 % (`/v1/embeddings`, batch'da ≤50 000 input). Fast mode embeddings'da yo'q. Yangi embedding modeli e'lon qilinmagan.
- UzExam: semantik dedup yo'q (inv. 4, `text_hash` + pg_trgm) — embeddings faqat RAG/bilim bazasi uchun ahamiyatli.

## Moderation
- `omni-moderation-latest` — matn + rasm (audio emas), **bepul**; rasm ≤20 MB. Eski `text-moderation-*` — faqat matn.
- Mustaqil: `POST /v1/moderations` (`input`: satr yoki `[{type:"text"},{type:"image_url"}]`) → `flagged`, `categories`, `category_scores`, `category_applied_input_types`.
- **Inline** (2026-06-04 dan): generatsiya so'rovida `moderation: {model: "omni-moderation-latest"}` → `response.moderation.input` va `.output`
  (tool argumentlari/natijalari qamrovda; tool nomi/sxemasi emas; stream'da natija oxirida). Moderatsiya bajarilmasa maydonda xato bo'lishi mumkin — turini tekshiring.
- CSAM yuborilmasin (endpoint bunga mo'ljallanmagan).
- Batch: `/v1/moderations` qo'llanadi (`stream` taqiqlangan; rasmlarni `image_url` bilan — 200 MB fayl limiti).

## Decisions API (beta 2026-10-06 → **GA 2026-10-22**) — `POST /v1/decisions`, faqat `gpt-6-luna`
- Matn, rasm va JSON'dan **tiplangan javob**: `predicate` (shart to'g'ri bo'lish ehtimoli 0–1), `choice` (berilgan variantlardan biri + taqsimot va `confidence`),
  `score` (tartiblangan darajalar bo'yicha ehtimollik-vaznli o'rtacha); har savolga unikal `name`, javoblar `answers` massivida.
- Responses'dan ~**10× tezroq**. Bir so'rovda **1–400 savol** (beta'da 200); bir-biriga bog'liq qarorlar (avval A, natijaga qarab B) — alohida so'rovlarda.
- GA bilan qo'shilgan: rasm — inline base64 data-URL **yoki ommaviy HTTP(S) URL** (`file_id` hali yo'q); savol `instructions`ida o'z rasmi (`input_text` + `input_image`,
  umumiy dalil bilan solishtirish uchun); `input_json` content part (faqat `user` rolida, obyekt/massiv `data`da); suhbat tarixi (function/custom tool chaqiriq va
  natijalari bilan; developer/system — faqat matn; fayl/audio yo'q); prompt caching; tashkilot usage hisoboti `GET /v1/organization/usage/decisions`
  (admin kalit, `api.usage.read`; `num_model_requests` savolni emas, so'rovni sanaydi); Private Link; GPT-Live bilan native integratsiya (10-15).
- Kesh: umumiy `input` oxirida implicit breakpoint, prefiks ≥1 024 token (savollar hisobga kirmaydi); `prompt_cache_key`, explicit breakpoint va
  `prompt_cache_options.mode: "explicit"` ham bor; savol ko'rsatmalarida breakpoint yo'q. Usage: `input_tokens_details.{cached_tokens, cache_write_tokens}` (`input_tokens` ichida).
- Narx: keshsiz input **$0.10/1M**; kesh read/write — oddiy `gpt-6-luna` kesh stavkalari ($0.01 / $0.125); **output undirilmaydi**; regional +10 % va
  long-context ko'paytiruvchilari amal qiladi.
- ZDR va HIPAA qo'llanadi; data residency barcha API-regionlarda, regional processing — US va Europe (EEA + Shveytsariya). Chegara (threshold)larni o'z belgilangan misollaringizda kalibrlang.
- UzExam uchun nomzod: shikoyat-triaji/marshrutlash, kontent-sifat bayroqlari, «savol mavzuga mosmi» kabi yopiq tasniflar (hozir LLM-chat bilan qilinayotgan bo'lsa).
  Bitta savol matni/rasmi ustidagi ko'p tekshiruvni bitta so'rovga (≤400 savol) yig'ish va umumiy prefiksni keshlash — eng arzon shakl.

## Files va fayl-input
- Files API: yuklash (`purpose`: masalan `batch` — Batch kirishi, `user_data` — model kirishidagi fayllar). Batch natija fayllari 30 kundan keyin o'chadi.
- Model kirishida fayl (`input_file`: `file_id`, `file_url` yoki base64): har fayl va so'rovdagi jami **≤50 MB**; PDF'da `detail` darajalari; jadvallar augmentatsiyasi.
  GPT-5.6+ da `detail` berilmasa/`auto` bo'lsa PDF sahifalari yuqori detalda → token ko'payishi mumkin.

## Vector stores / Retrieval
- `vector_store` → `vector_store.file` (chunk + embed qilingan, `attributes` filtrlari). Qidiruv: SDK `vector_stores.search` (`query`, `max_num_results` default 10, ≤50, `filters`, `ranking_options`, query rewriting).
- Chunking: default 800 token / overlap 400; `static` strategiya: `max_chunk_size_tokens` 100–4096, overlap ≤ yarmi.
- Fayl ≤512 MB, ≤5M token. `expires_after` bilan avtomatik o'chirish. Saqlash: 1 GB bepul, keyin $0.10/GB/kun. Ingest limiti: 300 so'rov/daq har store'ga.

## Sources
- https://developers.openai.com/api/docs/guides/embeddings
- https://developers.openai.com/api/docs/models/text-embedding-3-small
- https://developers.openai.com/api/docs/models/text-embedding-3-large
- https://developers.openai.com/api/docs/guides/moderation
- https://developers.openai.com/api/docs/models/omni-moderation-latest
- https://developers.openai.com/api/docs/guides/decisions
- https://developers.openai.com/api/docs/changelog (2026-10-22 — Decisions GA)
- https://developers.openai.com/api/docs/guides/file-inputs
- https://developers.openai.com/api/docs/guides/retrieval
- https://developers.openai.com/api/docs/guides/batch
- https://developers.openai.com/api/docs/pricing

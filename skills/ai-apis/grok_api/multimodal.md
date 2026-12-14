# Grok — rasm tushunish, rasm/video generatsiya, fayllar

## Rasm tushunish (vision input)
- grok-4.7, 4.6, 4.5, 4.3, 4.20 — `text, image → text`.
- Chat Completions: `content: [{"type":"image_url","image_url":{"url":"data:image/jpeg;base64,...","detail":"high"}}, {"type":"text","text":"..."}]`; Responses: `input_image` item. URL yoki base64 data-URL.
- `detail`: `auto` (default), `low` (arzon, tez, mayda detallar yo'qolishi mumkin), `high` (qimmatroq).
- Limitlar: rasm ≤ **20 MiB**, soni cheklanmagan, faqat **jpg/jpeg, png**; rasm/matn tartibi ixtiyoriy.
- Ogohlantirish: rasm yuborilganda server-side saqlashni o'chirish (`store: false`) tavsiya etiladi, aks holda so'rov yiqilishi mumkin.
- Rasm tokenlari `prompt_tokens_details.image_tokens` da; narx input token narxida.
- UzExam uchun: insho rasmidan OCR (inv. 93) uchun mos, lekin webp/heic qabul qilinmaydi — oldindan JPEG/PNG ga o'giring.

## Rasm generatsiyasi — `POST /v1/images/generations`
| Parametr | Qiymatlar |
|---|---|
| `model` | `grok-imagine-image-2.0` (tavsiya), `grok-imagine-image` |
| `n` | 1–10 (default 1) |
| `aspect_ratio` | `auto` (default), 1:1, 16:9, 9:16, 4:3, 3:4, 3:2, 2:3, 2:1, 1:2, 19.5:9, 9:19.5, 20:9, 9:20, 21:9, 5:2 |
| `resolution` | `1k` (default), `2k` (reference'da `1.5k` ham) |
| `quality` | `low`, `medium`, `auto` (default; hozir generatsiyada low, tahrirda medium) — **serve qilingan sifat bo'yicha** undiriladi |
| `response_format` | `url` (default, vaqtinchalik `imgen.x.ai` URL) yoki `b64_json` |
| `deferred` | `true` → `request_id`; `GET /v1/images/{request_id}` (pending 202 / done / failed); faqat `url` |
| `storage_options` | `{filename, expires_after (3600–2592000 s), public_url}` → Files API'ga saqlash va doimiy public URL |

Narx: `grok-imagine-image-2.0` $0.04, `grok-imagine-image` $0.02 (narx jadvali rasm boshiga; `GET /v1/models/{id}` `pricing[]` sifat×resolution tierlarini beradi). Rate limit Tier 0: **6 RPS** (Imagine limitlari tier bilan oshmaydi — sales@x.ai).

## Rasm tahriri — `POST /v1/images/edits`
- Faqat `application/json` — **OpenAI SDK `images.edit()` ishlamaydi** (multipart). xai_sdk, Vercel AI SDK yoki to'g'ridan HTTP.
- Manba: public URL, base64 data-URI yoki `file_id`; **5 tagacha** manba rasm (multi-image), chiqish nisbati 1-rasmga ergashadi (`aspect_ratio` bilan almashtiriladi).
- Kirish rasmi ham undiriladi.
- Prompt maslahati (prompting guide): avval sub'ektni aniq nomlang; tahrirda 1–3 o'zgarishni boshida ayting, so'ng "qolganini saqla" jumlasi; uzun "avoid" ro'yxatlari ishlamaydi.

## Image generation tool (suhbat ichida)
Responses `tools: [{"type":"image_generation","action":"auto|generate|edit"}]`; natija `image_generation_call` item, `result` = base64 (prefikssiz); id prefiks `ig_` / `ie_`. O'lcham parametri yo'q — nisbatni matnda so'rang.

## Video (qisqa)
`grok-imagine-video-1.5` ($0.08/s, 1080p native, 14 reference rasm, 3 ovoz), `-1.5-lite` ($0.02/s), `grok-imagine-video` ($0.05/s, edit/extend). Asinxron: `POST /v1/videos/generations` → `request_id` → polling (`pending/done/failed`). `duration` 1–15 s (default 8), `resolution` 480p (default)/720p/1080p, audio default yoqiq (`generate_audio=false`). Natija URL'lari vaqtinchalik.

## 2026-10-29 qo'shimcha (reference sahifalari yangilangan)
- `POST /v1/images/generations` va `/edits`: `output.upload_urls` — natijani o'z omboringizga HTTP PUT (S3/GCS presigned yoki Azure SAS URL), ro'yxat uzunligi = `n`; PUT `Content-Type` = rasmning `mime_type` (odatda `image/jpeg`). Video'da `output.upload_url` (bitta, `video/mp4`).
- Reference-to-video: `grok-imagine-video-1.5` — ≤14 reference rasm, ≤3 preset ovoz (`reference_audios` → `voice_id`; o'z audio-klipi faqat hamkorlarga), `last_frame` va ≤4 `keyframes`, ≤15 s, ≤720p; `grok-imagine-video` — ≤7 rasm, ≤10 s.
- Rasm narxlari o'zgarmagan: `grok-imagine-image-2.0` $0.04, `grok-imagine-image` $0.02, `grok-imagine-image-quality` $0.05 (2026-11-02 retire).

## 2026-11-17 qo'shimcha
- `grok-imagine-image-quality` **2026-11-02 da retire qilindi**: u va `grok-imagine-image-pro` endi `grok-imagine-image-2.0` `quality:"low"` (`grok-imagine-image-2.0-low`) da; pricing/models/rate-limits jadvallaridan olib tashlangan. Migration guide: 2.0-low $0.04 / 1K, $0.06 / 2K rasm, tahrirda + $0.01 har kirish-rasm uchun. `grok-imagine-image` (1.0) tegilmagan.
- `models/grok-imagine-image-2.0` sahifasi: Batch API — us-east-1, us-west-2 da; regionlar ro'yxatida `us-saltlake-2` ham bor. Imagine/video qo'llanma sahifalarining boshqa o'zgarishlari 10-29 nusxasi saqlanmagani uchun satrma-satr solishtirilmadi.

## Files API
- `POST /v1/files` (≤512 MB chat-attachment uchun), ro'yxat (`limit` ≤100, `pagination_token`), `GET /v1/files/{id}/content`, TTL: `expires_after` / `expires_at`.
- Public URL: ≤50 MiB, 1 soat–30 kun, bitta faylga bitta faol URL, idempotent.
- Saqlash $0.025/GiB/kun; yuklab olish $0.20/GiB. ZDR'da yangi yuklash bloklanadi.

## Sources
- https://docs.x.ai/developers/model-capabilities/images/understanding
- https://docs.x.ai/developers/model-capabilities/legacy/chat-completions (image detail)
- https://docs.x.ai/developers/model-capabilities/images/generation
- https://docs.x.ai/developers/model-capabilities/images/editing
- https://docs.x.ai/developers/model-capabilities/images/multi-image-editing
- https://docs.x.ai/developers/model-capabilities/images/prompting-guide
- https://docs.x.ai/developers/model-capabilities/imagine
- https://docs.x.ai/developers/tools/image-generation
- https://docs.x.ai/developers/model-capabilities/video/overview, /video/generation, /video/image-to-video, /video/reference-to-video, /video/editing, /video/extension
- https://docs.x.ai/developers/model-capabilities/imagine/files, /files/inputs, /files/outputs
- https://docs.x.ai/developers/files/managing-files, https://docs.x.ai/developers/files/public-urls
- https://docs.x.ai/developers/rest-api-reference/inference/images, /videos, https://docs.x.ai/developers/rest-api-reference/files

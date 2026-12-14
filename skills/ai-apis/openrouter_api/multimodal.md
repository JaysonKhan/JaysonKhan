# OpenRouter — Multimodal: rasm/PDF/audio/video kirishi, TTS/STT, video-generatsiya, Files, embeddings

> Holat: 2026-10-22. Manba sahifalar shu kuni o'qildi. Jonli JSON: `/api/v1/models` (468 model) va endpoint-JSON'lar shu kuni olindi.
> Rasm **generatsiyasi** alohida faylda: [image-generation.md](image-generation.md).

## Umumiy xarita

| Modallik | Qayerda | Kontent-qism / endpoint | URL | base64 | Narx asosi |
|---|---|---|---|---|---|
| Rasm (kirish) | `/api/v1/chat/completions` | `image_url` | ha | `data:image/...;base64,` | input-token yoki rasm boshiga |
| PDF / fayl | chat | `file` (+ `file-parser` plugin) | ha | `data:application/pdf;base64,` | parse bepul / OCR pullik / native = input-token |
| Audio (kirish) | chat | `input_audio` | **yo'q** | xom base64 + `format` | input-token (davomiylik bo'yicha) |
| Audio (chiqish) | chat | `modalities:["text","audio"]` + `audio` | — | — | completion-token |
| Video (kirish) | chat / Responses | `video_url` (Responses: `input_video`) | provayderga bog'liq | `data:video/mp4;base64,` | input-token (davomiylik + o'lcham) |
| TTS | `POST /api/v1/audio/speech` | OpenAI-mos | — | — | belgi yoki soniya boshiga |
| STT | `POST /api/v1/audio/transcriptions` | JSON yoki multipart | ba'zi modellar | xom base64 | soniya yoki token |
| Video generatsiya | `POST /api/v1/videos` (asinxron) | — | — | — | SKU (soniya/generatsiya) |

Bir so'rovda bir nechta modallikni aralashtirish mumkin; nechta fayl yuborish mumkinligi provayder/modelga bog'liq.
OpenRouter so'rov kontentiga qarab mos modellarni o'zi filtrlaydi. Manba: [multimodal overview](https://openrouter.ai/docs/guides/overview/multimodal/overview).

## Rasm kirishi (vision)

- Kontent-qism: `{"type":"image_url","image_url":{"url": "<https URL | data:image/png;base64,...>", "detail": "auto"}}`.
- Formatlar: `image/png`, `image/jpeg`, `image/webp`, `image/gif` ([image-understanding](https://openrouter.ai/docs/guides/overview/multimodal/image-understanding)).
- URL — ochiq rasm uchun samaraliroq (payload kichik); base64 — lokal/yopiq fayl uchun majburiy.
- Bir nechta rasm = `content` massividagi alohida qismlar; maksimal soni provayder/modelga bog'liq.
- Tavsiya: avval matn, keyin rasm(lar). Rasm albatta birinchi bo'lishi kerak bo'lsa — system-prompt'ga qo'ying.
- `detail`: `auto | low | high | original`. `original` — OpenRouter kengaytmasi (asl o'lcham); asl-o'lcham tieri yo'q
  provayderda `high`ga tushiriladi ([chat API ref, `ChatContentImage`](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion)).
- Rasm hajmi/o'lcham limiti hujjatda yo'q ⚠️ tekshirilmagan.

### Rasm tokenlari qanday narxlanadi
- Overview FAQ: rasm «odatda rasm boshiga yoki input-token sifatida» narxlanadi.
- `/models` pricing obyektida `image` maydoni hujjatda «Cost per image input» / «Price in USD per input image» deb yozilgan
  ([models guide](https://openrouter.ai/docs/guides/overview/models), [models API ref](https://openrouter.ai/docs/api/api-reference/models/list-all-models-and-their-properties)).
- ⚠️ Ziddiyat (jonli JSON): Gemini modellarida `pricing.image` aynan `prompt` token narxiga teng
  (`google/gemini-2.5-flash-lite`: `image` = `prompt` = `0.0000001`, ya'ni $0.10/M; `gemini-2.5-flash`: $0.30/M) — ya'ni amalda
  **token** narxi, rasm boshiga emas. Rasm tokenlari javobda `usage.prompt_tokens` ichida keladi. Xulosa: `pricing.image` birligini
  modelga qarab talqin qiling; aniq summa uchun doim `usage.cost`ni o'qing.
- Rasm tokenining Gemini'dagi o'lchami (2.5: ~258/tile; 3.x: media-resolution jadvali) — [../gemini_api/multimodal.md](../gemini_api/multimodal.md).

### Cookbook: obyekt topish (Moondream)
`moondream/moondream3.1-9b-a2b` (va `moondream3-preview`) oddiy chat so'rovida ikki slash-buyruqni tushunadi: matn qismi
`/detect {"object":"screwdriver"}` bilan boshlansa — har moslik uchun bounding box (`x_min,y_min,x_max,y_max`, 0–1 nisbiy),
`/point {"object":"hammer"}` — har moslik uchun bitta nuqta (`x,y`). Javob `message.content` ichida JSON (`{"objects":[...]}` /
`{"points":[...]}`), topilmasa bo'sh massiv. Buyruq matnning eng boshida, argument `object` kalitli JSON bo'lishi shart.
Moondream EXIF-orientatsiyani e'tiborsiz qoldiradi — telefon suratini oldin to'g'rilang. Manba:
[find-objects-in-images](https://openrouter.ai/docs/cookbook/image-understanding/find-objects-in-images).

## PDF va fayl kirishi

Kontent-qism ([pdfs](https://openrouter.ai/docs/guides/overview/multimodal/pdfs); sxema `ChatContentFile` — chat API ref):

```json
{"type": "file", "file": {"filename": "doc.pdf", "file_data": "<https URL | data:application/pdf;base64,...>"}}
```
Sxemada `file.file_id` ham bor («oldin yuklangan fayl ID») — chatda `or_file_…` ishlatilishi qo'llanmada yozilmagan ⚠️ tekshirilmagan.

- PDF **har qanday modelda** ishlaydi: model faylni native qo'llasa — PDF to'g'ridan-to'g'ri modelga beriladi; aks holda OpenRouter
  faylni parse qilib, natijani modelga uzatadi.
- PDF URL barcha engine'larda ishlaydi (mistral-ocr'ga URL o'zi uzatiladi; boshqalarida OpenRouter yuklab oladi).

### `file-parser` plugin va `pdf.engine`

```json
"plugins": [{"id": "file-parser", "enabled": true, "pdf": {"engine": "native"}}]
```
`enabled:false` — pluginni shu so'rov uchun o'chiradi (default `true`). Enum: `mistral-ocr | native | cloudflare-ai` (+ eskirgan `pdf-text`).

| Engine | Nima qiladi | Narx |
|---|---|---|
| `mistral-ocr` | skan/rasmli PDF uchun OCR (Mistral OCR API) | **$2 / 1 000 sahifa**; US-regionga pin qilingan so'rov — $2.2 / 1 000 (Mistral'ning 10 % regional ustamasi) |
| `cloudflare-ai` | PDF → markdown (Cloudflare Workers AI) | **bepul** |
| `native` | faylni modelning o'ziga beradi (faqat native file-input modellarida) | modelning **input-token** narxida |
| `pdf-text` | eskirgan — avtomatik `cloudflare-ai`ga yo'naltiriladi | bepul |

- **Default (engine ko'rsatilmasa):** avval modelning native fayl-qobiliyati, u bo'lmasa — `mistral-ocr` (ya'ni default **pullik** bo'lishi mumkin).
- OCR to'lovi BYOK'da ham olinadi: OpenRouter o'z Mistral kalitini ishlatadi, sahifa-to'lovi doim OpenRouter hisobidan yechiladi.
- `mistral-ocr` PDF'dan ko'pi bilan **8 ta rasm** so'raydi va modelga ≤8 rasm uzatadi (ortig'i tashlanadi, matn to'liq qoladi);
  model rasm qabul qilmasa — rasmlar butunlay olib tashlanadi.
- Overview FAQ xulosasi: «matn ajratish bepul, OCR pullik, native — model narxida».

### Qayta parse qilmaslik (`annotations`)
- Parse qilingan PDF uchun javobda `choices[0].message.annotations[]` keladi: `{type:"file", file:{hash, name?, content:[{type:"text"}|{type:"image_url"}]}}`.
- Shu annotatsiyani keyingi so'rovda assistant-xabar bilan qaytarsangiz, OpenRouter PDF'ni qayta parse qilmaydi → vaqt va
  (ayniqsa `mistral-ocr`da) pul tejaladi.
- Barcha provayderlar yiqilsa ham, parse muvaffaqiyatli bo'lgan bo'lsa, xato tanasida `error.metadata.file_annotations` keladi
  (faqat `mistral-ocr` va `cloudflare-ai`) — retry'da qayta yuboring; muvaffaqiyat/xato yo'llaridan `file.hash` bo'yicha dedup.
- **`native` annotatsiya qaytarmaydi** — fayl modelga to'g'ridan-to'g'ri ketadi, demak qayta-ishlatish tejamkorligi yo'q.
- Diagnostika: `X-OpenRouter-Metadata: enabled` sarlavhasi bilan `openrouter_metadata` pipeline'ida `plugin`/`file-parser` bosqichi
  (masalan, sahifa soni) ko'rinadi ([router-metadata](https://openrouter.ai/docs/guides/features/router-metadata)).

## UzExam eslatmasi (OCR, AI Slides 1d)

Klient: `apps/content_import/openrouter.py` `pdf_attachment()` + `apps/slides/material.py`: user-xabar `[text, file]`,
`plugins=[{'id':'file-parser','pdf':{'engine':'native'}}]`, model `google/gemini-2.5-flash-lite`, `models=[…, google/gemini-2.5-flash]`.

- ✅ `native` = PDF Gemini'ning o'ziga ketadi, **faqat input-token** sifatida undiriladi (OCR sahifa-to'lovi YO'Q). Gemini tomonda
  PDF sahifa-rasm tokenlari va native matn qatlami qanday sanalishi — [../gemini_api/multimodal.md](../gemini_api/multimodal.md) (PDF ≤ 50 MB / ≤ 1 000 sahifa).
- ✅ Ikkala model ham native fayl qo'llaydi: jonli `/models`da `gemini-2.5-flash-lite` va `gemini-2.5-flash` `input_modalities`
  ichida `file` bor. Matn tartibi (avval matn, keyin fayl) — tavsiyaga mos.
- ⚠️ Ikkala model ham **faqat Google AI Studio** endpointlarida (flex / standard / priority) — bitta provayder. Lab'dagi provayder-429
  zaxira modelga ham tegishi mumkin (bir provayder kvotasi). Vertex/boshqa provayderga failover yo'q.
- ⚠️ Engine'ni aniq `native` deb berib, **native fayl qo'llamaydigan** modelga yuborilsa nima bo'lishi hujjatda yozilmagan (default
  zanjir «native → mistral-ocr» faqat engine ko'rsatilmaganda tasvirlangan) ⚠️ tekshirilmagan. Amaliy xavf: jk-panel'da
  `ocr_fallback_model`ni `deepseek/deepseek-v4.1-flash`ga (input: faqat `text`, `image`) o'zgartirish — bunday qilmang. `anthropic/claude-haiku-5.5`
  va `google/gemini-3.1-flash-lite`da `file` bor.
- Engine'ni aniq `native` deb berish to'g'ri: bermasa, native yo'q modelda default `mistral-ocr` ($2/1 000 sahifa) ishga tushadi.
  OCR sahifa-to'lovi javobdagi `usage.cost` ichida keladimi — hujjatda aniq yozilmagan ⚠️ (activity-eksport xulosasida alohida
  fayl-xarajat ustuni `file$` bor).
- `native` annotatsiya bermaydi — bir PDF'ni ikki marta yuborish ikki marta token to'lovi. Kerak bo'lsa matnni o'zimizda keshlang.
- Activity-eksport (10-21…10-22, 63 qator) da `file` xarajati 0 va gemini-2.5-flash-lite'ning prompt-tokenlari kichik — ya'ni eksportda
  OCR-PDF chaqiruvi ko'rinmaydi; OCR billing'i amalda o'lchanmagan ⚠️.
- PDF uchun maksimal so'rov hajmi OpenRouter hujjatida yo'q ⚠️ (Gemini tomoni ≤ 50 MB). Base64 ~33 % kattalashtiradi.

## Audio

**Kirish** ([audio](https://openrouter.ai/docs/guides/overview/multimodal/audio)): `{"type":"input_audio","input_audio":{"data":"<base64>","format":"wav"}}` —
faqat base64 (URL yo'q). Keng tarqalgan formatlar: `wav, mp3, aiff, aac, ogg, flac, m4a, pcm16, pcm24` (provayderga bog'liq).
Narx — davomiylikka qarab input-token.

**Chiqish:** `modalities:["text","audio"]` + `audio:{voice, format}` (`voice` masalan `alloy, echo, fable, onyx, nova, shimmer`;
`format` masalan `wav, mp3, flac, opus, pcm16`). **`stream:true` majburiy**; har chunk'da `delta.audio.data` (base64 bo'lak) va
`delta.audio.transcript`. Narx — completion-token.

## Video kirishi

([videos](https://openrouter.ai/docs/guides/overview/multimodal/videos))
- `{"type":"video_url","video_url":{"url":"<URL | data:video/mp4;base64,...>","processing":"agentic"}}`; formatlar `video/mp4, mpeg, mov, webm`.
- Faqat API (chatroom'da video yuklab bo'lmaydi). Messages API (`/api/v1/messages`) video qo'llamaydi; Responses'da `input_video`.
- URL qo'llovi provayderga bog'liq: Gemini AI Studio — **faqat YouTube** havolasi; Vertex — URL yo'q, base64 ishlating.
  OpenRouter URL'ni faqat uni qo'llaydigan provayderga yuboradi.
- `processing` (faqat Gemini): `agentic` — model video vaqt chizig'ida o'zi «yuradi» (uzun video), `static` — qat'iy FPS'da kadr olish
  (qisqa, past kechikish). Berilmasa — Gemini default. Agentic qadamlar shifrlangan `reasoning_details` (chat) / `reasoning` item
  (Responses) bo'lib keladi — keyingi turda qaytaring.
- Narx: davomiylik va o'lchamga qarab input-token.

## TTS — `POST /api/v1/audio/speech`

([tts](https://openrouter.ai/docs/guides/overview/multimodal/tts), [API ref](https://openrouter.ai/docs/api/api-reference/tts/create-speech))
- OpenAI Audio Speech API bilan mos (OpenAI SDK ishlaydi). Javob — **xom audio oqimi** (JSON emas); sarlavhalar `Content-Type`
  (`audio/mpeg` | `audio/pcm`) va `X-Generation-Id`. Xato bo'lsa JSON qaytadi.
- Parametrlar: `model`, `input` (matn yoki ko'p-spikerli `[{text, voice?, instructions?}]` — Gemini TTS va S1'dan boshqa Fish Audio),
  `voice` (provayderga bog'liq; default ovozi yo'q provayderda majburiy), `instructions` (OpenAI gpt-4o-mini-tts, Gemini TTS, Fish Audio),
  `response_format` `mp3 | pcm` (default `pcm`), `speed` (default 1.0; qo'llamaydigan model 400 berishi mumkin),
  `input_references` (stateless ovoz-klonlash: 1–3 `input_audio` + ixtiyoriy `text` transkript, ≤1 `image_url`),
  `provider` — **faqat** `zdr`, `data_collection` va `options`; `order/only/ignore` speech'ga qo'llanmaydi.
- Klon: inline ≤ 15 MiB media, URL ≤ 15 MiB (413); endpoint bayroqlari `supports_voice_cloning`, `supports_multiple_audio_references`, `supports_image_reference`.
- Model kashfiyoti: `GET /api/v1/models?output_modalities=speech`. Narx: ko'p modelda **belgi boshiga**; Seed Audio 1.0 kabi — **soniya boshiga**
  (`pricing.completion`da).

## STT — `POST /api/v1/audio/transcriptions`

([stt](https://openrouter.ai/docs/guides/overview/multimodal/stt), [API ref](https://openrouter.ai/docs/api/api-reference/stt/create-transcription))
- JSON: `model`, `input_audio:{data (xom base64, data-URI EMAS), format}` (ba'zi modellarda `input_audio.url`), `language` (ISO-639-1),
  `temperature` 0–1, `response_format` `json | verbose_json` (`text/srt/vtt` → 400), `timestamp_granularities` `["segment","word"]`,
  `diarize`, `keyterms` (qo'llamaydigan modelda 400; qo'shimcha to'lov bo'lishi mumkin), `provider` (`zdr`, `data_collection`, `options`).
- OpenAI-uslub `multipart/form-data` ham qabul qilinadi (≤ **25 MB**); OpenAI va Groq modellarida katta faylni base64 JSON bilan yuborish
  mumkin. Upstream timeout **60 s** — uzun yozuvni bo'ling.
- Javob: `text` + `usage:{seconds, input_tokens, output_tokens, total_tokens, cost}`; `verbose_json`da `language, duration, segments, words`.
- Narx: davomiylik (Whisper — soniya boshiga) yoki token (yangi OpenAI modellari). BYOK qo'llanadi. Modellar: `?output_modalities=transcription`.

## Video generatsiya — asinxron `POST /api/v1/videos`

([video-generation](https://openrouter.ai/docs/guides/overview/multimodal/video-generation); API ref: submit / poll / content / models)
1. `POST /api/v1/videos` → **202** `{id, polling_url, status:"pending"}`.
2. `GET /api/v1/videos/{jobId}` (tavsiya: ~30 s oralig'ida) — `status`: `pending | in_progress | completed | failed | cancelled | expired`.
3. `GET /api/v1/videos/{jobId}/content?index=0` — API-kalit bilan (`unsigned_urls`). `urls` — kalitsiz imzolangan havola, `expires_at`gacha (sir kabi saqlang).
- Parametrlar: `model, prompt, duration, resolution` (`480p…4K`), `aspect_ratio`, `size` (`WxH`), `frame_images` (image-to-video, `first_frame/last_frame`;
  ustun turadi), `input_references` (uslub), `generate_audio` (default `true`), `seed`, `callback_url` (HTTPS), `provider.options`.
  Qo'llanmagan qiymat → 400 (ruxsat etilganlar ro'yxati bilan).
- **Webhook**: `callback_url` yoki workspace-default; hodisalar `video.generation.completed|failed|cancelled|expired`;
  `X-OpenRouter-Idempotency-Key: <job_id>-<status>`; imzo `X-OpenRouter-Signature: t=…,v1=…` = HMAC-SHA256(`{t},{raw_body}`), 5 daqiqalik replay-oyna.
- **Narx**: `GET /api/v1/videos/models` → `pricing_skus` (masalan `per-video-second`, `per-video-second-1080p`, `generate`; qiymatlar satr);
  yakuniy summa poll/webhook'da `usage.cost` (USD). ZDR bilan video **yo'naltirilmaydi** (natija vaqtincha saqlanishi shart).

## Files API (beta)

([files-api](https://openrouter.ai/docs/guides/features/files-api); API ref: upload / list / metadata / delete / content)
- `POST /api/v1/files` (multipart, `file` maydoni) → `id` (`or_file_…`). ≤ **100 MiB** (oshsa 413), bo'sh fayl 400, workspace jami ≤ **10 GiB** (403).
- Tur **kontentdan** aniqlanadi: PDF, PNG/JPEG/GIF/WebP, DOCX/XLSX/PPTX, MP3/WAV/FLAC/OGG, UTF-8 matn (JSON/NDJSON/CSV/Markdown/plain).
- Alohida to'lov yo'q, workspace fayllari muddatsiz (container fayllari — oxirgi ishlatilgandan 30 kun).
- **Yuklangan faylni qayta yuklab olib bo'lmaydi** (`/content` → 400) — faqat sandbox (shell/bash tool, `file_ids`) ichida ishlatiladi.
  Server tomonda yaratilgan fayllar (`downloadable:true`) yuklab olinadi.
- `GET /files` (limit 1–1000, `cursor` yoki OpenAI-uslub `after`), `GET/DELETE /files/{id}`, `?workspace_id=`, `?provider=openai|anthropic` (BYOK kaliti bilan provayderning Files API).
- Faqat global `openrouter.ai`; `eu.`/`us.` in-region endpointlarida 403.
- UzExam uchun: OCR uchun Files API kerak emas — chatda base64 `file_data` yetarli; chat orqali `or_file_` ishlatish hujjatlanmagan.

## Embeddings va rerank (qisqa)

- `POST /api/v1/embeddings` ([qo'llanma](https://openrouter.ai/docs/api_reference/embeddings), [API ref](https://openrouter.ai/docs/api/api-reference/embeddings/submit-an-embedding-request)):
  `model, input` (satr, satrlar massivi, token-massivlar yoki `[{content:[{type:"text"}|{type:"image_url"}|audio|video|file]}]`),
  `dimensions`, `encoding_format` `float|base64`, `input_type` (masalan `search_query`), `provider` (to'liq routing: `order`,
  `allow_fallbacks`, `data_collection`…), `user`. Javob: `data[].embedding`, `usage.prompt_tokens`, `usage.cost`. Streaming yo'q.
  Modellar: `GET /api/v1/embeddings/models` yoki `?output_modalities=embeddings`.
- `POST /api/v1/rerank` ([API ref](https://openrouter.ai/docs/api/api-reference/rerank/submit-a-rerank-request)): `model` (masalan
  `cohere/rerank-v3.5`), `query`, `documents` (satr yoki `{text?, image?}`), `top_n`, `provider`. Javob: `results[]{index,
  relevance_score, document}`, `usage{search_units, total_tokens, cost}`.
- UzExam'da hozircha ishlatilmaydi (dedup — pg_trgm, inv. 4).

## Sources
- https://openrouter.ai/docs/guides/overview/multimodal/overview
- https://openrouter.ai/docs/guides/overview/multimodal/image-understanding
- https://openrouter.ai/docs/guides/overview/multimodal/pdfs
- https://openrouter.ai/docs/guides/overview/multimodal/audio
- https://openrouter.ai/docs/guides/overview/multimodal/videos
- https://openrouter.ai/docs/guides/overview/multimodal/tts
- https://openrouter.ai/docs/guides/overview/multimodal/stt
- https://openrouter.ai/docs/guides/overview/multimodal/video-generation
- https://openrouter.ai/docs/guides/features/files-api
- https://openrouter.ai/docs/guides/features/router-metadata
- https://openrouter.ai/docs/guides/overview/models
- https://openrouter.ai/docs/api_reference/embeddings
- https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion
- https://openrouter.ai/docs/api/api-reference/models/list-all-models-and-their-properties
- https://openrouter.ai/docs/api/api-reference/tts/create-speech
- https://openrouter.ai/docs/api/api-reference/stt/create-transcription
- https://openrouter.ai/docs/api/api-reference/embeddings/submit-an-embedding-request
- https://openrouter.ai/docs/api/api-reference/embeddings/list-all-embeddings-models
- https://openrouter.ai/docs/api/api-reference/rerank/submit-a-rerank-request
- https://openrouter.ai/docs/api/api-reference/files/upload-a-file
- https://openrouter.ai/docs/api/api-reference/files/list-files
- https://openrouter.ai/docs/api/api-reference/files/get-file-metadata
- https://openrouter.ai/docs/api/api-reference/files/delete-a-file
- https://openrouter.ai/docs/api/api-reference/files/download-file-content
- https://openrouter.ai/docs/api/api-reference/video-generation/submit-a-video-generation-request
- https://openrouter.ai/docs/api/api-reference/video-generation/poll-video-generation-status
- https://openrouter.ai/docs/api/api-reference/video-generation/download-generated-video-content
- https://openrouter.ai/docs/api/api-reference/video-generation/list-all-video-generation-models
- https://openrouter.ai/docs/cookbook/image-understanding/find-objects-in-images
- https://openrouter.ai/api/v1/models
- https://openrouter.ai/api/v1/models/google/gemini-2.5-flash-lite/endpoints
- https://openrouter.ai/api/v1/models/google/gemini-2.5-flash/endpoints

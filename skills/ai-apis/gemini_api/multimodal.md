# Gemini — fayllar, vision/PDF/audio/video tushunish, token hisoblash

## Fayl kiritish usullari
| Usul | Maks. hajm | Saqlanish |
|---|---|---|
| Inline (`inlineData`, base64) | so'rov ≤ 100 MB (**PDF ≤ 50 MB**). Rasm/audio sahifalarida eski "20 MB jami so'rov" chegarasi ham yozilgan — ehtiyot uchun 20 MB deb hisoblang | yo'q |
| Files API (`/upload/v1beta/files`, resumable) | 2 GB / fayl, 20 GB / loyiha | **48 soat**, keyin avtomatik o'chadi |
| GCS URI registration | 2 GB / fayl | har so'rovda o'qiladi; ro'yxat 30 kungacha |
| Tashqi HTTPS / signed URL (S3, Azure, GCS) | **15 MB / fayl** | har so'rovda yuklanadi; moderatsiyadan o'tadi |
| YouTube URL (preview, bepul) | free tier: kuniga 8 soat video | — |

## Media resolution (token ↔ sifat richagi)
`generationConfig.mediaResolution` (global) yoki part darajasida (faqat Gemini 3, eksperimental).
Gemini 3 taxminiy tokenlar:

| Qiymat | Rasm | Video (kadr) | Audio | PDF (sahifa) |
|---|---|---|---|---|
| `MEDIA_RESOLUTION_UNSPECIFIED` (default) | **1120** | 70 | 25/s | 560 |
| `LOW` | 280 | 70 | 25/s | 280 + native matn |
| `MEDIUM` | 560 | 70 | 25/s | 560 + native matn |
| `HIGH` | 1120 | 280 | 25/s | 1120 + native matn |
| `ULTRA_HIGH` (faqat per-part) | 2240 | — | — | — |

Gemini 2.5: rasm 256 (+Pan&Scan), audio 32/s. OCR/kichik matn uchun HIGH, oddiy rasm uchun LOW/MEDIUM.

## Rasm tushunish
- Formatlar: PNG, JPEG, WEBP, HEIC, HEIF. So'rovda maks. **3,600** rasm.
- Eski hisob (2.5): ≤384 px ikkala tomoni → 258 token; kattasi 768×768 tile'larga, har biri 258.
- Bounding box: `[0, 1000]` ga normallashgan koordinatalar; segmentatsiya mavjud.

## PDF / hujjat
- ≤ 50 MB yoki ≤ **1000 sahifa** (inline va Files API uchun bir xil). Sahifa katta bo'lsa kichraytiriladi, kichigi 768×768 ga kattalashtiriladi.
- PDF'ning **native matn qatlami tokenlari to'lanmaydi**; sahifa-rasm tokenlari `IMAGE` modality ostida, rasm narxida.
- Hujjat sahifasida "har sahifa 258 token" deyilgan, media-resolution jadvalida Gemini 3 uchun 560 — o'lchab tekshiring.
- Maslahat: sahifalarni to'g'ri aylantiring, xira skan bermang; bitta sahifada prompt sahifadan **keyin**.

## Audio
- Formatlar: WAV, MP3, MPEG, M4A, AIFF, AAC, OGG, FLAC, L16, ALAW, MULAW; 16 Kbps ga downsample; bitta promptda jami ≤ **9.5 soat**.
- Token: 2.5 sahifasida 32 token/s (1 daqiqa = 1,920); Gemini 3 jadvalida 25/s.
- Maxsus STT: `gemini-3.5-transcribe` (85+ til, **uz-UZ bor**, diarization, so'z vaqtlari, 1,000 gacha custom vocabulary);
  narx $2.00/1M audio in (~$0.003/min) + $12 text out; ~$0.005/min jami.

## Video
- Default "static": 1 FPS kadrlar. **Agentic video understanding** (3.8 Flash, 3.6 Flash, 3.5 Flash-Lite):
  generateContent'da video part'ga `media_processing: "AGENTIC"` (Interactions: `processing: "agentic"`) — uzun videoda
  **88% gacha kam token**, ~7% sifat; qisqa (<5 min) videoda static tezroq TTFT.
- Klip: start/end offset, custom FPS.

## Token hisoblash
- ~4 belgi = 1 token; 100 token ≈ 60–80 inglizcha so'z (o'zbek tilida ko'proq token bo'ladi).
- `models/{model}:countTokens` — faqat input; `usageMetadata`: `promptTokenCount`, `cachedContentTokenCount`,
  `candidatesTokenCount`, `thoughtsTokenCount`, `toolUsePromptTokenCount`, `totalTokenCount`, `promptTokensDetails[]` (modality bo'yicha),
  `serviceTier`.

## Office / OpenDocument fayllar (2026-11-05)
- Yangi kirish turlari: PPT (97-2003), ODP, ODS; DOC (97-2003) endi sahifa-rasm sifatida. DOC/PPT/ODP — sahifa-rasmlar; ODS — birinchi
  varaqning ma'lumoti va formulalari. DOCX, DOTX, ODT, PPTX, XLSX, XLS ishlovi o'zgarmagan.

## Sources
- https://aistudio.google.com/docs/document-processing (2026-11-17)
- https://ai.google.dev/gemini-api/docs/file-input-methods
- https://ai.google.dev/gemini-api/docs/generate-content/file-input-methods
- https://ai.google.dev/gemini-api/docs/files
- https://ai.google.dev/gemini-api/docs/generate-content/files
- https://ai.google.dev/gemini-api/docs/media-resolution
- https://ai.google.dev/gemini-api/docs/generate-content/media-resolution
- https://ai.google.dev/gemini-api/docs/image-understanding
- https://ai.google.dev/gemini-api/docs/generate-content/image-understanding
- https://ai.google.dev/gemini-api/docs/document-processing
- https://ai.google.dev/gemini-api/docs/generate-content/document-processing
- https://ai.google.dev/gemini-api/docs/audio
- https://ai.google.dev/gemini-api/docs/generate-content/audio
- https://ai.google.dev/gemini-api/docs/video-understanding
- https://ai.google.dev/gemini-api/docs/generate-content/video-understanding
- https://ai.google.dev/gemini-api/docs/transcribe
- https://ai.google.dev/gemini-api/docs/models/gemini-3.5-transcribe
- https://ai.google.dev/gemini-api/docs/tokens
- https://ai.google.dev/gemini-api/docs/generate-content/tokens
- https://ai.google.dev/api/tokens
- https://ai.google.dev/api/files

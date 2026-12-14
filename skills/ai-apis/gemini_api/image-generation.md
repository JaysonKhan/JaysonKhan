# Gemini — rasm generatsiyasi (Nano Banana), Imagen, video (Veo/Omni), musiqa (Lyria)

## Nano Banana modellari (generateContent, `responseModalities: ["IMAGE"]` yoki `["TEXT","IMAGE"]`)
| Model ID | Laqab | Holat | Narx (Standard) | Batch |
|---|---|---|---|---|
| `gemini-nano-banana-2.1` | Nano Banana 2.1 | GA 2026-10-06, **yangi loyihalar uchun tavsiya** | in $1.50; out matn/thinking $7.50, rasm $30/1M ≈ **$0.0336 (1K)**, $0.0504 (2K), $0.113 (4K) | 50%: $0.0168 (1K), $0.0252 (2K), $0.0567 (4K) |
| `gemini-3.1-flash-image` | Nano Banana 2 | **deprecated** (shutdown sanasi yo'q) → 2.1 | in $0.50; out matn/thinking $3, rasm $60/1M ≈ $0.045 (0.5K), $0.067 (1K), $0.101 (2K), $0.151 (4K) | 50%: $0.034 (1K) |
| `gemini-3.1-flash-lite-image` | Nano Banana 2 Lite | GA 2026-06-30, shutdown e'lon qilinmagan | in $0.25; out matn/thinking **$1.50**; rasm $30/1M ≈ $0.0336 (faqat 1K) | 50%: $0.0168 (1K) |
| `gemini-3-pro-image` | Nano Banana Pro | GA | in $2.00; rasm $120/1M ≈ $0.134 (1K/2K), $0.24 (4K) | $0.067 / $0.12 |
| `gemini-2.5-flash-image` | Nano Banana | shutdown **2027-03-15** → `gemini-3.1-flash-lite-image` | in $0.30; $0.039/rasm | $0.0195 |

> 2026-11-17: Nano Banana narxlari va thinking default'lari o'zgarmagan. 1K rasm narxi 2.1 va 2 Lite'da bir xil ($0.0336) — farq faqat
> kirish ($1.50 vs $0.25) va matn/thinking tokenida ($7.50 vs $1.50) hamda default thinking'da (2.1 `medium`, Lite `minimal`); Lite'da
> Search grounding yo'q va faqat 1K. Ko'p rasmli arzon ish (badge) uchun Lite — sifat A/B'dan keyin.

Free tierda rasm modellari mavjud emas. Barcha rasmlarda **SynthID** suv belgisi.

### Parametrlar
- `generationConfig.imageConfig`: `aspectRatio` (`1:1`, `3:2`, `2:3`, `3:4`, `4:3`, `4:5`, `5:4`, `9:16`, `16:9`, `21:9`;
  2.1 da `1:4`, `4:1`, `1:8`, `8:1` ham), `imageSize` (`512` — faqat 3.1 Flash Image, `1K` default, `2K`, `4K`; Lite faqat 1K).
- 14 tagacha reference rasm (modelga qarab: obyektlar 14/10/6, personajlar 4–5, uslub 3).
- Thinking o'chirilmaydi; oraliq "thought image"lar (≤ 2 ta) to'lanmaydi, thinking tokenlari esa `includeThoughts`dan qat'i nazar
  to'lanadi. Darajalar: **2.1** — `minimal` / `medium` / `high`, default **`medium`**; 3.1 Flash Image va 3.1 Flash Lite Image —
  `minimal` / `high`, default `minimal`. (3.1 Flash Image → 2.1 ko'chishda `thinkingLevel: "minimal"`ni aniq bering, aks holda
  default thinking ko'payadi va 2.1 da thinking/matn tokeni $7.50/1M — 3.1 da $3.)
- Video kirish (video → rasm: thumbnail, poster, infografika) faqat 2.1, 3.1 Flash Image va 3.1 Flash Lite Image'da; audio kirish yo'q.
  2.1 token limiti: kirish 131,072, chiqish 32,768; caching, structured output, Flex/Priority yo'q.
- Google Search grounding (+ Image Search turi 2.1 va 3.1 Flash Image'da); Lite'da Search yo'q. Search'dan olingan kontekst input
  token sifatida hisoblanmaydi; Gemini 3+ dagi 1,500 RPD/loyiha kunlik grounding limiti bu yerda ham amal qiladi. 2.1 va 3.1 Flash
  Image grounding'da odamlarning real rasmlari ishlatilmaydi.
- Ko'p rasm uchun Batch API (yuqori limit, ≤24 soat).
- Rate limit: IPM (images per minute) alohida o'lchov.
- ⚠️ 2.1 uchun 4K token soni hujjatda ziddiyatli: narx izohida 3,780 token ($0.113), o'lcham jadvalida 2,520 token. Xarajatni
  qat'iy jadvaldan emas, javobdagi `usageMetadata` (IMAGE modality) dan hisoblang.

## Imagen
- `imagen-4.0-generate-001`, `-ultra-`, `-fast-` — **2026-08-17 da o'chirilgan** → `gemini-nano-banana-2.1`.
  `imagen-3.0-generate-002` 2025-11-10 da o'chgan.

## Video
- **`gemini-omni-1.2-flash`** (GA 2026-11-05): 15 s gacha video, video-chiqish narxi −30 % ($12/1M), paid rate limit 2×;
  `gemini-omni-1.1-flash` **2026-12-03** dan avtomatik 1.2 ga yo'naltiriladi (1.2 narxida).
- `gemini-omni-1.1-flash` (GA 2026-08-27): generatsiya, tahrir, interpolyatsiya, extension; `video_config.resolution`
  `360p`/`720p` (default)/`1080p`/`4k` (upscale). Narx: in $1.50, out video $17.50/1M (matn $9) ≈ $0.10 / soniya (720p, 5,792 token/s). `gemini-omni-flash-preview` 2026-10-22 da o'chirilgan.
- Veo 3.1 (`veo-3.1-generate-preview`, `-fast-`, `-lite-`): **2026-10-22 da o'chirilgan** → `gemini-omni-1.1-flash`.
  Narx soniyasiga: Standard $0.40 (720p/1080p), $0.60 (4k); Fast $0.10–0.30; Lite $0.05–0.08.
  Veo 2/3.0 2026-06-30 da o'chgan. OpenAI-compat `/v1/videos` (Sora uslubi) ham Veo bilan birga ishlamay qoldi — Omni faqat native SDK
  (Interactions API) orqali.

## Musiqa
- `lyria-3.5` (GA 2026-09-03): to'liq qo'shiq, 44.1 kHz stereo, matn+rasm input; $0.08/qo'shiq (batch narx qatori).
- `lyria-3-clip-preview` (30 s, $0.04), `lyria-3-pro-preview` (→ lyria-3.5), `lyria-realtime-exp` (Live Music WebSocket API).

## Sources
- https://ai.google.dev/gemini-api/docs/image-generation
- https://ai.google.dev/gemini-api/docs/generate-content/image-generation
- https://ai.google.dev/gemini-api/docs/imagen
- https://ai.google.dev/gemini-api/docs/models/gemini-nano-banana-2.1
- https://ai.google.dev/gemini-api/docs/models/gemini-3.1-flash-image
- https://ai.google.dev/gemini-api/docs/models/gemini-3.1-flash-lite-image
- https://ai.google.dev/gemini-api/docs/models/gemini-3-pro-image
- https://ai.google.dev/gemini-api/docs/models/gemini-2.5-flash-image
- https://ai.google.dev/gemini-api/docs/omni
- https://ai.google.dev/gemini-api/docs/veo
- https://ai.google.dev/gemini-api/docs/video
- https://ai.google.dev/gemini-api/docs/music-generation
- https://ai.google.dev/gemini-api/docs/realtime-music-generation
- https://ai.google.dev/gemini-api/docs/pricing
- https://ai.google.dev/gemini-api/docs/deprecations

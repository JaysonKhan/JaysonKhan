# Gemini API — release notes (2026, qisqa, yangidan eskiga)

Holat: 2026-11-17 (oldingi: 2026-10-29).

| Sana | O'zgarish | UzExam'ga ta'siri |
|---|---|---|
| 2026-11-17 | (deprecations jadvali, release notes'da e'lonsiz) preview TTS'lar (`gemini-3.1-flash-tts-preview`, `gemini-2.5-flash/pro-preview-tts`) eng erta shutdown **2026-11-17 → 2026-12-18**; `gemini-3.1-flash-live-preview` — sanasiz, `gemini-2.5-flash-native-audio-preview-12-2025` — 2027-03-31 | TTS migratsiya muddati 1 oyga uzaydi |
| 2026-11-12 | **Gemini 4 Hydrogen** (`gemini-4-hydrogen`) GA: free tier'da ham; paid $1.50/$7.50 (flat), implicit cache $0.075, Batch/Flex −50 %; thinking `low`/`medium`/`high` (default)/`xhigh`; Antigravity agentining default modeli | 3.8 Flash'ning 2027 narxi bilan teng — mentor/qgen uchun 2027 nomzodi (A/B) |
| 2026-11-11 | **Gemini Decision 1** + Decisions API: binary/choice/rubric qarorlar, 0 output token, kirish $0.10/1M, Batch yo'q | Yopiq tasniflar uchun arzon nomzod |
| 2026-11-10 | **Gemini 4 Carbon** (`gemini-4-carbon`) GA: eng kuchli reasoning, Argon bilan bir xil narx (intro $2/$10 2026-11-30 gacha, keyin $4/$20), free tierda yo'q | Kerak emas (Argon yetarli) |
| 2026-11-06 | `gemini-embedding-2-preview` deprecated → `gemini-embedding-2`ga auto-route (sxema/narx/vektor fazosi bir xil) | — |
| 2026-11-05 | `gemini-omni-1.2-flash` GA (video out −30 %); `gemini-omni-1.1-flash` 2026-12-03 dan 1.2 ga auto-route; PPT/ODP/ODS (+DOC sahifa-rasm) kirishi; function response'da audio/video/Office va `fileData` | — |
| 2026-11-04 | Voice remixing (3.8 TTS): mavjud ovozdan yangi `voice_...` | — |
| 2026-11-02 | **`gemini-2.5-flash` va `gemini-2.5-pro` deprecated**: 2026-12-01 dan 2.5 Flash → `gemini-3.5-flash-lite`, 2.5 Pro → `gemini-3.8-flash` (auto-route, yangi model narxida). `gemini-2.5-flash-lite` deprecated EMAS | OpenRouter `google/gemini-2.5-flash` (DTM varaqa AI-zaxira) — 12-01 dan Google tomonida boshqa model javob berishi mumkin (OpenRouter xulqi tekshirilmagan) |
| 2026-10-30 | Computer Use tool GA (Interactions + generateContent) | — |
| 2026-10-27 | **Gemini API CLI** (`gemini-api`, beta): Interactions API ustida stateless CLI (coding-agentlar, skriptlar, CI) — generate/analyze/transcribe, rasm/TTS/musiqa/video, managed agentlar, fayllar | Prod kodga ta'siri yo'q; smoke/ops uchun qulay. Interactions default saqlaydi → prod ma'lumot bilan `--body '{"store": false}'` |
| 2026-10-26 | **generateContent saqlash default yoqildi**: 10-26 dan keyin yaratilgan paid loyihalarda `generateContent`/`streamGenerateContent`/`batchGenerateContent` `store=true` (Interactions kabi); eski loyihalar sozlamasi o'zgarmaydi; o'chirish — so'rovda `store=false` yoki AI Studio Logs → Settings | `uzexam-bc26e` 10-26 dan oldingi → default o'chiq (Settings'da tasdiqlang). Yangi loyiha ochilsa REST tanasiga top-level `"store": false`. Vertex yo'liga taalluqli emas |
| 2026-10-23 | `deep-research-pro-preview-12-2025` o'chirildi (rejadagi shutdown) | — |
| 2026-10-22 | Veo 3.1 preview'lar (`veo-3.1-generate-preview`, `-fast-`, `-lite-`) va `gemini-omni-flash-preview` o'chirildi (rejadagi) | — |
| 2026-10-13 | **Gemini 4 Argon** (`gemini-4-argon`) GA: 1M umumiy oyna, long decode, intro narx $2/$10 (2026-12-01 dan 2×), explicit cache yo'q | Mentor "max" tarif uchun nomzod; narxni baholang |
| 2026-10-08 | **`gemini-3.7-flash` deprecated** → so'rovlar `gemini-3.8-flash`ga avtomatik; `gemini-3.5-flash` → `gemini-3.6-flash`; `deep-research-pro-preview-12-2025` 10-23 da o'chadi | Mentor base/plus aslida 3.8 Flash'da ishlaydi — ID'ni yangilang |
| 2026-10-06 | **Nano Banana 2.1** (`gemini-nano-banana-2.1`) GA; `gemini-3.1-flash-image` deprecated (sana yo'q) | Rasm generatsiyasini 2.1 ga ko'chirish (1K rasm $0.0336 vs $0.067) |
| 2026-09-22 | `gemini-3.8-flash-tts`, `gemini-3.8-flash-lite-tts` GA; Voices API, voice design/replication | 3.1/2.5 TTS preview'lar 2026-11-17 da o'chadi (11-17: eng erta sana 2026-12-18 ga surilgan) |
| 2026-09-18 | Gemini 2.5 modellariga kirish faqat ilgari ishlatgan loyihalarga | Yangi kalit/loyihada 2.5 ishlamasligi mumkin |
| 2026-09-17 | Antigravity agent 09-2026 (05-2026 2026-10-05 da o'chdi) | — |
| 2026-09-15 | `gemini-3.8-live`, `-extended-thinking` GA | Ovozli rejim uchun nomzod |
| 2026-09-03 | Lyria 3.5 GA | — |
| 2026-09-02 | **`gemini-3.8-flash` GA** | content_import / mentor asosiy modeli |
| 2026-09-01 | Agentic video understanding (88% gacha kam token) | — |
| 2026-08-27 | Gemini Omni Flash GA (`gemini-omni-1.1-flash`); Veo 3.1 preview'lar 2026-10-22 da o'chadi | — |
| 2026-08-26 | Gemini 3.5 Transcribe (+ Live) GA, uz-UZ bor | STT uchun arzon variant (~$0.005/min) |
| 2026-08-17 | Imagen 4 (generate/ultra/fast) **o'chirildi** | Koddagi `imagen-4.0-*` havolalarini tekshiring |
| 2026-08-13 | `gemini-3.7-flash` GA (intro narx 2026-12-31 gacha) | — |
| 2026-07-30 | Robotics ER 2 preview | — |
| 2026-07-21 | `gemini-3.6-flash`, `gemini-3.5-flash-lite` GA; **`temperature`/`top_p`/`top_k` deprecated** (e'tiborsiz; kelajakda 400); prefilled model turn → 400 | `temperature` yuboradigan kodni tozalang |
| 2026-07-06 | Interactions API uchun developer logs | — |
| 2026-06-30 | Omni Flash preview, Nano Banana 2 Lite | — |
| 2026-06 | Interactions API GA, generateContent "legacy" (lekin qo'llanadi) | Explicit cache/Batch faqat generateContent'da |
| 2026-06-01 | Gemini 2.0 Flash/Flash-Lite o'chirildi | — |
| 2026-05 | Interactions API breaking change (`outputs` → `steps`); 3.5 Flash, 3.1 Flash-Lite GA | — |
| 2026-03-23 | Prepay/Postpay billing | Prepay $0 → barcha kalitlar 402 |

To'liq ro'yxat (2024 dan) — manba sahifada.

### Release notes'da yo'q, lekin 10-18 → 10-29 hujjatlarda ko'rilgan
- Search grounding (Gemini 3+): standart **1,500 RPD / loyiha** kunlik limit (pricing, rate-limits, google-search).
- 3.8 TTS migratsiya qo'llanmasi: unary javob WAV (RIFF), uslub → `speechMetadata`; preview TTS'lar 2026-11-17 da o'chadi (audio-live.md).
- Gemini 4 caching: multi-turn'da oldingi so'rov faqat ≥ 2,050 token qo'shilsa to'liq cache'lanadi (caching.md).
- 403 "outstanding balance" / "Payment needed" va `models.list` 200 ≠ inference (troubleshooting); cheklanmagan standart kalitlar rad
  etiladi (api-key).
- REST `responseFormat.text.mimeType` — enum `APPLICATION_JSON` (structured-output.md).
- Bu bandlarning aynan qaysi kuni qo'shilgani noma'lum (eski matn saqlanmagan; faqat sha256 o'zgargan).

### 2026-11-17 tekshiruvida o'zgarmagani tasdiqlangan
- `gemini-4-argon` intro narxi 2026-11-30 gacha, 12-01 dan $4/$20 (Batch/Flex $2/$10) — kuchda.
- `gemini-3.8-flash` / `gemini-3.6-flash` $0.75/$3.75 2026-12-31 gacha, 2027-01-01 dan $1.50/$7.50 — kuchda; shutdown e'lon qilinmagan.
- `gemini-3.7-flash` → 3.8 Flash auto-route (endpoint o'chmaydi); `gemini-3.5-flash` → 3.6 Flash.
- `gemini-3.1-flash-lite` eng erta shutdown 2027-05-07 (→ 3.5 Flash-Lite); `gemini-3.5-flash-lite` narxi va holati o'zgarmagan.
- `gemini-nano-banana-2.1` narxi o'zgarmagan (1K $0.0336, Batch $0.0168).
- Hujjat saytining o'zi `aistudio.google.com/docs` ga ko'chgan (eski `ai.google.dev/...md.txt` 301/404) — manifest URL'lari yangilandi.
- Rate limits: Tier 2 spend-limit $200/10 daq (10-29 KB'da $50 edi — qachon o'zgargani noma'lum).

## Sources
- https://aistudio.google.com/docs/changelog (2026-11-17)
- https://aistudio.google.com/docs/deprecations (2026-11-17)
- https://aistudio.google.com/docs/pricing (2026-11-17)
- https://ai.google.dev/gemini-api/docs/changelog
- https://ai.google.dev/gemini-api/docs/deprecations
- https://ai.google.dev/gemini-api/docs/billing
- https://ai.google.dev/gemini-api/docs/logs-datasets
- https://ai.google.dev/gemini-api/docs/cli

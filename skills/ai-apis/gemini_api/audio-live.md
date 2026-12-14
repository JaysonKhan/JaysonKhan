# Gemini — TTS (nutq generatsiyasi), Live API, transcribe/translate

## TTS modellari (faqat matn kiradi, faqat audio chiqadi)
| Model ID | Holat | Narx Standard (in / out audio) | Batch/Flex |
|---|---|---|---|
| `gemini-3.8-flash-tts` | GA 2026-09-22, flagman | $0.50 / **$9.00** (≈ $0.00225 / 10 s); 2027-01-01 dan 2× | $0.25 / $4.50 |
| `gemini-3.8-flash-lite-tts` | GA 2026-09-22, arzon | $0.50 / **$6.00** (≈ $0.0015 / 10 s); 2027 dan 2× | $0.25 / $3.00 |
| `gemini-3.1-flash-tts-preview` | legacy preview, **eng erta shutdown 2026-12-18** (10-29 da 11-17 edi) | $1.00 / $20.00 | $0.50 / $10 |
| `gemini-2.5-flash-preview-tts`, `gemini-2.5-pro-preview-tts` | **eng erta shutdown 2026-12-18** (10-29 da 11-17 edi) | $0.50/$10, $1/$20 | |

- Tillar: 3.8 Flash TTS ~130, Lite ~101; **Northern Uzbek** ikkalasida bor.
- Ovoz tanlash: `speechConfig.voiceConfig` — 30 ta prebuilt studio ovozi; Extended Voice Library (`GET /v1beta/voices`,
  `client.voices.list()`, 150+); **Voice design** (`POST /v1beta/voices`, `type="prompted"` → `voice_...` ID);
  **Voice replication** (`type="replicated"`, rozilik audiosi talab qilinadi; `store=False` → `voicekey_...`).
- Limitlar: stateful custom ovozlar 200 / loyiha, oxirgi ishlatilgandan 1 yil TTL; stateless voicekey 7 kun.
- Multi-speaker: `multiSpeakerVoiceConfig.speakerVoiceConfigs` — **2 tagacha** prebuilt ovoz; custom ovozlar bilan
  dialogni har turnni alohida sintez qilib yig'ing.
- Token limiti (ikkala 3.8 TTS): kirish 8,192, chiqish 16,384 token / so'rov (25 audio token/s → ≈ 10.9 daqiqa audio).

> **2026-11-17 tekshiruvi:** deprecations jadvalida uchala preview TTS'ning sanasi **2026-12-18** ga surilgan (release notes'da alohida
> e'lon yo'q; sana — «eng erta mumkin bo'lgan» o'chish). Hujjatga ko'ra 11-17 da o'chmagan (API'ga jonli so'rov bilan tekshirilmagan).
> **Voice remixing** (2026-11-04): mavjud prebuilt/designed ovozni tabiiy-til ko'rsatmasi bilan o'zgartirib yangi mustaqil `voice_...`
> yaratish — `POST /v1beta/voices` + `gemini-3.8-flash-tts`; sintez 3.8 Flash / Flash-Lite TTS bilan.

### Preview TTS'dan 3.8 TTS'ga ko'chish (2026-12-18 gacha; hujjat holati 2026-11-17)
- O'rinbosar: `gemini-3.1-flash-tts-preview` → **`gemini-3.8-flash-lite-tts`** (sxema `gemini-3.8-flash-tts` bilan bir xil, faqat model ID
  almashadi); 2.5 preview TTS → istalgan 3.8 TTS.
- **Unary javob endi WAV** (`audio/wav`, RIFF sarlavha, 24 kHz, mono, 16-bit) — eski modellar sarlavhasiz PCM (`audio/l16`) qaytarardi.
  Kod PCM'ni o'zi WAV'ga o'rasa — o'rashni olib tashlang (aks holda ikki sarlavha). Streaming default — sarlavhasiz L16.
- Boshqa format: generateContent'da `generationConfig.responseFormat.audio.mimeType` (enum `AUDIO_WAV`, `AUDIO_L16`, `AUDIO_MULAW`,
  `AUDIO_ALAW`; reference enum'ida `AUDIO_MP3`, `AUDIO_OGG_OPUS` ham bor, TTS qo'llanmasida sanalmagan — sinab ko'ring) + `sampleRate`
  (24000 / 16000 / 8000).
- Matn so'zma-so'z transkript sifatida o'qiladi: davomli uslub ("shivirlab", "sekin") va so'zlovchi — part'dagi `speechMetadata`
  (`style`, `speaker`); lahzalik tovushlar — `<laugh>`, `<sigh>`, `<breath>`, `<short pause>` kabi teglar (o'zbekcha matnda ham teglar
  inglizcha). Multi-speaker'da har turnda `speaker` majburiy. Uzun "Director's notes" o'rniga Voice design bilan `voice_...` yarating.

## Live API (WebSocket, faqat v1beta)
| Model ID | Tavsif | Narx |
|---|---|---|
| `gemini-3.8-live` | default, past kechikish, interleaved reasoning, async function calling | in: matn $0.75, audio $3.00 (≈$0.005/min), rasm/video $1.00; out: matn $4.50, audio $12 (≈$0.018/min) |
| `gemini-3.8-live-extended-thinking` | fon reasoning bilan | xuddi shu |
| `gemini-3.1-flash-live-preview` | legacy preview, shutdown e'lon qilinmagan (11-17 holati; 10-29 da 11-17 deb yozilgan edi) → `gemini-3.8-live` | |
| `gemini-2.5-flash-native-audio-preview-12-2025` | eng erta shutdown **2027-03-31** → `gemini-3.8-live` | |
| `gemini-3.5-live-translate-preview` | speech-to-speech tarjima, 70+ til | $3.50 / $21 (≈$0.0368/min) |
| `gemini-3.5-transcribe-live` | streaming STT | ≈$0.009/min |

- Xususiyatlar: 70 til (uz bor), barge-in (to'xtatish), function calling + Google Search, input/output transkripsiya,
  proactive audio, affective dialog, VAD.
- Sessiya limitlari: compression'siz audio-only **15 daqiqa**, audio+video **2 daqiqa**; ulanish umri ~**10 daqiqa** —
  `contextWindowCompression` (sliding window, `trigger_tokens`) va `sessionResumption` + `GoAway` xabari bilan uzaytiriladi.
- Brauzerdan ulanish uchun **ephemeral token**: default 1 daqiqa ichida sessiya ochish (`newSessionExpireTime`),
  30 daqiqa xabar yuborish (`expireTime`). Asosiy API kalitni klientga bermang.

## Gemini 3.5 Transcribe (unary STT, generateContent)
- `gemini-3.5-transcribe`: faqat audio kiradi, ≤ **1 soat** / so'rov (diarization yoki so'z-vaqtlari yoqilsa ≤ 30 daqiqa); 85+ til,
  avtomatik aniqlash va code-switching, `uz-UZ` bor. Batch/Flex/Priority va caching yo'q.
- Sozlama: `generationConfig.audioTranscriptionConfig` (SDK `audio_transcription_config`) — `language_codes`, `custom_vocabulary`
  (≤ 1,000 ta, eng yaxshi natija ≤ 100), `word_timestamp`, `diarization` (≤ 8 so'zlovchi, 3+ eksperimental), `mode`:
  `VERBATIM` (default, so'zma-so'z) | `SMART` (to'ldiruvchi so'zlar va takrorlarni olib tashlaydi, o'z-o'zini tuzatishni hal qiladi,
  ro'yxat/sana/raqamlarni formatlaydi).
- Mos kelmaydi (API rad etadi): `custom_vocabulary` + diarization/timestamps; `SMART` + timestamps/diarization.
- Narx: in $2.00/1M audio (≈ $0.003/min), out $12/1M matn (≈ $0.002/min) → **≈ $0.005/min**. Formatlar: WAV, MP3, AIFF, AAC, OGG,
  FLAC, MPEG, M4A, L16, Opus, ALAW, MULAW, WebM. Live varianti (`gemini-3.5-transcribe-live`): sessiya ≤ 10 daqiqa, timestamps va
  diarization yo'q, ≈ $0.009/min.

## Sources
- https://aistudio.google.com/docs/deprecations (2026-11-17)
- https://aistudio.google.com/docs/voice-remixing
- https://ai.google.dev/gemini-api/docs/speech-generation
- https://ai.google.dev/gemini-api/docs/generate-content/speech-generation
- https://ai.google.dev/gemini-api/docs/voice-design
- https://ai.google.dev/gemini-api/docs/voice-replication
- https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash-tts
- https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash-lite-tts
- https://ai.google.dev/gemini-api/docs/live-api
- https://ai.google.dev/gemini-api/docs/live-api/capabilities
- https://ai.google.dev/gemini-api/docs/live-api/session-management
- https://ai.google.dev/gemini-api/docs/live-api/ephemeral-tokens
- https://ai.google.dev/gemini-api/docs/live-api/live-transcribe
- https://ai.google.dev/gemini-api/docs/live-api/live-translate
- https://ai.google.dev/gemini-api/docs/models/gemini-3.8-live
- https://ai.google.dev/api/live
- https://ai.google.dev/api/voices
- https://ai.google.dev/gemini-api/docs/transcribe
- https://ai.google.dev/gemini-api/docs/generate-content/transcribe
- https://ai.google.dev/gemini-api/docs/models/gemini-3.5-transcribe
- https://ai.google.dev/api/generate-content
- https://ai.google.dev/gemini-api/docs/pricing
- https://ai.google.dev/gemini-api/docs/deprecations

# Grok — Voice: TTS, STT, Speech-to-Speech, custom voices (holat: 2026-10-29)

## ⚠️ Til qamrovi (UzExam uchun asosiy)
- **O'zbek tili hech bir rasmiy ro'yxatda yo'q** (TTS 20 til, S2S 20+, STT 38+; 10-29 da qayta tekshirildi). Rus (`ru`), ingliz (`en`), turk (`tr`) bor. "Boshqa tillarda ham, turli aniqlik bilan" — kafolatsiz.
- STT `format=true` (raqam/valyutani yozma ko'rinishga) faqat ar, zh, en, fr, de, ja, pt, ru, es, sv, vi da.

## Text-to-Speech — `POST /v1/tts`, streaming `wss://api.x.ai/v1/tts`
- Narx **$15 / 1M belgi**. Ovozlar: o'rnatilgan to'plam (default `eve`), har ovoz har tilda gapiradi; ro'yxat `GET /v1/tts/voices`.
- `language` majburiy: BCP-47 yoki `auto` (case-insensitive).
- `output_format`: codec `mp3` (default, 24 kHz / 128 kbps), `wav`, `pcm`, `mulaw`, `alaw`; sample rate 8000–48000; bit rate (faqat mp3).
- Inline speech tag'lar (kulgi, pichirlash, pauza), `replace` (talaffuz almashtirish ≤200 juft), belgi-darajasidagi timestamp'lar.
- 10-29 sahifadagi qo'shimcha maydonlar: `speed` 0.7–1.5 (default 1.0); `text_normalization` (default `false`; raqam/qisqartma/belgini og'zaki shaklga); `optimize_streaming_latency` 0 (default, eng yaxshi sifat) / 1 / 2 (birinchi bo'lak kichikroq); `with_timestamps` (JSON: base64 audio + har belgi vaqti, kechikish qo'shadi). `replace` qiymati IPA ham bo'lishi mumkin; kalit ≤100, qiymat ≤128 belgi, almashtirishdan keyingi matn ≤240 000 belgi (billing va 60k chegarasi yuborilgan matn bo'yicha).
- Limitlar: unary ≤ **60 000 belgi**, 15 daq timeout; WebSocket — matn cheksiz (har `text.delta` ≤60k), **50 parallel sessiya/jamoa**.
- Rate limit Tier 0: 50 RPS.

## Speech-to-Text — `POST /v1/stt` (multipart), streaming `wss://api.x.ai/v1/stt`
- Model: `grok-voice-transcribe-2.0` (default va endi ro'yxatdagi yagona model); `-1.0` 2026-10-02 da EOL → barcha so'rovlar 2.0 ga yo'naltiriladi, narx o'sha.
- Narx **$0.10/soat** REST, **$0.20/soat** streaming.
- Asosiy maydonlar: `file` (≤500 MB, oxirgi maydon bo'lishi shart) yoki `url`; `language`; `format`; `diarize`; `multichannel`/`channels`; `keyterm` (≤100 ta, har biri ≤50 belgi); `filler_words` (default o'chiq); `vad_threshold` (0–1, default 0.5; 0 = o'chiq); raw audio uchun `audio_format` (pcm/mulaw/alaw) + `sample_rate`.
- Streaming: `interim_results`, `smart_turn` (0–1 chegara; ML bilan gap tugaganini aniqlash) + `smart_turn_timeout` (1–5000 ms), `endpointing` (default 400 ms, 0–5000), `encoding` pcm/mulaw/alaw/opus. Streaming'da `vad_threshold` default **0.08** (REST'da 0.5).
- Rate limit Tier 0: 10 RPS, 100 parallel.

## Speech-to-Speech (realtime) — `wss://api.x.ai/v1/realtime?model=grok-voice-latest`
- Model: `grok-voice-3.0` (2026-10; `grok-voice-latest` unga ishora qiladi — alias ishlatgan sessiyalar avtomatik o'tdi); `grok-voice-2.0` deprecated, retire sanasi e'lon qilinmagan. API (endpoint, sessiya parametrlari, event'lar) va narx o'zgarmagan; production'da versiyali nomni pin qiling. Migratsiya maslahati: system prompt'ni ancha qisqartiring, eski modelga qo'yilgan «yamoq» ko'rsatmalarni olib tashlang.
- Sessiya (`session.update`): `reasoning.effort` `"high"` (default) | `"none"`; `audio.output.speed` 0.7–1.5; `turn_detection.idle_timeout_ms` (jimlikda agent qayta gapiradi); `resumption.enabled` + qayta ulanishda `?conversation_id=<id>` (turlar keshdan qayta o'ynaladi); `audio.input/output.transport` `json` (default, base64) | `binary`; kodeklar `audio/pcm`, `audio/pcmu`, `audio/pcma`, `audio/opus`; PCM 8000–48000 Hz; `audio.input.transcription.keyterms` ≤100 (har biri ≤50 belgi); `replace`; `response.create` da bir martalik `instructions`.
- Narx **$0.08/daq** ($4.80/soat) + $0.004 / matn-input.
- OpenAI Realtime protokoliga mos (`session.update`, `conversation.item.create`, `response.create`); migratsiya — base URL + kalit + model. `force_message` — xAI kengaytmasi.
- `audio.input.transcription.language_hint` (BCP-47) ASR'ni yo'naltiradi. Function calling, remote MCP, session resumption, SIP (Twilio/Telnyx/Plivo, `wss://.../realtime?call_id=`) bor.
- Brauzer uchun: **ephemeral token** `POST /v1/realtime/client_secrets` → WebSocket subprotocol `xai-client-secret.<token>`; API kalitni klientga bermang.
- Limit: faqat parallel sessiyalar — Tier 0: **10**, T4: 200.
- SIP: `POST /v1/realtime/calls/{id}/refer` (transfer), `/hangup`; DTMF tugmalar matn sifatida modelga, agent o'zi bosishi uchun `send_dtmf` function — faqat SIP sessiyalarida.

## Custom voices — `POST /v1/custom-voices`
Reference klip ≤ **120 s**, jamoaga ≤ **30** ovoz, `voice_id` 8 belgi; TTS va S2S'da ishlaydi.

## Maxfiylik
"Audio real vaqtda qayta ishlanadi, saqlanmaydi va o'qitishga ishlatilmaydi"; ZDR'da voice-agent tarixi saqlanmaydi. US regional endpoint voice API'larni **xizmat qilmaydi**.

## 2026-11-17
- **Audio watermark default YOQIQ** (TTS, S2S, custom voices; AudioSeal, eshitilmaydi) — `x-watermark` javob header'i; opt-out faqat Console'da va EU/EEA/Kaliforniya userlari uchun baribir qo'yiladi (`regions-and-data.md`).
- STT: `grok-voice-transcribe-2.0` «38+ til» (ro'yxatda o'zbek **yo'q**), fayl ≤ 500 MB, `keyterm` ≤ 100 ta. Narxlar o'zgarmagan.

## Sources
- https://docs.x.ai/developers/model-capabilities/audio/voice
- https://docs.x.ai/developers/model-capabilities/audio/text-to-speech
- https://docs.x.ai/developers/model-capabilities/audio/speech-to-text
- https://docs.x.ai/developers/model-capabilities/audio/speech-to-speech
- https://docs.x.ai/developers/model-capabilities/audio/speech-to-speech/sip
- https://docs.x.ai/developers/model-capabilities/audio/speech-to-speech/prompting-guide
- https://docs.x.ai/developers/model-capabilities/audio/custom-voices
- https://docs.x.ai/developers/model-capabilities/audio/ephemeral-tokens
- https://docs.x.ai/developers/rest-api-reference/inference/voice
- https://docs.x.ai/developers/rate-limits
- https://docs.x.ai/developers/release-notes
- https://docs.x.ai/developers/advanced-api-usage/watermarking

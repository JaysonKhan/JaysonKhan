# Ovoz: GPT-Live, Realtime API, transkripsiya, TTS

> Holat: **2026-10-18**. Yangi suhbatdosh-ovoz ilovasi uchun OpenAI tavsiyasi — **GPT-Live**; Realtime — o'z sessiya/tool modeli kerak bo'lganda;
> fayl transkripsiyasi — `gpt-transcribe`. Eski TTS va whisper oilasi deprecated.

## Arxitektura tanlovi
| Ehtiyoj | API | Model |
|---|---|---|
| Full-duplex suhbat + backend agent («delegation») | GPT-Live, `POST /v1/live/sessions` | `gpt-live-1` |
| Speech-to-speech agent, o'z tool/session modeli | Realtime, `/v1/realtime` (WebRTC: `/v1/realtime/calls`) | `gpt-realtime-2.1`, `gpt-realtime-2.1-mini` |
| Mavjud matn-agentga ovoz | chained: STT → matn-agent → TTS | `gpt-transcribe` + LLM + (TTS) |
| Yozilgan audio → matn | `/v1/audio/transcriptions` | `gpt-transcribe` |
| Jonli transkripsiya | Realtime transcription session | `gpt-live-transcribe` |
| Jonli tarjima | `/v1/realtime/translations` | `gpt-realtime-translate` |

Ulanish: brauzer/mobil — WebRTC (tavsiya), server — WebSocket, telefon — SIP. Brauzerga server **ephemeral client secret** beradi (`/v1/realtime/client_secrets`).
Realtime Beta interfeysi (`OpenAI-Beta: realtime=v1`) 2026-05-12 da o'chdi — GA: `session.type`, `session.audio.output`, `response.output_text.delta` kabi yangi hodisa nomlari.
VAD: `server_vad` yoki `semantic_vad`. Xavfsizlik identifikatori — `OpenAI-Safety-Identifier` header.

## Narxlar
- `gpt-live-1`: **$0.05/daqiqa**, soniyalab (yaxlitlanmaydi); faol sessiya vaqti (jimlik ham) hisoblanadi; WebRTC sessiya yaratishda 15 s oldindan undiriladi (keyin hisobga o'tadi).
  Backend model/toollar alohida. 2026-10-16: prompt-to-voice (matndan maxsus ovoz yaratish bepul), 9 yangi tabiiy ovoz.
- `gpt-realtime-2.1` / `-2`: audio in $32 / cached $0.40 / out $64; text $4 / $0.40 / $24; image in $5.
- `gpt-realtime-2.1-mini`: audio $10 / $0.30 / $20; text $0.60 / $0.06 / $2.40; 128K kontekst, 32K max output.
- Transkripsiya: `gpt-transcribe` $0.0045/daq; `gpt-live-transcribe` va `gpt-realtime-whisper` $0.017/daq; `gpt-realtime-translate` $0.034/daq;
  `gpt-4o-transcribe` $0.006, `gpt-4o-mini-transcribe` $0.003, `whisper-1` $0.006 (uchalasi deprecated).
- TTS: `gpt-4o-mini-tts` text in $0.60 + audio out $12/1M; `tts-1` $15 / 1M belgi, `tts-1-hd` $30 / 1M belgi.

## Transkripsiya (`gpt-transcribe`)
- Fayl ≤25 MB; `mp3`, `mp4`, `mpeg`, `mpga`, `m4a`, `wav`, `webm`. Natija + aniqlangan tillar (`languages`, ishonchsiz bo'lsa `[]`).
- Kontekst: `prompt`, `keywords` (har biri bitta qator), `languages` (ko'p tilli; **eski yagona `language` bilan birga yubormang** — butun so'rov rad etiladi).
- Diarizatsiya kerak bo'lsa — `gpt-4o-transcribe-diarize` (`diarized_json`, >30 s uchun `chunking_strategy: "auto"`, ≤4 ma'lum so'zlovchi namunasi 2–10 s) — u ham deprecated.
- `/v1/audio/translations` (`whisper-1`, inglizchaga) — 2027-02-26 da o'chadi → `v1/realtime/translations`.

## TTS (`/v1/audio/speech`)
- 13 ichki ovoz (`tts-1`/`-hd` da 9 ta: alloy, ash, coral, echo, fable, onyx, nova, sage, shimmer). Formatlar: `mp3` (default), `opus`, `aac`, `flac`, `wav`, `pcm`; tez oqim uchun `wav`/`pcm`.
- Foydalanuvchiga ovoz AI ekanini oshkor qilish talab qilinadi.
- ⚠️ `tts-1`, `tts-1-hd`, `gpt-4o-mini-tts-2025-03-20`, `gpt-4o-mini-tts-2025-12-15` — **2027-01-06 da o'chadi**; rasmiy almashtirish — `gpt-realtime-2.1-mini` (Realtime orqali).

## UzExam eslatmasi
`apps/content_import/ai_bench.py` / `bench_prices.py` va `apps/assistant` STT/TTS provayderlarida `tts-1`, `tts-1-hd`, `gpt-4o-mini-tts`, `whisper-1`,
`gpt-4o(-mini)-transcribe` ID'lari bor. Rejalashtiring: STT → `gpt-transcribe` (arzonroq ham: $0.0045 vs $0.006), TTS → Realtime mini yoki boshqa provayder.

## Sources
- https://developers.openai.com/api/docs/guides/audio
- https://developers.openai.com/api/docs/guides/live
- https://developers.openai.com/api/docs/guides/voice-latency-cost
- https://developers.openai.com/api/docs/guides/realtime
- https://developers.openai.com/api/docs/guides/realtime-conversations
- https://developers.openai.com/api/docs/guides/realtime-vad
- https://developers.openai.com/api/docs/guides/voice-webrtc
- https://developers.openai.com/api/docs/guides/transcription
- https://developers.openai.com/api/docs/guides/speech-to-text
- https://developers.openai.com/api/docs/guides/text-to-speech
- https://developers.openai.com/api/docs/models/gpt-live-1
- https://developers.openai.com/api/docs/models/gpt-realtime-2.1-mini
- https://developers.openai.com/api/docs/models/gpt-transcribe
- https://developers.openai.com/api/docs/deprecations
- https://developers.openai.com/api/docs/pricing

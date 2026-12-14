# ElevenLabs STT — Scribe (2026-11-17)

Endpoint: `POST /v1/speech-to-text` (multipart). Biz: `assistant/providers_voice.py:ElevenLabsSTTProvider`
(`model_id=scribe_v2`, ixtiyoriy `language_code`, fayl).

## Scribe v3 (2026-11-09) — v2 vorisi

- Xuddi shu API; `model_id: scribe_v3`. «Mavjud parametrlar o'zgarishsiz ishlaydi», v2 mavjud qoladi.
- FLEURS, 102 til: WER 16.94 % → 12.38 % (27 % kam xato), «har tilda yaxshilangan». ⚠️ ElevenLabs WER'ni klip bo'yicha
  hisoblab til bo'yicha o'rtalaydi — boshqa manbalardagi korpus-WER bilan solishtirib bo'lmaydi.
- Yangi parametrlar: `numbers_format` (`digits` | `words`), `secondary_language_codes` (aralash tilli audio — masalan
  o'zbek + rus).
- v2 imkoniyatlari saqlangan: 90+ til, diarizatsiya (≤32), so'z/belgi vaqt-belgilari, audio-hodisa teglari, keyterm
  (≤1 000), entity detection, transcript editing, `no_verbatim`, webhook.
- Narx: $0.20/soat (v2 bilan bir xil).

## Scribe v2 (prod'dagi modelimiz)

- O'zbek (`uzb`) aniqlik darajasi: **Good (>10 % … ≤20 % WER)** — rasmiy til-jadvali.
- Narx 11-17: $0.20/soat (10-29 da $0.22).

## Parametrlar (bizga tegishlisi)

| Parametr | Izoh |
|---|---|
| `model_id` | majburiy |
| `file` | ≥100 ms audio, < 5 GB; yoki `source_url` (`cloud_storage_url` deprecated) |
| `language_code` | ISO-639-1/3; bo'sh — til avtomatik aniqlanadi (biz shunga tayanamiz) |
| `secondary_language_codes` | faqat v3 |
| `numbers_format` | faqat v3 |
| `tag_audio_events`, `diarize`, `num_speakers`, `timestamps_granularity` | ixtiyoriy |
| `no_verbatim` | to'ldiruvchi so'zlarsiz; v2, v2_medical, v3 |
| `temperature`, `seed` | determinizm kafolatlanmaydi |
| `keyterms`, `transcript_edit`, `detect_speaker_roles`, entity opsiyalari | QO'SHIMCHA HAQ |
| `file_format: pcm_s16le_16` | 16 kHz mono PCM — latency pastroq |
| query `enable_logging=false` | zero retention, faqat Enterprise |

Javob: `text`, `language_code`, `language_probability`, `words[]`, `transcription_id`; davomiylik —
`audio_duration_secs` (biz narxni shundan hisoblaymiz — `voice_pricing.record_stt_price`).

## Realtime

`scribe_v3_live` (WS `wss://api.elevenlabs.io/v1/speech-to-text/realtime`, `commit_strategy=turn_prediction`,
ko'p tilli rejim, keyterm kutubxonasi ≤10 000) va `scribe_v2_realtime` (~150 ms) — $0.22/soat. Biz ishlatmaymiz.

## Bizga tavsiya

`scribe_v3` ga o'tish bir qatorli o'zgarish va narxi bir xil, lekin o'zbek uchun o'z o'lchovimiz yo'q: AI Bench'da
(katalogda bor) bir xil o'zbek/rus audio'larda v2 bilan ko'r-taqqos → keyin `_DEFAULT_STT_MODEL` va
`voice_pricing.STT_USD_PER_HOUR` (narx qatori allaqachon bor).

## Realtime STT: til aniqlash (as of 2026-11-25; hujjat + LiveBridge'dagi jonli o'lchov)

`wss://api.elevenlabs.io/v1/speech-to-text/realtime` (`scribe_v2_realtime`, `scribe_v3_live`):

- `include_language_detection=true` → `partial_transcript` va `committed_transcript_with_timestamps` ga `language_code`
  qo'shiladi. Hujjatda bu xabar `committed_transcript` dan KEYIN keladi deyilgan; amalda (`scribe_v3_live`, manual
  commit) u birinchi keldi va `text` ni ham olib keladi — ikkala tartibga tayyor bo'lish kerak.
- **`language_code` majburan berilsa, qaytgan `language_code` — aniqlangan til emas, berilgan tilning o'zi**
  (o'lchandi: `language_code=uz` bilan inglizcha va ruscha nutq ham `uz` deb qaytdi; matn esa o'sha tilda to'g'ri
  yozildi — Scribe tarjima qilmaydi). Ya'ni majburiy til bilan til-filtr qurib bo'lmaydi.
- `language_code` berilmasa — avtomatik aniqlash, 3 namunada to'g'ri (en/ru/uz).
- `secondary_languages` (takrorlanadigan parametr) aniqlashni sanab o'tilgan tillar bilan cheklaydi; lekin
  `language_code=uz&secondary_languages=en&secondary_languages=ru` da o'zbekcha nutq `ru` deb aniqlandi (1 namuna) —
  ishonchsiz.
- `multilang_mode=true` (gap ichida til almashish) — faqat `scribe_v3_live`; qisqa iboralarda xato ko'payadi.
- So'z darajasida til maydoni yo'q (`TranscriptionWord`: `text`, `start`, `end`, `type`, `speaker_id`, `logprob`).

Xulosa (LiveBridge): tilni STT'dan emas, tarjima modelidan so'rash ishonchliroq chiqdi.

**Eleven v4 tillari × realtime STT (jonli tekshirildi, 2026-11-25, `scribe_v3_live`, har kod bilan sessiya ochib):**
Eleven v4 hujjatidagi 91 til kodidan (`language_code`: ISO 639-1, yo'q bo'lsa 639-3 — `ast`, `yue`, `ceb`, `fil`, `kam`,
`ckb`) 88 tasi STT'da o'sha kod bilan qabul qilinadi. Istisnolar: `ff` (Fula) va `ln` (Lingala) `invalid_request`
beradi, lekin 639-3 kodi (`ful`, `lin`) qabul qilinadi; `kam` (Kamba) STT'da umuman yo'q. Demak ikkala yo'nalishda
ishlaydigan to'plam — 90 til (LiveBridge `packages/protocol/src/languages.ts`).

## Sources
- https://elevenlabs.io/docs/overview/capabilities/speech-to-text
- https://elevenlabs.io/docs/api-reference/speech-to-text/convert
- https://elevenlabs.io/docs/overview/models
- https://elevenlabs.io/docs/api-reference/speech-to-text/v-1-speech-to-text-realtime
- https://elevenlabs.io/docs/eleven-api/guides/how-to/speech-to-text/realtime/event-reference
- https://elevenlabs.io/docs/eleven-api/guides/how-to/speech-to-text/realtime/language-options

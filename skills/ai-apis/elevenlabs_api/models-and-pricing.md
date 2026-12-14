# ElevenLabs — modellar va narxlar (2026-11-17)

Manba: https://elevenlabs.io/docs/overview/models · https://elevenlabs.io/pricing/api

## TTS modellari

| Model ID | Nima | Tillar | Belgi-limiti | Latency (median, server) | $ / 1K belgi |
|---|---|---|---|---|---|
| `eleven_v4` | joriy flagman, eng ifodali; ko'p-so'zlovchili dialog | 90+ (uz bor) | 10 000 | e'lon qilinmagan (sifat uchun) | 0.08 |
| `eleven_v4_turbo` | v4 ning realtime varianti, audio-teglar | 90+ (uz bor) | — (jadvalda yo'q) | ~100 ms | 0.04 |
| `eleven_v3` | oldingi avlod, ifodali | 70+ (uz bor) | 5 000 | e'lon qilinmagan | 0.08 |
| `eleven_v3_conversational` | oldingi avlod realtime | 70+ (uz bor) | — | ~165 ms | 0.04 |
| `eleven_multilingual_v2` | barqaror, uzun matnda eng tekis | 29 (uz YO'Q) | 10 000 | e'lon qilinmagan | 0.08 |
| `eleven_flash_v2_5` | eng tez/arzon | 32 (uz YO'Q) | 40 000 | ~100 ms | 0.04 |
| `eleven_flash_v2` | faqat ingliz | en | 30 000 | ~135 ms | 0.04 |

- Latency raqamlari — WebSocket oqimi, «iliq» ovoz, tarmoqsiz; oxirgi yangilanish 2026-10-29
  (`/docs/eleven-api/concepts/latency-methodology`). Foydalanuvchi sezadigan TTFA bundan katta.
- v4 oilasi til-ro'yxati v3 dan farqi: qo'shilgan — Amharic, Fula, Kamba, Lao, Luganda, Shona, Sorani Kurdish, Wolof,
  Zulu; v3 da bor, v4 ro'yxatida yo'q — Chichewa, Irish, Yoruba. O'zbek, rus, qozoq, qirg'iz, tojik, ingliz — ikkalasida.
- `language_code` — ISO 639-1 (uz, ru, en); qo'llanmagan kod e'tiborsiz qoldiriladi; multilingual_v2 da ishlamaydi.
- Flash v2.5 raqamlarni default normalizatsiya qilmaydi (`apply_text_normalization: "on"` kerak) — bizga taalluqli emas.

## STT modellari

| Model ID | Nima | $ / soat |
|---|---|---|
| `scribe_v3` | yozilgan audio, eng aniq (11-09); `numbers_format`, `secondary_language_codes` | 0.20 |
| `scribe_v2` | oldingi avlod, mavjud qoladi | 0.20 (10-29 da 0.22 edi) |
| `scribe_v2_medical` | klinik audio | 0.20 |
| `scribe_v3_live` | realtime, turn prediction | 0.22 |
| `scribe_v2_realtime` | realtime (~150 ms) | 0.22 |

Qo'shimcha: keyterm prompting +$0.05/soat (realtime +$0.08), transcript editing +$0.07/soat (realtime +$0.12),
`detect_speaker_roles` +10 %. Biz bularni yubormaymiz.

## Boshqa (biz ishlatmaymiz)

`eleven_realtime_v1_mini` / `_max` (to'liq ovozli agent, $0.08/daq; OpenAI-Realtime-mos API), `eleven_text_to_sound_v3`,
`music_v2_5`, `eleven_ttv_v3` (voice design), `eleven_multilingual_sts_v2` (voice changer; yo'li endi `/v1/voice-changer/`).

## Deprecated

| Model | O'rniga | Sana |
|---|---|---|
| `eleven_turbo_v2_5`, `eleven_turbo_v2` | `eleven_flash_v2_5`, `eleven_flash_v2` (funksional teng, flash tezroq) | o'chish sanasi yo'q |
| `scribe_v1` | `scribe_v2` | yo'q |
| `music_v1` | `music_v2_5` | **2027-01-31** o'chadi |
| `eleven_text_to_sound_v2` | `eleven_text_to_sound_v3` | **2027-03-01** o'chadi |

`eleven_v3` / `eleven_v3_conversational` deprecated EMAS — «previous generation», mavjud.

## Concurrency (bir vaqtdagi so'rovlar)

| Tarif | Multilingual v2 | Flash | STT | Realtime STT |
|---|---|---|---|---|
| Free | 2 | 4 | 8 | 6 |
| Starter | 3 | 6 | 12 | 9 |
| Creator | 5 | 10 | 20 | 15 |
| Pro | 10 | 20 | 40 | 30 |
| Scale / Business | 15 | 30 | 60 | 45 |

Limitdan oshgan so'rov navbatga tushadi (odatda ~50 ms). Javob sarlavhalari: `current-concurrent-requests`,
`maximum-concurrent-requests`. Jadvalda v4/v3 ustuni yo'q (qaysi ustunga kirishi yozilmagan).

## Billing va xatolar

- **Pay As You Go** (self-serve tariflar, bepul ham): oldindan to'ldirish, min $5; kredit 12 oyda kuyadi; obuna krediti
  tugagach ishlatiladi; Auto Top Up (default $20, chegara $10) yiqilsa xizmat TO'XTAYDI — balans zaxirasi kerak.
  Yangi self-serve mijozlarda eski «usage based billing» (overage) o'rnini bosadi; Enterprise va legacy tariflar overage'da.
- Kredit tugasa (PAYG/overage yo'q): so'rovlar `402 payment_required` — bizda ovoz jim o'chadi (TTS best-effort),
  shuning uchun `check_elevenlabs_quota` (qoldiq < 20 % → alert) muhim.
- Xato tanasi: `type`, `code`, `message`, `request_id`, `param`. Turlar: `validation_error`/`invalid_request` 400,
  `authentication_error` 401, `payment_required` 402, `authorization_error` 403, `not_found` 404, `conflict` 409,
  `rate_limit_error` 429 (`code`: `rate_limit_exceeded` → eksponensial backoff; `concurrent_limit_exceeded` → joriy
  so'rovlar tugashini kutish), `internal_error` 500, `service_unavailable` 503.

## Bizning kod bilan moslik

- `assistant/voice_pricing.py` `TTS_USD_PER_1K` / `STT_USD_PER_HOUR` — shu jadvalga mos (11-17).
- Mentor MXM stavkasi shundan hisoblanadi (`mentor/pricing.py:voice_rates`) — v3 → v4 da foydalanuvchi narxi o'zgarmaydi.
- Narx — ro'yxat-narxi bahosi (hisob-faktura emas): obuna-chegirma, soliq va Voice Library ovoz-ustamasi kirmaydi.

## Sources
- https://elevenlabs.io/docs/overview/models
- https://elevenlabs.io/pricing/api
- https://elevenlabs.io/docs/eleven-api/concepts/latency-methodology
- https://elevenlabs.io/docs/overview/administration/billing
- https://elevenlabs.io/docs/overview/administration/pay-as-you-go
- https://elevenlabs.io/docs/eleven-api/resources/errors

# DeepSeek — ilova-imkoniyatlari: safety, sarlavha, user-metadata, TTS, ASR

> Holat: 2026-11-17. 2026-11-13 da «DeepSeek App imkoniyatlari API'da» e'lon qilingan (Change Log + news261113). Web tool'lar — `search-fetch.md`, fayl parsing / OCR — `vision-and-files.md`, narxlar — `models-and-pricing.md`.
> Hammasi **faqat `deepseek-flash`** bilan; Messages (`/anthropic/v1/messages`), Responses (`/responses`) va Chat Completions (`/chat/completions`) da (`latest_reminder` bundan mustasno — pastda).

## Model content safety — `safety_check`

- `{"safety_check": {"level": "high"}}` — kirish (user, `tool_result` va h.k.) va chiqishni asosiy xavf-nazoratidan o'tkazadi. `low` = default tekshiruvlar (parametrsiz bilan bir xil); boshqa qiymat → 400.
- Ommaga xizmat ko'rsatadigan ilova uchun hujjat buni **yoqishni talab qiladi**; kontent-moderatsiya, model ro'yxatdan o'tkazish va AI-yorliq majburiyatlari baribir dasturchida.
- Tool'siz `high`da `tool_choice` faqat `auto`/`none` (aks holda 400).
- Rad etilganda: kirish o'tmasa 400 `Content Exists Risk`; chiqish o'tmasa javob refusal bilan tugaydi — Messages `stop_reason: "refusal"`, Responses `status: incomplete` + `content_filter`, Chat `finish_reason: "content_filter"`, `content: ""`. Model tugagandan keyin ham servis to'liq chiqishni tekshiradi (ulanish ochiq turadi) — stream qilingan matnni klient o'chirib, o'z rad-matnini ko'rsatishi kerak. Sabab aytilmaydi. Rasm o'tmasa qaysi rasm bloklangani yoziladi.
- **Narx:** tekshiruv tokenlari output narxida, `usage.*_tokens_details.safety_tokens` da alohida (Chat: `completion_tokens_details.safety_tokens`). Rad etilishdan oldingi tokenlar undiriladi; 400 bo'lgan inputning tokenlari cache-hit narxida.
- Web tool e'lon qilingan so'rov `safety_check`siz ham refusal bilan tugashi mumkin.

## Suhbat sarlavhasi — `title`

- `{"title": {"enabled": true}}` — javob bilan birga qisqa sarlavha (Chat: `message.title` / oxirgi chunk `delta.title`; Messages: top-level yoki `message_delta.delta.title`; Responses: top-level / yakuniy event). Javobdan keyin ≤ 5 s kutadi. Faqat suhbatning birinchi so'rovida yoqing; refusal/xatoda bo'lmasligi mumkin. **Bepul.**

## User metadata marker — `latest_reminder` roli

- `{"role": "latest_reminder", "content": "<YYYY-MM-DD>,<hafta kuni>,<joy>,<App|Web>,<til nomi o'z tilida>"}` — tegishli user xabaridan bevosita oldin. Messages va Chat Completions'da; **Responses qabul qilmaydi**. Har turga o'zinikini qo'yish mumkin; tarixda qaytarmaslik kesh-hitni kamaytiradi. Format xatosi 400, content satr bo'lmasa 422.
- Til ro'yxati uzun (Afrikaans … ) — o'zbekcha nom ro'yxatda **topilmadi** (11-17 tekshiruvi).

## Text to Speech — `POST /v1/tools/tts`, streaming `wss://api.deepseek.com/v1/tools/tts`

- Ovozlar: `stella` (ayol, default), `tide` (erkak). Format `wav` (default) / `pcm` (24 kHz mono 16-bit); WS'da `pcm` yoki konteynersiz `opus`. `filter_markdown` default true. Til avtomatik.
- Tillar: zh, yue, en, ja, ko, ms, ar, id, th, vi — **o'zbek yo'q**.
- So'rovda ≤ 10 000 belgi (Xitoy belgisi = 2), tana ≤ 64 KiB, audio ≤ 30 daq; tezlik nazorati yo'q. Hisobda bir vaqtda ≤ 50 so'rov.
- Narx: $0.45 / 10 000 belgi, vaqtinchalik −50 % → $0.225 (tugash sanasi yo'q).

## Speech to Text — `POST /v1/tools/asr` (multipart `file`)

- 16-bit PCM WAV yoki Ogg Opus, ≤ 8 MiB, ≤ 120 s, streaming yo'q; stereo'da faqat chap kanal. Javob: `text`, `duration_ms`.
- Tillar (21): zh, yue, en, ja, ko, de, fr, es, pt, it, ru, ar, hi, id, vi, th, tr, ms, fil, pl, hu — **o'zbek yo'q**.
- Narx: $0.116 / soat, vaqtinchalik −50 % → $0.058; soniyagacha. Bir vaqtda ≤ 50.

## UzExam uchun

- Mentor/AI Lab'da `deepseek-flash` hozirgi yo'li (Chat Completions, tool'siz) o'zgarishsiz ishlaydi — yangi parametrlar ixtiyoriy.
- TTS/ASR o'zbek tilini qo'llamaydi → mentor ovozi uchun nomzod emas.
- Hujjat «ommaga xizmat ko'rsatsangiz `safety_check`ni yoqing» deydi — mentor foydalanuvchilarga ochiq, shuning uchun bu talab bizga ham tegishli o'qilishi mumkin (egasi qarori). Yoqilsa output narxiga safety-tokenlar qo'shiladi — `meter_call` output tokenlarida ko'rinadi (`completion_tokens` ichida).

## Sources
- https://api-docs.deepseek.com/news/news261113
- https://api-docs.deepseek.com/updates
- https://api-docs.deepseek.com/guides/build_a_chatbot
- https://api-docs.deepseek.com/guides/safety
- https://api-docs.deepseek.com/guides/conversation_title
- https://api-docs.deepseek.com/guides/latest_reminder
- https://api-docs.deepseek.com/guides/tts
- https://api-docs.deepseek.com/guides/asr
- https://api-docs.deepseek.com/api/tts
- https://api-docs.deepseek.com/api/asr
- https://api-docs.deepseek.com/api/create-message
- https://api-docs.deepseek.com/api/create-chat-completion

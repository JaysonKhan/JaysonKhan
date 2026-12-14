# ElevenLabs API — UzExam ichki bilim bazasi

> **Holat: 2026-11-17** (birinchi yig'ish; 27 sahifa to'g'ridan-to'g'ri o'qilgan — `manifest.json`).
> Manba: https://elevenlabs.io/docs (indeks: `/docs/llms.txt` — bo'lim-indekslar ro'yxati; har sahifaning toza
> Markdown'i: URL + `.md`) va https://elevenlabs.io/pricing/api.
> Matnlar o'z so'zlarimiz bilan qisqartirilgan; model-id, parametr va raqamlar manbadagidek.

## Fayllar

| Fayl | Mavzu |
|---|---|
| [models-and-pricing.md](models-and-pricing.md) | Barcha model-id'lar, tillar (o'zbek qayerda bor), belgi-limitlari, narxlar, deprecation, concurrency |
| [text-to-speech.md](text-to-speech.md) | Eleven v4 / v4 Turbo: nima o'zgardi, ovoz-sozlamalari, audio-teglar, endpointlar, latency, v3 → v4 ko'chish |
| [speech-to-text.md](speech-to-text.md) | Scribe v3 / v2: parametrlar, o'zbek WER darajasi, ko'chish, qo'shimcha haq olinadigan opsiyalar |
| [changelog.md](changelog.md) | 2026-10-05 → 11-16 haftalik changelog'dan bizga tegishlisi |
| `manifest.json` | O'qilgan har sahifa: url, title, topic_file, fetched_at, sha256 |

## UzExam uchun eng muhim

1. **Mentor ovozi v4 oilasida (2026-11-17 dan, `mentor/0045`):** sync/bot — `eleven_v4`, jonli oqim —
   `eleven_v4_turbo`. Narx v3 juftligi bilan bir xil: **$0.08 / $0.04 per 1K belgi**. O'zbek (uz) v4 va v3 oilalarining
   rasmiy til-ro'yxatida; `multilingual_v2` (29 til) va `flash_v2_5` (32 til) da YO'Q.
2. **v4 da faqat ikki ovoz-sozlamasi: Stability va Similarity** (+ `clone_strength` faqat v4'ga o'qitilgan PVC uchun).
   **Style va Speed yo'q, SSML yo'q.** Bizda `MentorSettings.tts_speed = 1.2` (prod) v3 davridan qolgan — kod uni v4
   so'roviga yubormaydi (`assistant/providers_voice.py:voice_settings_for`). Jonli sinov 2026-11-18: API v4 uchun
   `speed`ni xatosiz qabul qiladi, lekin E'TIBORSIZ qoldiradi (audio uzunligi `speed`siz bilan bir xil) — v4 da tezlik 1.0.
3. **Stability v4 da butun 0–1 oraliq** (v3 faqat 0.0 / 0.5 / 1.0 qabul qilardi) — emotsiya-case'lardagi `0.0`
   override'lar ishlayveradi.
4. **Audio-teglar** (`[whispers]`, `[laughs]`, `[excited]` …) v3 va v4 da bir xil sintaksis; v4 ularga aniqroq
   ergashadi, lekin teg ba'zan ovoz EFFEKTI deb o'qilishi mumkin — teg ovoz sifatini aniq tasvirlasin.
5. **Ovoz v4 da boshqacha eshitilishi mumkin**: klon manba-ovozga ancha sodiq (aksent, balandlik, yozuv nuqsonlari ham),
   va boshqa tilda gapirganda manba aksenti KO'CHMAYDI (native accent handling — ataylab). Voice Design ovozlari v4 da
   v3 dagidan zaifroq chiqishi mumkin. → Almashtirgach egasi quloq bilan tekshiradi; orqaga — jk-panel maydoni.
6. **Endpoint:** v4 ning ikkala varianti ham `POST /v1/text-to-speech/{voice_id}/stream` da ishlaydi — jonli sinov
   2026-11-18 (prod kalit, 73 belgili o'zbek jumla + teg): `eleven_v4_turbo` `pcm_16000` birinchi bayt **0,21–0,27 s**
   (iliq; sovuq birinchi chaqiruv 1,47 s), jami 0,76 s; `eleven_v3_conversational` 0,66 s / 1,07 s; `eleven_v4`
   mp3 va `opus_48000_64` birinchi bayt ~0,8 s, jami ~1,9 s. Hujjat turbo'ni faqat «Text to Dialogue WebSocket» bilan
   tilga oladi — HTTP `/stream` ham ishlaydi. TTS WebSocket (`stream-input`) v3/v4 ni QABUL QILMAYDI.
7. **Narx 11-17 (`/pricing/api`):** TTS o'zgarmagan (10-29 dagidek). **Scribe v2 $0.22 → $0.20/soat**, yangi
   **Scribe v3 ham $0.20/soat**; realtime (v3 Live, v2 Realtime) $0.22. Keyterm +$0.05/soat, transcript-editing
   +$0.07/soat (biz ishlatmaymiz). `assistant/voice_pricing.py` ✅ 11-17.
8. **Scribe v3** (11-09): FLEURS'da v2 dan 27 % kam so'z-xato (102 til, «har tilda yaxshilangan»), API va parametrlar
   bir xil — `model_id` almashadi xolos. Bizda hali `scribe_v2`: o'zbek uchun o'z o'lchovimiz yo'q → AI Bench'da
   ko'r-taqqosdan keyin (`providers_voice._DEFAULT_STT_MODEL`). O'zbek Scribe v2 da «Good» (WER >10 % … ≤20 %).
9. **Minimal undirish** (10-26): bir kreditdan arzon TTS/STT so'rovi 1 kredit undiriladi — juda qisqa bo'laklarni
   ko'paytirmaslik (bizning birinchi-bo'lakni ikkiga bo'lish mantiqiga ta'siri arzimas).
10. **Deprecated:** `eleven_turbo_v2(_5)` → flash; `scribe_v1` → v2; `music_v1` (2027-01-31 o'chadi),
    `eleven_text_to_sound_v2` (2027-03-01). Biz ularning hech birini prod'da ishlatmaymiz.

## Yangilash

`python3 tools/sync_docs.py elevenlabs_api` — manifest + `overview/`, `changelog/`, TTS va STT referens indekslari.
Haftalik changelog yangi yozuvi «added» bo'lib chiqadi → o'qib `changelog.md`ga qo'shiladi.

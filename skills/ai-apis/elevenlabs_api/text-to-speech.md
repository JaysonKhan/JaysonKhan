# ElevenLabs TTS — Eleven v4 va chaqiruv qoidalari (2026-11-17)

## Eleven v4 nima o'zgartirdi (v3 ga nisbatan)

- Yangi avlodning birinchi modeli; ElevenLabs uni «deyarli har holatda v3 dan yaxshi» deb, o'tishni tavsiya qiladi,
  lekin o'z ovoz va kontent bilan sinashni so'raydi. Model chiqqandan keyin ham o'qitilmoqda — xulqi vaqt o'tib
  siljishi mumkin, davriy qayta sinov tavsiya etiladi.
- **Klon aniqligi**: IVC va PVC manba-ovozning tembri, ritmi, aksenti, balandligi — va yozuv nuqsonlarini ham
  (shovqin, plozivlar, EQ) — sodiqroq takrorlaydi. Shu sababli v4 dagi ovoz v3 dagidan sezilarli farq qilishi mumkin.
- **Native accent handling**: ovoz o'z tilida gapirsa aksent saqlanadi; BOSHQA tilda gapirsa manba aksenti ko'chmaydi —
  maqsad tilda ravon nutq. Hozircha o'chirib bo'lmaydi (toggle — tadqiqot bosqichida, muddat yo'q).
- **Voice Design** ovozlari v4 bilan ishlaydi, lekin oldingi modellardagidek ifodali chiqmasligi mumkin.
- PVC'ni v4 ga o'qitish: My Voices → ovoz ustida → Eleven v4 yonidagi «+» (11-02 dan hamma workspace'da).

## Variantlar

| | `eleven_v4` | `eleven_v4_turbo` |
|---|---|---|
| Maqsad | kontent, audiokitob, personaj ovozi — sifat | realtime: agent, suhbat |
| Latency | e'lon qilinmagan | median ~100 ms (server, WebSocket, iliq ovoz) |
| Narx | $0.08 / 1K | $0.04 / 1K |
| Belgi-limiti | 10 000 | hujjatda yo'q |
| Dialog-WS ovozlari | ≤ 10 | faqat 1 |

## Ovoz-sozlamalari (`voice_settings`)

v4 ning ikkala varianti faqat **Stability** va **Similarity** dan foydalanadi:

- `stability` — past: ifodali, o'zgaruvchan; yuqori: bir tekis. v4 da butun 0–1 (v3: faqat 0.0 / 0.5 / 1.0).
- `similarity_boost` — manba-ovozga yaqinlik; yuqori qiymat tabiiylikni kamaytirishi mumkin.
- `clone_strength` (0–1, 10-26) — faqat v4'ga o'qitilgan PVC; tavsiya 0, muammo bo'lsa 0.5. So'rovda berilmasa
  ovozning saqlangan qiymati ishlatiladi (11-02).
- **`style` va `speed` v4 da yo'q; SSML (`<break>`) v3/v4 da qo'llanmaydi.** Pauza — ellips (`...`), tinish belgisi,
  matn tuzilishi va teglar bilan. API sxemasi (`VoiceSettingsResponseModel`) umumiy — `speed`/`style` maydoni bor,
  lekin v4 uchun ta'siri hujjatda aytilmagan; jonli sinov 2026-11-18: `speed` 200 qaytaradi va e'tiborsiz qoladi.
  Bizning kod v4 ga ularni yubormaydi.
- `speed` oralig'i (v2/v3 modellar): 0.7–1.2, default 1.0.

## Audio-teglar

- Sintaksis: kvadrat qavsdagi qisqa inglizcha ko'rsatma, ta'sir boshlanadigan joyga; ovozda o'qilmaydi.
  v3 va v4 da bir xil teglar; `eleven_v4_turbo` ham qo'llaydi.
- Ovozga oid: `[laughs]`, `[laughs harder]`, `[starts laughing]`, `[wheezing]`, `[whispers]`, `[sighs]`, `[exhales]`,
  `[sarcastic]`, `[curious]`, `[excited]`, `[crying]`, `[snorts]`, `[mischievously]`.
- Effekt: `[applause]`, `[gunshot]`, `[explosion]`, `[swallows]`, `[gulps]`. Eksperimental: `[strong X accent]`, `[sings]`.
- v4 teglarga v3 dan ishonchliroq ergashadi (ovoz o'sha uslubda o'qitilmagan bo'lsa ham), lekin mukammal emas.
  v4 ham nutq uslubini, ham ovoz EFFEKTINI generatsiya qilgani uchun teg noto'g'ri talqin qilinishi mumkin →
  tegni ovoz sifati sifatida aniq yozish (`[low, gravelly voice]`).
- Bir nechta tegni birlashtirish mumkin; KATTA HARF — urg'u; ellips — pauza va og'irlik.
- Tegni ovoz xarakteriga moslash: jiddiy ovoz `[giggles]`ga yomon javob beradi.
- Bizning `MentorEmotionCase.audio_tags` (prod: `[calm]`, `[happily] [laughs softly]`, `[excited]`,
  `[frustrated] [sighs]`, `[sarcastic]`, `[sorrowful]`, `[whispers]`, `[proud], [warmly]`, `[surprised], [gasps]`,
  `[curious]`, `[worried], [sighs]`, `[tired], [sighs]`, `[laughs], [laughs harder]`, `[warmly]`,
  `[dramatically], [short pause]`) — hammasi ovoz-uslubi teglari, v4 da o'zgarishsiz ishlatiladi.

## Endpointlar

| Endpoint | v4 / v3 oilasi |
|---|---|
| `POST /v1/text-to-speech/{voice_id}` (Create speech) | `eleven_v4`, `eleven_v3` — ha (FAQ) |
| `POST /v1/text-to-speech/{voice_id}/stream` (Stream speech) — **biz shuni ishlatamiz** | `eleven_v4`, `eleven_v3` — ha (FAQ); turbo/conversational — hujjatda aniq aytilmagan (v3_conversational bizda ishlagan) |
| TTS WebSocket `…/stream-input`, multi-context | **yo'q** — v3/v4 qabul qilinmaydi (Flash, Multilingual v2 uchun) |
| Text to Dialogue HTTP (`/v1/text-to-dialogue`, `/stream`) | v4, v3 — ko'p-so'zlovchili |
| Text to Dialogue WebSocket | `model_id` `eleven_v3…` yoki `eleven_v4…` bilan boshlanishi shart; ulanish 20 s faoliyatsizlikda yopiladi; har ochiq ulanish alohida «dialogue session» hovuzidan joy oladi |

Stream speech so'rovi: `model_id` (default `eleven_multilingual_v2` — DOIM aniq yuboramiz), `language_code`,
`voice_settings`, `seed`, `previous_text`/`next_text`, `apply_text_normalization` (auto/on/off),
`pronunciation_dictionary_locators` (≤3), `audio_effects` (10-12: filtr, masofa, reverb, fon-shovqin; reverb/pan
`pcm_*`/`ulaw` bilan 400). Query: `output_format` (`mp3_44100_128` default; `pcm_24000` va h.k.; `opus_48000_*`),
`optimize_streaming_latency` — DEPRECATED. `enable_logging=false` (zero retention) faqat Enterprise.
Region hostlari: `api.us.elevenlabs.io`, `api.eu.residency…`, `api.in.residency…`, `api.sg.residency…`.

## v3 → v4 ko'chish (bizda 2026-11-17, uzexam `mentor/0045`)

1. `model_id`: `eleven_v3` → `eleven_v4`; `eleven_v3_conversational` → `eleven_v4_turbo`. Narx bir xil.
2. `voice_settings` dan `style`, `speed`, `use_speaker_boost` chiqariladi (kod: `voice_settings_for`).
3. Teglar va matn-tayyorlash (`speechify`, raqamlarni so'zga aylantirish) o'zgarmaydi — v4 da ham SSML yo'q.
4. Quloq bilan tekshirish: Mubina/Jahongir ovozlari (klon aniqligi + aksent o'zgarishi), tezlik (endi 1.0), teglar.
5. Orqaga: jk-panel → Mentor sozlamalari → TTS model maydonlari (deploy'siz).

## Sources
- https://elevenlabs.io/docs/overview/capabilities/text-to-speech/eleven-v4
- https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices
- https://elevenlabs.io/docs/overview/capabilities/text-to-speech
- https://elevenlabs.io/docs/api-reference/text-to-speech/stream
- https://elevenlabs.io/docs/api-reference/streaming
- https://elevenlabs.io/docs/eleven-api/guides/how-to/websockets/tts-vs-ttd-websockets
- https://elevenlabs.io/docs/eleven-api/guides/how-to/best-practices/latency-optimization
- https://elevenlabs.io/docs/help-center/product/core-capabilities/text-to-speech/what-is-eleven-v4
- https://elevenlabs.io/docs/help-center/product/core-capabilities/text-to-speech/how-do-audio-tags-work-with-eleven-v3-and-v4

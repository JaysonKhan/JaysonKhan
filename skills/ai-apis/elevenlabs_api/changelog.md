# ElevenLabs — changelog (bizga tegishlisi)

Manba: https://elevenlabs.io/docs/changelog (haftalik yozuvlar; indeks `/docs/changelog/llms.txt`). Bu yerda faqat
TTS / STT / narx / API-xulqiga oid bandlar; ElevenAgents, Studio, Music, Dubbing tafsilotlari tashlab ketilgan.

| Sana | O'zgarish | Bizga ta'siri |
|---|---|---|
| 2026-11-16 | ElevenAgents API (`/v1/convai`) 11-26 dan server-timeout → `504` | yo'q (agent API'ni ishlatmaymiz) |
| 2026-11-09 | **Scribe v3 / Scribe v3 Live**: `scribe_v3` (`numbers_format`, `secondary_language_codes`), `scribe_v3_live` (`commit_strategy=turn_prediction`); v2 lar mavjud qoladi | STT nomzodi — AI Bench taqqosidan keyin |
| 2026-11-09 | Agentlarda v3 Conversational yiqilsa zaxira tartibi: v4 Turbo → v4 → Flash (hech qachon `eleven_v3` emas) | ElevenLabs'ning o'zi v3_conversational → v4_turbo ni ekvivalent o'rinbosar deb biladi |
| 2026-11-09 | Flows TTS-tugunida v4 uchun Stability butun 0–100 % | v4 da stability uzluksiz |
| 2026-11-09 | Sound effects alohida concurrency-limit; a'zo/servis-hisob oylik kredit-limiti API (`PUT /v1/workspace/members/{id}/usage-limit`) | kalitga limit qo'yish imkoni |
| 2026-11-02 | **PVC fine-tuning v4 / v4 Turbo uchun hamma workspace'da**; so'rovda yo'q bo'lsa saqlangan `clone_strength` ishlatiladi; tarixda v4 generatsiyalari `clone_strength` va `speed`ni saqlaydi | Mubina/Jahongir PVC bo'lsa v4 ga alohida o'qitish kerak bo'lishi mumkin |
| 2026-11-02 | SFX v3 (`eleven_text_to_sound_v3`); `eleven_text_to_sound_v2` deprecated (2027-03-01); Eleven Realtime hamma workspace'da; loyiha sozlamalari v4 ni tavsiya qiladi | yo'q |
| 2026-10-26 | `voice_settings.clone_strength` (0–1) TTS va Dialogue'da; Dialogue'da `use_pvc_as_ivc` deprecated | — |
| 2026-10-26 | **Minimal undirish**: 1 kreditdan arzon TTS/STT so'rovi 1 kredit | juda qisqa bo'laklar biroz qimmatroq |
| 2026-10-26 | Voice Changer yo'li `/v1/voice-changer/{voice_id}`; `/v1/speech-to-speech/…` deprecated; guruh concurrency-limitlari TTS'ga ham majburiy; CLI `say` → `eleven_v4`, agent shablonlari → `eleven_v4_turbo` | yo'q |
| 2026-10-19 | **Eleven Realtime** (`eleven_realtime_v1_mini`/`_max`) — to'liq ovozli agent modeli; Realtime Translation (default ovoz v4 Turbo); to'lov-kategoriyalarida `v3_addon`, `v4_addon` | kelajakdagi «jonli suhbat» uchun variant |
| 2026-10-12 | TTS / Dialogue so'rovlarida `audio_effects` (filtr, masofa, reverb, fon); narxni o'zgartirmaydi; reverb/pan `pcm_*` bilan 400 | ishlatmaymiz (PCM oqim) |
| 2026-10-05 | SDK v2.71.0: Eleven v4 agent ovoz modellari | — |
| ≤ 2026-10-29 | Narx: v4 / v3 / multilingual_v2 $0.08, v4_turbo / v3_conv / flash $0.04 (09-09 da $0.10 / $0.05 edi) | `voice_pricing.py` 10-29 |
| 2026-11-17 (kuzatuv) | Narx sahifasi: Scribe v2 $0.22 → **$0.20/soat**, Scribe v3 $0.20 | `voice_pricing.py` 11-17 |

## Bizning kuzatuv qaydlari
- 2026-11-17: KB birinchi marta yig'ildi (27 sahifa). Mentor ovozi v3 → v4 oilasiga ko'chirildi (uzexam `mentor/0045`,
  lokal commit; deploy va jonli sinov — egasi ruxsati bilan). `eleven_v4_turbo` HTTP `/stream`da va `speed`ning v4 ga
  ta'siri — sinalmagan.
- 2026-11-18: jonli sinov (7 chaqiruv, hammasi 200): `eleven_v4_turbo` HTTP `/stream` + `pcm_16000` ishlaydi (TTFB 0,21–0,27 s);
  `speed` v4 da xato bermaydi, e'tiborsiz qoladi; `eleven_v4` mp3/opus ~0,8 s. Shundan keyin uzexam PROD'ga deploy.

## Sources
- https://elevenlabs.io/docs/changelog/2026/11/16
- https://elevenlabs.io/docs/changelog/2026/11/9
- https://elevenlabs.io/docs/changelog/2026/11/2
- https://elevenlabs.io/docs/changelog/2026/10/26
- https://elevenlabs.io/docs/changelog/2026/10/19
- https://elevenlabs.io/docs/changelog/2026/10/12
- https://elevenlabs.io/docs/changelog/2026/10/5

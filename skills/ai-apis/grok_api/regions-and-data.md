# Grok — regionlar, ma'lumot saqlash, xavfsizlik

## Regional endpointlar
- `https://api.x.ai` — global; SpaceXSI so'rovni regionlar orasida yo'naltirishi mumkin, joy kafolatlanmaydi.
- `https://us.api.x.ai/v1` — so'rovni qayta ishlash, inference, moderatsiya va saqlangan so'rov ma'lumotlari **AQShda**. Har jamoa uchun ochiq, o'sha API kalit. **Faqat `grok-4.7` va `grok-4.6`**; rasm/video/voice yo'q; boshqa model (shu jumladan `grok-latest`) → 404. Token narxi **+10%**.
- Kafolat **qamramaydi**: Files, Collections, server-side tool'lar (web/X search, code execution), tarmoq yo'li. "Regional endpoint o'zi to'liq data-residency kafolati emas."
- Kesh endpointlar orasida o'tmaydi.
- Model sahifalaridagi klasterlar: us-east-1, us-west-2, us-central-1 (4.7/4.6), eu-west-1 (grok-4.3). Grok 4.5 2026-07 da EU konsolida ochilgan. Model mavjudligi geografiya va akkauntga qarab farq qilishi mumkin.
- **O'zbekiston/Markaziy Osiyo regioni yo'q**; bizning so'rovlar global endpointga.

## Saqlash va o'qitish
- Default: so'rov/javoblar 30 kun shifrlangan holda (abuse audit uchun) saqlanadi, keyin avtomatik o'chadi. **API ma'lumotida o'qitilmaydi** (aniq ruxsatsiz).
- Responses API `store: true` (default) — javob 30 kun saqlanadi (`previous_response_id` uchun). `store: false` bilan o'chiriladi.
- **ZDR** (jamoa darajasida, self-serve konsolda): prompt/javob diskka yozilmaydi; lekin o'chadi: stateful Responses, Files, Collections, **Batch**, deferred, saqlangan rasm/video chiqishlari, per-key logging, voice tarixi. Hujjat ko'pchilikka ZDR'ni **tavsiya qilmaydi**. Holatni `x-zero-data-retention` response header'idan tekshirish mumkin.
- Collections ma'lumoti o'qitishga ishlatilmaydi; Imagine chiqishlari o'qitishga ishlatilmaydi; audio saqlanmaydi.
- Sertifikatlar: SOC 2 Type II; HIPAA BAA (so'rovnoma orqali); GDPR (DPA).
- `safety_identifier` — har end-user uchun xesh ID; buzilish butun API kalitga emas, foydalanuvchiga yoziladi (gateway/ko'p-foydalanuvchili ilovalar uchun tavsiya).
- GitHub Secret Scanning — sizib chiqqan kalit avtomatik o'chiriladi.

## Output watermarking (yangi sahifa, 2026-11-17 da topildi; release notes'da e'lon yo'q)
- Maqsad: AI-matn/audio keyin aniqlanishi uchun ko'rinmas signal; EU AI Act muvofiqligiga yordam sifatida berilgan.
- **Matn — default O'CHIQ.** Jamoa admini Console → Team settings → «Model output watermarking» da har model uchun yoqadi (grok-4.7, 4.6, 4.5, 4.3, 4.20-reasoning/non-reasoning, 4.20-multi-agent). Jamoaning barcha API-kalitlariga, Chat Completions va Responses'ning barcha matn-chiqishlariga (structured output va tool-call argumentlari ham) qo'llanadi; o'zgarish ≤ 5 daqiqada; kod o'zgarmaydi. Ayrim modellar jamoa uchun «locked on» bo'lishi mumkin.
- Usul: SynthID Text (token tanlovini biroz siljitadi — belgi/teg qo'shmaydi); sifat va tezlikka ta'siri yo'q deyilgan. Aniqlash statistik, detection-API faqat ariza bilan.
- Tekshirish: javobdagi `x-watermark: true` header.
- **Audio (TTS, Speech-to-Speech, custom voices) — default YOQIQ** (AudioSeal). Admin voice-modelni opt-out qilishi mumkin, lekin end-user EU/EEA yoki Kaliforniyada bo'lsa (IP bo'yicha) yoki so'rovda `x-watermark: true` (WS: `?watermark=true`) bo'lsa baribir qo'yiladi; boshqa qiymat → 400.
- Opt-in/opt-out audit-log'ga yoziladi.
- UzExam: Grok faqat matn (mentor tanlovi / AI Lab); default o'chiq bo'lgani uchun chaqiruvlarimizga ta'siri yo'q, narx qo'shimchasi aytilmagan.

## Sources
- https://docs.x.ai/developers/advanced-api-usage/regions
- https://docs.x.ai/developers/faq/security
- https://docs.x.ai/developers/pricing#us-regional-endpoint-pricing
- https://docs.x.ai/developers/models/grok-4.7, /models/grok-4.3
- https://docs.x.ai/developers/release-notes
- https://docs.x.ai/developers/advanced-api-usage/watermarking

# Bing Webmaster Guidelines (2026 qayta yozilgan), GEO, AI-yaratilgan kontent va llms.txt pozitsiyasi

> Holat: 2026-11-08. Manbalar: rasmiy guidelines `webmaster-guidelines-30fba23a` (to'liq o'qildi 2026-11-06),
> SEJ 2026-02-27 (qayta yozilish sanasi), Microsoft Advertising qo'llanmasi 2025-10-08, Bing blog 2025-12-19
> (dublikat kontent), 2025-11-20, 2025-07-31, SER 2025-03-20 va 2025-08-01 (Fabrice Canel iqtiboslari).

## 1. Nima o'zgardi (2026-02, AI Performance chiqqanidan ~2 hafta keyin, alohida e'lonsiz)

- Guidelines endi **Bing qidiruv + Copilot + grounding API** uchun yagona hujjat: har band «indexing/ranking» va
  «grounding results and citations» ta'sirini aytadi. Qoidabuzarlik oqibati: qidiruvda ko'rinish pasayishi, grounding'ga
  yaroqsizlik, delisting.
- **GEO (Generative Engine Optimization)** rasmiy atama: kontentning AI-javobga asos (grounding) va manba bo'lishga
  yaroqliligi; SEO reyting kafolatlamaganidek, GEO ham iqtibos kafolatlamaydi.
- Eski «machine-generated content» ogohlantirishi olib tashlangan; o'rniga «Automatically Generated Content at Scale» —
  **nazoratsiz, sifat-nazorat va tahririy ko'riksiz ommaviy generatsiya** indeksdan chiqarilishi mumkin. Ya'ni AI bilan
  yozish taqiq emas — qiymat + nazorat talab (SEJ tahlili + rasmiy matn).
- Yangi suiiste'mol bandlari: «Keyword Stuffing and Artificially Engineered Language» (iqtibos/AI-javobni
  «trigger» qilish uchun yozilgan matn ham), **«Prompt Injection and AI Manipulation»** (Bing/Copilot modellariga
  ta'sir qilishga urinish).
- O'chirilgan: sitemap format tafsiloti, JS-rendering bo'limi, SafeSearch belgilash, social-media sxemalari (SEJ).
- §22 «Measuring beyond clicks»: kliklar tushishi ≠ ko'rinish yo'qolishi; Impressions, Indexing status, grounding/
  citation eligibility'ni kuzating.

## 2. 22 band — qisqa konspekt (grounding'ga tegishli joylari bilan)

1. SEO asoslari grounding'ga ham amal qiladi (crawl samaradorligi, indeks aniqligi, URL konsolidatsiyasi, tuzilma,
   ishonch). 2. Topilish: **IndexNow**, XML sitemap, crawl qilinadigan ichki havolalar, tashqi havolalar. 3. Sitemap: faqat
   canonical URL'lar, o'chirilgan/redirect'larni tez olib tashlash, `lastmod`. 4. O'zgarishda **IndexNow** (qo'shish /
   yangilash / o'chirish). 5. Standart `<a href>` + anchor/alt. 6. Dublikatlarni birlashtirish (canonical, parametr
   nazorati) — dublikat grounding uchun URL tanlash ishonchini pasaytiradi. 7. **301** doimiy, **302 faqat < 2 kun**,
   redirect > canonical. 8. Crawl/render: muhim kontentni client-side rendering orqasiga yashirmaslik, ortiqcha
   so'rovlar/parametrli URL'lar yo'q, Bingbot'ni bloklamaslik. 9. O'chirishda 404 + Content Removal + IndexNow.
   10. robots.txt = crawl, NOINDEX = qidiruv + Copilot + grounding; NOARCHIVE/NOCACHE/nosnippet ta'siri (qarang
   `crawlers-and-ai-controls.md`). 11. Aniq, fokusli, foydali: niyatni to'liq qondirish, original/avtoritet, kontekstsiz
   tushunarli; **thin / reklama-bosim / faqat-affiliate URL'lar grounding ko'rinishini yo'qotadi**. 12. Rasm/video matnni
   to'ldiradi, almashtirmaydi: fayl nomi, alt, sarlavha/transkript/structured data. 13. HTML tuzilma: `<title>`, meta
   description, H1–H6 ierarxiya, semantik teglar — **yo'q/dublikat/juda qisqa title va description indeks ishonchi,
   reyting va grounding/iqtibos yaroqliligini pasaytiradi**. 14. Structured data grounding'ga yordam berishi mumkin,
   kafolat yo'q, ko'rinadigan kontentga mos bo'lsin. 15. Mustaqil tekshiriladigan: faktlar/ta'riflar aniq, muhim ma'lumot
   URL'ning o'zida. 16. Entitetlar (odam/tashkilot/mahsulot/joy) izchil nomlansin. 17. **Bir URL — bir mavzu**; title,
   heading, niyat mos. 18. Asosiy ma'lumot sahifa boshida, uzun kirishsiz. 19. Dolzarblik: faktlar o'zgarsa yangilash,
   eskirganini olib tashlash, IndexNow. 20. URL barqarorligi. 21. Crawl samaradorligi: Bing crawl-imkoniyatni sayt
   salomatligi/samaradorlik/signal sifati/crawl qiymatiga qarab ajratadi — chiqindi URL'lar muhim kontent indeksini
   kechiktiradi. 22. Klikdan tashqari o'lchov.

Suiiste'mol ro'yxati: cloaking; havola sxemalari; dublikat kontent; qiymatsiz ko'chirma; keyword stuffing/sun'iy til;
ommaviy avtomatik kontent; qiymatsiz affiliate; zararli xatti-harakat; noto'g'ri structured data; prompt injection.
Shikoyat — https://www.bing.com/webmasters/support.

## 3. «Qanday yozish» — rasmiy Microsoft qo'llanmasi (2025-10-08, K. Madhavan, Microsoft Advertising blogi)

- AI-yordamchi sahifani boshdan-oxir o'qimaydi — **bo'laklab** oladi: title/H1/meta mos, aniq H2/H3, savol → qisqa
  javob, ro'yxat/qadamlar/solishtirma jadval, **«snippable» 1–2 jumlali javoblar** (kontekstdan uzilganda ham ma'noli).
- JSON-LD (product, review, FAQ, event…); aniq, o'lchanadigan faktlar («42 dB» kabi), sinonimlar, oddiy punktuatsiya,
  em-dash kam.
- Xatolar: uzun matn devorlari, javobni tab/akkordeon ichiga yashirish, asosiy ma'lumot PDF'da, faqat rasmda (alt'siz),
  «next-gen» kabi asossiz da'volar. Kafolat yo'q («no secret sauce»).
- Qo'shimcha rasmiy signallar: Canel, SMX Munich 2025-03 — **schema markup Copilot LLM'lariga kontentni tushunishga
  yordam beradi**, yangi kontentni IndexNow bilan yuboring (SER 2025-03-20); Canel, X 2025-07-31 — «Optimize for AI
  Search by following SEO guidelines» (SER 2025-08-01).
- Dublikat kontent (2025-12-19): jazo yo'q, lekin signal bo'linadi; AI yaqin-dublikatlarni guruhlab **bittasini**
  tanlaydi (eskirgani bo'lishi mumkin); choralar: bitta asosiy sahifa, 301, canonical (sindikatsiya bilan kelishib),
  hreflang faqat mazmunan farqli lokalizatsiya uchun, staging/arxivni yopish, IndexNow, Recommendations'dagi «identical
  titles»ni CSV'ga olish.

## 4. llms.txt — Bing pozitsiyasi

- **Rasmiy bayonot topilmadi** (2026-11-08: Bing blog, guidelines, help, Canel/Madhavan izohlari qidirildi). Guidelines
  va yangi AI Preferences hujjatlarida llms.txt tilga olinmaydi; Bing'ning rasmiy mexanizmlari — robots.txt, meta/
  header direktivalari, IndexNow, sitemap, structured data. Canel'ning pozitsiyasi: AI-qidiruv uchun oddiy SEO
  qoidalari + IndexNow + schema.
- Xulosa biz uchun: `/llms.txt` uchala saytda bor (200 OK, 2026-11-08) — zararsiz, qoldiramiz; lekin Bing/Copilot
  ko'rinishi uchun **tayanch emas**; mehnatni sarlavha/tuzilma/entitet/yangilik (yuqoridagi §2–§3) ga sarflash.
  Google ham llms.txt'ni qo'llamaydi (boshqa papka).

## 5. AI-yaratilgan kontent — bizning amaliyotga tatbiq

- UzExam'da savollar/yechimlar AI bilan qayta generatsiya qilinadi (regen, Sonnet 5.5) — Bing uchun masala «AI'mi»
  emas, **nazorat va qiymat**: verifier/QC quvuri, `source_kind` belgisi, inson tekshiruvi izlari, savol sahifasida
  o'z-o'zidan tushunarli stem + yechim (§11, §15), bitta mavzu (§17). 163K+ `/q/` sahifa — «at scale» toifasi;
  thin/dublikat stem'lar (text_hash dublikatlari) §6/§11 xavfi → canonical/noindex siyosati va sifat-chegara saqlansin.
- EduStats'da universitet/yo'nalish sahifalari — ma'lumot-jadvalli; «Education» mavzusida Topic Size 500M–1B — eng
  katta talab, lekin raqobat ham (100K–500K sayt): entitet nomlari (universitet rasmiy nomi + qisqartma) izchil (§16),
  kirish ballari/kontrakt raqamlari sanasi bilan (§15, §19).
- Blog (Bunzy, uzexam `/blog/`): muallif, sana, manbalar — «tahririy ko'rik» signali.

## Tekshirilmagan
- Guidelines sahifasining aniq nashr sanasi (sahifada ko'rsatilmagan; SEJ ~2026-02-25).
- «GEO» qoidalari Recommendations'da alohida ajratiladimi.

## Sources
- https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a
- https://www.searchenginejournal.com/bing-adds-geo-to-official-guidelines-expands-ai-abuse-definitions/568442 (2026-02-27, ikkilamchi)
- https://about.ads.microsoft.com/en/blog/post/october-2025/optimizing-your-content-for-inclusion-in-ai-search-answers (2025-10-08)
- https://blogs.bing.com/webmaster/2025/12/Does-Duplicate-Content-Hurt-SEO-and-AI-Search-Visibility/ (2025-12-19)
- https://blogs.bing.com/webmaster/2025/11/How-AI-Search-Is-Changing%E2%80%AFthe%E2%80%AFWay%E2%80%AFConversions%E2%80%AFare-Measured/ (2025-11-20) · https://blogs.bing.com/webmaster/2025/4/AI-Revolutionizes-Search-Key-Insights-from-Microsoft-Accelerate/ (2025-04-02)
- Ikkilamchi: https://www.seroundtable.com/schema-llms-copilot-bing-microsoft-39093.html (2025-03-20) · https://www.seroundtable.com/bing-ai-search-seo-guidelines-39866.html (2025-08-01) · https://www.seroundtable.com/microsoft-ads-optimize-for-ai-search-answers-40241.html (2025-10-10)

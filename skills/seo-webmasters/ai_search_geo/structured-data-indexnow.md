# Structured data (schema.org) va IndexNow AI-javoblar nuqtai nazaridan

> Holat: **2026-11-08**. Manbalar: Google qo'llanma (2026-05-15), robots-meta hujjati, Bing blog/Microsoft Ads blog, indexnow.org, Apple hujjati. O'z so'zimiz bilan.
> IndexNow'ning to'liq texnikasi (kalit, cron, 403 `SiteVerificationNotCompleted`) — `../bing_webmaster_tools/indexnow.md` (yagona manba; `reference_indexnow_setup` xotirasi eskirgan).

## 1. Kim nima deydi

| Manba | Pozitsiya |
|---|---|
| **Google** (ai-optimization-guide, 2026-05) | Generativ AI uchun **maxsus schema yo'q**, structured data'ga «ortiqcha urg'u» kerak emas; rich-result uchun odatdagidek davom eting; markup ko'rinadigan matnga mos bo'lsin (ai-features). `max-snippet` rich-result structured data'ni cheklamaydi (`article.description` bundan mustasno); `data-nosnippet` ichidagi JSON-LD ishlaydi |
| **Google** (AI features) | AI Overviews/AI Mode uchun «yangi mashina-o'qiydigan fayl, AI-matn fayli yoki markup kerak emas»; Merchant Center / Business Profile ma'lumotlari — mahsulot/lokal uchun manba |
| **Microsoft Ads** (2025-10-08, K. Madhavan) | JSON-LD qo'shing (product, review, FAQ, event misollari); title/description/H1 mos; H2/H3; savol-javob bloklari; 1–2 gaplik mustaqil javoblar; jadval/ro'yxat; xatolar: matn-devor, tab/accordion ichida yashirin javob, faqat PDF/rasm, «next-gen» kabi bo'sh da'volar |
| **Bing blog** (2025-11-20) | «schema-marked pages, FAQs, comparison tables» AI-tizimlarga talqin va iqtibos uchun yordam beradi |
| Bing (ikkilamchi) | F. Canel, SMX Munich 2025-03: «schema markup helps Microsoft's LLMs understand your content»; «Gen AI'lar yangi kontentni qadrlaydi — IndexNow bilan yuboring» (searchengineland 453455, seroundtable 39093) — **Tekshirilmagan** (asl chiqish o'qilmadi) |
| **Apple** | JSON-LD `isAccessibleForFree:false` = pullik sahifa AI-kontekst sifatida ishlatilmaydi, qidiruvda qoladi |
| **Yandex** | Alice AI manba-tanlovi = pozitsiya + kontent sifati; structured data alohida aytilmagan (2025–2026 yangiliklarda yo'q) |

Xulosa: schema AI-ko'rinish uchun «sehr» emas (Google aniq aytadi), lekin Bing/Copilot tomonida ijobiy signal (rasmiy blog + ikkilamchi) va umumiy rich-result foydasi
saqlanadi. Eng foydalisi — **javob-birinchi tuzilma** (H2 savol → 1–2 gap javob → jadval), buni uchala tizim ham tavsiya qiladi.

## 2. IndexNow va AI
- Protokol: https://www.indexnow.org/documentation — bitta POST (≤10 000 URL) barcha ishtirokchi tizimlarga tarqaladi; kalit 8–128 belgi, `/<key>.txt`;
  javoblar 200/202/400/403/422/429. Sahifa ishtirokchilarni nomlamaydi; Google ishtirok etmaydi (`../bing_webmaster_tools/`).
- Bing: IndexNow «AI-javoblarni dolzarb ushlash» uchun tavsiya (AI Performance blogi 2026-02-10; sitemaps-blog 2025-07-31; Copilot'dan olib tashlashni tezlatadi — removal help).
- Bizning sxema (cron, bo'limlar, batch, «batch mode» qoidasi) — **yagona manba `../bing_webmaster_tools/indexnow.md` §5** (uzexam 2026-10-25 dan
  soatlik, faqat o'zgarganlar; edustats hali kunlik — ko'chirish rejada); xotiradagi `reference_indexnow_setup` (kunlik cron, 222 URL) **eskirgan**.
  Yangi qo'llanma/blog-maqola chiqqan kuni darhol yuborish (uzexam blog e'lonida avtomatik) — Copilot/Bing AI-xulosalarida tezroq.

## 3. Bizning structured data (AI nuqtai nazaridan tekshiruv ro'yxati)
- uzexam: Organization (`sameAs`: Telegram, Instagram, YouTube; `contactPoint`, `knowsLanguage` — 2026-10-23), WebSite, EducationalOrganization; landinglarda Course
  (`isAccessibleForFree:false` pullik mocklar), FAQPage, BreadcrumbList; blog-muallif brend bo'lsa Organization; `max-image-preview:large` sayt bo'ylab.
  ⚠️ Google FAQ rich-result 2026-05-08 deprecation banneri, hujjat 2026-06-15 olib tashlangan (updates) — FAQPage markup zarar bermaydi, lekin rich-result kutmang;
  AI-javoblar uchun ko'rinadigan savol-javob matni muhimroq.
- edustats: har sahifada JSON-LD (llms.txt da'vosi), Organization entity (`/haqida/`, 2026-10-25), answer-first yonalish/otish-ball snippetlari (2026-10-25) —
  GSC gen-AI hisobotida `/kontrakt-narxlari/` 8 661 ko'rsatish bilan yetakchi, demak jadval-sahifalar AI Overviews'ga tushadi.
- jaysonkhan: Person/entity signallari (2026-06-28 GEO commit).
- Qoida: markup **ko'rinadigan matn bilan bir xil** (Google), raqamlar `brand_facts` bilan bir xil (llms.txt pariteti) — aks holda AI «da'vo tekshirilmagan» deydi.

## 4. Tekshirilmagan
- Canel SMX bayonoti asl manbasi; Bing'da qaysi schema turlari Copilot'ga ko'proq ta'sir qiladi — faqat vendor-blog fikrlari.
- Yandex Alice uchun structured data roli — rasmiy hujjat yo'q.

## Sources
developers.google.com/search/docs/fundamentals/ai-optimization-guide · …/appearance/ai-features · …/crawling-indexing/robots-meta-tag · developers.google.com/search/updates (FAQ deprecation) ·
about.ads.microsoft.com (2025-10) · blogs.bing.com (2025/7, 2025/11, 2026/2) · indexnow.org/documentation · support.apple.com/119829.

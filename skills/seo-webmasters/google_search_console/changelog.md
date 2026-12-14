# Google Search Console — changelog

## Bazaning o'zi

### 2026-11-30 — haftalik sync
- Status Dashboard: November core update 11-10…11-24, December core update oldindan e'lon qilingan (11-24) → `search-central-policies-2025-2026.md` §1.
  Oldingi ikki hafta sync'i bu yozuvni o'tkazib yuborgan: dashboard HAR hafta qo'lda ochilsin.
- Gen-AI logging xatosi 9–11 noy → `data-freshness-and-anomalies.md` §2. Yangi sahifalar 11-24 → policies §7.
- support.google.com 429/CAPTCHA berdi: «added» 47 ta asosan oldin yuklanmagan eski sahifalar, yangi emas. «changed» blog-2005 va structured-data —
  11-27 dagi ko'chirish/texnik; mazmuni alohida o'qilmadi.

### 2026-11-23 — haftalik sync
- Yangi: Search Central blog 2026-11-16 «New filtering and reporting capabilities in the Search Analytics API» → `api-and-bigquery.md` §1
  (`brandedClassification`, `type=webMultimodal`, `filterLists`).
- Updates sahifasi: 11-18 — Data Feed validation tool o'chirildi (book actions; bizga ta'siri yo'q).
- `crawling-cdn` (11-11) va `identify-google-search-traffic` (11-12) sync'da «removed/skipped» — sahifalar joyida (updates ro'yxatida bor),
  vosita ularni yuklay olmadi; konspektlar 11-16 dan amalda.
- Qolgan ~35 «changed» — asosan structured-data/office-hours sahifalarining texnik shovqini (sarlavha/sana bloki), mazmun tekshirilmadi.
- searchengineland (Cloudflare 403): «AI-powered configuration rolling out» va «24-hour view export» — faqat sarlavha, o'qilmadi.

### 2026-11-08 — initial import
Birinchi yig'ish: 12 mavzu-fayl, README, manifest (72 manba). Rasmiy manbalar WebFetch bilan o'qildi; `help.openai.com` va
`searchengineland.com` 403 berdi — jumlalar qidiruv matn-fragmenti orqali, manifest'da `read_depth` shunday belgilangan.
Ochiq savollar: Gen-AI hisoboti ma'lumot boshlanish sanasi (uchinchi tomon 2026-05-18), AI-konfiguratsiya «hammaga» sanasi,
Page indexing yangilanish oralig'i (faqat kuzatuv), 16 oy jumlasi Webmasters yordamida (GA yordamida bor).

### 2026-11-08 (kech) — tekshiruv-tuzatishlar (review pass)
- AI-powered configuration: iqtibos aniq matnga keltirildi («small percentage of Search Console users for testing and
  feedback»), «foydalanuvchi-darajali» xulosasi olib tashlandi — rasmiy ikki manba zid (blog: «limited set of websites»),
  savol Tekshirilmagan'ga ko'chdi; 11-08 da edustats mulkida tugma ko'rindi.
- AI-training control: Unite.AI o'rniga rasmiy post (2026-10-30, J. Mueller) + google-common-crawlers (token, «early 2027»).
- `utm_source=chatgpt.com`: «OpenAI rasmiy» → Tekshirilmagan (FAQ 403/redirect); da'vo egasi — ai_search_geo/openai-chatgpt.md §3.
- AI Overviews/AI Mode UZ + uz/ru — rasmiy ro'yxatlar (14901683, 16011537) qo'shildi, ochiq savol yopildi.
- Back button hijacking 06-15 sanasiga blog-manba; changelog qatori alohida.
- 2025-05-13…2026-04-27 xatosi CTR bilan birga **o'rtacha pozitsiyani** ham buzgani qo'shildi (striking-distance ogohlantirishi);
  `&num=100` (2025-09) qatori ikkilamchi belgisi bilan.
- Yangi fayllar: `crawl-stats-and-robots-report.md` (Crawl stats haftalikka ko'chdi), `platform-properties.md`.
- RU interfeys jadvali jonli chap-menyudan to'ldirildi (edustats mulki); gen-AI hisoboti yorlig'i bir xil qilindi
  (nav «Эффективность → Генеративный ИИ», sahifa «Функции на основе генеративного ИИ»).
- Yangilash tartibi → ildiz `tools/sync_docs.py`.

### 2026-11-16 — haftalik yangilash
- `tools/sync_docs.py` birinchi marta to'liq yurdi (`state.json` yo'q edi → shu yurish asos; o'zgarish-diff keyingi haftadan).
- Yangi rasmiy sahifa (2026-11-12) «Identify Google Search traffic…» → `ai-traffic-attribution.md` §2 (Referer qiymatlari, bo'sh Referer
  holatlari, redirect/Referrer-Policy ta'siri). Blog 2026-11-11 «Moving to a CDN…» → `crawl-stats-and-robots-report.md` §6a.
- Jonli: GSC RU menyusida «Рекомендации» = Discover (`/performance/discover`), yangi vosita emas; uzexam Overview kartasi —
  milliy-sertifikat-sanalari +295 % klik.

---

## Search Console va Search Central xronikasi (2025–2026, yangidan eskiga)

**Qalin** = bizning uch saytga bevosita ta'sir qiladi. «(2)» = sana faqat ikkilamchi manbadan.

| Sana | O'zgarish | Bizga ta'siri |
|---|---|---|
| **2026-11-12** | **Yangi sahifa: Google Search trafigini analitika/server-logda Referer bo'yicha aniqlash** (origin policy, android-app Referer, bo'sh Referer sabablari, redirect ta'siri) | uzexam organic→direct siljishini tekshirish ro'yxati |
| 2026-11-11 | Blog: CDN'ga o'tishda crawl sakrashi, verified-bot istisnosi, kesh isitish, vaqtincha 429/503 | CDN qo'yilsa — qo'llanma |
| 2026-11-09 | Aggregator/supplier unit'larga «things to do» so'rovlari | bizga tegmaydi |
| 2026-11-04 | Search Central Live Zurich (12-04) e'loni | — |
| 2026-10-30 | Google blog «Supporting a shared AI training control for websites» (J. Mueller): umumiy robots.txt **AI-training** policy-tokenini «2027 da» qo'llab-quvvatlash rejasi; Google-Extended qoladi; token `__usage_ai-training` + «early 2027» — google-common-crawlers sahifasida | hozircha harakat yo'q |
| 2026-10-26 | **UGC spam-oldini olish** qo'llanmasi: havola-ulashilgan kontentni indekslashdan to'sish, GSC'da kuzatish | EduStats sharhlar, UzExam UGC |
| 2026-10-21 | «Control what you share» sahifasiga Search generative AI control, robots meta, data-nosnippet, X-Robots-Tag | — |
| 2026-10-01 | **Gen-AI kontent qo'llanmasi** QRG 4.6.5/4.6.6 havolalari bilan yangilandi | AI-regen savollar sifat isboti |
| 2026-09-24 | **Web: multimodal** search type (Search results + Gen-AI hisobotida), queries yo'q; **September 2026 spam update** (13 kun 16 soat) | Web taqqoslashda sakrash; spam update sanasini annotatsiya |
| 2026-09-16 | Search profile badge qo'llanmasi | jaysonkhan.com ixtiyoriy |
| 2026-08-31 | **Gen-AI performance reports** va **Search generative AI control** — «all websites worldwide» | «Генеративный ИИ» paydo bo'lishi |
| 2026-08-28 (kuchga 08-30) | Site reputation policy: EEA'da manual action ta'siri yo'q | bizga tegmaydi (O'zbekiston) |
| 2026-08-18 | August 2026 spam update (2 kun 16 soat) | — |
| 2026-08-13…17 (tiklandi 08-21) | Gen-AI (Search) impressions logging xatosi; Discover/gen-AI Discover 08-13 | avgust chuqurligi |
| 2026-07-29 | **Platform properties** global (Instagram/TikTok/X/YouTube) + social/video tahlil qo'llanmasi | ixtiyoriy mulk |
| 2026-07-24 | Review snippet: soxta/oshkor etilmagan rag'batli sharhlar qoidasi | EduStats sharhlar |
| 2026-07-07 | Platform properties e'lon (bosqichli) | — |
| 2026-06-24 | June 2026 spam update (2 kun 1 soat); Discover logging xatosi | — |
| 2026-06-15 | llms.txt «kerak emas» aniqlashtirildi; **FAQ** hujjati o'chirildi (updates sahifasi) | FAQ schema qoldiqlari |
| 2026-06-15 | **Back button hijacking** siyosati kuchga kirdi (manba: blog 2026-04-13 — «enforcement on June 15, 2026») | Mini App navigatsiyasi |
| 2026-06-05 | Uchinchi tomon SEO-vositalar/maslahat haqida ko'rsatma | — |
| 2026-06-03 | **Search Generative AI performance reports** e'lon (saytlarning bir qismi) | — |
| 2026-05-27 | Preferred sources AI Overviews/AI Mode'da | yangilik nashriyotlari |
| 2026-05-21 | **May 2026 core update** (11 kun 21 soat) — so'nggi core | tahlilda sana |
| 2026-05-15 | **Gen-AI funksiyalar uchun optimizatsiya qo'llanmasi**; spam-siyosatlar gen-AI javoblariga ham | «GEO» xarajati yo'q |
| 2026-05-07/08 | **FAQ rich results** Search'dan yo'qoldi (impressions tushdi); deprecation e'loni | FAQ appearance NULL |
| 2026-04-13 | **Back button hijacking** spam-siyosati (kuchga 06-15) | Mini App navigatsiyasi |
| 2026-04-14 / 04-23 | Spam report asosida manual action mumkin | — |
| 2026-04-03 | **Impressions 2025-05-13…2026-04-27 kam ko'rsatilgan** → CTR **va o'rtacha pozitsiya** ham noto'g'ri (clicks to'g'ri) — hal qilindi | CTR va pozitsiya tarixini (striking-distance) tuzatib o'qish |
| 2026-03-27 | March 2026 core update (12 kun 4 soat); 03-24 spam update (19,5 soat); 03-24 Discussion forum / Q&A yangi property'lar | — |
| 2026-03-11 | **Branded queries filtri** hamma mos (top-level) saytlarda | ishlatish |
| 2026-03 | Crawler IP-diapazon fayllari `developers.google.com/crawling/ipranges/` ga ko'chdi | anti-scraping allowlist manbai |
| 2026-02-28, 03-01 | BigQuery eksportda ikki kun yo'q (ba'zi mulklar) | — |
| 2026-02-05 | **February 2026 Discover core update** (21 kun 17 soat; US-EN birinchi): mahalliy saytlar, kamroq clickbait; Discover hujjati kengaytirildi | EduStats Discover |
| 2026-02-03 | Googlebot fayl-hajm chegaralari crawler hujjatiga | — |
| 2026-01-30 | Preferred sources hujjati | — |
| 2026-01-06 | **Practice problem** hujjati o'chirildi (GSC/RRT qo'llab-quvvatlash 2026-01 da tugagan) | UzExam markup qoldig'i |
| 2025-12-11 | December 2025 core update (18 kun 2 soat) | — |
| 2025-12-10 | **Haftalik/oylik grafik** (Search/Discover/News) | haftalik taqqoslash |
| 2025-12-09 | Core updates hujjati: kichik uzluksiz yangilanishlar bo'limi | «update yo'q» haftada ham tebranish |
| 2025-12-08 | Social channels eksperimenti (Insights) | → platform properties |
| 2025-12-04 | **AI-powered configuration** (experimental, Search results) | tugma goh bor |
| 2025-11-20 | **Branded queries filtri** e'lon; crawling hujjatlari alohida saytga | — |
| 2025-11-19 | Discover «Follow» ko'rsatmasi olib tashlandi | — |
| 2025-11-17 | **Custom annotations** (120 belgi, 200/mulk, 500 kun) | har deploy |
| 2025-11-12 / 11-03 / 10-09 | `Google-Pinpoint`, `Google-CWS`, `Google-NotebookLM` user-triggered fetcher'lar | log-tahlil |
| 2025-11-05 | Practice problem va Dataset bosqichma-bosqich o'chish e'loni | — |
| 2025-10-27 | **Query groups** (Insights, katta hajm) | — |
| 2025-09-10…14 (2) | Google `&num=100` SERP-parametrini o'chirdi → desktop impressions ↓, pozitsiya ↑ (o'lchov artefakti; anomaliyalar sahifasida yo'q) | 2025-09 dan keyingi taqqoslashlar — data-freshness §2 qoidasi |
| 2025-09 (2) | Achievements alohida hisobot | — |
| 2025-09-09 | Course info, Estimated salary, Learning video, Special announcement, Vehicle listing hujjatlari o'chirildi | Course markup bo'lsa |
| 2025-08-26 | August 2025 spam update (26 kun 15 soat) | — |
| 2025-06-30 | **Yangi Insights hisoboti** asosiy interfeysda; June 2025 core update (16 kun 18 soat) | — |
| 2025-06-16 | **AI Mode ma'lumotlari Performance yig'indisida** (Web) | AI-trafik ajralmaydi |
| 2025-06-12 | 7 structured data turi bekor qilish banneri | — |
| 2025-05-21 | «AI features and your website» + gen-AI kontent hujjatlari | — |
| 2025-04 | Search Analytics API `hour` o'lchovi | API pull |
| 2025-03-13 | March 2025 core update (13 kun 21 soat); 03-05 AI Mode Labs (robots meta hujjati) | — |
| 2025-01-22 | Breadcrumbs faqat desktop natijalarda — hujjat eslatmasi | — |
| 2025-01 (2) | Recommendations to'liq rollout; 01-07 24 soatlik ko'rinish eksporti | — |
| 2024-12-12 (2) | 24 soatlik ko'rinish (soatlik) | — |
| 2024-08-05 | Recommendations e'lon (experimental) | — |

Manbalar: `developers.google.com/search/updates`, Search Central blog arxivi, Status Dashboard, Data anomalies sahifasi,
tegishli yordam sahifalari — har biri `manifest.json`da; «(2)» sanalar uchun ikkilamchi manba mavzu-faylda ko'rsatilgan.

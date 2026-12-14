# Haftalik GSC tekshiruv ro'yxati — uzexam.uz, edustats.uz, jaysonkhan.com

> Holat: 2026-11-08. Egasining 4-savoliga javob: aynan qaysi hisobot/sozlama, qaysi tartibda, nimaga qarab. Har qator
> tegishli mavzu-fayliga ishora qiladi; RU yorliqlar — egasi interfeysida ko'rgan nomlar, qolganlari taxminiy tarjima
> (rasmiy RU-lokalizatsiya o'qilmadi).

## 0. Qoidalar
- Taqqoslash birligi — **hafta** (weekly granularlik, yakshanba–shanba, Pacific time); kunlik solishtirish shovqinli.
- Har deploy/kontent-ko'chirish/qidiruv-yangilanishi → **annotation** (performance-report.md §7).
- «Tushish» → avval data-freshness-and-anomalies.md §4 protokoli, keyin SEO.
- Domain property (`sc-domain:`) ishlating — subdomen/http/https hammasi bir joyda; branded filtri faqat shu darajada.

RU yorliqlar ustuni — jonli ko'rilgan (edustats mulki, 2026-11-08) ro'yxat README «RU interfeys» jadvalida; shu yerdagi
nomlar o'sha jadvaldan.

## 1. Haftalik (≈25 daqiqa / 3 mulk)

| # | Qayerda (EN / RU) | Nimaga qarash | Qizil chiziq | Fayl |
|---|---|---|---|---|
| 1 | Overview / «Обзор» | Recommendations kartalari; Manual actions va Security «yashil» | har qanday karta/qizil | recommendations-insights-achievements.md §1, links-security-manual-actions.md |
| 2 | Performance → Search results / nav «Эффективность» (sahifa sarlavhasi «Эффективность», oynacha «Данные по эффективности контента в результатах поиска») | Web **text-based** clicks/impressions 7d vs oldingi 7d (weekly), top sahifalar, trending queries | clicks −20 % haftada (update/anomaliya yo'q bo'lsa) | performance-report.md |
| 3 | Performance → Generative AI / nav «Эффективность → Генеративный ИИ», sahifa «Функции на основе генеративного ИИ (Beta)», URL `/performance/search-analytics/ai` | gen-AI impressions va top Pages; Web clicks bilan yonma-yon | hisobot yo'qolsa — chegara; AI-impressions ↑ & clicks ↓ naqshi | generative-ai-reports.md |
| 4 | Performance → Web: multimodal | bor-yo'qligi (rasm bilan qidiruv) | — | performance-report.md §2 |
| 5 | Discover / «Рекомендации» (yulduzcha) | hisobot bormi; bo'lsa Pages/Country | — | discover.md |
| 6 | Insights / «Статистика» | trending down sahifalar, trending up so'rovlar, branded ulushi | top sahifa −30 % | recommendations-insights-achievements.md §2 |
| 7 | Indexing → Pages / «Страницы» | «Last updated» shtampi; Not indexed sabablari deltasi (5xx, 404, Soft 404, noindex, Discovered/Crawled not indexed); uzexam — filtr «Все отправленные страницы»: Discovered (asos 13.11: 23 902) va Crawled-not-indexed (642) | 5xx/Soft 404 ↑; indexed ↓ >5 % | indexing-reports.md §1–2 |
| 8 | Indexing → Sitemaps / «Файлы Sitemap» | hamma sitemap «Success», Last read yangi | «Couldn't fetch»/«Has errors» | indexing-reports.md §3 |
| 9 | Indexing → Removals / «Удаления» | kutilmagan so'rov yo'q (uchinchi tomon «Outdated content» ham) | begona so'rov | indexing-reports.md §4 |
| 10 | Experience → Core Web Vitals / «Основные интернет-показатели» | Poor guruhlar (mobile) | yangi Poor guruh | experience-and-enhancements.md §1 |
| 11 | Enhancements (Breadcrumbs, Profile page, Discussion forum, Q&A, Review…) | Invalid ↑ / Valid ↓ | deploy'dan keyin Invalid | experience-and-enhancements.md §3–4 |
| 12 | Settings → Search generative AI / «Настройки → AI controls → Генеративный ИИ в Поиске» | = **Include** (3 mulkda; URL-prefix mulkda «Наследовать настройки <domen>» ko'rinadi — ota domen-mulkda Include bo'lsa yetarli) | Exclude/Inherit kutilmagan | generative-ai-reports.md §4 |
| 13 | Settings → Users and permissions / «Пользователи и разрешения» | begona foydalanuvchi yo'q | yangi owner | ../cross_tool/ownership-and-notifications.md |
| 14 | Data anomalies sahifasi | yangi sana yozuvi | — | data-freshness-and-anomalies.md §2 |
| 15 | Search Status Dashboard | core/spam/Discover update boshlanish/tugash → annotation | — | search-central-policies-2025-2026.md §1 |
| 16 | Settings → Crawl stats / «Статистика сканирования» (**haftalik**, ayniqsa CDN yoqilgandan keyingi 4 hafta) | Host status yashil; By response: 5xx va 403/429 ulushi; avg response time trendi; By Googlebot type | Host status qizil; 5xx > 1 %; Googlebot'ga 403 > 0; javob vaqti ×2 | crawl-stats-and-robots-report.md |
| 17 | Settings → robots.txt / «robots.txt» hisoboti | hamma host «Fetched», issues 0, oxirgi versiya kutilgan | «Not fetched» / yangi versiya kutilmagan | crawl-stats-and-robots-report.md §3 |

## 2. Oylik
- Links → Top linking sites: spam domenlar; o'zaro havolalar (uzexam↔edustats↔jaysonkhan) External'da ko'rinadi.
- Branded vs non-branded (filtr + Insights kartasi) — brend o'sishi vs SEO o'sishi.
- Pages regex `[?&]utm_` = 0 (UTM-dublikatlar indekslanmagan) — ai-traffic-attribution.md §4.
- Search appearance: bekor qilingan turlar (FAQ, Practice problems) bo'yicha impressions NULL/0 — kutilgan.
- Search Central «Latest documentation updates» + blog — yangi hisobot/siyosat (changelog.md ga qo'shish).
- API pull (date×page, date×query) lokal arxivga — 16 oylik oynadan chiqib ketmasin (api-and-bigquery.md §4).
- Google crawler IP-diapazonlari (`developers.google.com/static/crawling/ipranges/*.json`) yangilanishi — anti-scraping
  allowlist (crawl-stats-and-robots-report.md §4). (Crawl stats o'zi endi haftalik — §1 №16.)
- Platform property ochish kerakmi (YouTube/Instagram kanallari) — platform-properties.md.

## 3. Mulk-xos eslatmalar
- **uzexam.uz** — Bing-auditidagi www→non-www 301 Page indexing'da «Page with redirect» (normal); `/q/` katalogida
  «Discovered – currently not indexed» tabiiy yuqori; staff/noindex «URL marked noindex»; FAQ/Practice problem markup qoldig'i
  bo'lsa olib tashlash; AI-regen savollar — scaled content abuse mezonlari (search-central-policies §4).
  `/ru/` egizaklar (2026-11-14): Performance → Pages filtri `/ru/` — ko'rsatish/klik o'sishi (o'lchov 2026-12-14 dan mazmunli); `sitemap-ru.xml` holati.
- **edustats.uz** — sitemap-index chunk'lari; Discover nomzodi (og:image ≥1200 px, `max-image-preview:large`); UGC sharhlar
  — user-generated spam oldini olish (2026-10-26 ko'rsatma); 403 anti-scraping Google crawler'lariga tegmasin (Crawl stats'da
  403 ↑ bo'lsa).
- **jaysonkhan.com** — hreflang/4 lokal: «Alternate page with proper canonical» normal; Profile page markup imkoniyati;
  Search profile badge (2026-09-16 hujjat) ko'rib chiqish.

## 4. Egasi so'ragan uch holatga qisqa javob
1. **Recommendations kartalari goh bor, goh yo'q** — rasmiy qoida: faqat tavsiya bo'lganda, muntazam qayta hisoblanadi,
   eskiradi; «AI tavsiya» degan alohida funksiya yo'q (recommendations-insights-achievements.md §1.3).
2. **«Настройте отчет… с помощью ИИ» tugmasi** — eksperimental, 20 so'rov/kun, faqat Search results; yordam sahifasi
   «This feature is currently only visible to a small percentage of Search Console users for testing and feedback»
   (help 17011165, 2026-11-08), blog 2025-12-04 esa «a limited set of websites» — rollout birligi (akkaunt yoki mulk)
   Tekshirilmagan; 11-08 da edustats mulkida tugma bor edi (performance-report.md §7).
3. **Page indexing «23.10.2026»** — rasmiy jadval yo'q; 2026 da 2–3 haftalik qotishlar bir necha marta kuzatilgan, Google
   «indekslash sekin, avval Performance'ga qarang» deydi (indexing-reports.md §2).

## Sources
Shu papkadagi mavzu-fayllar va ulardagi rasmiy havolalar; qo'shimcha: https://support.google.com/webmasters/answer/9133276
(Reports at a glance — hisobotlar ro'yxati).

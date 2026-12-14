# Ma'lumot yangiligi, «Last updated» va rasmiy anomaliyalar ro'yxati (2026)

> Holat: 2026-11-08. Manba: Search Console Help «Data anomalies» + hisobot yordam sahifalari (EN). Konspekt; [n] pastda.
> Maqsad: grafikdagi «chuqurlik»ni ko'rganda avval shu faylga qarash — ko'pi Google tomonidagi logging xatosi.

## 1. Har hisobot qanchalik tez yangilanadi

| Hisobot | Yangilanish | Izoh | Manba |
|---|---|---|---|
| Performance (Search/Discover/News/Gen-AI) | kunlik; bugun/kecha **preliminary** (nuqtali), soatlik ko'rinish yanada tez | GA'ga nisbatan to'liq ma'lumot 2–3 kunda; «last updated» = ma'lumot bor oxirgi sana | [1][2] |
| Page indexing | jadval yo'q; amalda 2–3 haftalik guruhlangan nuqtalar (kuzatuv) | indexing-reports.md §2 | [3] |
| Core Web Vitals | 28 kunlik dumalab oyna (CrUX) | yangi mulkda bir necha kun bo'sh | [4] |
| Rich result / Enhancements | crawl bilan; «last crawled» har issue'da | validate ~2 hafta | [5] |
| Sitemaps | «Last read» — Google o'qigan sana | o'z jadvalida | [6] |
| Links | aytilmagan | namuna | [7] |
| Manual actions / Security | hodisa bo'lganda | email ham | [8] |
| BigQuery eksport | kuniga bir marta, jadvallar turli vaqtda | o'tkazib yuborilgan kun ~1 hafta qayta | [9] |

Vaqt zonasi: kunlik ma'lumot **Pacific time** (24 soatlik ko'rinish — mahalliy), hafta yakshanba–shanba; Toshkent bilan
farq tufayli «kun» chegarasi siljiydi — GA4/Metrika bilan kunma-kun emas, haftama-hafta solishtiring [1].

## 2. Rasmiy anomaliyalar — 2026 (Google o'zi e'lon qilgan) [10]

| Sana | Hisobot | Nima bo'ldi | Biz uchun |
|---|---|---|---|
| 2026-02-28, 03-01 | BigQuery bulk export | ba'zi mulklarda ikki kun yo'q, tiklanmaydi | eksport bo'lsa bo'shliq normal |
| 2026-04-03 e'lon | Performance (Search) | **2025-05-13 … 2026-04-27** oralig'ida impressions kam ko'rsatilgan → **CTR va o'rtacha pozitsiya ham noto'g'ri**; clicks to'g'ri («Only impressions and related metrics - CTR and average position - were affected; clicks were not affected»); hal qilingan | bu davrdagi CTR **oshirib**, pozitsiya esa noto'g'ri ko'rsatilgan; **pozitsiya-asosli tahlil (striking distance) uchun bu davr ishonchsiz** — xotiradagi `gsc-striking-distance-method` baseline'lari (2026-06, 2026-08) shu oynada; 2026-04-27 dan keyin impressions «o'sishi» qisman shu tuzatish — YoY/oylik taqqoslashda eslang; 11-02 o'lchovi tashqarida |
| 2025-09-10…14 (ikkilamchi, keng tasdiqlangan) | Performance (Search), asosan desktop | Google `&num=100` SERP-parametrini o'chirdi (rasmiy qo'llab-quvvatlanmaydi) → ko'pchilik saytlarda desktop impressions keskin tushdi, o'rtacha pozitsiya «yaxshilandi» — SEO-vositalar skrapingi hosil qilgan 11–100-pozitsiya impressions hisobdan chiqdi. Google anomaliyalar sahifasida **yo'q**, sabab-oqibatni Google tasdiqlamagan [12][13] | **Talqin qoidasi: 2025-09-10 dan keyin impressions↓ + position↑ = o'lchov artefakti, reyting o'zgarishi emas.** 2025-05-13…2026-04-27 kam-ko'rsatish oynasi bilan ustma-ust — 2025-09 dan keyingi impression/pozitsiya taqqoslashlari ikki karra ehtiyot; 2025-yil baseline'lari (`seo-measure-*`, `sat-seo-push`) shu ta'sir ostida |
| 2026-04-16…27 | Performance | Job listing / Job details appearance'lari yozilmagan | tegishli emas |
| 2026-05-07 dan | Search + Rich result | **FAQ rich results** Search'da to'xtadi → FAQ impressions tushdi | FAQ schema bor sahifalarda doimiy |
| 2026-05-07…08, 05-21 | Discover | logging xatosi: clicks/impressions kam | bir kunlik chuqurlik |
| 2026-06-24 | Discover + Gen-AI Discover | logging xatosi | — |
| 2026-08-13 | Discover + Gen-AI Discover | logging xatosi | — |
| **2026-11-09…11** | **Gen-AI (Search)** | logging xatosi: ko'rsatish kam yozilgan (seroundtable 11-12, rasmiy matnni keltiradi; rasmiy sahifa 11-30 da 429) | 7–13 noy asos-haftasi past: 11-23 auditidagi +29 % / +14 % shishgan |
| 2026-08-13…17 | **Gen-AI (Search)** | impressions kam; 08-21 da tiklandi | gen-AI grafikdagi avgust chuqurligi |

Product-wide, Crawl stats, Page indexing, Video indexing, AMP, CWV — 2026-11-08 holatida ochiq hodisa yo'q [10].
**System annotations** ham xuddi shu hodisalarni grafikda ko'rsatadi (filtrdan qat'i nazar) [11].

## 3. Grafik vs jadval farqlari — xato emas [2]
Mulk vs sahifa agregatsiyasi (performance-report.md §1), 1 000 qator qisqartirish, anonim so'rovlar, filtr qo'yilganda
yig'indi o'zgarishi, «match + not match ≠ total», vaqt zonasi, GA faqat JS-foydalanuvchilarni ko'radi.

## 4. Amaliy protokol: «tushish» ko'rganda
1. Sana → shu fayl §2 va Data anomalies sahifasi (yangi yozuv bormi). 2. Dashboard: core/spam update bormi
(search-central-policies-2025-2026.md §1). 3. Preliminary kunlar (oxirgi 1–2 kun) hisobga olinmasin. 4. Haftalik
granularlik bilan qayta qarang. 5. Keyin saytga: deploy annotatsiyalari, Page indexing deltalari, 5xx (serverda
unattended-upgrades Postgres restart bursti — bizning «false alarm» ro'yxati), robots/noindex o'zgarishi.
6. Faqat shundan keyin «SEO muammo» deb belgilang.

## 5. Haftalik
- Data anomalies sahifasini ochib yangi sana bormi — 1 daqiqa.
- Performance «last updated» va Page indexing shtampini jurnalga yozish (shtamp qotgan bo'lsa Google tomonida).

## Sources
1. https://support.google.com/webmasters/answer/17011259 — Dates & time zones
2. https://support.google.com/webmasters/answer/17010575 — Troubleshooting data discrepancies
3. https://www.seroundtable.com/google-fresh-index-reporting-42381.html (ikkilamchi)
4. https://support.google.com/webmasters/answer/9205520
5. https://support.google.com/webmasters/answer/7552505
6. https://support.google.com/webmasters/answer/7451001
7. https://support.google.com/webmasters/answer/9049606
8. https://support.google.com/webmasters/answer/9044175
9. https://support.google.com/webmasters/answer/12917991
10. https://support.google.com/webmasters/answer/6211453 — Data anomalies in Search Console
11. https://support.google.com/webmasters/answer/16530728 — Annotations (system annotations)
12. https://searchengineland.com/why-google-search-console-impressions-dropped-interpret-data-463677 (ikkilamchi — `&num=100`, 2025-09)
13. https://www.nua.ie/why-your-google-search-console-impressions-dropped-after-september-11-and-what-it-really-means/ (ikkilamchi; sana 2025-09-10/11)

# Performance report (Search results) — RU interfeysda «Результаты поиска»

> Holat: 2026-11-08. Manba: Search Console Help (EN) + Search Central blog. O'z so'zimiz bilan konspekt; har faktdan
> keyin manba raqami [n] (ro'yxat pastda). So'zma-so'z ko'chirilmagan, bitta qisqa iqtibos bor.

Asosiy hisobot: Google Search'dan kelgan **clicks / impressions / CTR / average position**. Grafik mulk (property)
bo'yicha, jadval esa tanlangan o'lchov bo'yicha agregatlanadi — shuning uchun grafik va jadval yig'indisi farq qilishi
normal [1][4].

## 1. Asosiy raqamlar va qoidalar

| Nima | Qiymat | Manba |
|---|---|---|
| Saqlash muddati | **16 oy** («Search Console keeps data for the last 16 months»); eskisi o'chadi — uzoq tarix uchun BigQuery eksport (api-and-bigquery.md) | [9] |
| Default oraliq | oxirgi 3 oy | [1] |
| Jadval chegarasi | 1 000 qator (ekran ham, eksport ham); qisqartirish hisobotga kelguncha bo'ladi | [1][6] |
| Vaqt zonasi | kunlik/haftalik/oylik — Pacific time; 24 soatlik ko'rinish — brauzer vaqti; hafta = yakshanba–shanba | [3] |
| Yangi ma'lumot | «preliminary» (nuqtali chiziq), bir necha soatda o'zgaradi; GA bilan solishtirganda to'liq ma'lumot odatda 2–3 kunda | [4][6] |
| «Last updated» | ma'lumot bor eng so'nggi SANA (hisobot qayta ishlangan vaqt emas) | [4] |
| Anonim so'rovlar | jadvaldan tashlanadi, grafik yig'indisiga kiradi (so'rov filtri qo'yilmaguncha) | [3][6] |
| Eksport | grafik + jadval; `~` va `-` qiymatlar eksportda 0 bo'ladi; «Share» faqat shu ko'rinishga havola | [1] |

Hisoblash qoidalari [4]: mulk darajasida bir sahifada saytning bir nechta natijasi = **1 impression**, bir so'rovda ikki
sahifaga bosish = **1 click**, pozitsiya = eng yuqori natijaniki; sahifa darajasida har URL alohida. Shuning uchun
«Pages» bo'yicha CTR/pozitsiya mulk darajasidagidan pastroq ko'rinadi — xato emas.

⚠️ Tarixiy taqqoslashda ikki o'lchov-artefakti bor: (1) 2025-05-13…2026-04-27 — impressions kam yozilgan, demak CTR va
**o'rtacha pozitsiya** ham noto'g'ri (rasmiy); (2) 2025-09-10…14 — `&num=100` o'chirilgandan keyin desktop impressions ↓ va
pozitsiya ↑ (ikkilamchi, keng tasdiqlangan). Ikkalasi data-freshness-and-anomalies.md §2 da.

## 2. Search type (qidiruv turi) — 2026-09-24 dan beri Web ikkiga bo'lindi

| Tur | Nima kiradi | Izoh |
|---|---|---|
| **Web: text-based** | oddiy matnli qidiruv; **AI Overviews va AI Mode shu yerda** | AI Mode 2025-06-16 dan yig'indiga kiradi [12]; AI-trafikni alohida bosish-filtri YO'Q [10] |
| **Web: multimodal** | rasm bilan qidiruv: Google Lens, Circle to Search, rasm yuklash, Chrome «Search this image» | 2026-09-24 global; faqat shunday trafik bor saytlarda ko'rinadi; **Queries o'lchovi yo'q**; Gen-AI hisobotida ham bor [1][3][11] |
| Image / Video / News | mos tablar | Discover va Google News — alohida hisobotlar (discover.md) |

Tekshirilmagan: SERoundtable (2026-09-24) J. Mueller'ga tayanib multimodal trafik avval Web yig'indisida bo'lmagan deydi —
rasmiy postda bu aniq aytilmagan [13]. Taqqoslashda sentyabr oxiridan sakrash ko'rsangiz shuni eslang.

## 3. O'lchovlar (dimensions) va Search appearance [3]

- **Query** — anonimlar yashirin; filtr katta-kichik harfga sezgir emas. **Page** — dublikat URL bosishlari kanonikka yoziladi.
- **Country**, **Device** (desktop/tablet/mobile), **Date** (kun/hafta/oy; grafik soatlik ham).
- **Search appearance** — faol turlar: AMP (3 xil), Discussion forums, Education Q&A, Job details/listings, Math solvers,
  Media actions, Merchant listings, Practice problems, Product snippets, Q&A rich results, Recipe (2), Review snippets,
  Subscribed content, Translated results, Videos, Web Stories. **Bekor qilinganlar** (yangi eksportda NULL): Android app,
  Event, **FAQ** (2026-05-07 dan Search'da yo'q), Good page experience, How-to, Learning videos, Product results,
  Special announcements, Web Light. Breadcrumbs, Profile page, AI-funksiyalar — appearance sifatida YO'Q.

## 4. Filtrlar va regex [2]

- Queries/Pages: «containing» / «not containing» = substring (harf registri e'tiborsiz, bo'shliqlar aniq);
  **Custom (regex)** = `Matches` / `Doesn't match`, sintaksis **RE2**, qisman moslik (`^`/`$` bilan bog'lang),
  default case-insensitive — `(?-i)` qo'shsangiz sezgir bo'ladi; bir nechta qiymat `(a|b|c)`.
- Bir nechta sahifa/so'rovni include/exclude qilish mumkin; **bir nechta Search appearance** bo'yicha filtr bo'lmaydi;
  Country/Device'da ko'p qiymat bo'ladi. Date va Search type filtrlarini olib tashlab bo'lmaydi.
- Filtr qo'yilganda yig'indi o'zgaradi (anonim so'rovlar + qisqartirish) — «match + not match ≠ hammasi» normal.

## 5. Taqqoslash (compare) [2][7]

- Bir o'lchovning **ikki qiymati** (ikki davlat, ikki qurilma, ikki sahifa) yoki **ikki sana oralig'i**; jadvalda
  `Difference` ustuni; bir vaqtda **faqat bitta** taqqoslash (yangisi eskisini almashtiradi); kam uchraydigan qiymat `~`.
- **Haftalik/oylik grafik** (2025-12-10, hamma mulklarda): «Daily» ro'yxatidan tanlanadi; sana-taqqoslashda hafta kuni
  siljishini yo'qotadi; eksport fayl/ustun nomlari granularlikka moslashadi. Qisman hafta/oy chekkalarda ko'rinishi mumkin [3].

## 6. Branded / non-branded filtri (2025-11-20 → hamma mos saytlarga 2026-03-11) [8][3]

- Brend nomi, xato yozilishi, brendsiz mahsulot nomlari — **ichki AI-tasnif** (regex emas); xato tasnif bo'lishi mumkin;
  reytingga ta'sir qilmaydi. Faqat **top-level mulk** (URL-prefix/subdomen emas) va yetarli hajm. 16 oylik tarix
  2025-mart'dan. Insights'da «Branded and non-branded traffic» kartasi (recommendations-insights-achievements.md).

## 7. 24 soatlik ko'rinish, izohlar (annotations), AI-konfiguratsiya

- **24 hours**: soatlik grafik, mahalliy vaqt, to'liq bo'lmagan soat nuqtali; eksport mumkin. Sana: 2024-12-12 e'lon,
  eksport 2025-01-07 — ikkalasi ikkilamchi manbadan [14][15]; API'da `hour` o'lchovi rasmiy (api-and-bigquery.md).
- **Annotations** (2025-11-17) [5][16]: grafikda sana ustida o'ng tugma → «Add annotation», ≤120 belgi, mulk uchun
  ≤200 ta, **500 kundan keyin o'chadi**, tahrirlab bo'lmaydi (faqat delete), Owner/Full user qo'shadi, Restricted faqat
  ko'radi; filtrdan qat'i nazar ko'rinadi; **compare rejimida va 24 soatlik ko'rinishda ko'rinmaydi**. System annotations —
  Google'ning o'zi ma'lumot-muammolari uchun qo'yadi. Deploy'lardan keyin qo'yish — bizning odat bo'lsin.
- **AI-powered configuration** («Настройте отчет об эффективности с помощью ИИ») [2][17]: 2025-12-04 e'lon, EKSPERIMENTAL.
  Sarlavhadagi filtr-ikonkasidan ochiladi, oddiy tilda so'rov → taklif qilingan filtr/compare/metrika → tasdiqlash.
  Faqat **Search results** (Discover/News yo'q); **20 so'rov / foydalanuvchi / kun**; mavjud filtrlarni saqlab qo'shadi;
  saralash, eksport, izoh qo'sha olmaydi; noto'g'ri filtr qo'yishi mumkin — tekshiring. Kiritilgan matn o'qitishga
  ishlatilmaydi, PII tozalab vaqtincha loglanishi mumkin. **Mavjudlik** — ikki rasmiy manba ikki xil gapiradi: yordam
  sahifasi (2026-11-08 da o'qildi) — «This feature is currently only visible to a small percentage of Search Console users
  for testing and feedback» [2]; 2025-12-04 blog esa «rolling out … to a limited set of websites» deydi [17]. **Mavjudlik
  darajasi aniq emas: yordam sahifasi 'users' deydi, 2025-12-04 blog esa 'a limited set of websites' — Tekshirilmagan;
  tugma goh bor/goh yo'q bo'lsa ikkala sabab ham mumkin.** SEL Google'ning LinkedIn'da «hammaga ochildi» deganini yozgan —
  sanasi tasdiqlanmadi (sahifa 403) [18]. Jonli kuzatuv: 2026-11-08 da `https://edustats.uz/` (URL-prefix) mulkida tugma
  («Настройте отчет об эффективности с помощью ИИ», filtr-ikonkasi yonida) **ko'rindi**. Tugma «bir bor, bir yo'q» bo'lsa:
  (a) boshqa Google-akkaunt, (b) boshqa mulk, (c) kunlik 20 limit tugagan, (d) eksperiment guruhi — rasmiy sabablar
  ro'yxati yo'q (Tekshirilmagan).

## 8. Bizning saytlar uchun amaliy

- UzExam katalog oilalari uchun regex: `^https://uzexam\.uz/(c|q|sat|ielts|multilevel)/` kabi; `utm_` bo'lgan URL'lar
  Pages'da ko'rinsa — indekslangan UTM-dublikat (ai-traffic-attribution.md §4).
- Haftalik solishtirish: **weekly** granularlik + «Compare last 7 days with previous period»; oylik — monthly.
- Branded filtri uzexam.uz / edustats.uz (domain property) uchun mavjud bo'lishi kerak; subdomen/URL-prefix'da yo'q.
- `utm_source=chatgpt.com` kabi trafik bu hisobotda **hech qachon** ko'rinmaydi — bu Google Search emas.

## Tekshirilmagan
- **AI-konfiguratsiya rollout birligi — foydalanuvchimi, mulkmi?** Yordam sahifasi [2] «small percentage of Search Console
  users», blog [17] «limited set of websites». Ikkalasi rasmiy, bir-biriga zid; qaysi biri amalda — aniqlanmagan. Tekshirish
  usuli: bitta akkaunt bilan 3 mulkni ochib tugma bor-yo'qligini yozish; keyin boshqa akkaunt bilan o'sha mulkni ochish.
- **`&num=100` SERP-parametrining o'chirilishi (2025-09-10…14)** — Google e'lon qilmagan, anomaliyalar sahifasida yo'q, lekin
  keng tasdiqlangan: desktop impressions keskin tushdi, o'rtacha pozitsiya «yaxshilandi» (SEO-vositalar skrapingi hisobdan
  chiqdi). Talqin qoidasi va manbalar — data-freshness-and-anomalies.md §2.
- 16 oy sharti Webmasters yordamining o'zida (o'qilgan 5 sahifa) aniq jumla sifatida topilmadi; manba — Google Analytics
  yordami [9] (rasmiy Google sahifasi).
- 24 soatlik ko'rinish sanalari — faqat ikkilamchi manbalar.

## Sources
1. https://support.google.com/webmasters/answer/7576553 — Performance report (Search results)
2. https://support.google.com/webmasters/answer/17011165 — Advanced filtering and comparison
3. https://support.google.com/webmasters/answer/17011259 — Dimensions and data groupings
4. https://support.google.com/webmasters/answer/17011364 — About the data
5. https://support.google.com/webmasters/answer/16530728 — Annotations
6. https://support.google.com/webmasters/answer/17010575 — Troubleshooting data discrepancies
7. https://developers.google.com/search/blog/2025/12/weekly-monthly-views-search-console
8. https://developers.google.com/search/blog/2025/11/search-console-branded-filter
9. https://support.google.com/analytics/answer/13682862 — GA4 Search Console queries report (16 oy jumlasi)
10. https://developers.google.com/search/docs/appearance/ai-features
11. https://developers.google.com/search/blog/2026/09/web-multimodal-in-sc
12. https://developers.google.com/search/updates (2025-06-16 yozuvi)
13. https://www.seroundtable.com/google-search-console-multimodal-search-type-filter-42156.html (ikkilamchi)
14. https://www.searchenginejournal.com/google-launches-new-24-hours-view-in-search-console/535182 (ikkilamchi)
15. https://searchengineland.com/google-search-console-performance-report-24-hour-view-now-can-be-exported-450255 (ikkilamchi)
16. https://developers.google.com/search/blog/2025/11/custom-chart-annotations
17. https://developers.google.com/search/blog/2025/12/ai-powered-configuration (2025-12-04, N. Yosephian — «limited set of websites»)
18. https://searchengineland.com/google-search-console-ai-powered-configuration-rolling-out-469349 (ikkilamchi, 403)

# Experience va Enhancements: Core Web Vitals, HTTPS, Rich result hisobotlari (Breadcrumbs, Profile page), 2025–2026 bekor qilishlar

> Holat: 2026-11-08. Manba: Search Console Help + Search Central docs/updates (EN). Konspekt; manba raqamlari [n] pastda.

## 1. Core Web Vitals report («Основные интернет-показатели») [1]

| Metrika | Good | Needs improvement | Poor |
|---|---|---|---|
| LCP (eng katta element) | ≤ 2.5 s | ≤ 4 s | > 4 s |
| INP (bosishga javob) | ≤ 200 ms | ≤ 500 ms | > 500 ms |
| CLS (layout siljishi) | ≤ 0.1 | ≤ 0.25 | > 0.25 |

- Manba — **CrUX** real foydalanuvchi ma'lumoti, **oxirgi 28 kun**, 75-persentil; lab-test emas.
- URL'lar **guruhlanadi** (o'xshash shablon); guruh statusi = eng yomon metrika; ma'lumot kam bo'lsa origin (protokol+host)
  guruhiga tushadi; faqat indekslangan URL'lar, namuna.
- **«No data available»** — yangi mulk (CrUX bir necha kun) yoki trafik kam (ayniqsa desktop) — kichik saytlarda normal.
  Guruhga LCP **va** CLS uchun yetarli ma'lumot kerak.
- Mobile/Desktop alohida; «Start Tracking» → 28 kunlik kuzatuv (qayta indekslash emas); muvaffaqiyatsiz bo'lsa «Start new
  validation».
- Biz uchun: edustats.uz (SQLite, 403-anti-scraping) va uzexam.uz (katta HTML) — INP/LCP guruhlari; o'zgartirishdan keyin
  28 kun kuting, oldin «tuzatildi» demang.

## 2. HTTPS hisoboti
URL Inspection'da HTTPS sub-hisobot bor [2]; alohida hisobot tafsiloti o'qilmadi (Tekshirilmagan). Uch saytimiz LE DNS-01
sertifikat bilan — kutilma: hamma URL HTTPS.

## 3. Rich result (Enhancements) hisobotlari — umumiy qoidalar [3]
- Har qo'llab-quvvatlanadigan tur uchun alohida hisobot **Enhancements** bo'limida; Product snippets va Merchant listings —
  **Shopping** bo'limida. Hisobot faqat Google o'sha turdagi **yaroqli markup topganda** paydo bo'ladi.
- Sanoq — **item**lar bo'yicha (sahifa emas), namuna; landing: valid/invalid grafik, critical (item'ni yaroqsiz qiladi) va
  non-critical muammolar jadvali; issue sahifasida first detected, misollar, last crawled.
- «Fix» tugmasi yo'q — manbada tuzating → URL Inspection → Validate (Page indexing kabi ~2 hafta).
- Manual action bo'lsa sahifadagi structured data e'tiborga olinmaydi [4].

### 3.1 Breadcrumbs [4]
`BreadcrumbList` → `itemListElement` (kamida 2 `ListItem`), har birida `position` (1 = boshi), `name`, `item` (URL yoki
`@id`li Thing; oxirgi elementda ixtiyoriy — sahifa URL'i olinadi). Yo'l URL tuzilmasini emas, foydalanuvchi yo'lini aks
ettirsin; bir sahifada bir nechta trail mumkin (JSON-LD massiv). 2025-01-22 hujjat eslatmasi: breadcrumb natijalar faqat
**desktop**da ko'rinadi [5]. Xato nomlari ro'yxati hujjatda yo'q — umumiy structured data xatolari + Unparsable report.

### 3.2 Profile page [6]
Bitta shaxs/tashkilot haqidagi sahifa (muallif sahifasi, forum profili, «About me», xodim sahifasi); do'kon bosh sahifasi
yoki saytga aloqasiz tashkilot sharhi uchun EMAS. Majburiy: `mainEntity` (`Person`/`Organization`) + `name` (yoki
`alternateName`). Tavsiya: `alternateName`, `identifier`, `image` (placeholder emas), `description`, `sameAs`,
`interactionStatistic`, `agentInteractionStatistic`, `dateCreated`/`dateModified`. Hisobot 2023-11 da Discussion forum
bilan birga paydo bo'lgan (ikkilamchi) [7]. Biz uchun: jaysonkhan.com (shaxsiy brend), EduStats staff/muallif sahifalari.

## 4. 2025–2026 structured data bekor qilishlari — hisobot yo'qolsa sabab shu [5]

| Sana | Nima | Bizga |
|---|---|---|
| 2025-06-12 → 2025-09-09 | 7 tur bannerlandi, keyin hujjat o'chirildi: Book actions, **Course info**, Estimated salary, ClaimReview, Learning video, Special announcement, Vehicle listing | EduStats/UzExam'da Course markup bo'lsa — hisobot yo'qolishi normal |
| 2025-11-05 → 2026-01 | **Practice problem** va **Dataset** bosqichma-bosqich o'chdi; Search Console + Rich Results Test qo'llab-quvvatlashi 2026-01 da tugadi; 2026-01-06 hujjat o'chirildi | **UzExam**: test/mashq sahifalarida Practice problem markup bo'lsa — olib tashlash, hisobotning yo'qolishi xato emas |
| 2026-05-07 / 2026-05-08 / 2026-06-15 | **FAQ** rich result Search'dan yo'qoldi → impressions tushdi; hujjat 06-15 da o'chirildi; API `searchAppearance` FAQ — 2026-08 deprecation | FAQ schema'li sahifalarda «FAQ rich results» appearance NULL bo'ladi; CTR taqqoslashda hisobga oling |
| 2026-03-24 | Discussion Forum va Q&A Page markup'iga qo'shimcha property'lar | UzExam forum/savol-javob sahifalari uchun dolzarb |
| 2026-07-24 | Review snippet: soxta/oshkor etilmagan rag'batli sharhlar qoidasi | EduStats universitet sharhlari |
| 2026-09-16 | «Search profile badge»ni saytga qo'shish qo'llanmasi | jaysonkhan.com uchun ko'rib chiqish |

Performance report'dagi bekor qilingan Search appearance ro'yxati (FAQ, How-to, Event, Product results, Learning videos,
Special announcements, Web Light, Good page experience, Android app) — performance-report.md §3 [8].

## 5. Shopping / Merchant — bizga tegishli emas
Product snippets, Merchant listings, Shipping/returns sozlamalari — e-commerce uchun [3]; uch saytimizda yo'q (Vaygo/
SellerSpree test maqomida, GSC-mulk ochilmagan — egasi 2026-10-25 qarori).

## 6. Haftalik tekshiruv (shu mavzu)
- CWV: Poor guruhlar soni (mobile) o'zgarmaganmi; «No data» bo'lsa — kutish.
- Enhancements: har hisobotda **Invalid** items ↑ yoki Valid ↓ — deploy'dan keyin ayniqsa (template o'zgarishi).
- Yangi turdagi hisobot paydo bo'lsa (masalan Discussion forum) — markup biz atay qo'shganmi, tekshirish.

## Sources
1. https://support.google.com/webmasters/answer/9205520 — Core Web Vitals report
2. https://support.google.com/webmasters/answer/9012289 — URL Inspection (HTTPS sub-report)
3. https://support.google.com/webmasters/answer/7552505 — Rich result status reports
4. https://developers.google.com/search/docs/appearance/structured-data/breadcrumb
5. https://developers.google.com/search/updates — Latest documentation updates
6. https://developers.google.com/search/docs/appearance/structured-data/profile-page
7. https://www.seroundtable.com/google-profile-page-discussion-forum-structured-data-search-console-reports-36457.html (ikkilamchi)
8. https://support.google.com/webmasters/answer/17011259 — Dimensions and data groupings

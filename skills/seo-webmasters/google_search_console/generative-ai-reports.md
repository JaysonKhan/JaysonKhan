# Generative AI performance reports + Search generative AI control — RU: chap menyu «Эффективность → Генеративный ИИ», sahifa «Функции на основе генеративного ИИ (Beta)»

> Holat: 2026-11-08. Manba: Search Console Help + Search Central blog (EN). Konspekt; manba raqamlari [n] pastda.

## 1. Xronologiya (nima qachon o'zgardi)

| Sana | Voqea | Manba |
|---|---|---|
| 2025-03-05 | AI Mode Search Labs'da; robots meta hujjatiga AI Mode qo'shildi | [8] |
| 2025-05-21 | «AI features and your website» hujjati: AI Overviews/AI Mode uchun qo'shimcha talab yo'q, trafik **Web** turida | [8][6] |
| 2025-06-16 | AI Mode ma'lumotlari Performance report yig'indisiga kira boshladi (alohida filtr yo'q) | [8] |
| 2026-06-03 | **Search Generative AI performance reports** e'lon qilindi — avval saytlarning bir qismiga | [1] |
| 2026-08-31 | Hisobotlar ham, **Search generative AI control** ham «all websites worldwide» | [2][3][4] |
| 2026-08-13…17 | Logging xatosi: Gen-AI (Search) impressions kam ko'rsatildi; 08-21 tiklandi | [5] |
| 2026-09-24 | Gen-AI hisobotida ham «Web: multimodal» search-type filtri | [7] |

## 2. Hisobot nimani ko'rsatadi (Search) [2]

Interfeys (jonli, edustats mulki, 2026-11-08): chap menyu punkti **«Эффективность → Генеративный ИИ»**; sahifa yo'li
«Эффективность › Функции на основе генеративного ИИ (Beta)»; brauzer-sarlavhasi «Эффективность функций на основе
генеративного ИИ в Поиске»; URL `/performance/search-analytics/ai?resource_id=<mulk>`; karta «Всего показов»; filtr
«Тип поиска: Веб-поиск (текст)»; tablar «Страницы / Страны / Устройства / Дни».

- **Qamrov:** AI Overviews + AI Mode (ro'yxat kengayishi mumkin); Search Labs tajribalari KIRMAYDI; Discover uchun alohida hisobot.
- **Metrika: faqat impressions** — saytingiz havolasi gen-AI funksiyasida foydalanuvchiga ko'rsatilgan soni. Clicks, CTR,
  position **yo'q** (Google «vaqt o'tishi bilan qo'shimcha metrikalar» va'da qiladi [1]).
- **O'lchovlar:** Pages (redirect'dan keyingi yakuniy URL → kanonik), Countries, Devices (faqat Search), Dates (kun/hafta/oy;
  blog soatlikni ham aytadi [1]); Search type: Web text-based / Web multimodal. **Queries yo'q.**
- **Bog'liqlik:** bu ma'lumot Performance report'dagi **Web** turining ichida ham bor — ya'ni Web impressions'ning qanchasi
  AI-funksiyalardan ekanini shu yerdan bilasiz; bosishlar esa faqat Web'da, ajratib bo'lmaydi.
- **Cheklovlar:** sayt yetarli gen-AI impressions olmasa hisobot **umuman ko'rinmaydi**; control'da Exclude qilingan saytda
  ma'lumot yo'q; 1 000 qator va sana cheklovlari Performance report bilan bir xil; eksport bor (`~`/`-` → 0).
- Pacific time; yangi kunlar preliminary (nuqtali).

## 3. Discover varianti [3]

Impression = havola ekranga **scroll qilib kelganda** (karuselda ham), sessiyada bir marta; Pages = manba sahifaning
kanonik URL'i (kanonik mulkdan tashqarida bo'lsa ko'rinmaydi); Countries; Dates. Yetarli impressions bo'lmasa ko'rinmaydi;
chegaradan past kunlar grafikda yashirin, lekin yig'indiga kiradi; bir ro'yxatda bir mulkning bir nechta natijasi alohida
sanaladi. Discover gen-AI logging xatolari: 2026-06-24, 2026-08-13 [5].

## 4. Search generative AI control — Settings → Search generative AI [4]

| Variant | Ma'nosi |
|---|---|
| **Include** (default) | havolalar/kontent AI Overviews, AI Mode, Discover gen-AI'da chiqishi mumkin; impressions va trafik keladi |
| **Exclude** | havola sifatida ham, javobni «grounding» qilish uchun ham ishlatilmaydi; «You won't receive any traffic or impressions from these features» |
| **Inherit from parent** | eng yaqin qo'lda sozlangan ota-mulkdan oladi; bo'lmasa top-level domen mulkidan |

- Oddiy reytingga/indekslashga signal **emas**; Merchant Center/Ads tanlovlarini bekor qilmaydi; Exclude 1–2 kunda
  (ba'zan ko'proq) kuchga kiradi; **AI-o'qitishga ta'sir qilmaydi** — buning uchun `Google-Extended` (robots.txt).
- Bola-mulk otani bekor qilsa, top-level egasi xabardor qilinadi. Butunlay chiqarish — faqat `noindex`.
- Bizning qaror: **Include** qolsin — trafik manbai; o'zgartirishdan oldin Gen-AI hisobotidagi impressions ulushiga qarang.

## 5. AI Overviews / AI Mode trafigi qanday hisoblanadi [6][9]

- Rasmiy: AI Overviews va AI Mode trafigi umumiy qidiruv trafigiga kiradi, Performance report'da **Web** turi.
- Pozitsiya/impression'ning AI-blok ichidagi aniq qoidalari o'qilgan sahifalarda ochilmagan (ai-features sahifasi alohida
  «how AI features are counted» hujjatiga ishora qiladi) — Tekshirilmagan.
- Nazorat: `nosnippet`, `data-nosnippet`, `max-snippet`, `noindex` — Search'da ko'rinishni; `Google-Extended` — o'qitish/grounding
  (boshqa Google tizimlarida); Search generative AI control — Search'dagi gen-AI funksiyalarini.
- Optimizatsiya qo'llanmasi (2026-05-15): yangi fayl/markup/llms.txt/Markdown **kerak emas** — «You don't need to create new
  machine readable files…» [9]; shart: indekslangan + snippet'ga yaroqli + control'da Include.

## 6. Nega «bir bor, bir yo'q» bo'lishi mumkin (rasmiy qoidalar asosida)

1. Hisobot faqat **yetarli** gen-AI impressions bo'lsa ko'rsatiladi — kichik/o'zbek-tilli mulklarda chegaradan tushib qolishi mumkin [2].
2. Discover varianti 2026-11-08 da ham «access is being rolled out over time» deydi [3].
3. Logging xatolari (08-13…17) vaqtincha chuqurlik hosil qilgan [5].
4. Boshqa Google-akkaunt / bola-mulk (URL-prefix) ochilgan bo'lsa qamrov boshqa.

## 7. Bizning saytlar uchun

- uzexam.uz / edustats.uz / jaysonkhan.com — har biri uchun: hisobot bormi? bo'lsa haftalik: top Pages, country (UZ/RU),
  device; Web clicks bilan birga ko'rib «AI impressions o'sdi, clicks tushdi» naqshini kuzatish.
- Hisobot yo'q bo'lsa — bu «xato» emas, chegara; Web impressions o'sishi bilan paydo bo'ladi.
- AI Overviews: O'zbekiston va o'zbek/rus tillari rasmiy ro'yxatda — support.google.com/websearch/answer/14901683; AI Mode:
  O'zbekiston + uzbek/russian — support.google.com/websearch/answer/16011537 (ikkalasi 2026-11-08 da o'qildi) [10][11].
  Hajmni hisobotning o'zidan (Countries=UZ) oling.
- Ma'lumot boshlanish sanasi: uchinchi tomon 2026-05-18 deydi, rasmiy sahifalarda yo'q — Tekshirilmagan.

## Sources
1. https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports
2. https://support.google.com/webmasters/answer/16984139 — Generative AI performance report (Search)
3. https://support.google.com/webmasters/answer/16983858 — Generative AI performance report (Discover)
4. https://support.google.com/webmasters/answer/16908024 — Search generative AI control
5. https://support.google.com/webmasters/answer/6211453 — Data anomalies in Search Console
6. https://developers.google.com/search/docs/appearance/ai-features
7. https://developers.google.com/search/blog/2026/09/web-multimodal-in-sc
8. https://developers.google.com/search/updates — Latest documentation updates (2025-03-05, 2025-05-21, 2025-06-16)
9. https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
10. https://support.google.com/websearch/answer/14901683 — AI Overviews: mamlakatlar (Uzbekistan) va tillar (Uzbek, Russian)
11. https://support.google.com/websearch/answer/16011537 — AI Mode: mamlakatlar (Uzbekistan) va tillar (Uzbek, Russian)

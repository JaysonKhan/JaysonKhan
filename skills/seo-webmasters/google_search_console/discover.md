# Discover: performance report + moslik + 2026 Discover core update — RU: «Рекомендации» (yulduzcha ikonka)

> Holat: 2026-11-08. Manba: Search Console Help + Search Central docs/blog (EN). Konspekt; manba raqamlari [n] pastda.
> Diqqat: RU interfeysda Discover hisoboti «Рекомендации» deb tarjima qilingan — Overview'dagi Recommendations kartalari
> bilan adashtirmang (recommendations-insights-achievements.md).

## 1. Hisobot qachon ko'rinadi
- Mulk **oxirgi 3 oyda** Discover'da minimal impressions'ga yetgandagina [1]; sahifa darajasida ham minimal chegara [1][2].
  Chegara raqami e'lon qilinmagan. Ko'rinmasa — xato emas, trafik yo'q.
- Discover trafigi so'rovsiz, Google «proaktiv» ko'rsatadi — Search'dan kamroq bashorat qilinadi; Google uni «qo'shimcha»
  deb hisoblashni maslahat beradi [3].

## 2. Hisobot mazmuni [2]

| Element | Qiymat |
|---|---|
| Metrika | impressions, clicks, CTR — **position yo'q** |
| O'lchovlar | Page, Country, Date, Discover appearance (AMP articles, News Showcase, Web Stories, Videos) — **query va device yo'q** |
| Impression qoidasi | element ekranga **scroll qilib kelganda** (karusel ham); sessiyada bir marta; Web Story'da keyingi hikoya ochilsa ham impression |
| Attributsiya | kanonik URL'ga (landing emas) — dublikatlar 0 ko'rsatadi |
| Vaqt | Pacific time; 24 soatlik ko'rinish — brauzer vaqti; bugungi/kechagi preliminary |
| Jadval | 1 000 qator; page regex RE2, qisman, case-insensitive (`(?-i)`), «Exact URL» case-sensitive |
| Tarix | 16 oy (Discover hujjati: «last 16 months» chegaraga yetgach) [3] |
| Chrome | Chrome'dagi Discover trafigi shu hisobotda (2021-02 dan) [4] |

Gen-AI (Discover) alohida hisobot — faqat impressions (generative-ai-reports.md §3).

## 3. Moslik va eng yaxshi amaliyot [3]
- Indekslangan + Discover kontent-siyosatiga mos sahifa **avtomatik** mos; maxsus teg/structured data shart emas;
  moslik ≠ ko'rsatilish.
- Rasm: kamida **1200 px** eni, >300 000 piksel, 16:9; `max-image-preview:large` (yoki AMP); `og:image` / schema primary image;
  logo/matnli rasm emas.
- Yaxshi ishlaydi: o'z vaqtidagi, hikoya-uslub, noyob fikr; sport/salomatlik/ko'ngilochar/lifestyle qiziqishlari; eski lekin
  foydali kontent ham. Chiqmaydi: ariza/forma/petitsiya/kod repozitoriylari, kontekstsiz satira, shok-kontent.
- Taqiq: clickbait, chalg'ituvchi sarlavha/rasm, ma'lumotni atay yashirish, sensatsiya. Umumiy sifat — «helpful, reliable,
  people-first» hujjati; sahifa tajribasi muhim.
- «Follow» funksiyasi bo'yicha ko'rsatma 2025-11-19 da hujjatdan olib tashlangan [5].

## 4. 2026-02-05 — February 2026 Discover core update [6][7]
- Discover'dagi maqolalarni tanlovchi tizimlarga keng yangilanish: **foydalanuvchi davlatidagi** saytlardan ko'proq mahalliy
  kontent, kamroq sensatsiya/clickbait, ko'proq chuqur/original/o'z vaqtidagi kontent; ekspertiza **mavzu bo'yicha**
  baholanadi (bir bo'limda ekspert sayt shu bo'limda chiqadi).
- Avval **AQSh, ingliz tili**; «months ahead» da hamma davlat/tillarga. Status dashboard'da davomiylik 21 kun 17 soat
  (2026-02-05 boshlangan) [7]. O'zbekiston/o'zbek tiliga qachon yetgani — e'lon topilmadi (Tekshirilmagan).
- Tavsiya: core update qo'llanmasi + «Get on Discover» sahifasi; ba'zi saytlar o'sadi/tushadi, ko'pi o'zgarmaydi.

## 5. 2026 Discover ma'lumot-anomaliyalari [8]
2026-05-07…08, 05-21, 06-24, 08-13 — logging xatolari: Discover (va gen-AI Discover) clicks/impressions kam ko'rsatilgan.
Grafikdagi bir kunlik chuqurliklarni shu sanalar bilan solishtiring, «tuzatish» qidirmang.

## 6. Bizning saytlar
- **EduStats** (universitet yangiliklari, reytinglar, «yonalish» sahifalari) — Discover uchun eng realistik nomzod: katta
  `og:image` (≥1200 px), `max-image-preview:large`, sarlavhalarda clickbait'siz aniqlik. Hisobot paydo bo'lsa — haftalik
  Pages + Country.
- **UzExam** — test/mashq sahifalari Discover formatiga mos emas; blog/qo'llanmalar (SAT sanalari, IELTS yangiliklari)
  nomzod. **jaysonkhan.com** — portfolio, Discover kutilmaydi.
- `max-image-preview:large` ni `robots` meta orqali qo'yish — texnik vazifa (uch saytda ham tekshiruv).

## Sources
1. https://support.google.com/webmasters/answer/10268906 — How are you performing on Google?
2. https://support.google.com/webmasters/answer/9216516 — Performance report (Discover)
3. https://developers.google.com/search/docs/appearance/google-discover
4. https://developers.google.com/search/blog/2021/02/search-console-performance-discover-chrome (qidiruv-xulosa orqali)
5. https://developers.google.com/search/updates (2025-11-19)
6. https://developers.google.com/search/blog/2026/02/discover-core-update
7. https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history
8. https://support.google.com/webmasters/answer/6211453 — Data anomalies

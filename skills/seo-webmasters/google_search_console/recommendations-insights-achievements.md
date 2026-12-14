# Overview kartalari: Recommendations, Insights («Статистика»), Achievements («Достижения»)

> Holat: 2026-11-08. Manba: Search Console Help + Search Central blog (EN). Konspekt; manba raqamlari [n] pastda.
> Egasining 2-savoli («bir ishlab, bir ishlamayapti») — §1.3 va §4.

## 1. Recommendations (Overview sahifasidagi tavsiya-kartalar)

### 1.1 Nima
Saytingiz ma'lumotidan chiqarilgan **amaliy** takliflar; har birida «call to action» (tegishli hisobotga olib boradi).
Ixtiyoriy — bajarmasangiz jarima yo'q [1]. Uch tur [1]:

| Tur | Ma'nosi |
|---|---|
| Issues | tuzatsa bo'ladigan muammo |
| Opportunities | trafikni oshirishi mumkin bo'lgan imkoniyat |
| Configuration | ishni osonlashtiradigan sozlama |

### 1.2 Tarix
2024-08-05 e'lon, «experimental», bosqichma-bosqich [2]; ikkilamchi manbalar bo'yicha 2024-12 … 2025-01 da «hamma
foydalanuvchilarga» yetdi [3]. 2025–2026 da alohida kengaytirish e'loni topilmadi.

### 1.3 Mavjudlik qoidasi (rasmiy) — nega karta goh bor, goh yo'q
- GSC tavsiyani **faqat e'tiborga loyiq narsa bo'lganda** ko'rsatadi [1].
- Tavsiyalar **muntazam yangilanadi** — eskirishi yoki o'zgarishi mumkin [1]; ya'ni karta yo'qolishi = muammo hal bo'lgan
  yoki dolzarbligini yo'qotgan, «funksiya o'chdi» emas.
- Yordam sahifasida mulk-mosligi, «cheklangan vaqt», «dismiss» tugmasi, yangilanish jadvali va **AI** so'zi YO'Q — demak
  «AI tavsiya» degan rasmiy narsa yo'q; kartalar Google Search tizimlari ma'lumotidan (indekslash, crawl, performance) [2].
- Google launch postida: to'liq rollout'dan keyin ham faqat tavsiya bor bo'lganda ko'rsatiladi [3].

### 1.4 Biz uchun
Karta chiqsa — skrinshot + annotatsiya (performance-report.md §7) va bajarilgan/rad etilgan deb `weekly-checklist.md`
jurnaliga yozish. Karta yo'qligi — tekshiruv ro'yxatidan ozod qilmaydi (manual actions, CWV, sitemap).

## 2. Insights («Статистика») — 2025-06-30 dan asosiy interfeys ichida

- Eski alohida «Search Console Insights (beta)» o'rniga asosiy GSC ichidagi hisobot; bosqichma-bosqich — yordam sahifasi
  hamon «may not be available to everyone» deydi [4][5].
- Kartalar [4]: **Clicks and impressions** (davr va trend); **Your content** (top / trending up / trending down sahifalar);
  **Queries leading to your site** (top / up / down; katta hajmli saytlarda **Query groups**); **Top countries**;
  **Branded and non-branded traffic** (AI-tasnif, sub-mulk va kam impressions'li saytlarda yo'q); **Additional traffic
  sources** (Image/Video/News/Discover); **Social channel insights (experimental)** — avtomatik aniqlangan YouTube/Instagram/
  TikTok kanallari, o'zingiz tanlay olmaysiz, menyudan olib tashlash mumkin.
- Trend qoidasi: bosishlar **absolyut** o'zgarishi bo'yicha (foiz emas); «View more» — 20 tagacha; elementga bosilsa
  Performance report o'sha filtr + sana bilan ochiladi; guruh yig'indisi Performance bilan teng bo'lishi kerak [4].
- **Query groups** (2025-10-27): o'xshash so'rovlar (variant, xato yozuv) AI bilan guruhlanadi, vaqt o'tishi bilan
  o'zgarishi mumkin; faqat **katta so'rov hajmi** bo'lgan mulklarda; reytingga ta'sir qilmaydi [6].
- **Social channels** tajribasi (2025-12-08) → 2026-07 da «Platform properties» (Instagram/TikTok/X/YouTube) alohida mulk
  turi bo'ldi (changelog.md) [7].

## 3. Achievements («Достижения»)

- Alohida hisobot; maqsad — o'sishni «nishonlash», yordam sahifasi ochiq aytadi: reyting tizimlarini aks ettirish uchun
  mo'ljallanmagan [8].
- **Bosishlar** asosida: tizim bitta «in progress» yutuqni tanlaydi (misol: 28 kunda birinchi marta 50 click); unga bosilsa
  oldingi 28 kun bilan taqqoslash + Insights havolasi; **Achieved** — erishilganlar (badge). Erishilganda **email** keladi [8].
- Yangi mulkda ~28 kun ma'lumot to'planishi kerak; bo'sh bo'lsa keyinroq qarang [8]. Rasmiy mos-lik mezonlari yo'q.
- Tarix: 2025-06-30 Insights posti «o'tgan yutuqlar yon panelga chiqadi» degan [5]; alohida hisobot sifatida 2025-09
  (SEJ — ikkilamchi) [9]. Chegaralar (50, 100, …) qanday tanlanishi — hujjatlashtirilmagan (Tekshirilmagan).

## 4. «Bir bor, bir yo'q» — jamlangan sabablar

| Element | Nega ko'rinmasligi mumkin | Manba |
|---|---|---|
| Recommendation kartasi | tavsiya yo'q / eskirgan; muntazam qayta hisoblanadi | [1] |
| Insights hisoboti | bosqichli rollout; sub-mulk | [4] |
| Branded/non-branded karta va filtr | top-level mulk emas yoki kam impressions | [4][10] |
| Query groups | so'rov hajmi kichik | [6] |
| Social channel insights | GSC kanalni avtomatik topmagan | [4] |
| Achievements | <28 kun ma'lumot / yangi mulk | [8] |
| AI-config tugmasi | foydalanuvchi-darajali eksperiment, 20/kun | performance-report.md §7 |
| Gen-AI hisoboti | yetarli impressions yo'q | generative-ai-reports.md §6 |

## 5. Biz uchun amaliy
- Haftada bir: Overview (Recommendations), Insights «trending down» sahifalar (tez reaksiya), «Queries trending up» —
  kontent g'oyasi (UzExam: yangi fan/yo'nalish so'rovlari; EduStats: universitet nomlari).
- Achievements email'larini filtrga tushirmang — ular «click-milestone» signali, lekin KPI emas.

## Sources
1. https://support.google.com/webmasters/answer/15107108 — Recommendations in Search Console
2. https://developers.google.com/search/blog/2024/08/search-console-recommendations (qidiruv-xulosa orqali)
3. https://searchengineland.com/?p=448631 va https://seroundtable.com/google-search-console-recommendations-live-38479.html (ikkilamchi)
4. https://support.google.com/webmasters/answer/16308503 — Insights report
5. https://developers.google.com/search/blog/2025/06/search-console-insights
6. https://developers.google.com/search/blog/2025/10/search-console-query-groups
7. https://developers.google.com/search/blog/2025/12/social-channels-search-console (qidiruv-xulosa orqali)
8. https://support.google.com/webmasters/answer/16543604 — Achievements in Search Console
9. https://www.searchenginejournal.com/google-search-console-adds-achievements-report-to-track-milestones/556146/ (ikkilamchi)
10. https://developers.google.com/search/blog/2025/11/search-console-branded-filter

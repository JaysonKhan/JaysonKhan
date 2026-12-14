# AI Performance hisoboti (Copilot / Bing AI javoblaridagi iqtiboslar)

> Holat: 2026-11-08. Manbalar: Bing Webmaster blog (2026-02-10, 2026-06-16, 2026-10-13), Microsoft Advertising blog
> (2026-03-23), rasmiy help-sahifa `ai-performance-9f8e7d6c` (Chrome orqali o'qildi 2026-11-06), bizning WMT
> hisobotlarimiz (uzexam.uz / edustats.uz / jaysonkhan.com, 2026-08-08…2026-11-05 oynasi).

## 1. Nima o'lchaydi, nima o'lchamaydi

| Metrika | Ma'nosi (rasmiy ta'rif) |
|---|---|
| **Total Citations** | Tanlangan davrda kontentimiz AI-javobda **ko'rinadigan manba** sifatida necha marta ko'rsatilgani. O'rin/rank emas |
| **Cited pages / Avg. Cited Pages** | Bir kunda iqtibos olgan unikal sahifalar soni / davr bo'yicha kunlik o'rtacha |
| **Grounding query** | AI javob tuzishda kontentimizni **olib kelishda ishlatgan kalit ibora** — foydalanuvchi prompt'i EMAS, guruhlangan qisqa ibora («solar panels» kabi) |
| **Pages** | URL bo'yicha iqtibos soni; bitta query → ko'p sahifa, bitta sahifa → ko'p query bo'lishi mumkin |
| **Citation Share** (preview) | Shu grounding query uchun barcha saytlarga berilgan iqtiboslar ichida bizning ulushimiz (%). Raqobatchi domenlarni **ko'rsatmaydi** |
| **Intent** (preview) | Query niyati — AI/ML klassifikator. Taksonomiya: Informational, Media, Navigational, Commercial, Learn and Solve, Research, Live Event, Local, Comparison, Planning, Utility, Creation, Conversational, Other |
| **Topic** (preview) | Bir nechta grounding query'ni birlashtiruvchi mavzu-klaster («Tutoring & Test Prep» kabi) |
| **Compare** (preview) | Oldingi davrni shu grafikka ustma-ust qo'yish (joriy — tutash, oldingi — punktir chiziq); standart «oldingi 30 kun» yoki ixtiyoriy ikki oraliq |

- **Qamrov:** Microsoft Copilot, Bing'dagi AI-xulosalar va «tanlangan hamkor integratsiyalar». UI'da yorliq: «Citation
  sources: Microsoft Copilots and Partners». ChatGPT / Perplexity / Gemini **kirmaydi** (ular grounding-loglarini
  Microsoft'ga bermaydi — SEJ 2026-05-21, ikkilamchi manba; rasmiy sahifa faqat «supported AI surfaces» deydi).
- **Klik yo'q.** Rasmiy FAQ: «Do citations represent clicks or traffic? No». Kliklar faqat Search Performance'da (u yerda
  Copilot kliklari «Web and Chat» manbasiga qo'shilgan, alohida ajratilmaydi — qarang `search-performance-and-ai-attribution.md`).
- **Namuna (sample), to'liq log emas:** kam/siyrak iqtiboslar ko'rinmasligi mumkin; har xil ko'rinishlar (pages / queries /
  vaqt-qatori) yig'indisi mos kelmasligi normal; query va page turli vaqt-oynalarda namuna olinadi — filtr yo'nalishiga
  qarab raqam farq qiladi (rasmiy FAQ).
- Yangilanish **har kuni**, qisqa kechikish bilan. Oynalar: 7 kun / 30 kun / 3 oy / custom (help), UI'da 6 oy ham bor
  (2026-11-06). Eksport: CSV/Excel (grounding query, page, vaqt-qatori); eksport joriy filtrni hurmat qiladi.
- Faqat indekslashga yaroqli kontent; robots.txt va boshqa boshqaruvlar hurmat qilinadi.

## 2. Xronologiya (nima yangi, 2026)

| Sana | O'zgarish | Manba |
|---|---|---|
| 2026-02-10 | **Public preview**: Total Citations, Avg Cited Pages, Grounding Queries (sample), Pages, trend | https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/ |
| 2026-03-23 | **Grounding Query ↔ Page mapping**: query tanlansa — uning sahifalari, sahifa tanlansa — uning query'lari (bir vaqtda ikkala filtr emas; eksport filtrga bog'liq) | https://about.ads.microsoft.com/en/blog/post/march-2026/the-ai-performance-dashboard-your-view-into-where-your-brand-appears-across-the-ai-web |
| 2026-04-28 | SEO Week'da 4 funksiya **oldindan ko'rsatildi** (citation share, intent, topic, GEO-tavsiyalar) — o'shanda hali chiqmagan | https://www.seroundtable.com/bing-webmaster-tools-new-ai-reporting-41227.html (ikkilamchi) |
| 2026-06-16 | **Intents, Topics, Citation Share, Compare** — preview, global rollout; AI Performance'ga fikr-mulohaza dialogi | https://blogs.bing.com/search/June-2026/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare |
| 2026-10-13 | **Topics Portfolio (Beta)** — mavzu-portfel + «Opportunity Queries» (raqobatchilar iqtibos olgan, biz yo'q) | https://blogs.bing.com/webmaster/2026/10/introducing-topics-portfolio-beta-in-ai-performance/ |

«GEO-focused recommendations» (SEO Week'da va'da qilingan) — 2026-11-06 holatida Recommendations ustuni «SEO/GEO error
type» deb nomlangan, lekin alohida GEO-qoida ko'rmadik (Tekshirilmagan: qaysi qoidalar «GEO» hisoblanadi).

## 3. Topics Portfolio (Beta) — nimani ko'rsatadi, qachon chiqadi

- Tab «Citations & Pages» yonida, **faqat sayt uchun yetarli ma'lumot bo'lsa** («If there is sufficient data for your
  site»). Kichik saytlar uchun mavzular kam yoki umuman bo'lmasligi mumkin. **Bizda:** uzexam.uz va edustats.uz'da tab
  ko'rinadi (edustats'da 6 ta grounding query bilan ham), jaysonkhan.com'da (0 iqtibos) **yo'q** — bu «goh bor, goh yo'q»
  savoliga javob: chegara = saytning AI-qidiruvdagi faolligi, sozlama emas.
- Mavzu jadvali: **Topic**, **Topic Size** (davrdagi barcha saytlar bo'yicha taxminiy iqtibos yig'indisi = talab),
  **Sites Cited** (nechta sayt — raqobat zichligi), **Queries** (distinkt grounding query'lar), **Top Opportunity Queries**
  (boshqa saytlar iqtibos olgan, biz yo'q; hajmlar **diapazon** sifatida).
- Mavzu sahifasi: 3 KPI (Topic Size, bizning iqtiboslar, query soni) + «Your Grounding Queries» + «Opportunity Queries».
- Oyna: 1 / 2 / 3 oy. Tasnif AI tomonidan — xato bo'lishi mumkin; brend-so'rovlar ham «opportunity» bo'lib chiqishi mumkin;
  raqamlar «directional» (yo'naltiruvchi), aniq hisob emas. Qatorlarda 👍/👎 fikr tugmalari bor.
- Tavsiya qilingan ish tartibi (rasmiy post): iqtiboslar jamlangan mavzudan boshlash → opportunity query'lar bo'yicha
  pastga tushish → fikr bildirish.

## 4. «Goh ishlaydi, goh yo'q» — rasmiy mavjudlik qoidalari

| Holat | Sabab (rasmiy) |
|---|---|
| Grounding queries jadvali bo'sh | Tanlangan davrda agregat iqtibos faolligi kam — «expected, not a penalty» |
| Topics Portfolio tabi yo'q | Yetarli ma'lumot yo'q (sayt darajasida) |
| Intent/Topic ustuni «—» | Klassifikator yorliq bermagan yoki «potentially unsafe» query filtrlangan (UI izohi: «Intent and topic labels are AI generated and can filter potentially unsafe queries») — edustats'da «cyber university» shunday |
| Raqamlar kundan kunga o'zgaradi | Talab, kontent yangiligi, model yangilanishi, hamkor-refresh sikli; «Results may be refined as additional data is processed» |
| Compare bo'sh | Oldingi davr ma'lumoti yo'q (yangi qo'shilgan sayt) |
| Hamma narsa preview | Intents/Topics/Citation Share/Compare — preview; Topics Portfolio — beta; sanasiz GA |

## 5. Bizning raqamlar (2026-08-08 → 2026-11-05, 90 kun; o'qilgan 2026-11-06)

| Sayt | Citations | Avg cited pages/kun | Grounding queries | Topic Portfolio |
|---|---|---|---|---|
| uzexam.uz | **17.2K** | 24 | 141 | bor (7 mavzu, 50 opportunity query) |
| edustats.uz | 1.1K | 4 | 6 | bor |
| jaysonkhan.com | 0 | 0 | 0 | yo'q |

uzexam top grounding query'lar (iqtibos / Citation Share / intent / topic): «ingliz tilidan testlar» 1.6K / **11.82 %**
/ Learn and Solve / Language Courses & Tutoring · «ingliz tili test» 670 / 20.77 % · «ingliz tili test savollari»
625 / 25.03 % · «the origins of tennis ielts reading» 552 / **73.21 %** / Informational / Tutoring & Test Prep ·
«a study of introvert and extrovert characters» 489 / 37.56 % / Research · «biologiya fanidan testlar» 292 / 12.28 % ·
«the economic effect of climate ielts reading» 246 / 58.71 %. 141 query'ning ko'pi — IELTS Reading passage nomlari
(Tutoring & Test Prep) + o'zbekcha «… testlar» so'rovlari. Kunlik iqtiboslar sentyabr oxirida 350–430 cho'qqi,
noyabr boshida 100–250.

**uzexam Topics Portfolio (Beta), o'qilgan 2026-11-06.** Oynalar: «1M (Sep)», «2M (Aug–Sep)», «3M (Jul–Sep)» —
ya'ni portfel ma'lumoti **taxminan bir oy kechikadi** (noyabrda eng yangi oy — sentyabr). 7 mavzu (Topic Size /
Sites Cited / Queries): Tutoring & Test Prep 10M–50M / 10K–50K / 50K–100K · Language Proficiency Exams 10M–50M /
10K–50K / 10K–50K · University Rankings & Reviews 10M–50M / 10K–50K / 50K–100K · **Education 500M–1B / 100K–500K /
500K–1M** · Language Courses & Tutoring 10M–50M · Online Universities & Distance Learning 5M–10M / 5K–10K / 10K–50K ·
University Programs & Majors 10M–50M / 10K–50K / 50K–100K. «Top Opportunity Queries» — 50 ta; birinchi o'nlik:
**duolingo english test 5K–10K**, duolingo test, ielts reading, bachelor's degree, ielts listening, ielts registration,
ielts reading test, toefl test, toefl exam, ielts test (har biri 1K–5K). Izoh: «Topics and opportunity queries are
personalized based on your context». Bizga aniq nomzodlar: Duolingo English Test sahifasi/qo'llanmasi (bizda yo'q),
IELTS registration/listening landinglari, TOEFL kirish sahifasi.

edustats: «bulung'ur tumani 18-maktab» 84 / 37.33 % (K-12 Education), «yangi asr universiteti» 16 / 72.73 %,
«diplomatiya universiteti kirish ballari 2025» 8 / 100 %, «filologiya kirish ballari» 7 / 100 %, «cyber university» 5 /
13.16 % (yorliqsiz), «osiyo texnologiyalar universiteti» 3 / 60 %.

### 5a. 2026-11-16 o'lchovi (30D Compare: 17.10–13.11 vs 17.09–16.10)
| | Iqtiboslar | Avg. cited pages |
|---|---|---|
| uzexam | **4,4K** (oldin 7,8K, **−44 %**) | 21 (28) |
| edustats | 376 (294, +28 %) | 4 (3) |
uzexam pasayishi asosan «ingliz tilidan testlar» (1,1K → 133), «ingliz tili test» (412 → 134), «ingliz tili testlar» (159 → 55) grounding-so'rovlarida;
IELTS reading-matn so'rovlari o'sdi yoki tekis. edustats'da grounding-so'rovlar jadvali bo'sh («No data available»). Banner: «NEW — Find where to
grow in AI Search → Explore Topics» (Topics Portfolio'ga yo'naltiradi, yangi vosita emas).

## 6. Qanday harakat qilamiz

1. **Haftalik:** 30D + Compare → Total Citations va Avg Cited Pages trendi; grounding queries'ni Citation Share bo'yicha
   saralab, **hajmi katta, ulushi past** so'rovlarni ajratish (uzexam: «ingliz tilidan testlar» 1.6K / 11.8 %,
   «ingliz tili testlar» 325 / 12.9 %, «biologiya fanidan testlar» 292 / 12.3 %) — shu landinglarda sarlavha/H1,
   savol-javob bloklari, aniq faktlar, yangilash sanasi.
2. **Oylik:** Topics Portfolio → «Top Opportunity Queries» eksporti → yangi qo'llanma/landing nomzodlari;
   «Sites Cited» kam bo'lgan mavzularda tezroq o'sish mumkin.
3. IELTS passage'lari — eng katta iqtibos manbai: sahifada passage nomi, savol-javob tuzilmasi, yangilash sanasi
   saqlansin; «Title too long» (Recommendations, 87 sahifa) shu klasterda — qisqartirish iqtibos sifatiga ham ta'sir qiladi
   (guidelines §13).
4. Iqtibos ≠ klik: Copilot'dan kelgan kliklar Metrika/GA'da `copilot.microsoft.com` referer bilan (standalone) yoki
   `bing.com` ichida (Bing Copilot Search) ko'rinadi — `search-performance-and-ai-attribution.md`.
5. Rasmiy «qanday yozish» qo'llanmasi (2025-10-08, Microsoft Ads) va guidelines §11–§19 — `guidelines-geo-ai-content.md`.
6. Eksportni oyda bir CSV sifatida saqlash (tarix faqat dashboard oynalari bo'yicha mavjud — uzoq tarix API'da yo'q;
   Bing Webmaster API'da AI Performance metodi yo'q, 2026-11-08 holatida).

## Tekshirilmagan
- Hamkor «partner integrations» kimlar — Microsoft ochiq ro'yxat bermagan.
- 6 oylik oyna UI'da bor, help-sahifa 3 oygacha deydi — tarix qancha saqlanishi aniq emas.
- «GEO-focused recommendations» alohida qoidalar sifatida chiqdimi — ko'rilmadi.

## Sources
- https://www.bing.com/webmasters/help/ai-performance-9f8e7d6c (rasmiy help; Intents/Topics/Citation Share/Compare FAQ shu yerda)
- https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/
- https://about.ads.microsoft.com/en/blog/post/march-2026/the-ai-performance-dashboard-your-view-into-where-your-brand-appears-across-the-ai-web
- https://blogs.bing.com/search/June-2026/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare
- https://blogs.bing.com/webmaster/2026/10/introducing-topics-portfolio-beta-in-ai-performance/
- Ikkilamchi: https://www.seroundtable.com/bing-webmaster-tools-ai-performance-more-41103.html (2026-03-24), https://www.seroundtable.com/bing-webmaster-tools-new-ai-reporting-41227.html (2026-04-28), https://www.seroundtable.com/topics-portfolio-bing-webmaster-tools-42288.html (2026-10-13), https://www.searchenginejournal.com/microsoft-clarity-now-shows-grounding-queries-behind-ai-citations/575279/ (2026-05-21)

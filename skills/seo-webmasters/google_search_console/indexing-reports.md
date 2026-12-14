# Indekslash: Page indexing («Страницы»), Sitemaps, Removals, URL Inspection — va «Last updated» masalasi

> Holat: 2026-11-08. Manba: Search Console Help + API hujjatlari (EN); yangilanish tezligi bo'yicha rasmiy jadval YO'Q —
> §2 da kuzatuvlar alohida belgilangan. Manba raqamlari [n] pastda.

## 1. Page indexing report [1]

**Mantiq:** qaysi URL'lar indekslangan, qaysilari nega yo'q. «Not indexed» har doim muammo emas — har sababni alohida
baholang, bitta URL uchun URL Inspection.

| Guruh | Sabablar |
|---|---|
| Server/so'rov | Server error (5xx); Redirect error; Blocked due to unauthorized request (401); Not found (404); Blocked due to access forbidden (403); Blocked due to other 4xx |
| Robots/direktiva | URL blocked by robots.txt; URL marked 'noindex' |
| Sifat/tanlov | **Crawled – currently not indexed**; **Discovered – currently not indexed**; Soft 404 |
| Kanonik | Alternate page with proper canonical tag; Duplicate without user-selected canonical; Duplicate, Google chose different canonical than user; Page with redirect |
| Ogohlantirish («Improve page experience») | Indexed, though blocked by robots.txt; Page indexed without content |

- Jadvallar: «Why pages aren't indexed» (Google muhimlik bo'yicha saralaydi), «Improve page experience», «View data about
  indexed pages» (tarix + 1 000 tagacha namuna URL). Namuna jadvallari 1 000 qator — hamma URL emas.
- Sitemap filtri: All known / All submitted / Unsubmitted only / aniq sitemap.
- **Validate fix**: odatda ~2 hafta, ba'zan ko'proq; muvaffaqiyatsiz bo'lsa tuzatib qayta boshlash mumkin; Google oddiy
  crawl'da ham tuzatishni o'zi sezadi.

## 2. «Last updated» qachon siljiydi — rasmiy javob yo'q, kuzatuvlar bor

- Yordam sahifasida yangilanish jadvali yo'q: «Google reindexes pages based on a number of criteria» [1]. Performance report
  uchun esa «last updated» = ma'lumot bor oxirgi sana [2].
- Google (J. Mueller, Reddit, 2026-10-27 SERoundtable orqali): indekslash sekin o'zgaradi, o'zgarish avval performance
  hisobotlarida ko'rinadi; har hisobotning yangiligi haqida doim izoh berish ma'nosiz, sanalar ko'rsatib turibdi [3].
- 2026 kuzatuvlari (ikkilamchi): hisobot 2026-06-11 dan 07-03 gacha qotgan [4]; 2026-07-28 holatida nuqtalar **guruhlangan
  davrlar** (masalan 07-11…24), 06-13 dan beri 3 ta unikal nuqta [5]; 2026-10-16 dan ≥10-27 gacha yangilanmagan [3].
- **Bizning 23.10.2026 shtampi (2026-11-08 da ko'rilgan)** shu naqshga mos: 2–3 haftalik oraliqlar odatiy; shtamp
  siljimasligi = sayt muammosi EMAS. Indekslash holatini tezroq bilish: URL Inspection (jonli) va Performance'dagi yangi
  URL'larning impressions olishi.
- Anomaliya ro'yxatida Page indexing uchun ochiq hodisa yo'q (2026-11-08) [6].

## 3. Sitemaps report («Файлы Sitemap») [7]
- Statuslar: **Success** / **Has errors** (to'g'ri parse bo'lgan URL'lar baribir navbatga kiradi) / **Couldn't fetch**.
- «Discovered pages» = sitemap'dan o'qilgan URL soni (indeksda ularning qanchasi — Page indexing'da sitemap filtri bilan);
  «Submitted» = siz yuborgan sana, «Last read» = Google oxirgi o'qigan sana (faqat muvaffaqiyatli bo'lsa).
- Chegaralar: fayl 50 MB (siqilmagan) / 50 000 URL; sitemap index 50 000 sitemap; index ichida index bo'lmaydi.
- Muvaffaqiyatli sitemap o'z jadvalida qayta o'qiladi (sayt crawl'idan alohida); fetch xato bo'lsa bir necha kun qayta
  uriniladi, keyin to'xtaydi — tuzatib **qayta yuboring**. Hisobotdan o'chirish Google xotirasidan o'chirmaydi.
- Rasm/yangilik URL'lari hisobotda ko'rinmaydi; video URL'lar — «Discovered videos».

## 4. Removals («Удаления») [8]
- **Temporary removal** ~6 oy: «Remove this URL only» (aniq URL, parametrlar bilan) yoki «Remove all URLs with this prefix»
  (www/non-www, http/https qamraydi, `m.` kabi subdomen yo'q); «Clear snippet» — qayta indekslanguncha. Odatda 1 kun ichida.
- Doimiy olib tashlash uchun 404/410, parol yoki `noindex`; robots.txt bloklash uchun emas; vaqtinchalik blok crawl'ni
  to'xtatmaydi; URL 404/5xx qaytarsa so'rov muddati tugaydi.
- «Outdated content» — egasi bo'lmaganlarning so'rovlari (6 oy), «SafeSearch filtering» — adult deb belgilash so'rovlari;
  noto'g'ri bo'lsa 2–3 oy ko'rsatmaga amal qilgach review.

## 5. URL Inspection [9][10]
- Holatlar: «URL is on Google» (ko'rinish kafolati emas) / «…but has issues» / «URL is not on Google» / «alternate version».
  Ko'rsatadi: user-declared vs Google-selected canonical, Last crawl (mahalliy vaqt), user-agent, robots ruxsati, rich
  results, HTTPS, referring page (har doim emas). «View crawled page» — HTML, sarlavhalar, JS konsol, resurslar.
- **Live test** — real vaqtda; manual action, sifat, dublikatni tekshirmaydi; «does not check for the presence of the URL
  in any sitemaps»; skrinshot faqat jonli testda.
- **Request indexing** — indeksga kirish kafolati yo'q; kunlik limit **mulk bo'yicha**, raqami e'lon qilinmagan; ko'p sahifa
  uchun sitemap. URL faqat ochiq mulkniki bo'lishi kerak.
- **URL Inspection API**: 2 000 so'rov/kun/mulk, 600/daqiqa (api-and-bigquery.md).

## 6. Boshqa indekslash hisobotlari [11]
Video indexing report («Индексирование → Видео»); **robots.txt report** va **Crawl stats** (ikkalasi Settings ichida) —
«sayt tushib qoldimi / Googlebot bizni ko'ryaptimi» savolining asosiy javob joyi; alohida fayl: crawl-stats-and-robots-report.md
(Host status, By response 5xx/403/429, javob vaqti, qizil chiziqlar, Googlebot IP-tasdiq).

## 7. Bizning saytlar — nimani kuzatish
- **uzexam.uz**: `/q/` savol sahifalari «Discovered/Crawled – currently not indexed» ulushi (katta katalog); www→non-www
  301 (Bing auditida topilgan) Page indexing'da «Page with redirect» bo'lib ko'rinadi — normal; staff/noindex sahifalar
  «URL marked noindex» da bo'lsin (2026-06-27 qarori).
  **2026-11-14 dan 5 ta ruscha egizak** (`/ru/dtm/`, `/ru/c/abiturient|nat-cert|multilevel|sat/`, `sitemap-ru.xml`, ikki tomonlama hreflang uz/ru/x-default→uz): Sitemaps'da `sitemap-ru.xml` «Success» va 5 URL; URL Inspection'da «User-declared canonical» = o'zi; «Duplicate, Google chose different canonical» chiqsa — uz/ru matni juda o'xshash deb ko'rilgan (hreflang ziddiyati emas). Boshqa sahifalarda uz/ru BITTA URL (hreflang yo'q) — ataylab.
- **edustats.uz**: sitemap-index (6 465 URL chunk'lari) — hamma chunk «Success»; «Soft 404» bo'sh yo'nalish sahifalari.
- **jaysonkhan.com**: 4 lokal + hreflang — «Alternate page with proper canonical» normal; «Duplicate, Google chose different
  canonical» chiqsa hreflang/kanonik ziddiyati.
- **Xat-ogohlantirish kelganda** («New reasons…», «Some fixes failed…»): triaj tartibi va 2026-11-16 dagi beshta xatning
  yechimi — `audits/2026-11-16-gsc-alerts.md` (5xx = tungi patch-oynasi; `/r/<token>/` plitka-havolalari; edustats 403
  sahifa emas yo'llar; jaysonkhan SearchAction shabloni).
- Haftalik: Not indexed sabablari bo'yicha delta (ayniqsa 5xx, 404, Soft 404, noindex), Sitemaps statuslari, Removals'da
  kutilmagan so'rov yo'qligi.

## Tekshirilmagan
- Page indexing yangilanish oralig'i (2–3 hafta) — faqat kuzatuv; Request indexing kunlik raqami — e'lon qilinmagan.

## Sources
1. https://support.google.com/webmasters/answer/7440203 — Page indexing report
2. https://support.google.com/webmasters/answer/17011364 — About the data (last updated ma'nosi)
3. https://www.seroundtable.com/google-fresh-index-reporting-42381.html (ikkilamchi, 2026-10-27)
4. https://www.techwyse.com/news/reports-data/google-search-console-page-indexing-report-delayed-june-2026 (ikkilamchi)
5. https://www.seroundtable.com/google-page-indexing-report-delays-static-data-41769.html (ikkilamchi, 2026-07-28)
6. https://support.google.com/webmasters/answer/6211453 — Data anomalies
7. https://support.google.com/webmasters/answer/7451001 — Sitemaps report
8. https://support.google.com/webmasters/answer/9689846 — Removals and SafeSearch reports tool
9. https://support.google.com/webmasters/answer/9012289 — URL Inspection tool
10. https://developers.google.com/webmaster-tools/limits
11. https://support.google.com/webmasters/answer/9133276 — Reports at a glance

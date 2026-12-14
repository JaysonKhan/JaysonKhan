# Recommendations (SEO/GEO qoidalar), Site Scan, URL Inspection, Site Explorer, Robots.txt tester, Sitemaps, Crawl control

> Holat: 2026-11-08. Manbalar: WMT help-sahifalari `recommendations-55a30304`, `site-scan-623520c9`,
> `url-inspection-55a30305`, `site-explorer-c680da37`, `robotstxt-tester-623520ca`, `sitemaps-3b5cf6ed`,
> `crawl-control-55a30303`, `block-urls-264e560b` (Chrome, 2026-11-06); Bing blog 2024-03-21 va 2024-10-16;
> bizning uchta sayt hisobotlari (2026-11-06).

## 1. Recommendations (UI yo'li: `/webmasters/seoreports`, sarlavha «Recommendations»)

- Avtomatik: Bing **indeksidagi** sahifalarimizni SEO best-practice to'plamiga solishtiradi; faqat tasdiqlangan saytlar;
  «muntazam oraliqda» va qayta crawl bilan yangilanadi (aniq chastota e'lon qilinmagan; bizning tajriba: tuzatishdan keyin
  bir necha kun–2 hafta).
- Ko'rinish: doughnut (High / Moderate / Low), «Total pages with errors», jadval **«SEO/GEO error type» · Severity ·
  Page count**; qator → Recommended Action sahifasi: severity, sahifalar soni, jami xato, tushuntirish, **50 tagacha URL +
  «Download all» CSV**. Bosh sahifada «Top Recommendations» — 3 ta karta.
- Tarix: 2024-03 «Top Insights» (Pubcon) → 2024-10-16 «Insights → Recommendations» qayta ishlangan; 2026'da ustun nomi
  «SEO/GEO error type» (GEO = generative engine optimization, guidelines'da rasmiy atama).
- **Raqamli rule ID yo'q** — UI faqat matnli qoida nomini ko'rsatadi (Tekshirilmagan: CSV eksportida ID ustuni bormi).

### Bizda uchragan qoidalar (2026-11-06) — bu Bing'ning rasmiy qoida-matnlari

| Qoida matni | Severity | uzexam | edustats | jaysonkhan |
|---|---|---|---|---|
| Title too long | High | 87 sahifa | 1 | — |
| The description is missing in the head section of the page. | High | — | 2 | — |
| Learn how IndexNow boosts site visibility with easy setup. (= IndexNow ulanmagan) | High | — | — | ✓ |
| IndexNow is in batch mode. | Moderate | **yo'q** (10-25'gacha bor edi) | ✓ | — |
| Your site lacks inbound links from high-quality domains. | Moderate | ✓ | ✓ | ✓ |
| Meta descriptions on many of your pages are too short. | Moderate | — | — | 3 |
| The <img> tag does not have an ALT attribute defined. | Low | 26 | 150 | — |
| **Jami** | | 114 xato / 113 sahifa | 155 / 153 | 5 / 3 |

Ilgari (2026-08) uzexam'da: «important pages missing from sitemap», 525 bir xil meta-description — tuzatilgan va
yo'qolgan (xotira: `bing-uzexam-audit-2026-08`). Demak qoida-ro'yxat dinamik: tuzatilgani tushib ketadi, yangi crawl'da
yangilari chiqadi — haftalik ko'rish kerak.

Harakat: (1) uzexam «Title too long» 87 → CSV eksport, qaysi shablon (ehtimol IELTS to'liq mock sarlavhalari — 10-25'da
formulani qisqartirgan edik, qayta crawl kutilmoqda; tekshirish); (2) edustats «description missing» 2 sahifa + IndexNow
batch; (3) jaysonkhan meta-description 3 sahifa + IndexNow; (4) img alt — Low, lekin guidelines §12 «alt text» grounding
sifatiga ham kiradi.

## 2. Site Scan (on-demand audit)

- «Start new scan»: nom; **Scope** = Website (bosh sahifa/subdomen/katalog + outlink'lar; «Crawl all subdomains»
  bayrog'i) | Sitemap (faqat sitemap URL'lari) | URL List; **Limit scan to** (sahifa soni); oylik **kvota avtomatik**,
  oshirish so'rovi qabul qilinmaydi; Advanced: Max scan depth, crawling speed (URL/s — saytni sekinlashtirmaslik),
  e'tiborsiz URL-parametrlar (tavsiya etilganlarini bosish), «Ignore robots.txt».
- UA — bingbot satri, lekin **Bingbot IP'laridan emas** («Non-Bingbot IP address») — bizning crawler-tasdiq
  middleware'imiz (inv. 143: rDNS/IP tekshiruvi) Site Scan'ni **SPOOFED deb ban qilishi mumkin**! Skan oldidan
  `uzexam_safe`/ban-logni kuzatish yoki Site Scan'ni sitemap-scope'da kichik limit bilan sinab ko'rish. (Tekshirilmagan:
  Bing «later this year» Bingbot IP'ga o'tamiz degan — sana yo'q.)
- Natija: Errors (indekslanishga ta'sir qiladi) / Warnings (SEO salomatlik) / Notices (past); har muammo → sahifalar
  ro'yxati (depth bo'yicha) + CSV. 5 tagacha skan saqlanadi (6-chisi uchun bittasini o'chirish). Faqat Administrator /
  Read-Modify foydalanuvchi boshlaydi.

## 3. URL Inspection

- Index card: discovered → crawled → indexed sanalari, HTTP javob va HTML; indekslanmagan bo'lsa sabab + harakat
  (request indexing — **URL submission kvotasidan**, support, robots.txt tahriri).
- **SEO card**: xato soni; **qizil = High, sariq = Medium, ko'k = Low**; «How to fix»; HTML'da joyini ko'rsatadi.
- Markup card: HTML Microdata, Microformats, Open Graph, JSON-LD (oddiy HTML validatsiyasi emas).
- **Live URL**: Bingbot nimani ko'rishini jonli oladi; **redirect'ni kuzatmaydi** (manzilni ko'rsatadi, «Inspect redirect
  destination» kerak) — bu Bingbot xulqi; sayt buzilganini (bot/user farqli HTML) aniqlashga yordam beradi. Oxirgi 10 ta
  tekshiruv tarixda. Jonli so'rov bizning serverga Bingbot UA + haqiqiy Bing IP'dan keladi (tasdiqdan o'tishi kerak).

## 4. Site Explorer

Papka (= yo'l yoki subdomen) bo'yicha: URL soni, klik, ko'rinish, backlink; crawl: Indexed / Error / Warning / Excluded.
URL bo'yicha: klik, ko'rinish, oxirgi crawl, discovered, HTTP kodi, backlink, https?, robots test, Inspect, request
indexing. Filtrlar: Indexed · deadlinks (404–410) · server errors (403, 5xx) · robots.txt disallowed · NOINDEX ·
redirecting · canonical source · **guideline issues** (spam/suspended/low rank) · selected but not crawled · malware ·
other. Bizga: `/q/` (163K+ ID) qamrovi, `/u/` noindex, `/r/<token>/` robots-blocked sonlarini shu yerdan kuzatish.

## 5. Robots.txt tester

Editor'dagi matn bo'yicha URL test (Bingbot yoki AdIdxBot); https:// va http:// variantlar; tahrir → qayta test; «Fetch
latest»; download + ildizga yuklash + Bing'ga yangilash so'rovi. Eslatma: robots.txt faqat ildizda. Bizda uzexam
robots.txt'da nomlangan AI-botlar guruhi umumiy qoidalar bloki bilan (RFC 9309 — eng aniq guruh ustun) — har
o'zgarishdan keyin shu tester'da `/auth/`, `/r/`, `/api/` yopiqligini Bingbot uchun tekshirish.

## 6. Sitemaps

Formatlar: XML, RSS 2.0, Atom 0.3/1.0, matn. Ro'yxat: yuborilgan + GSC'dan import + Bing topgan; ustunlar: sana,
oxirgi ishlov, status, topilgan URL soni; filtr tur/status; bitta sitemap'ni qayta yuborish (bir nechta birdan — yo'q);
indeks ichidagi har sitemap'ning ishlov tafsiloti; CSV. robots.txt'da `Sitemap:` qatori. Bing sitemap'ni yuborilganda
darhol, keyin **kamida kuniga bir marta** o'qiydi; `lastmod` ISO 8601 (vaqt bilan, kontent o'zgargan vaqt),
`changefreq`/`priority` e'tiborsiz; 50 000 URL / fayl, 50 000 fayl / indeks (blog 2025-07-31).

## 7. Crawl control va Block URLs

- Crawl control: 24 soat bo'yicha Bingbot tezligi (preset «eng band soatlar» yoki qo'lda kublar; 5 kub = algoritmik
  baza); **robots.txt'dagi `Crawl-delay` har doim ustun** — jaysonkhan.com robots'ida `Crawl-delay: 1` (Bingbot) bor,
  demak u yerda crawl control ishlamaydi; uzexam/edustats'da yo'q.
- Block URLs: vaqtinchalik **90 kun** (uzaytirish mumkin), URL yoki katalog, «URL and cached page» / «cached page only»,
  ko'pi < 12 soatda; crawl'ni to'xtatmaydi; doimiy yechim — 404/410, NOINDEX, `X-Robots-Tag: noindex` (PDF/rasm),
  redirect; tezlashtirish — IndexNow + sitemap. Egasi bo'lmaganlar uchun Content Removal Tool.

## 8. Qo'shish va tasdiqlash

Usullar: Domain Connect (DNS provayder qo'llasa), XML fayl ildizda, meta-teg, DNS TXT, **GSC'dan import** (blog
2025-06-17). http/https — bitta mulk (SER 2026-05-12). Ma'lumot sayt qo'shilgan kundan yig'iladi — orqaga yo'q.

## Tekshirilmagan
- Recommendations yangilanish chastotasi (rasmiy raqam yo'q).
- Site Scan'ning bizning crawler-tasdiq tizimimiz bilan to'qnashuvi — sinovda tekshiriladi.

## Sources
- https://www.bing.com/webmasters/help/recommendations-55a30304 · https://www.bing.com/webmasters/help/site-scan-623520c9
- https://www.bing.com/webmasters/help/url-inspection-55a30305 · https://www.bing.com/webmasters/help/site-explorer-c680da37
- https://www.bing.com/webmasters/help/robotstxt-tester-623520ca · https://www.bing.com/webmasters/help/sitemaps-3b5cf6ed
- https://www.bing.com/webmasters/help/crawl-control-55a30303 · https://www.bing.com/webmasters/help/block-urls-264e560b
- https://blogs.bing.com/webmaster/2024/10/Introducing-Recommendations-Bing-Webmaster-Tools-Next-Evolution-in-Analytics-and-SEO/ · https://blogs.bing.com/webmaster/2024/3/Evolving-SEO-Fresh-New-Features-and-Updates-for-Website-Owners-Announced-at-Pubcon/ · https://blogs.bing.com/webmaster/2025/6/Start-Using-Bing-Webmaster-Tools-to-Improve-Your-Site-Visibility/

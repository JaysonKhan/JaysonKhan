# Haftalik / oylik tekshiruv ro'yxati — Bing Webmaster Tools (uzexam.uz, edustats.uz, jaysonkhan.com)

> Holat: 2026-11-08. URL'lar `?siteUrl=` parametri bilan to'g'ridan-to'g'ri ochiladi (WMT'ga kirgan bo'lish kerak).
> Sayt kodlari: `U` = https%3A%2F%2Fuzexam.uz%2F, `E` = https%3A%2F%2Fedustats.uz%2F, `J` = https%3A%2F%2Fjaysonkhan.com%2F.
> Baza-raqamlar (2026-11-06) shu yerda — keyingi o'lchovda solishtirish uchun.

## Har hafta (dushanba, ~20 daqiqa, 3 sayt)

| # | Hisobot (URL) | Nimaga qarash | Baza 2026-11-06 | Signal / harakat |
|---|---|---|---|---|
| 1 | Home `https://www.bing.com/webmasters/home?siteUrl=<S>` | «Top Recommendations» 3 karta; «Latest updates» karuselida **yangi e'lon** bormi | U: inbound links; E: IndexNow batch + inbound; J: IndexNow setup + inbound + meta desc | Yangi qoida → shu papkadagi tegishli faylni yangilash; yangi e'lon → `changelog.md` |
| 2 | Recommendations `/webmasters/seoreports?siteUrl=<S>` | High/Moderate/Low sonlari, qoida ro'yxati; oyda bir CSV | U 114 (87 title too long H, 26 alt L); E 155 (2 desc missing H, 1 title H, IndexNow batch M, 150 alt L); J 5 | «IndexNow is in batch mode» E'da yo'qolishi kerak (soatlik change-only'dan keyin); U title too long 87 → kamayishi kerak |
| 3 | AI Performance `/webmasters/aiperformance?siteUrl=<S>` — 30D + **Compare** | Total Citations, Avg Cited Pages trendi; grounding queries: hajm ↑ / Citation Share ↓ bo'lganlar; Intent/Topic taqsimoti | U 17.2K / 24 (90 kun), 141 query; E 1.1K / 4, 6 query; J 0 | Asosiy query'da share tushsa → o'sha landing (sarlavha, FAQ, yangilash sanasi); iqtibos ≠ klik |
| 4 | IndexNow `/webmasters/indexnow?siteUrl=<S>` | «URLs submitted in last 12 hours» (o'zgarish bo'lgan kunda > 0), Insights: Indexed/Crawled nisbati, **Need Attention** toifalari, **Important URLs Missed** | U 59.3K jami, Indexed 13.9K / Crawled 14K; E 152.5K (1.2K/kun paket); J ulanmagan | Missed ≠ 0 → bo'limni DEFAULT_SECTIONS'ga; 403 `SiteVerificationNotCompleted` → kalit-faylni tekshir; cron FAILED alert → `cron_run indexnow` logi |
| 5 | Search Performance `/webmasters/searchperf?siteUrl=<S>` — 30D Compare, manba All va **Web and Chat** | Clicks/Impressions/CTR; Keywords: ko'rinish yuqori, CTR 0 % | U 2.6K klik / 42.6K imp / 6.21 % (90 kun); E 665 / 11.6K; J 1 / 82 | 0 % CTR («exam uz», «exams uz», «ona tili test») → title/description; Web and Chat ulushi = Copilot ta'siri yuqori chegarasi |
| 6 | Sitemaps `/webmasters/sitemaps?siteUrl=<S>` | Oxirgi ishlov ≤ 24 soat, status Success, URL soni sitemap'dagi bilan mos | (yozib qo'yish) | Xato → sitemap tafsilotidagi aniq xabar; yangi seksiya indeksga 6 soat keshdan keyin tushadi |
| 7 | Site Explorer `/webmasters/siteexplorer?siteUrl=<S>` filtrlar: deadlinks, server errors, guideline issues, robots disallowed | Sonlarning o'sishi | (yozib qo'yish) | «guideline issues» ↑ → spam/thin shubha — o'sha papkani ko'rish |
| 8 | Search Performance → manba «Crawl and Indexing» | Crawl requests / crawl errors / indexed pages | (yozib qo'yish) | Crawl errors sakrashi → `uzexam_safe` log, crawler-tasdiq (ban) tekshiruvi |

## Har oy (+30 daqiqa)

- **Topics Portfolio** (AI Performance → tab, U va E) — «Top Opportunity Queries» CSV; eng katta diapazon + mavjud
  mavzu kesishmasi → 1–2 ta yangi qo'llanma (U baza: duolingo english test 5K–10K, ielts registration/listening,
  toefl; ma'lumot ~1 oy kechikadi).
- **Site Scan** (`/webmasters/sitescan`) — oylik kvotada sitemap-scope skan (limit 500–1 000); Errors ro'yxati →
  issue CSV. Eslatma: skan bingbot UA, lekin Bing IP'dan emas — uzexam crawler-tasdiq uni ban qilsa, vaqtincha
  istisno kerak (sinovda tekshiriladi).
- **Backlinks → Backlinks to any site** — 2 ta o'xshash sayt bilan «domains not linking to my site».
- **Keyword Research** — mavsumiy root'lar (dekabr–yanvar: «dtm 2027», «sertifikat 2027»; mart–iyun: «kirish
  ballari», «kontrakt»; IELTS har doim) → Question keywords → FAQ-bloklar.
- **URL Inspection** — oxirgi 3 ta yangi qo'llanma/landing: indexed? SEO card qizil yo'qmi? Live URL = Bingbot ko'rgani.
- Clarity (o'rnatilsa): Channels → AIPlatform ulushi; AI Visibility → Citations (BWT-tasdiq).
- Blog/yangiliklar: https://blogs.bing.com/webmaster va https://blogs.bing.com/search — yangi post → `changelog.md`.
- Shu papkadagi «as of» sanalari 30 kundan eskirsa — manifest hash'larini qayta hisoblash (`tools/` hali yo'q;
  WebFetch/Chrome bilan qo'lda) va fayllarni yangilash.

## Sanali ishlar (kalendar)

| Sana | Nima | Bizga ta'siri |
|---|---|---|
| 2026-08-31 (o'tdi) | SOAP/POX API o'chirildi → JSON | ishlatmaymiz |
| **2026-12-15** | BWT'da vaqtinchalik AI Grounding afzalligi ochiladi (faqat NOARCHIVE/NOCACHE ishlatganlar uchun) | bizda NOARCHIVE/NOCACHE yo'q → **amal kerak emas** |
| **2027-02-01** | AI Training / AI Grounding afzalliklari crawl bilan kuchga kiradi (sukut Allow) | egasi «AI ochiq» qarorida qolsa — hech narsa; «faqat Microsoft yuzalari» kerak bo'lsa `ai-grounding:disallowextended` |
| 2027-03-01 | NOARCHIVE/NOCACHE training/grounding uchun hurmat qilinmaydi | — |
| 2027-09-30 | vaqtinchalik afzalliklar tugaydi | — |

## Hozirgi auditdan chiqqan aniq ishlar (2026-11-08)

1. **edustats IndexNow → soatlik, faqat o'zgarganlar** (uzexam `indexnow.py` naqshi: `CronRun.meta` holati,
   `BATCH=1000`, FAILED alert) + `crontab.edustats.txt` `17 * * * *`; `install_cron.sh` qo'lda (deploy o'rnatmaydi).
2. **jaysonkhan IndexNow**: `INDEXNOW_KEY` + `/<key>.txt` + o'zgarish-asosli buyruq (13 URL; `lastmod` bo'yicha);
   3 sahifada meta description uzaytirish (Moderate).
3. **uzexam «Title too long» 87 sahifa**: Recommendations CSV → shablon (IELTS mock sarlavha formulasi 10-25'da
   qisqartirilgan — qayta crawl'dan keyin kamayishini tekshirish; qolganlari uchun ≤ ~65 belgi).
4. **edustats description missing 2 sahifa** (CSV'dan aniq URL) + 150 ta img alt (Low; shablon darajasida bitta tuzatish).
5. Analitikada AI-segment (Metrika/GA4): host ro'yxati kanonik v1 (`../ai_search_geo/analytics-attribution.md` §6) + `utm_source=chatgpt.com`;
   Clarity o'rnatish qarori (egasi).
6. Opportunity: Duolingo English Test sahifasi (U, 5K–10K diapazon, bizda yo'q); IELTS registration/listening landinglari.

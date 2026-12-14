---
name: seo-webmasters
description: Webmaster va qidiruv-analitika vositalari — Google Search Console, Google Analytics 4, Bing Webmaster Tools + IndexNow, Yandex Вебмастер, Yandex Metrika va AI-qidiruv/GEO (ChatGPT, Gemini/AI Mode, Copilot, Perplexity, Claude, Alice AI) — rasmiy hujjatlarining lokal bilim bazasi uzexam.uz / edustats.uz / jaysonkhan.com uchun — 2025–2026 yangiliklari, «goh bor, goh yo'q» funksiyalarning rasmiy shartlari, AI-trafik atributsiyasi va kanonik AI-host ro'yxati, yagona UTM-matritsa (saytlararo, Telegram bot/kanal/Mini App), Bunzy (AI blog) foydasi, bitta haftalik dushanba-marshruti. SEO/GEO auditida, webmaster-xabari yoki banner kelganda (manual action, «ma'lumot yo'q», tugma yo'qoldi), yangi hisobot/feature haqida savolda, atributsiya/UTM savolida («ChatGPT'dan kelyaptimi», «edustats→uzexam qancha») va haftalik SEO-tekshiruvda ishlat. Yangilash — tools/sync_docs.py.
---

# Webmaster / qidiruv-analitika hujjatlari (JaysonServer)

Bilim bazasi shu skill papkasining o'zi: `/Users/mac/Documents/Skills/seo-webmasters/` (egasi qoidasi: skill'lar `~/Documents/Skills/`da,
`~/.claude/skills/<nom>` — symlink). Git'siz; uzexam/edustats/jaysonkhan_v2 uchun umumiy. Uslub va tuzilma `ai-apis` bilan bir xil.

| Papka | Vosita / manba | Asosiy fayllar |
|---|---|---|
| `google_search_console/` | support.google.com/webmasters, developers.google.com/search (updates, blog), Search Status Dashboard, Search Console API | performance-report, generative-ai-reports, data-freshness-and-anomalies, crawl-stats-and-robots-report |
| `google_analytics_4/` | support.google.com/analytics («What's new», channel groups, UTM, filtrlar), GA4 dev hujjatlari, «GA4 Source Categories» PDF | channel-grouping-and-ai-traffic, utm-and-campaign-tagging, internal-and-developer-traffic-filters, firebase-apps-and-web |
| `bing_webmaster_tools/` | bing.com/webmasters/help (JS — Chrome, `snapshots/`), blogs.bing.com (webmaster, search), indexnow.org, learn.microsoft.com (Webmaster API, Clarity) | ai-performance, indexnow, crawlers-and-ai-controls, search-performance-and-ai-attribution |
| `yandex_webmaster/` | yandex.ru/support/webmaster, webmaster.yandex.ru/blog, API v4, kompaniya/IR yangiliklari | outage-2026-10, query-analytics, security-violations-and-excluded-pages, regionality |
| `yandex_metrika/` | yandex.ru/support/metrica (llms.txt), yandex.ru/dev/metrika (llms.txt), b2b.yandex.ru/adv/news | ai-assistant-traffic, traffic-sources-reports, logs-api, monitoring-reports |
| `ai_search_geo/` | Google AI features/crawlers, OpenAI/Anthropic/Perplexity bot-hujjatlari, Bing AI Performance, Alice AI, llms.txt, AIPREF/Content-Signal | analytics-attribution (**§6 kanonik AI-host ro'yxati**, **§7 o'z o'lchovimiz**), openai-chatgpt, our-sites-audit-weekly, ai-visibility-measurement |
| `audits/` | sanali o'lchov-hisobotlari (har dushanba yangisi) | `2026-11-08.md` |
| `cross_tool/` | Telegram Mini App docs, GA4/Metrika/Bing egalik sahifalari | **utm-standard**, **bunzy-blog-roi**, telegram-attribution, ownership-and-notifications |

Har papkada: `README.md` (indeks + «UzExam/EduStats uchun eng muhim» + egasining 4 savoliga xarita), mavzu-fayllar, `weekly-checklist.md`
(cross_tool'dan tashqari), `manifest.json` (url, title, topic_file, fetched_at, sha256, read_depth, kind, hash_of), `changelog.md`
(papka tarixi + vosita xronikasi). Ildiz `README.md` — umumiy indeks, «Eng muhim xulosalar», «Vosita → bizda yoqilganmi» jadvali.

## Qachon nima qilish

1. GSC/GA4/Bing/Yandex/Metrika/AI-trafik haqidagi savolga javob berishdan OLDIN tegishli `README.md` va mavzu-faylni o'qi — xotiradan
   emas (rasmiy sahifalar 2026-11-08 da o'qilgan; «Tekshirilmagan» belgisi bor fakt — fakt emas, taxmin; ikkilamchi manba «(2)» — faqat sana).
2. Webmaster-xabari/banner («manual action», «данные временно не обновляются», tugma yo'qoldi, «Пока недостаточно данных») — avval o'sha
   vositaning «goh bor, goh yo'q» jadvali: GSC `recommendations-insights-achievements.md` §4 / `performance-report.md` §7, GA4
   `reports-explorations-and-ai-features.md` §4, Bing `ai-performance.md` §4, Yandex `whats-new-2025-2026.md` §3, Metrika `whats-new-2025-2026.md` §5.
3. UTM yozishda — faqat `cross_tool/utm-standard.md` matritsasi (source = domen, medium ∈ referral/social/push/email/cpc); AI-referer
   segment/regex — faqat `ai_search_geo/analytics-attribution.md` §6 (versiyali kanonik ro'yxat); Telegram bot/kanal/Mini App —
   `cross_tool/telegram-attribution.md`.
4. «ChatGPT'dan kelyaptimi» — GSC javob bermaydi (faqat Google AI, impressions); GA4 «AI Assistant» kanali + Metrika saqlangan segment;
   `utm_source=chatgpt.com` rasmiy hujjati o'qib bo'lmaydi → o'z ma'lumotimizdan tasdiqlash protokoli `analytics-attribution.md` §7.
5. «Holat» sanasi 30 kundan eski bo'lsa yoki vosita xat/banner ko'rsatsa — avval yangilash (pastda), keyin javob.
6. Jonli saytlarni tekshirishda crawler-UA **yuborilmaydi** (uzexam ban — xotira `feedback_live_check_no_crawler_ua`); webmaster-kabinetlarda
   sozlama o'zgartirilmaydi, faqat o'qiladi; kodga tegish — loyiha CLAUDE.md tartibi bilan (local → commit → `./deploy.sh`).

## Yangilash tartibi

```bash
python3 /Users/mac/Documents/Skills/seo-webmasters/tools/sync_docs.py                        # hammasi yoki: ... google_search_console
python3 /Users/mac/Documents/Skills/seo-webmasters/tools/sync_docs.py --links                # faqat nisbiy havolalar
```
Chiqish: YANGI / O'ZGARGAN / YO'QOLGAN / XATO sahifalar (`tools/last_report.json`). Vosita har papkaning `manifest.json`i + rasmiy indeks-sahifalar
(`INDEXES`/`DOMAINS`: GSC updates/blog/«All reports», GA4 «What's new», Bing bloglari + indexnow.org, Вебмастер blog/Spravka, Metrika ikki `llms.txt`)
bo'yicha URL yig'adi; JS-sahifalar (`hash_of: body.innerText (Chrome)`) o'tkazib yuboriladi — Chrome'da qo'lda (Bing help uchun
`bing_webmaster_tools/snapshots/`). Har o'zgargan sahifa: o'qi → mavzu-fayl → `manifest.json` (fetched_at, sha256) → papka `changelog.md`
sana bilan → README «eng muhim» o'zgarsa egasiga ayt. Tugagach:
```bash
python3 /Users/mac/Documents/Skills/seo-webmasters/tools/sync_docs.py --baseline
```
Oyiga bir: har papka README «Yangilash tartibi»dagi yangilik-manbalar (updates/blog/changelog) qo'lda. Ko'p sahifa o'zgargan bo'lsa — parallel
agentlar, har biri o'z papkasida (egasi qoidasi: `model: "opus"`).

## Haftalik SEO-tekshiruv (dushanba-marshruti, ≈70 daqiqa / 3 sayt)

Bitta ro'yxat — 6 papkaning `weekly-checklist.md`laridan dublikatlarsiz (AI-trafik, UTM, bot-hisobot bir marta). Qoidalar: taqqoslash birligi —
hafta (GSC Pacific-hafta, yakshanba–shanba); «tushish» → avval anomaliya/update/sboy protokoli, keyin SEO; har deploy → GSC + GA4 annotatsiya;
natijalar `seo-measure-*` xotirasiga. GA4 interfeysi English'da (Ask Advisor sharti), GSC/Yandex/Metrika — RU; quyida RU yorliqlar.

| # | Vosita → qayerda (RU yorliq) | Nimaga qarash / qizil chiziq | Fayl |
|---|---|---|---|
| **A. Sog'liq (10 daqiqa)** | | | |
| 1 | GSC → **Обзор** (3 mulk) | Меры, принятые вручную / Проблемы безопасности yashil; Recommendations kartasi; «Сообщения» | `google_search_console/weekly-checklist.md` №1 |
| 2 | GSC → **Настройки → Статистика сканирования** + robots.txt hisoboti | Статус хоста yashil; 5xx > 1 %, Googlebot'ga 403 > 0, Среднее время ответа ×2 (CDN'dan keyin 4 hafta — har kuni) | `google_search_console/crawl-stats-and-robots-report.md` §5 |
| 3 | Yandex Вебмастер → **Сводка** + **Безопасность и нарушения** + **Статистика обхода** | bannerlar (avariya), Диагностика «Ошибки» = 0, buzilish yo'q, 4xx/5xx sakrashi | `yandex_webmaster/weekly-checklist.md` №2–4, 7 |
| 4 | Bing → **Home** + Site Explorer (dead links / server errors) + «Crawl and Indexing» | yangi Recommendation; crawl errors sakrashi (crawler-tasdiq ban) | `bing_webmaster_tools/weekly-checklist.md` №1, 7, 8 |
| 5 | Metrika → hisoblagichlar ro'yxati banneri + Telegram haftalik hisobot | sboy banneri; keskin o'zgarish | `yandex_metrika/weekly-checklist.md` №1, 9 |
| **B. Trafik va qidiruv (20 daqiqa)** | | | |
| 6 | GSC → **Эффективность** (weekly, 7d vs 7d), «Тип поиска: Веб-поиск (текст)»; **Статистика** (trending) | clicks −20 % (update/anomaliya yo'q bo'lsa); Data anomalies + Status Dashboard → annotatsiya | `google_search_console/weekly-checklist.md` №2, 6, 14, 15; `data-freshness-and-anomalies.md` §4 |
| 7 | GSC → **Индексирование → Страницы / Файлы Sitemap / Удаления** | Not indexed deltasi (5xx, Soft 404, noindex); «Last updated» shtampi qotishi normal (2–3 hafta) | `google_search_console/indexing-reports.md` |
| 8 | Yandex → **Эффективность → Статистика запросов** (2 hafta, «Узбекистан») + **Мониторинг запросов** + **Страницы в поиске → Исключённые** | pozitsiya 2 hafta > 2 punkt yomon; > 5 % chiqib ketish, HTTP_ERROR sakrashi | `yandex_webmaster/query-analytics.md`, `security-violations-and-excluded-pages.md` §3 |
| 9 | Bing → **Search Performance** 30D Compare (All + Web and Chat) | 0 % CTR yuqori-ko'rinish so'rovlari; Web and Chat ulushi | `bing_webmaster_tools/weekly-checklist.md` №5 |
| 10 | GA4 → Traffic acquisition (7d vs 7d) + Metrika → **Источники, сводка** + **Поисковые системы** | kanal tarkibi; Unassigned > 3 %; Direct +10 п.п.; Yandex/Google/Bing ulushi — GSC/Вебмастер bilan trend-trend | `google_analytics_4/weekly-checklist.md` №1, 5; `yandex_metrika/weekly-checklist.md` №3, 6 |
| **C. AI-ko'rinish va AI-trafik — BIR MARTA (15 daqiqa)** | | | |
| 11 | GSC → **Эффективность → Генеративный ИИ** (3 mulk) + **Настройки → AI controls → Генеративный ИИ в Поиске** = Включить | impressions ↑ & Web clicks ↓ naqshi; −30 %/hafta; Exclude'ga o'tib qolmaganmi | `google_search_console/generative-ai-reports.md`; `ai_search_geo/our-sites-audit-weekly.md` №1–2 |
| 12 | Bing → **AI Performance** 30D Compare (Citations, Citation Share, Topics) | asosiy query'da share ↓ 2 hafta; Topics Portfolio oylik | `bing_webmaster_tools/ai-performance.md`; `ai_search_geo/our-sites-audit-weekly.md` №4 |
| 13 | Yandex → **Видимость сайта в Алисе AI** | «Пока недостаточно данных» o'zgardimi | `yandex_webmaster/alice-ai-neuro-answers.md` |
| 14 | GA4 → AI Assistant qatori + source regex; Metrika → segment «AI assistants» + **Метки UTM** `chatgpt*` | kanonik host-ro'yxat v1 bilan; UTM'li ChatGPT sessiya paydo bo'lsa → §7 jadvaliga yozib 4 faylni yangilash | `ai_search_geo/analytics-attribution.md` §6–§7 |
| 15 | Server: `daily_health_report` «🤖 Botlar» / nginx | verified AI/search botlarda 403/429 paydo bo'lsa — ro'yxat eskirgan (`sync_crawler_ranges`) | `ai_search_geo/our-sites-audit-weekly.md` №8 |
| **D. UTM va saytlararo — BIR MARTA (8 daqiqa)** | | | |
| 16 | GA4 → Manual (Session manual medium) + Session source = `edustats.uz`/`uzexam.uz`; Metrika → **Метки UTM** | matritsadan tashqari medium (`post`, `footer`, `messenger`) → manba; saytlararo oqim `referral` bilan ko'rinadi | `cross_tool/utm-standard.md` §3; `google_analytics_4/weekly-checklist.md` №3–4; `yandex_metrika/weekly-checklist.md` №5 |
| 17 | GSC → **Эффективность** → Страницы regex `[?&]utm_` (oylik yetadi) | 0 qator | `google_search_console/ai-traffic-attribution.md` §4 |
| 18 | GA4 key events / Metrika **Конверсии** kanal bo'yicha | key event = 0 kun (tag buzilgan) | `google_analytics_4/weekly-checklist.md` №7; `yandex_metrika/weekly-checklist.md` №7 |
| **E. Indekslash-yetkazib berish va sifat (10 daqiqa)** | | | |
| 19 | Bing → **IndexNow** (12 soat, Insights Need Attention, Important URLs Missed); Yandex → **Переобход страниц** kvotasi, **Файлы Sitemap** OK | Missed ≠ 0 → bo'lim; 403 kalit; cron FAILED | `bing_webmaster_tools/indexnow.md` §4–6; `yandex_webmaster/weekly-checklist.md` №8–9 |
| 20 | GSC → **Качество → Core Web Vitals** + **Улучшения**; Yandex → **Заголовки и описания**; Bing → Recommendations soni | yangi Poor guruh; dubl % pasayishi; High qoidalar | `google_search_console/experience-and-enhancements.md`; `yandex_webmaster/titles-descriptions-duplicates.md`; `bing_webmaster_tools/recommendations-site-scan-inspection.md` |
| 21 | Metrika → **Мониторинг** (Роботы, Нагрузка на сайт, Время загрузки страниц p90) | robot ulushi ×2; «Ответ сервера» p90 ×1,5 (CDN taqqoslash) | `yandex_metrika/monitoring-reports.md` |
| 22 | Yandex → **Региональность** («Узбекистан» so'rovi), **Уведомления**; GSC/Bing/Yandex egalar | so'rov statusi; begona ega yo'q | `yandex_webmaster/regionality.md`; `cross_tool/ownership-and-notifications.md` |

**Oylik qo'shimcha (≈40 daqiqa):** GSC Ссылки / Branded / API-arxiv; GA4 referral top-20, Data filters, Unwanted referrals, Tasks; Bing Topics Portfolio,
Site Scan, Backlinks-to-any-site, Keyword Research; Yandex Инструменты (robots/Sitemap/ответ сервера/IP), Показатели качества; Metrika Счётчик/Фильтры
auditi, Вебмастер bog'lanish; AI-ko'rinish 9-savol testi (`ai_search_geo/ai-visibility-measurement.md`); yangiliklar → har papka `changelog.md`;
`tools/sync_docs.py`. **Choraklik:** kanonik AI-host ro'yxati versiyasi; GA4 retention/rollar; egalik-inventar; platform property kerakmi.

## Mualliflik

O'z so'zimiz bilan qisqa konspekt + manba-URL + «Holat»/«as of» sana; sahifalar so'zma-so'z ko'chirilmaydi (bitta qisqa iqtibosdan ko'p emas);
ikkilamchi manba faqat sana uchun va «(2)/ikkilamchi» belgisi bilan; jonli kabinet-raqamlar — sana bilan, sozlama o'zgartirilmasdan.

## Joriy xulosalar

Umumiy jadval: `/Users/mac/Documents/Skills/seo-webmasters/README.md` («Eng muhim xulosalar» + «Vosita → bizda yoqilganmi») — har ishdan oldin o'qi.

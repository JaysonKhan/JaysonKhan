# Google Search Console — bilim bazasi (uzexam.uz · edustats.uz · jaysonkhan.com)

> **Holat: 2026-11-08** (birinchi yig'ish + o'sha kuni kechki tekshiruv-tuzatishlar, changelog §2). Manbalar: Search Console Help (`support.google.com/webmasters`, 28 sahifa),
> Search Central blog (18) + hujjat/«Latest documentation updates» (9), Google Search Status Dashboard, Search Console API
> hujjatlari, Google Analytics yordami (1 sahifa), OpenAI nashriyot-FAQ (1), ikkilamchi (12). Jami 72 manba — `manifest.json` (url, sarlavha,
> mavzu-fayl, sana, o'qilgan matn sha256, o'qish chuqurligi). Ikkilamchi manbalar (SERoundtable, SEL, SEJ…) faqat sana va
> kuzatuv uchun, har joyda «ikkilamchi» deb belgilangan; rasmiy tasdiq topilmagan fakt — faylning «Tekshirilmagan» bo'limida.
> Uslub `ai-apis` bilan bir xil: o'z so'zimiz bilan konspekt, har faktda manba, bitta qisqa iqtibosdan ko'p emas.

## Fayllar

| Fayl | Mavzu |
|---|---|
| [performance-report.md](performance-report.md) | «Результаты поиска»: metrikalar, 16 oy, Web text/multimodal (2026-09-24), o'lchovlar va Search appearance ro'yxati, regex/compare, branded filtri, haftalik/oylik ko'rinish, izohlar (annotations), **AI-konfiguratsiya tugmasi** mavjudlik qoidalari |
| [generative-ai-reports.md](generative-ai-reports.md) | «Генеративный ИИ»: 2026-06-03 → 08-31 hamma saytlar, faqat impressions, nimalar kiradi/kirmaydi, **Search generative AI control**, AI Overviews/AI Mode qanday sanaladi, nega hisobot goh yo'q |
| [ai-traffic-attribution.md](ai-traffic-attribution.md) | GSC nimani ko'radi (Google AI) va ko'rmaydi (ChatGPT, Perplexity, Copilot, Claude, Gemini app, Yandex); `utm_source=chatgpt.com` rasmiy; UTM-dublikatlarni GSC bilan tekshirish |
| [recommendations-insights-achievements.md](recommendations-insights-achievements.md) | Overview tavsiya-kartalari (qoidalar: faqat tavsiya bo'lganda, eskiradi), «Статистика» (Insights, query groups, branded karta), «Достижения» |
| [discover.md](discover.md) | «Рекомендации» (yulduzcha) = Discover hisoboti: chegara, metrikalar, moslik (1200 px rasm), **2026-02 Discover core update**, anomaliyalar |
| [indexing-reports.md](indexing-reports.md) | «Страницы» statuslari, **«Last updated» nega 2–3 hafta qotadi**, Sitemaps, Removals, URL Inspection va kvotalar |
| [experience-and-enhancements.md](experience-and-enhancements.md) | Core Web Vitals (CrUX 28 kun), rich result hisobotlari (Breadcrumbs, Profile page), **2025–2026 structured data bekor qilishlari** (Practice problems, FAQ, Course info…) |
| [links-security-manual-actions.md](links-security-manual-actions.md) | Links, Security issues, Manual actions; 2026 jazo-siyosati (back button hijacking, site reputation EEA, spam report, UGC) |
| [api-and-bigquery.md](api-and-bigquery.md) | Search Analytics API (`hour`, regex, 25 000 qator, `dataState`), kvotalar, BigQuery eksport jadvallari/maydonlari, saqlash muddati va arxiv strategiyasi |
| [search-central-policies-2025-2026.md](search-central-policies-2025-2026.md) | Core/spam update taqvimi 2025–2026, tushishdan keyingi rasmiy tartib, spam-siyosatlar, AI-kontent pozitsiyasi, gen-AI optimizatsiya qo'llanmasi, crawler hujjat ko'chishlari |
| [data-freshness-and-anomalies.md](data-freshness-and-anomalies.md) | Har hisobot qanchalik tez yangilanadi; Google e'lon qilgan 2026 anomaliyalari (impressions 2025-05-13…2026-04-27 kam ko'rsatilgan!); «tushish» protokoli |
| [crawl-stats-and-robots-report.md](crawl-stats-and-robots-report.md) | **Crawl stats** (Host status 3 toifa, By response/file type/purpose/Googlebot type, javob vaqti) + **robots.txt hisoboti**; qizil chiziqlar, tekshiruv protokoli, Googlebot IP-tasdiq fayllari; anti-scraping 403, tungi 5xx, CDN-dan keyingi o'zgarish |
| [platform-properties.md](platform-properties.md) | Platform properties (Instagram/TikTok/X/YouTube, 2026-07-29): qanday ochiladi, nima ko'rsatadi, Telegram yo'q, bizga foydasi bormi |
| [weekly-checklist.md](weekly-checklist.md) | 17 qadamli haftalik + oylik ro'yxat, mulk-xos eslatmalar, egasining 3 holatiga qisqa javob |
| [changelog.md](changelog.md) | Shu bazaning yangilanish jurnali + Search Console/Search Central 2025–2026 xronikasi (yangidan eskiga) |
| `manifest.json` | O'qilgan har sahifa: url, title, topic_file, fetched_at, sha256, read_depth |

## UzExam/EduStats uchun eng muhim (2026-11-08)

| # | Nima | Biz uchun ma'nosi / harakat | Fayl |
|---|---|---|---|
| 1 | **Gen-AI performance reports** 2026-06-03 e'lon, 2026-08-31 dan hamma saytlarda; faqat **impressions**, queries yo'q; sayt chegaradan past bo'lsa ko'rinmaydi | «Генеративный ИИ» = shu; bosishlar hamon Web ichida; haftalik: AI-impressions ↑ & Web clicks ↓ naqshi | generative-ai-reports |
| 2 | **Search generative AI control** (Settings) — default Include; Exclude = AI Overviews/AI Mode/Discover-AI'dan 0 trafik; o'qitishga ta'sir qilmaydi (Google-Extended alohida) | 3 mulkda Include ekanini tekshirish; o'zgartirmaymiz | generative-ai-reports §4 |
| 3 | **AI Mode** 2025-06-16 dan Web yig'indisida, alohida bosish-filtri yo'q; AI Overviews ham Web | GA4 google/organic ≈ GSC Web; «AI-trafik» faqat impressions darajasida ajraladi | ai-traffic-attribution |
| 4 | **Web: multimodal** (Lens/Circle to Search) 2026-09-24 dan alohida tur, queries yo'q; Gen-AI hisobotida ham | sentyabr oxiridan Web taqqoslashlarida sakrash bo'lishi mumkin | performance-report §2 |
| 5 | **AI-powered configuration** (2025-12-04) — eksperimental, 20 so'rov/kun, faqat Search results; yordam sahifasi: «This feature is currently only visible to a small percentage of Search Console users for testing and feedback» (help 17011165, 2026-11-08); blog: «limited set of websites». Mavjudlik darajasi aniq emas: yordam sahifasi 'users' deydi, 2025-12-04 blog esa 'a limited set of websites' — Tekshirilmagan; tugma goh bor/goh yo'q bo'lsa ikkala sabab ham mumkin | 11-08 da edustats mulkida tugma bor edi; Discover/News'da bo'lmaydi | performance-report §7 |
| 6 | **Recommendations** — faqat tavsiya bo'lganda, muntazam qayta hisoblanadi, eskiradi; «AI tavsiya» degan alohida funksiya yo'q | karta yo'q = muammo emas; chiqsa annotatsiya + jurnal | recommendations-insights-achievements §1 |
| 7 | **Page indexing «Last updated»** uchun rasmiy jadval yo'q; 2026 da 2–3 haftalik qotishlar (06-11→07-03, 10-16→10-27+) | 23.10.2026 shtampi normal; indeks holatini URL Inspection + Performance'dan oling | indexing-reports §2 |
| 8 | Google e'loni (2026-04-03): **impressions 2025-05-13…2026-04-27 kam ko'rsatilgan → CTR va o'rtacha pozitsiya ham noto'g'ri**; clicks to'g'ri. Qo'shimcha (ikkilamchi, keng tasdiqlangan): 2025-09-10…14 `&num=100` o'chirilishi — desktop impressions ↓, pozitsiya ↑ | 2026-06 baseline va 2026-08 audit CTR/pozitsiyalari shu davr ichida — **pozitsiya-asosli tahlil (striking distance) uchun bu davr ishonchsiz**; 11-02 o'lchovi tashqarida; 2025-09 dan keyin impressions↓+position↑ = artefakt | data-freshness-and-anomalies §2 |
| 9 | Structured data: **Practice problem/Dataset** 2026-01 da o'chdi; **FAQ** 2026-05-07 dan Search'da yo'q (API 2026-08); Course info va 4 tur 2025-09 | UzExam test sahifalarida Practice problem/FAQ markup qoldig'i bo'lsa olib tashlash; hisobot yo'qolishi normal | experience-and-enhancements §4 |
| 10 | Reyting taqvimi: so'nggi **core** 2026-11-10…11-24, keyingisi dekabrda (11-24 da oldindan e'lon); spam 06-24, 08-18, **09-24**; **Discover core update 2026-02-05** (mahalliy saytlar, kamroq clickbait); kichik uzluksiz core-o'zgarishlar e'lon qilinmaydi | tushish tahlilida annotatsiya; EduStats Discover uchun «local-first» foyda | search-central-policies §1 |
| 11 | Spam-siyosat: **scaled content abuse** gen-AI'ni aniq nomlaydi; **back button hijacking** (kuchga 2026-06-15); spam report → manual action; **UGC** oldini olish qo'llanmasi (2026-10-26); site reputation EEA o'zgarishi bizga tegmaydi | AI-regen savollar — foyda/tekshiruv isboti; EduStats sharhlar va UzExam UGC moderatsiya | search-central-policies §3–4, links-security |
| 12 | Yangi analitika: **branded filtri** (top-level mulk, 2026-03-11 hamma mos saytlar), **haftalik/oylik grafik** (2025-12-10), **annotations** (≤120 belgi, 200/mulk, 500 kun), **query groups** (katta hajm) | haftalik taqqoslash weekly'da; har deploy annotatsiya | performance-report §5–7 |
| 13 | **16 oy** saqlash (GA yordami tasdiqlaydi); BigQuery eksport backfill'siz | API bilan haftalik arxiv; 2027-03 gacha qaror | api-and-bigquery §4 |
| 14 | **ChatGPT** havolalarida `utm_source=chatgpt.com` — **o'z ma'lumotimiz bilan TASDIQLANDI 2026-11-08** (Metrika UTM: uzexam 217, edustats 259 tashrif/hafta; GA4 → AI Assistant); GSC'da Google'dan tashqari AI **hech qachon** ko'rinmaydi | «ChatGPT'dan kelyaptimi» — GA4/Metrika savoli; GSC'da `[?&]utm_` regex = 0 bo'lsin | ai-traffic-attribution |
| 15 | **Platform properties** (2026-07-29 global): Instagram/TikTok/X/YouTube Search'dagi ko'rinishi, domen egaligisiz; **Telegram yo'q**; faqat Google-trafik (platforma ichidagi ko'rishlar emas) | UzExam/EduStats YouTube/Instagram kanallari uchun ixtiyoriy mulk — how-to | platform-properties |
| 16 | Gen-AI uchun optimizatsiya (2026-05-15): llms.txt/Markdown/maxsus markup **kerak emas**; shart — indekslangan + snippet + Include | «GEO» xarajati yo'q; sifat + texnik gigiyena | search-central-policies §5 |
| 17 | **Crawl stats** («Статистика сканирования», faqat domen/ildiz mulk): Host status (robots.txt / DNS / server), By response, avg response time, 90 kun — anti-scraping 403/ban, tungi 5xx-burst va **infra o'zgarishi** uchun asosiy signal; robots.txt hisoboti — fetch-status + 30 kunlik versiyalar | **haftalik**ka ko'chdi (checklist №16–17); edustats baza 11-08: 163K so'rov/90 kun, avg 460 ms, host yashil, 200 94 % | crawl-stats-and-robots-report |

## Egasining 4 savoliga javob — qaysi faylda
1. **2025–2026 da nima yangi** → changelog.md (xronika) + har faylning birinchi jadvali.
2. **«Bir ishlab, bir ishlamayapti»** → recommendations-insights-achievements.md §1.3 va §4 (jamlangan jadval), performance-report.md §7 (AI-konfiguratsiya), generative-ai-reports.md §6.
3. **AI-yordamchilar trafigi va attributsiya** → ai-traffic-attribution.md (GSC qamrovi, rasmiy UTM), generative-ai-reports.md §5.
4. **Haftalik nimani tekshirish** → weekly-checklist.md.

## RU interfeys ↔ rasmiy nom

Chap menyu **jonli yozib olindi** 2026-11-08 (edustats.uz URL-prefix mulki, akkaunt tili RU; `ko'rilgan`). Uch mulkda menyu bir
xil, faqat ma'lumotga bog'liq punktlar (Discover, Gen-AI, ayrim Enhancements) bor-yo'q bo'ladi. `taxminiy` = jonli
ko'rilmagan, Google RU-lokalizatsiyasi bo'yicha. ai_search_geo papkasi shu jadvaldan foydalanadi (bir xil matn).

| RU (chap menyu / sahifa) | EN rasmiy | Holat | Izoh |
|---|---|---|---|
| Обзор | Overview | ko'rilgan | Recommendations kartalari shu yerda |
| Статистика | Insights | ko'rilgan | `/performance/insights` |
| **Эффективность** (guruh sarlavhasi = Search results hisobotiga havola) | Performance → Search results | ko'rilgan | sahifa sarlavhasi «Эффективность», brauzer-sarlavhasi «Данные по эффективности контента в результатах поиска»; filtr «Тип поиска: Веб-поиск (текст)»; «Результаты поиска» nomi guruh ichida bir nechta hisobot bo'lganda (Discover/News bor mulkda) ko'rinadi — egasi uzexam'da shuni ko'rgan (taxminiy) |
| Эффективность → **Генеративный ИИ** | Generative AI performance report (Search) | ko'rilgan | nav punkti «Генеративный ИИ»; sahifa yo'li «Эффективность › Функции на основе генеративного ИИ (Beta)»; brauzer-sarlavhasi «Эффективность функций на основе генеративного ИИ в Поиске»; URL `/performance/search-analytics/ai` |
| Эффективность → Рекомендации (yulduzcha ikonka) | Performance → Discover | egasi ko'rgan (uzexam) | edustats menyusida 11-08 da yo'q (Discover-ma'lumot yo'q); Overview'dagi Recommendations kartalari bilan adashtirmang |
| Настройте отчет об эффективности с помощью ИИ (filtr-ikonka) | AI-powered configuration (experimental) | ko'rilgan | 11-08 edustats'da bor edi |
| Проверка URL | URL Inspection | ko'rilgan | |
| Индексирование → Страницы | Page indexing | ko'rilgan | «Last updated 23.10.2026» shtampi |
| Индексирование → Видео | Video indexing | ko'rilgan | |
| Индексирование → Файлы Sitemap | Sitemaps | ko'rilgan | |
| Индексирование → Удаления | Removals | ko'rilgan | |
| Качество → Core Web Vitals | Experience → Core Web Vitals | ko'rilgan | guruh nomi RU'da «Качество» |
| Качество → HTTPS | HTTPS | ko'rilgan | |
| Улучшения → Строки навигации | Enhancements → Breadcrumbs | ko'rilgan | `/r/breadcrumbs` |
| Улучшения → Проверка кода | Enhancements → Review snippets (`/r/review-snippet`) | ko'rilgan (yorliq), EN mosligi taxminiy | URL bo'yicha review-snippet; boshqa mulkda boshqa rich-result punktlari chiqadi |
| Проблемы безопасности и меры, принятые вручную → Меры, принятые вручную | Security & Manual Actions → Manual actions | ko'rilgan | |
| … → Проблемы безопасности | Security issues | ko'rilgan | |
| Ссылки | Links | ko'rilgan | |
| Достижения | Achievements | ko'rilgan | |
| Настройки | Settings | ko'rilgan | |
| Настройки → Подтверждение права собственности · Пользователи и разрешения · Связи · Изменение адреса · Массовый экспорт данных | Ownership verification · Users and permissions · Associations · Change of address · Bulk data export | ko'rilgan | |
| Настройки → AI controls → Генеративный ИИ в Поиске | Search generative AI control | ko'rilgan | URL-prefix mulkda «Наследовать настройки edustats.uz» |
| Настройки → Сканирование → robots.txt («Страница без ошибок», ОТКРЫТЬ ОТЧЕТ) | robots.txt report | ko'rilgan | |
| Настройки → Сканирование → Статистика сканирования | Crawl stats | ko'rilgan | sahifada: «Всего запросов на сканирование», «Общий размер скачивания», «Среднее время ответа (мс)», «Статус хоста», «По ответу / По цели / По типу файла / По типу робота Googlebot» |
| Настройки → О Маркере («Когда ресурс был добавлен в аккаунт») | About property | ko'rilgan | lokalizatsiya g'alati, lekin shunday |
| Параметры запроса / Statistika kartasi «Всего показов» | Total impressions | ko'rilgan | gen-AI hisobotida |

## Yangilash tartibi
```bash
python3 -I /Users/mac/Documents/Skills/seo-webmasters/tools/sync_docs.py google_search_console   # o'zgargan sahifalar
```
(umumiy vosita, 7 papkaning manifest'ini o'qiydi; `--baseline` o'qib bo'lgach; `--links` nisbiy havolalar; ildiz README).
Oyiga bir qo'lda ham: (1) https://developers.google.com/search/updates — yangi sanalar; (2) https://developers.google.com/search/blog;
(3) https://support.google.com/webmasters/answer/6211453 — anomaliyalar; (4) Status Dashboard.
O'zgarish bo'lsa: mavzu-fayl → `manifest.json` (fetched_at, sha256) → `changelog.md` sana bilan → shu README jadvali.

## Sources (indeks sahifalar)
- https://support.google.com/webmasters/answer/9133276 — Reports at a glance (hisobotlar ro'yxati)
- https://support.google.com/webmasters/topic/9456557 — All reports and tools
- https://developers.google.com/search/updates — Latest documentation updates
- https://developers.google.com/search/blog — Search Central blog (arxiv indeksi)
- https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history — Ranking updates
- https://developers.google.com/webmaster-tools — Search Console API
To'liq ro'yxat (72 manba, sha256 bilan) — `manifest.json`; har mavzu-fayl oxirida o'z manbalari.

# Yandex Metrika — SEO/webmaster bilim bazasi (uzexam.uz · edustats.uz · jaysonkhan.com)

> **Holat: 2026-11-08** (birinchi yig'ish). Manba: Яндекс Метрика Справка — https://yandex.ru/support/metrica/ru/ (indeks: `https://yandex.ru/support/metrica/ru/llms.txt`, 379 sahifa; har sahifaning `.md`-versiyasi bor),
> API hujjatlari — https://yandex.ru/dev/metrika/ru/ (indeks `llms.txt`, 382 sahifa), rasmiy yangiliklar — https://b2b.yandex.ru/adv/news?tag=metrika, yordam-changelog — https://yandex.ru/support/metrica/ru/changelog.md.
> 136 rasmiy yordam/dev sahifasi yuklab olindi va hash qilindi (102 tasi to'liq o'qildi, 29 — grep/skim, 5 — faqat indeks orqali; 2 ta URL 404), 2 `llms.txt` indeks, 19 rasmiy Yandex Реклама yangilik-posti, 6 ikkilamchi manba (faqat sana/kuzatuv uchun, matnda «ikkilamchi» deb belgilangan). Ro'yxat + sha256: [`manifest.json`](manifest.json) (166 yozuv). O'z so'zimiz bilan konspekt; sahifalar ko'chirilmagan.

## Fayllar

| Fayl | Nima bor |
|---|---|
| [counter-settings.md](counter-settings.md) | Hisoblagich sozlamalari: manzil/qo'shimcha manzillar, «Принимать данные только с указанных адресов» (+поддомены), часовой пояс, Вебвизор/карта кликов (bizda o'chiq), IP-maskalash, tayм-aut, ограниченный режим, init-parametrlar (`clickmap`, `webvisor`, `accurateTrackBounce`…), Management API maydonlari |
| [filters-robots-and-data-gaps.md](filters-robots-and-data-gaps.md) | Filtrlar/operatsiyalar, «Не учитывать мои визиты», robotlar (identifikatsiyalangan vs xulq; qaytarib bo'lmaydigan filtr), «ma'lumot yo'qoldi» 9-qadamli diagnostika, kvotalar (5 000/kun, 200/5 min), semplirovanie, kirish-filtrlari va rollar |
| [traffic-sources-reports.md](traffic-sources-reports.md) | Manba qanday aniqlanadi (birinchi просмотр metkasi → referer), 12 manba turi + API id, hisobotlar «Источники, сводка», «Сайты», «Поисковые системы/запросы», «Социальные сети», «Мессенджеры», «Рекомендательные системы», «Рекламные системы», ichki o'tishlar, **atributsiya modellari 2026-05-20** |
| [ai-assistant-traffic.md](ai-assistant-traffic.md) | ChatGPT/Perplexity/Gemini/Copilot/Claude/Алиса AI trafigi Metrika'da qayerga tushadi (AI-tur YO'Q), ChatGPT UTM (ikkilamchi), segment-retsept, Reporting/Logs API filtrlari |
| [utm-and-labels.md](utm-and-labels.md) | UTM/Openstat/from/yclid/ysclid/ymclid/gclid qoidalari, manba-turini belgilaydigan juftliklar, **bizning nomlash standarti** (uzexam⇄edustats, Telegram-bot, email, QR, ilova), PII taqiqi |
| [cross-domain-and-multisite.md](cross-domain-and-multisite.md) | Bir hisoblagich vs alohida hisoblagichlar + guruh-hisobot, «Дополнительные адреса» semantikasi, ClientID/`_ym_uid`/UserID, tenant-subdomenlar |
| [goals-and-conversions.md](goals-and-conversions.md) | Maqsad turlari va limitlar, `reachGoal`, «Параметры» va Мультицель (2026-06), avto-maqsadlar, **offline-konversiyalar CSV/API (21 kun) + Telegram-bot retsepti**, параметры посетителей |
| [logs-api.md](logs-api.md) | Logs API: cheklovlar (1 yil, 3 000 belgi, 10 GB, kecha), ish tartibi, atributsiya parametri (2026-06-25), визит/хит maydonlari, first-touch eksport retsepti, Data Streaming (Pro) |
| [reporting-api.md](reporting-api.md) | OAuth (scope'lar), `/stat/v1/data*` parametrlari, parametrizatsiya, segment-sintaksis, presetlar, namuna so'rovlar, kvotalar/xatolar |
| [privacy-retention-and-data.md](privacy-retention-and-data.md) | Saqlash muddatlari jadvali, cookie'lar, GDPR/PII taqiqi, consent-banner, opt-out, o'chirish/tiklash, bildirishnomalar (email, Telegram haftalik hisobot, Инсайты) |
| [webmaster-integration.md](webmaster-integration.md) | Metrika ↔ Вебмастер bog'lash, «Обход по счётчикам», statuslar, `ysclid` va qidiruv iboralari, 2026-06 Tag Manager tasdig'i |
| [whats-new-2025-2026.md](whats-new-2025-2026.md) | Xronologiya 2024–2026, **2026-10 DC-sboy va cheklangan rejim**, «goh bor, goh yo'q» funksiyalar jadvali, bizga ta'siri, kuzatish tartibi |
| [monitoring-reports.md](monitoring-reports.md) | «Мониторинг» bloki: «Время загрузки страниц» (DNS/ответ сервера/DOM, kvantil 50/90), «Нагрузка на сайт», «Трафик по минутам», «Роботы»; sayt-mavjudligi monitoringi 2024-09-03 yopilgan — muqobil; CDN foydasini va tungi restart «soxta-signal»larini o'lchash |
| [weekly-checklist.md](weekly-checklist.md) | Haftalik 9 band + oylik — alohida fayl (README'dan ko'chirildi) |
| [changelog.md](changelog.md) | Bu bazaning o'zgarishlar jurnali |
| `manifest.json` | Har o'qilgan sahifa: url, title, topic_file, fetched_at, sha256, read_depth, kind |

Qo'shni papkalar (`google_search_console/`, `yandex_webmaster/`, …) — boshqa vositalar; bu fayl faqat Metrika.

---

## UzExam/EduStats uchun eng muhim (2026-11-08)

| # | Nima | Qayerda | Qilish kerak |
|---|---|---|---|
| 1 | **2026-10-08…20 Yandex DC-hujumlari** → Metrika kabineti yopiq, 10-16 dan «cheklangan rejim»; ma'lumot **yig'ilgan**, 10-11 dan kechikib ko'rsatilgan, Logs API kechikkan, offline-konversiya statuslari xato bo'lishi mumkin. Bizning «Статистика на странице списка счётчиков может временно не отображаться» banneri — shu davr | [whats-new §1](whats-new-2025-2026.md) | Grafiklarga 10-08…10-20 izoh; hafta-ga-hafta solishtirishda chiqarib tashlash; Logs API'dan 10-11…10-20 qayta yuklash |
| 2 | **AI-assistent manba turi YO'Q.** ChatGPT/Perplexity/Gemini/Copilot/Claude → referer bo'lsa «Переходы по ссылкам на сайтах» (hisobot **Сайты**), UTM bo'lsa «Метки UTM»da ham; referer'siz (ilova) → «Прямые заходы»; Алиса AI → ehtimol Яндекс organic ichida (ikkilamchi) | [ai-assistant-traffic](ai-assistant-traffic.md) | Segment «AI assistants» (referer ∪ utm_source) 3 hisoblagichda; haftalik vidjet; raqam = pastki baho |
| 3 | **Atributsiya 2026-05-20:** «Первый», «Последний значимый», «из Директа» o'chirildi; qoldi `last`, `cross_device_first`, `cross_device_last_significant`, `automatic`; API 2026-06-25 dan eski qiymatlarni jim map qiladi | [traffic-sources §5](traffic-sources-reports.md) · [reporting-api §3](reporting-api.md) | Skriptlarda `lastsign`/`first` nomlarini yangilash; hisobotlarda `last` + `cross_device_last_significant` yonma-yon |
| 4 | **«Принимать данные только с указанных адресов»** — ro'yxatda yo'q xost (tenant-subdomen, yangi domen) **xatosiz nolga** tushadi; «Включая поддомены» alohida belgi | [counter-settings §1](counter-settings.md) · [filters §3](filters-robots-and-data-gaps.md) | uzexam: `mirrors2` + поддомены tekshirish (API `GET counter?field=mirrors`); oyiga 1 audit |
| 5 | **Reporting API kvotasi 200 so'rov/5 min** (2025-12-17), 5 000/kun/login, Logs API 10 so'rov/s | [filters §4](filters-robots-and-data-gaps.md) | Cron'larda throttle + 429 backoff |
| 6 | **2025-04-30 просмотр-hisoblash o'zgargan** (глубина/время/отказы siljidi), «(устар.)» metrikalar 05-27 dan | [whats-new §3](whats-new-2025-2026.md) | YoY solishtirishda «(устар.)» yoki 2025-05 dan keyingi davr |
| 7 | **UTM standarti (yagona matritsa, GA4 bilan bir xil):** saytlararo `utm_source=<domen>&utm_medium=referral`; Telegram kanal-posti `telegram`+`social`; bot-push `telegram`+`push`; email/qr/cpc; registrga sezgir, PII taqiq. (Avvalgi `messenger` varianti bekor — GA4'da Unassigned edi) | [../cross_tool/utm-standard.md](../cross_tool/utm-standard.md) (+ [utm-and-labels §3](utm-and-labels.md)) | Barcha saytlararo/bot ssilkalarini standartga keltirish; «Метки UTM»da tekshirish |
| 8 | **Saytlararo oqim** — boshqa saytimizni «Дополнительные адреса»ga QO'SHMANG (ichki o'tishga aylanadi); 3 alohida hisoblagich + UTM + «Сайты»; umumiy ko'rinish uchun metka-guruh hisoboti | [cross-domain](cross-domain-and-multisite.md) | Django `SECURE_REFERRER_POLICY` kamida `strict-origin-when-cross-origin` |
| 9 | **Telegram-bot/Click konversiyalari** — offline-konversiya CSV/API (`ClientID` yoki `UserID`, 21 kun oynasi, ≤ 3 soat), hisobot «Офлайн-конверсии» sabablar bilan (2026-06-26) | [goals §5](goals-and-conversions.md) | `getClientID` → user/deep-link; kunlik upload cron |
| 10 | **Logs API** first-touch eksport: kecha va oldingisi, 1 yil/so'rov, 3 000 belgi, 10 GB, `clean`; robotlar xom ma'lumotda bor (filtrni YOQMANG — qaytarib bo'lmaydi) | [logs-api](logs-api.md) | Haftalik cron, T−3 qayta yuklash, `ym:s:isRobot=='No'` Reporting API'da |
| 11 | **«Goh bor, goh yo'q»** rasmiy shartlari: Инсайты (≥100 tashrif/kesim, ≥4 anomal kun), benchmarklar (opt-in), qidiruv iboralari (≥10 user), Direct-hisobotlar (ulangan kampaniya), yangi hisobot-interfeys («Новые отчёты» tugmasi, 2025-12-15), Вебвизор 6 oy ko'rilmasa o'chadi | [whats-new §5](whats-new-2025-2026.md) | Hech narsa buzilmagan — shartlarni bilish |
| 12 | **Yangi hisobotlar 2026:** Retention/kohorta (08-27, manba bo'yicha), «Средние показатели по индустрии» (09-18), «Параметры»-maqsad va Мультицель (06-16), voronkalarda offline qadamlar (05-13) | [whats-new §2](whats-new-2025-2026.md) | uzexam «qaytib kelish» = Retention; test-parametrlari = «Параметры» maqsadi |
| 13 | **Saqlash:** Вебвизор 15 kun, параметры посетителей 2 yil, offline 21 kun, hisoblagich o'chirilsa 3 oy, akkaunt ma'lumotlari o'chirilsa 14 kun; IP-maskalash geo-aniqlikni pasaytiradi (hududiy reyting uchun muhim) | [privacy](privacy-retention-and-data.md) | IP-maskalashni yoqmaslik (uzexam geo); Telegram haftalik hisobot + «Изменения в API» email obunasi |
| 14 | **Metrika ↔ Вебмастер:** hisoblagich «Привязан» + «Обход по счётчикам» — indeks tezlashadi, lekin nopublik sahifalar topiladi | [webmaster-integration](webmaster-integration.md) | 3 saytda status tekshirish; `noindex` tartibi |

### Egasining 4 savoli → qayerda javob

1. **2025–2026 da nima yangi/o'zgardi va bizga ta'siri** → [whats-new-2025-2026.md](whats-new-2025-2026.md) (§2–§3, §6).
2. **«Goh ishlaydi, goh yo'q» funksiyalar — rasmiy qoidalar** → [whats-new §5](whats-new-2025-2026.md) + [filters §3](filters-robots-and-data-gaps.md).
3. **AI-assistentlar trafigi va atributsiya** → [ai-assistant-traffic.md](ai-assistant-traffic.md) (+ [traffic-sources §1–2](traffic-sources-reports.md), [utm §2](utm-and-labels.md)).
4. **Haftalik nimani tekshirish** → [weekly-checklist.md](weekly-checklist.md) (boshqa 5 papka bilan bir xil format; ildiz
   README'dagi dushanba-marshruti shundan yig'iladi).

## Tekshirilmagan (bu bazada fakt sifatida yozilmagan)

- ChatGPT ssilkalaridagi aniq `utm_source` qiymati (`chatgpt` vs `chatgpt.com`) — OpenAI sahifasi 403/redirect, o'qiladigan rasmiy hujjat **yo'q** (da'vo egasi `../ai_search_geo/openai-chatgpt.md` §3); o'z «Метки UTM» hisobotimizdan oling va `../ai_search_geo/analytics-attribution.md` §7 ga yozing.
- Алиса AI / Нейро o'tishlarining referer'i (`yandex.ru/search` → organic) — faqat Habr-kuzatuv.
- Logs API'da `cross_device_first` uchun maydon-nomi yozilishi; Reporting API `date1/date2` defaultlari, `limit` maksimumi, `currency=UZS`.
- «Принимать данные только…» rad etilgan hitlarning hech qayerda ko'rinmasligi — bizning kuzatuv, rasmiy tasdiq yo'q.
- Bannerning aynan matni («Статистика на странице списка счётчиков может временно не отображаться») rasmiy sahifalarda topilmadi; 2026-10-16 cheklangan rejim posti bilan mos.

## Yangilash tartibi

0. Umumiy vosita: `python3 -I /Users/mac/Documents/Skills/seo-webmasters/tools/sync_docs.py yandex_metrika` (7 papka manifest'ini
   o'qiydi; `--baseline`, `--links`).
1. (qo'lda) `manifest.json`dagi har `official-doc` URL — `.md`-versiya: `curl -sL -A Mozilla/5.0 <url>` → front-matter (`---…---`) va `> **Documentation Index:**` qatorini olib tashlang → bo'shliqlarni bittaga yig'ing → `sha256`; farq bo'lsa sahifani qayta o'qib mavzu faylini yangilang, `fetched_at`/`sha256`ni yangilang, `changelog.md`ga sana bilan qayd.
2. Yangi sahifalar: `https://yandex.ru/support/metrica/ru/llms.txt` va `https://yandex.ru/dev/metrika/ru/llms.txt` indekslarini saqlangan hash bilan solishtiring.
3. Yangiliklar: yordam-changelog (`/ru/changelog.md`), API-changelog (`/dev/metrika/ru/intro/changelog.md`), `b2b.yandex.ru/adv/news?tag=metrika` (+ teg'siz lenta — sboy/tiklanish postlari).
4. `read_depth`: `full` — to'liq o'qilgan, `skim` — grep/qisman, `list` — faqat indeks orqali ma'lum, `none` — yuklanmagan (404/403).

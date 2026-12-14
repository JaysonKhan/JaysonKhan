# Yandex Vebmaster («Яндекс Вебмастер») — UzExam / EduStats / jaysonkhan bilim bazasi

> **Holat: 2026-11-08** (birinchi yig'ish). Manbalar: Яндекс Вебмастер Справка (yandex.ru/support/webmaster), rasmiy blog
> (webmaster.yandex.ru/blog), Yandex kompaniya yangiliklari va IR press-relizlari, Metrika Spravka (manba-atributsiya),
> API hujjati — jami **69 sahifa** (ro'yxat + sha256: [`manifest.json`](manifest.json)) + **jonli UI tekshiruvi**
> (egasining akkaunti, 3 sayt, faqat o'qish). O'z so'zimiz bilan konspekt; har faktda manba; sahifalar so'zma-so'z
> ko'chirilmagan. Ikkilamchi (SEO-blog) manbalar faqat sana/yo'nalish topish uchun ishlatilgan va «Tekshirilmagan»
> bo'limlarida belgilangan.

## Fayllar

| Fayl | Nima bor |
|---|---|
| [neurowebmaster.md](neurowebmaster.md) | «Нейровебмастер» (2025-09-29): nima, qayerda (2025 «?» vidjeti → 2026 menyu punkti), chegaralar, nega «ba'zan yo'q» (11-08 da o'chiq), bizga qanday ishlatish |
| [iks-site-quality-index.md](iks-site-quality-index.md) | ИКС: signallar, 2026-02-27 algoritm yangilanishi, ranjirlashga ta'sir yo'q, qayerda, «—» qoidasi, taqqoslash (20 sayt), bizning qiymatlar (10 / 10 / —) |
| [regionality.md](regionality.md) | «Региональность»: jarayon, talablar, muddatlar (Spravka «kunlar–haftalar», UI «7 kun»), mamlakat darajasi, Yandex Biznes, bizning «Узбекистан» so'rovi (10-25, navbatda), «данные временно не обновляются» izohi |
| [titles-descriptions-duplicates.md](titles-descriptions-duplicates.md) | «Заголовки и описания»: vosita, yangilanish, eksport (hozir yo'q), uzexam 1 347/4 110 dubl — sabablar (`/u/` profillar, «Premium talab qilinadi» `/sat/learn/*`) va reja |
| [metrika-link-and-counter-crawl.md](metrika-link-and-counter-crawl.md) | «Привязка к Яндекс Метрике» + «Обход по счётчикам»: ikki qadam, statuslar, xavf/foyda, 3 saytda ham yoqilmagan |
| [robots-txt-clean-param.md](robots-txt-clean-param.md) | Yandex robots.txt: direktivalar, `Host` (2018-03-20) va `Crawl-delay` (2018-02-22) bekor, `Clean-param` spetsifikatsiyasi, yangi «Настройка GET-параметров» (2025-12), `YandexAdditionalBot`, robot/IP tekshiruvi |
| [indexnow-recrawl-sitemaps.md](indexnow-recrawl-sitemaps.md) | IndexNow (endpoint, 10 000, kodlar, 10 daqiqa), «Переобход страниц» kvotasi va statuslari (API), «Скорость обхода», Sitemap qoidalari va «Файлы Sitemap» statuslari (10×/30 kun) |
| [signs-reviews-reputation.md](signs-reviews-reputation.md) | «Знаки» (joriy 3 ta; 2022-10-19 bekor qilinganlar), «Отзывы и рейтинг в Поиске», «Баллы за отзывы» (2026) |
| [alice-ai-neuro-answers.md](alice-ai-neuro-answers.md) | Нейро → Алиса AI xronologiyasi (2024-04 → 2026-09), manbalar qanday tanlanadi (ЭПОС), opt-out, «Видимость сайта в Алисе AI» (SoV, 3 oy, haftalik), Metrika atributsiyasi |
| [ranking-updates-2025-2026.md](ranking-updates-2025-2026.md) | Rasmiy ranjirlash e'lonlari: 2024-03-22 Проксима, 2025-03-28 sifat/AI-kontent 99 %, 2026-04-07 ИИ-блендер + Alice AI Search ×1,5, 2026-09-11; bizga xulosalar |
| [outage-2026-10.md](outage-2026-10.md) | 2026-10 avariya (UAV hujumlari, 3 DC): xronologiya, nima ishlaydi/ko'rish rejimi, bizning kabinetdagi bannerlar, nimaga ishonmaslik, tiklanishdan keyingi ro'yxat |
| [whats-new-2025-2026.md](whats-new-2025-2026.md) | Vosita yangiliklari 2025–2026 jadvali + «ba'zan bor/yo'q» qoidalari + **Turbo yopilgan** (2025-04-01; shartnoma 2026-06-02) |
| [security-violations-and-excluded-pages.md](security-violations-and-excluded-pages.md) | «Безопасность и нарушения» (9 tur, «Отправить на проверку», 30 kun), «Страницы в поиске → Исключённые» sabablari (LOW_DEMAND, DUPLICATE, NOT_CANONICAL, HTTP_ERROR, REDIRECT…), uzexam `/q/` + `/u/` xavfi, haftalik delta-mezonlar |
| [query-analytics.md](query-analytics.md) | «Эффективность»: «Статистика запросов», «Мониторинг запросов» (soatlik), URL-analitika β + API (100/kun), показ/позиция qanday sanaladi vs GSC, hudud «Узбекистан», haftalik skript-sxema |
| [serp-presentation.md](serp-presentation.md) | «Представление в поиске»: snippet/description, «Быстрые ссылки», favicon talablari, «Валидатор микроразметки», Open Graph/Schema.org — checklist 17-qator uchun |
| [weekly-checklist.md](weekly-checklist.md) | 19 bandli haftalik ro'yxat (menyu → URL → nimaga qarash), bir martalik sozlamalar, oylik, API, 2026-11-08 bazaviy holat |
| [changelog.md](changelog.md) | Bizning yangilanish jurnali + Yandex tomonidagi sanali o'zgarishlar/deprecation'lar |
| [manifest.json](manifest.json) | O'qilgan sahifalar: url, sarlavha, mavzu-fayli, sana, sha256 (matn), jonli tekshiruv ro'yxati |
| `tools/hash_pages.py`, `tools/urls.txt` | qayta tekshirish: `python3 -I tools/hash_pages.py tools/urls.txt /tmp/new.json` → hash farqi = sahifa o'zgargan |

## UzExam / EduStats / jaysonkhan uchun eng muhim (2026-11-08)

| # | Topilma | Holat / harakat |
|---|---|---|
| 1 | **Avariya 2026-10-07→**: Vebmaster 10-11 dan tiklanmoqda; 11-08 da «Мои сайты», «Сводка», «Региональность», «Показатели качества» — «данные временно не обновляются», eksportlar yo'q, «Нейровебмастер» o'chiq. Indekslash esa davom etmoqda (uzexam «Обновления поиска до 5 ноября»). | Oktabr–noyabr Vebmaster raqamlariga asoslanib kod o'zgartirmaymiz; Yandex trafigi — Metrika bo'yicha. [outage-2026-10.md](outage-2026-10.md) |
| 2 | **«Узбекистан» hudud so'rovi** (uzexam, edustats; 2026-10-25) — UI «7 kun» va'da qilgan, 14 kun o'tdi, hali «Заявка принята в обработку». Sabab — avariya; Spravka'da umumiy muddat «kunlar–haftalar». | Bekor qilmaymiz/qayta yubormaymiz; kontakt sahifalarida to'liq manzil + telefon matn ko'rinishida bo'lsin. [regionality.md](regionality.md) |
| 3 | **«Нейровебмастер»** — faqat umumiy savollar (sayt bo'yicha emas), Spravka+KB asosida (YandexGPT 5 Pro); 2026-da chap menyu punkti, hozir disabled. | Tiklangach — Spravka o'rniga tez javob manbai; sayt masalalari — qo'llab-quvvatlash chati. |
| 4 | **uzexam dubl title/description 1 347 / 4 110**: `/u/<id>/` profillar (bir xil/bo'sh ismlar) va `/sat/learn/*` sahifalar robotga **«Premium talab qilinadi»** title bilan beriladi. | Profillarni `noindex` yoki unikal title; `/sat/learn/*` uchun haqiqiy title+teaser yoki `noindex`; eksport ochilgach CSV tahlili. [titles-descriptions-duplicates.md](titles-descriptions-duplicates.md) |
| 5 | **«Обход по счётчикам Метрики» 3 saytda ham yoqilmagan** («Подключить»; uzexam Диагностика 25.10 dan). | edustats — yoqish; uzexam — avval yopiq zonalar (profil, test, admin) auth/robots bilan to'silganini tekshirib, «Примеры страниц»dan keyin. [metrika-link-and-counter-crawl.md](metrika-link-and-counter-crawl.md) |
| 6 | **«Видимость сайта в Алисе AI»** (2026-04-07): SoV faqat sayt yuqori turgan so'rovlarda; 3 oy, haftalik; **3 saytda ham «Пока недостаточно данных»**. Alisa klik Metrikada alohida manba emas (ehtimol «Яндекс» qidiruv ichida — rasmiy emas). | Yandex pozitsiyalari o'sgach qaytib tekshirish; `YandexAdditionalBot`ni bloklamaslik. [alice-ai-neuro-answers.md](alice-ai-neuro-answers.md) |
| 7 | **ИКС**: uzexam 10, jaysonkhan 10, edustats «—»; 2026-02-27 dan yangi algoritm; **ranjirlashga ta'sir qilmaydi**. | Faqat trend; «обновление ИКС» bildirishnomasi. |
| 8 | **Ranjirlash**: 2025-03-28 — AI-generatsiya past sifatli kontentni 99 % aniqlash; AI matn ekspert tekshiruvi + foyda bo'lsa OK. 2026-04-07 — SERP bloklari ИИ-блендер bilan, tez javoblar ×1,5. | uzexam regen-savollarda inson-tekshiruv/muallif signallari; yupqa sahifalarni indeksdan olish; CTR o'zgarishini SERP tuzilmasi bilan izohlash. [ranking-updates-2025-2026.md](ranking-updates-2025-2026.md) |
| 9 | robots.txt: `Host`/`Crawl-delay` e'tiborsiz; `utm_*`/`ysclid` Clean-param'siz avtomatik; o'z parametrlarimiz uchun `User-agent: Yandex` + `Clean-param`; yangi «Настройка GET-параметров». | robots auditi + GET-parametrlar sahifasi. [robots-txt-clean-param.md](robots-txt-clean-param.md) |
| 10 | IndexNow: 10 000 URL/so'rov, bir URL ≥10 daqiqada bir, kafolat yo'q; «Переобход» kunlik kvota (API `recrawl/quota`), avariyada ko'rish rejimi. | IndexNow davom; kvota qaytgach reliz URL'lari. |
| 11 | «Мониторинг важных страниц» uzexam 26/100. | 100 tagacha to'ldirish; bildirishnomalar. |
| 12 | Turbo-sahifalar **yopilgan** (2025-04-01); eski «Знаки» (Выбор пользователей, Популярный сайт) 2022-10-19 bekor. «Баллы за отзывы» — **mavjud emas** (RF rezident + .ru/.su/.рф sharti; .uz qabul qilinmaydi). | Eski yo'riqnomalarga ishonmaslik; «Баллы за отзывы»ni rejalashtirmaslik. [signs-reviews-reputation.md](signs-reviews-reputation.md) §4 |
| 13 | **«Безопасность и нарушения»** (9 tur, «Отправить на проверку», 30 kun) va **«Страницы в поиске → Исключённые»** sabablari (LOW_DEMAND = jazo emas, deyarli har kun qayta baholanadi) — uzexam 163K `/q/` + `/u/` uchun asosiy xavf-ko'rsatkichlar | Haftalik delta-mezonlar — [security-violations-and-excluded-pages.md](security-violations-and-excluded-pages.md) |
| 14 | **«Эффективность»** so'rov-analitikasi: показ 2-sahifada faqat ochilganda sanaladi, pozitsiya kun bo'yicha o'rtacha, «Мониторинг запросов» 150K so'rov / soatlik / 18 oy, URL-analitika API 100 so'rov/kun | GSC bilan farqlar + haftalik skript sxemasi — [query-analytics.md](query-analytics.md) |
| 15 | **«Представление в поиске»**: быстрые ссылки (ko'rsatish/yashirish, 2 hafta), favicon (SVG/120×120, 2 hafta, переобход bilan 3 kun), snippet (description, 2 hafta), «Валидатор микроразметки» | [serp-presentation.md](serp-presentation.md) |

## «Ba'zan ishlaydi, ba'zan yo'q» — qisqa javob

Vebmasterda ko'pchilik bloklar **shartli**: ma'lumot yetarli bo'lsa ko'rinadi («—», «Пока недостаточно данных»,
kulrang progress), mamlakatga qarab to'plam farq qiladi («Знаки»), ba'zi vositalar faqat kabinet ichida
(«Нейровебмастер»), 2026-10 dan esa avariya rejimi hamma narsani «vaqtincha» qilib qo'ydi. Rasmiy qoidalar jadvali —
[whats-new-2025-2026.md](whats-new-2025-2026.md) §3.

## Yangilash tartibi

1. `python3 -I /Users/mac/Documents/Skills/seo-webmasters/tools/sync_docs.py yandex_webmaster` (umumiy vosita; eski
   `tools/hash_pages.py` ham ishlaydi) → o'zgargan sahifalar.
2. O'zgargan sahifani WebFetch bilan qayta o'qish → mavzu faylini yangilash («Holat» sanasi) → `manifest.json`
   (fetched_at, sha256) → `changelog.md`ga sanali qayd.
3. Har dushanba: blog + «Новые возможности» + Telegram-kanal — yangi post bo'lsa shu tartib.

## Sources
Asosiy: https://yandex.ru/support/webmaster/ · https://webmaster.yandex.ru/blog/ · https://yandex.ru/support/webmaster/ru/service/about ·
https://yandex.ru/company/news/ · https://ir.yandex.ru/press-releases?year=2026 · https://yandex.ru/dev/webmaster/doc/ru/ ·
Telegram: https://t.me/+xFaQNWhQ6DJhYzUy. To'liq ro'yxat — `manifest.json`; har fayl oxirida o'z manbalari.

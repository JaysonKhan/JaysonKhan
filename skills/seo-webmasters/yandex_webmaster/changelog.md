# Yandex Vebmaster — o'zgarishlar jurnali

> Ikki qism: (A) bizning bilim bazasi yangilanishlari; (B) Yandex tomonidagi sanali o'zgarishlar (yangisi tepada).

## A. Bilim bazasi

### 2026-11-30 — haftalik sync
- Blog 11-23: 5 vosita va eksport tiklandi → `outage-2026-10.md` §1. Jonli: yangi «AI-аналитика» bo'limi → `alice-ai-neuro-answers.md` §3.
- «Обход по счётчикам» **hali ham yopiq** (uzexam, edustats). Spravkadagi ~25 «changed» sahifa mazmuni alohida o'qilmadi
  (`service/about.md` da yangi yozuv yo'q, oxirgisi 2026-04-07).

### 2026-11-23 — haftalik sync
- Spravkada ikki yangi URL: `service/site-indexing.md` («Статистика обхода», ma'lumot 6 soat ichida, XLS/CSV eksport) va
  `service/security-threats.md` («Безопасность и нарушения» — «Оптимизация сайта» bo'limida). Mazmun eski sahifalar bilan bir xil —
  qayta joylashtirish; konspekt o'zgarmadi.
- Blog: yangi post yo'q (oxirgisi 10-29 «Вебмастер восстанавливается» — sahifa 11-21 da texnik yangilangan).
- Jonli: «Обход по счётчикам» **hali ham «временно недоступен»** (uzexam: hisoblagich «Связан с Метрикой», Обход «Выключен»).

### 2026-11-08 — initial import
- 69 rasmiy sahifa o'qildi va hashlandi (blog 25, Spravka Vebmaster 31, Metrika Spravka 2, legal 1, API 3, yangiliklar/IR 7)
  — `manifest.json`.
- Jonli UI tekshiruvi (faqat o'qish): `/sites/`, uzexam `dashboard`, `optimization/checklist`, `optimization/quality`,
  `indexing/double-descriptions`, `efficiency/alice` (3 sayt), `serp-snippets/regions` (3 sayt).
- 13 mavzu fayli + README + manifest + tools.
- Ochiq savollar «Tekshirilmagan» bo'limlarida: Yandex Biznes UZ qamrovi; Alisa klik atributsiyasi; «Нейровебмастер»
  menyuga ko'chgan sana; hudud so'rovini qayta yuborish ta'siri; переобход navbati avariyada.

### 2026-11-16 — haftalik tekshiruv
- «Обход по счётчикам» hali bloklangan (uzexam'da tekshirildi), Alice AI — kechikish banneri + «недостаточно данных» → `metrika-link-and-counter-crawl.md`.
- Sync birinchi to'liq yurish (asos); blog-indeksda yangi post yo'q (oxirgisi 10-29). Сводка: «Нейровебмастер» tugmasi (disabled), 8 bildirishnoma.

## B. Yandex tomonidagi o'zgarishlar (rasmiy e'lon sanasi)

| Sana | O'zgarish | Fayl |
|---|---|---|
| 2026-11-23 | Tiklandi: Мониторинг запросов, Алиса AI, Страницы в поиске, Структура, Статистика запросов, eksport | outage |
| 2026-10-29 | Tiklandi: tashqi API, «Баллы за отзывы», «Безопасность и нарушения», «Скорость обхода», Metrika bog'lash | outage |
| 2026-10-16 | Qisman tiklanish; переобход/udalenie/billing ko'rish rejimi; eksport yo'q | outage |
| 2026-10-11 | Vebmaster vaqtincha mavjud emas (DC hujumlari 10-07…10-11) | outage |
| 2026-09-11 | Alice AI Search Pretrain ochiq kodda; tez javoblar modeli iyuldan prod'da | alice, ranking |
| 2026-09-07 | «Баллы за отзывы»: 40/100/150/200 ball | signs |
| 2026-08-24 | Wordstat redizayni | whats-new |
| 2026-06-25 | «Мониторинг запросов» — soatlik ma'lumot | whats-new |
| 2026-05-18 (2) | «Баллы за отзывы» ishga tushdi — sana faqat ppc.world; rasmiy blog/Telegram posti topilmadi; bizga mavjud emas (RF-rezident + TLD sharti) | signs |
| 2026-04-30 | Huquq tasdiqlash: Яндекс Тег Менеджер, GTM | whats-new |
| 2026-04-07 | «Видимость сайта в Алисе AI»; yagona Alisa/klassik interfeys; Alice AI Search ×1,5; ИИ-блендер | alice, ranking |
| 2026-02-27 | ИКС algoritmi yangilandi | iks |
| 2026-01-28 | Menyu: «Оптимизация сайта» ← «Показатели качества», «Отзывы», «Иконка ИКС» | whats-new |
| 2025-12-25 | SERP'da «Алиса AI» tugmasi/chat; 137 mln tez javob/kun | alice |
| 2025-12-11 | «Настройка GET-параметров» | robots |
| 2025-11-27 | «Диагностика сайта»: «Ошибки»/«Рекомендации»/«Самостоятельные проверки» | whats-new |
| 2025-10-15 | Huquq tasdiqlash registrator orqali (β) | whats-new |
| 2025-10-09 | So'rov-analitika URL bo'yicha (β), API limit 100/kun | whats-new, weekly |
| 2025-10-01 | «Проверка IP-адреса» | robots |
| 2025-09-29 | «Нейровебмастер» | neurowebmaster |
| 2025-07-04 | Rollar | whats-new |
| 2025-05-22 | Qidiruv Alisa texnologiyalari bilan (Нейро vorisi) | alice |
| 2025-04-01 | **Turbo-sahifalar yopildi** (e'lon 02-07; shartnoma: 02.06.2026 dan mavjud emas) | whats-new |
| 2025-03-28 | Sifatli kontent algoritmi: past sifat/AI 99 %, birinchi sahifada «в несколько раз» kam | ranking |
| 2025-02-28 | «Переобход страниц» hujjati | indexnow |
| 2024-10-22 / 09-26 | Menyu «Оптимизация сайта»/«Эффективность»; yangi dizayn | whats-new |
| 2024-10-03 | «Поиск с Нейро» | alice |
| 2024-04-16 | Нейро; `YandexAdditional` opt-out 2–14 kun | alice, robots |
| 2024-03-22 | Проксима sifat-klassifikatori yangilandi | ranking |
| 2022-10-19 | «Выбор пользователей», «Популярный сайт» va 4 rasmiylik toifasi olib tashlandi | signs |
| 2021-11-19 | Tashkilot insofsizligi signallari ranjirlashda | ranking |
| 2021-10-18 | IndexNow qo'llab-quvvatlanadi | indexnow |
| 2021-03-25 | Dubl title/description hisoboti | titles |
| 2019-11-20 | ИКС beta tugadi | iks |
| 2018-12-12 | Metrika hisoblagichi orqali obxod | metrika |
| 2018-08-31 | ИКС тИЦ o'rnida | iks |
| 2018-03-26 | Yandex.Каталог hududlari yangilanmaydi | regionality |
| 2018-03-20 | `Host` direktivasi e'tiborsiz (301 + «Переезд сайта») | robots |
| 2018-02-22 | `Crawl-delay` e'tiborsiz → «Скорость обхода» (e'lon 02-15) | robots |

## Deprecation / bekor qilinganlar (tez ko'rish)

| Nima | Holat | Sana |
|---|---|---|
| Турбо-страницы | yopilgan; bo'lim yo'q; shartnoma bo'yicha mavjud emas | 2025-04-01 / 2026-06-02 |
| `Host` | e'tiborsiz | 2018-03-20 |
| `Crawl-delay` | e'tiborsiz | 2018-02-22 |
| «Выбор пользователей», «Популярный сайт», «Визовые центры», «Бренды», «Сервисные центры», «Авиакомпании» | Vebmasterdan olib tashlangan | 2022-10-19 |
| Yandex.Каталог hududi | yangilanmaydi | 2018-03-26 |
| «Нейро» brendi | Alisa AI tarkibiga o'tgan (rasmiy «унаследует и расширит») | 2025-05-22 |
| Diagnostika 4 toifa (fatal/kritik/возможные/рекомендации) | UI'da 2 toifa; API eski | 2025-11-27 |

### 2026-11-08 (kech) — tekshiruv-tuzatishlar
- «Баллы за отзывы»: Spravka `service/review-points` qo'shildi — **RF soliq rezidenti + faqat umumiy TLD/.ru/.su/.рф** → .uz
  saytlarimiz uchun mavjud emas; 05-18 sanasi «(2) ppc.world» deb belgilandi (rasmiy post topilmadi); 40/100/150/200 (blog) vs
  «от 40 до 200» (Spravka) farqi qayd etildi. README 12-qator yangilandi.
- Yangi fayllar: `security-violations-and-excluded-pages.md`, `query-analytics.md`, `serp-presentation.md`; weekly 4/6/13/14/17
  qatorlariga normal/qizil mezon va havola.
- Yangilash tartibi → ildiz `tools/sync_docs.py` (eski `tools/hash_pages.py` qoladi).

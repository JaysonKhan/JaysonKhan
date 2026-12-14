# Haftalik tekshiruv: Yandex Vebmaster (uzexam.uz · edustats.uz · jaysonkhan.com)

> Holat: **2026-11-08**. URL shabloni: `https://webmaster.yandex.ru/site/https:<host>:443/<yo'l>`. Avariya bannerlari
> turguncha raqamlarga ishonmang ([outage-2026-10.md](outage-2026-10.md)). Dushanba, ~25 daqiqa / 3 sayt.

## 1. Har hafta (menyu → URL → nimaga qarash)

| # | Bo'lim | URL yo'li | Tekshiramiz |
|---|---|---|---|
| 1 | «Мои сайты» | `/sites/` | «У вас есть неподтверждённые сайты» — tasdiqlash yoki o'chirish; zerkalolar guruhlangan; ИКС, «Страниц в поиске» deltasi |
| 2 | «Сводка» | `/dashboard/` | bannerlar; «Диагностика» soni; dubl soni; «Клики в поиске»; **«Обновления поиска»** — qo'shilgan/o'chirilgan URL'lar |
| 3 | «Оптимизация сайта → Диагностика сайта» | `/optimization/checklist/` | «Ошибки» = 0; yangi «Рекомендации»; tuzatilgach «Я всё исправил» (takror — 30 kundan keyin) |
| 4 | «Оптимизация сайта → Безопасность и нарушения» | menyudan | **normal:** bo'sh; **qizil:** istalgan yozuv (9 tur: SEO-matn, redirect, mimikriya, cloaking, nojo'ya PO, ijtimoiy injeneriya, недобросовестные действия, малополезный контент, imitatsiya) → tuzat → «Нарушение исправлено» → «Отправить на проверку» (30 kun, takror 30 kundan keyin) — [security-violations-and-excluded-pages.md](security-violations-and-excluded-pages.md) §1 |
| 5 | «Оптимизация сайта → Показатели качества» | `/optimization/quality/` | ИКС, «Знаки», sharh reytingi; **«Мониторинг важных страниц»** 100 tagacha (uzexam 26/100 — to'ldirish) |
| 6 | «Индексирование → Страницы в поиске» | menyudan | «Последние изменения» (3 oy, ≤50 000): chiqib ketish sabablari — `LOW_DEMAND`, `DUPLICATE`, `NOT_CANONICAL`, `HTTP_ERROR`, `REDIRECT`, robots/noindex; **normal:** haftalik chiqarilganlar < 2 % indeksdan va LOW_DEMAND qayta kiradi; **qizil:** bir haftada > 5 % chiqib ketish yoki `HTTP_ERROR` sakrashi; XLS/CSV eksport — [security-violations-and-excluded-pages.md](security-violations-and-excluded-pages.md) §2 |
| 7 | «Индексирование → Статистика обхода» | menyudan | kunlik obxod soni, 4xx/5xx sakrashlari (filtr «Условия»: `~`regex, `!`inkor); 6 soat kechikish; bizning tungi 500-burstlari (unattended-upgrades) — soxta signal |
| 8 | «Индексирование → Переобход страниц» | menyudan | kvota qoldig'i; reliz URL'lari; «Ошибка» statuslari |
| 9 | «Индексирование → Файлы Sitemap» | menyudan | hamma fayl **OK**, oxirgi o'qish sanasi; «Неизвестный тег» — e'tiborsiz |
| 10 | «Индексирование → Заголовки и описания» | `/indexing/double-descriptions/` | % va soni pasayyaptimi; CSV eksport ([titles-descriptions-duplicates.md](titles-descriptions-duplicates.md)) |
| 11 | «Индексирование → Настройка GET-параметров» | menyudan | robot topgan yangi parametrlar → «Да/Нет» |
| 12 | «Индексирование → Обход по счётчикам» + «Настройки → Привязка к Яндекс Метрике» | menyudan | status; qaror — [metrika-link-and-counter-crawl.md](metrika-link-and-counter-crawl.md) |
| 13 | «Эффективность → Мониторинг запросов» | menyudan | sevimli so'rovlar; relizdan keyin «По часам»; «2 недели» taqqoslash; **normal:** «Спрос» o'zgarmay показы tushsa — ko'rinish muammosi, ikkalasi tushsa — mavsum — [query-analytics.md](query-analytics.md) §2 |
| 14 | «Эффективность → Статистика поисковых запросов» | `/efficiency/statistics/` | top so'rovlar, ko'rsatuv/klik/CTR/pozitsiya, 2 hafta vs oldingi; yuklab olish; **qizil:** o'rtacha pozitsiya 2 hafta ketma-ket > 2 punkt yomonlashsa (hudud «Узбекистан» filtri bilan) — [query-analytics.md](query-analytics.md) §1 |
| 15 | «Эффективность → Видимость сайта в Алисе AI» | `/efficiency/alice/` | SoV, «Запросы с моим сайтом», «Сайты» (raqobatchilar); «недостаточно данных» → hali yo'q |
| 16 | «Представление в поиске → Региональность» | `/serp-snippets/regions/` | «Узбекистан» so'rovi statusi (uzexam, edustats) |
| 17 | «Представление в поиске → Отзывы и рейтинг (β)», «Сниппеты и ответы», «Быстрые ссылки» | `/serp-snippets/…` | yangi sharh → javob; **normal:** быстрые ссылки ro'yxati barqaror, favicon «Всё в порядке» (Диагностика); **qizil:** yangi «new/chg» havola noto'g'ri nomda, favicon ogohlantirishi, snippet'da «Premium talab qilinadi» kabi xizmat-matn — [serp-presentation.md](serp-presentation.md) |
| 18 | «Ссылки» | menyudan | ichki/tashqi buzuq havolalar (2024-05-30 vositasi) |
| 19 | «Уведомления» | `/notifications/` | o'qilmaganlar; Telegram ulangan |

## 2. Bir marta sozlanadi (keyin nazorat)

- **Bildirishnomalar** («Уведомления» → «Настроить», har sayt uchun alohida mumkin): «ошибки сайта», «рекомендации»,
  «обновление ИКС», «изменение региона», «изменение robots.txt», «запросы от Метрики» + «обход по счётчикам не
  включён», «отзывы», «поддомены в поиске», «обновление поисковой базы», muhim sahifalar mavzulari (title, kod,
  status, canonical); kanallar: servis, email, **Telegram**, push. Haftalik dayjest (dushanba–yakshanba) — email.
- **«Мониторинг важных страниц»** — har saytga 100 ta eng muhim URL (uzexam: kategoriya/landing, top `/q/`;
  edustats: top yo'nalish/OTM sahifalar; jaysonkhan: bosh + case'lar). Tarix 100 o'zgarishgacha, daqiqalar ichida.
- **Rollar** (2025-07-04): jamoaga «Владелец» emas, cheklangan rol.
- robots.txt'da `User-agent: Yandex` seksiyasi + `Clean-param` ([robots-txt-clean-param.md](robots-txt-clean-param.md)).

## 3. Oyda bir

- «Инструменты»: «Анализ robots.txt», «Анализ файлов Sitemap», «Проверка ответа сервера» (Yandex robot UA bilan,
  bosh sahifa + 2–3 ichki), «Проверка IP-адреса» (ban ro'yxatidagi shubhali IP'lar).
- «Показатели качества → Сравнение» — raqobatchilar ro'yxatini yangilash.
- Blog https://webmaster.yandex.ru/blog/ + «Новые возможности» sahifasi + Telegram-kanal — yangi vosita/limit bormi →
  shu papka `changelog.md`ga yozish; manifestdagi hashlarni `tools/hash_pages.py` bilan solishtirish.

## 4. API bilan avtomatlashtirish (ixtiyoriy)

- Baza `https://api.webmaster.yandex.net/v4/` (hujjat v4.1), OAuth (ilova ro'yxatdan o'tkaziladi, `client_id`);
  `GET /v4/user` → `user_id`; `GET /v4/user/{uid}/hosts` → `host_id` (`https:uzexam.uz:443`).
- Foydali: переобход kvotasi (`…/recrawl/quota` → `daily_quota`, `quota_remainder`), so'rov-analitika (URL bo'yicha β:
  bazaviy 100 so'rov/kun), diagnostika (hali eski 4 toifa), sitemaps, indeks tarixi.
- Avariya: API 10-29 dan qisman; bo'sh javob = «ma'lumot yo'q», 0 emas.

## 5. 2026-11-08 jonli bazaviy holat

| Sayt | Qo'shilgan / qidiruvda | ИКС | Диагностика | Metrika obxod | Hudud | Alisa SoV |
|---|---|---|---|---|---|---|
| uzexam.uz | 30 367 / 29 869 | 10 | 0 xato, 4 tavsiya (dubl 23.06; obxod 25.10; Biznes 23.06; +1) | «Подключить» | «Узбекистан» — navbatda (10-25) | ma'lumot yo'q |
| edustats.uz | 10 716 (−6 %) / 9 272 (+1 %) | — | 4 tavsiya | «Подключить» | «Узбекистан» — navbatda | ma'lumot yo'q |
| jaysonkhan.com | 75 (−1 %) / 42 | 10 | 3 tavsiya | «Подключить» | so'rov yo'q | ma'lumot yo'q |

uzexam dubl: 1 347 title (5 %) / 4 110 description (14 %); «Мониторинг важных страниц» 26/100; top so'rovlar:
«s ilk-1015», «sertifikat test savollari 2026», «yeoju universiteti», «сертификат 2026 тест саволлари», «bluebook», «tatu».

## Sources
- https://yandex.ru/support/webmaster/ru/service/notifications — mavzular va kanallar
- https://yandex.ru/support/webmaster/ru/service/tracking-url — 100 URL, tarix 100
- https://yandex.ru/support/webmaster/ru/service/searchable — statuslar, eksport, 50 000
- https://yandex.ru/support/webmaster/ru/service/site-indexing — «Статистика обхода», filtrlar, 6 soat
- https://yandex.ru/support/webmaster/ru/service/site-diagnostics — «Я всё исправил», 30 kun
- https://yandex.ru/dev/webmaster/doc/ru/ , https://yandex.ru/dev/webmaster/doc/ru/reference/host-recrawl-quota-get — API
- https://webmaster.yandex.ru/blog/rasshirennaya-analitika-poiskovykh-zaprosov-v-yandeks-vebmastere — API limitlari
- Jonli UI 2026-11-08 (3 sayt)

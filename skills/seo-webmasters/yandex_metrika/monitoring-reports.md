# «Мониторинг» bloki: «Время загрузки страниц», «Нагрузка на сайт», «Трафик по минутам», «Роботы» — CDN foydasi va tungi «soxta-signal»lar uchun

> Holat: 2026-11-08. Manbalar: https://yandex.ru/support/metrica/ru/reports/monitoring.md · reports/timing.md · reports/load.md ·
> reports/robots.md · changelog (2024-09-03 — saytlar mavjudligi monitoringi yopilgan). Konspekt.

## 1. Blokda nima bor [1]
Отчёты → **Мониторинг**: «Нагрузка на сайт», «Трафик по минутам», «Время загрузки страниц», «Роботы». Shart: yetarli trafik —
«Работа мониторинга для сайтов с небольшой посещаемостью не гарантируется» (jaysonkhan uchun bo'sh bo'lishi normal).
**«Результаты проверки» / sayt-mavjudligi monitoringi — 2024-09-03 da yopilgan** (whats-new §4); Spravka'ning joriy «Мониторинг»
sahifasida bunday hisobot yo'q. Muqobil: bizning `server_monitor` (Telegram «Service DOWN/Recovered», 11 servis) + GSC Crawl stats
Host status + Yandex Вебмастер «Статистика обхода» 4xx/5xx.

## 2. «Время загрузки страниц» [2]
- Bosqichlar (soniya): **DNS**, **Редиректы**, **Установка соединения**, **Ответ сервера** (so'rovdan sahifa tarkibini olishgacha —
  TTFB'ning eng yaqin analogi, sahifa atamani ishlatmaydi), **Загрузка и парсинг HTML**, **Время до загрузки DOM** (asosiy, ≤ 30 s
  ko'rsatiladi), **Время до отрисовки**. DNS/redirect/ulanish/javob uchun faqat nolga teng bo'lmagan qiymatlar.
- **Kvantil**: default 50 %, o'zgartiriladi; **90 %** = holatlarning 90 %ida shu vaqtdan oshmaydi — CDN taqqoslashi uchun p90 oling.
- Kesimlar: brauzer bo'yicha (tavsiya), sahifa («Просмотр URL» sharti), geografiya (Группировки → Аудитория → География);
  qurilma kesimi sahifada aytilmagan (segment bilan mumkin — Tekshirilmagan). O'lchov usuli (Navigation Timing?) ko'rsatilmagan.
- **Infra o'zgarishi oldin/keyin** (masalan, gunicorn/nginx sozlamasi): «Ответ сервера» p50/p90 va «Время до загрузки DOM» p90, hudud UZ vs boshqa,
  4 hafta oldin / 4 hafta keyin; GSC Crawl stats avg response time va CrUX bilan yonma-yon.

## 3. «Нагрузка на сайт» va «Трафик по минутам» [3][1]
- «Нагрузка на сайт»: **Запросы в секунду (максимум)** (просмотр = sahifa yuklash, shu jumladan reload/AJAX/`hit`) va **Посетители
  онлайн (максимум)**; kun bo'yicha guruhlangan. «Трафик по минутам»: jami просмотр va daqiqaga o'rtacha.
- Foydasi: bot-to'lqin/scraping (JS bajaradiganlari) va reliz/push-kampaniya cho'qqilari; nginx RPS bilan farq — JS'siz botlar yo'q.

## 4. «Роботы» [4]
- O'zini tanishtirgan robotlar — statistikadan darhol chiqariladi, faqat shu hisobotda; xulq-robotlar — default statistikada,
  «без роботов / с роботами» rejimi bilan ajratiladi; «Фильтровать роботов по поведению» — qaytarib bo'lmaydi, **yoqmaymiz**
  (filters-robots-and-data-gaps.md §2).
- Metrika robot-aniqlash hisoblagich-JS asosida (IP emas); IP-filtrlar («Не учитывать…») server haqiqiy IP'ni ko'rgani uchun ishlaydi (CDN yo'q).

## 5. Tungi «soxta-signal»lar (bizning false-alarm ro'yxati bilan bog'lash)
- 22:30–22:50 CEST (01:30–01:50 Toshkent) unattended-upgrades restart'lari — «Время загрузки страниц»da o'sha soatda «Ответ
  сервера» cho'qqisi, «Нагрузка»da hech narsa; kunlik agregatda ko'rinmaydi — soatlik grafikda ko'ring va e'tiborsiz qoldiring.
- Postgres restart (~13 s) — bir necha tashrifda «Ответ сервера» > 10 s; p50 ta'sirlanmaydi, p99 ta'sirlanadi.

## Tekshirilmagan
- «Время загрузки страниц» uchun o'lchov API'si (Navigation Timing / Performance API) va namuna ulushi — sahifada yo'q.
- Qurilma bo'yicha kesim — segment orqali ishlaydimi.

## Sources
1. https://yandex.ru/support/metrica/ru/reports/monitoring.md — blok tarkibi, trafik sharti
2. https://yandex.ru/support/metrica/ru/reports/timing.md — bosqichlar, kvantil, kesimlar
3. https://yandex.ru/support/metrica/ru/reports/load.md — RPS maksimum, onlayn tashrifchilar
4. https://yandex.ru/support/metrica/ru/reports/robots.md — robotlar
5. https://yandex.ru/support/metrica/ru/changelog.md — 2024-09-03 mavjudlik-monitoringi yopilgan

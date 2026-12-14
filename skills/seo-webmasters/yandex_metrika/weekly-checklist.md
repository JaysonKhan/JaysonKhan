# Haftalik / oylik tekshiruv — Yandex Metrika (uzexam `110054001`, edustats `110060210`, jaysonkhan `108550200`)

> Holat: 2026-11-08. README'dan alohida faylga ko'chirildi (boshqa 5 papka bilan bir xil format); ildiz README'dagi
> dushanba-marshruti shu yerdan yig'iladi. Dushanba, ~20 daqiqa / 3 hisoblagich. Yo'llar — RU interfeys (Metrika RU'da ishlatiladi).

## Har hafta

| # | Qayerda | Nimaga qarash | Signal / qizil chiziq | Fayl |
|---|---|---|---|---|
| 1 | Telegram haftalik hisobot | визиты/посетители/отказы/sevimli maqsadlar | keskin o'zgarish → №2–4 | privacy-retention-and-data.md |
| 2 | **Дашборды → Обзор** + **Инсайты** | anomaliya lentasi (≥100 tashrif/kesim sharti) | manba/qurilma kesimi | whats-new §5 |
| 3 | **Источники, сводка** (hafta vs o'tgan hafta; atributsiya `Последний переход` + `Последний значимый кросс-девайс`) | «Прямые заходы» va «Внутренние переходы» ulushi | Прямые +10 п.п. = UTM/referer yo'qolgan | traffic-sources-reports.md |
| 4 | **Сайты** + saqlangan segment **AI assistants** | yangi referer-domenlar; `edustats.uz`/`uzexam.uz`/`jaysonkhan.com` qatorlari; AI-segment dinamikasi | AI-host ro'yxati kanonik v1 bilan mos (`../ai_search_geo/analytics-attribution.md` §6) | ai-assistant-traffic.md §3 |
| 5 | **Метки UTM** (90 kun) | `utm_source` qiymatlari matritsaga mos (`edustats.uz`, `uzexam.uz`, `telegram`, `chatgpt*`); «Другая реклама/соцсеть: по меткам» qatorlari | ro'yxatdan tashqari medium/source → manbasini top | `../cross_tool/utm-standard.md`, utm-and-labels.md §5 |
| 6 | **Поисковые системы** + **Поисковые запросы** | Яндекс/Google/Bing ulushi; iboralar (faqat Yandex) — GSC/Вебмастер bilan trend-trend | Yandex ulushi haftada −30 % (avariya emas bo'lsa) | traffic-sources-reports.md |
| 7 | **Конверсии** (sevimli maqsadlar) manbalar bo'yicha; «Офлайн-конверсии» bog'lanish ulushi | kanal sifati | key maqsad = 0 kun | goals-and-conversions.md |
| 8 | **Мониторинг → Роботы**, **Нагрузка на сайт**, **Время загрузки страниц** (kvantil 90, «Ответ сервера») | xulq-robot ulushi; yuklama sakrashi; TTFB trendi (CDN'dan keyin kamayishi kerak) | robot ulushi ×2; «Ответ сервера» p90 ×1,5 | monitoring-reports.md |
| 9 | Hisobotlar ro'yxati sahifasidagi banner | «Статистика… может временно не отображаться» kabi sboy-bannerlari | bor bo'lsa — davrni taqqoslashdan chiqar | whats-new §1 |

## Har oy
- Настройки → Счётчик / Фильтры audit: «Принимать данные только с указанных адресов» + `mirrors2` (tenant-subdomenlar, www, yangi
  domenlar — API `GET counter?field=mirrors`); «Фильтровать роботов по поведению» **O'CHIQ**; IP-filtr ro'yxati (CDN yo'q — server haqiqiy IP'ni ko'radi).
- Вебмастер bog'lanish statusi («Привязан») + «Обход по счётчикам» qarori — webmaster-integration.md.
- Yordam-changelog + API-changelog + `b2b.yandex.ru/adv/news?tag=metrika` → shu papka `changelog.md`.
- Cron loglarida 429 (kvota 200/5 min, 5 000/kun) — filters-robots-and-data-gaps.md §4.
- Logs API first-touch eksport T−3 qayta yuklash ishlayaptimi — logs-api.md §5.

## Bir martalik (tekshirilgan deb belgilang)
- Segment «AI assistants» 3 hisoblagichda saqlangan (ai-assistant-traffic.md §3) — kanonik ro'yxat v1.
- Offline-konversiya upload cron (Telegram-bot/Click) — goals-and-conversions.md §5.
- `SECURE_REFERRER_POLICY ≥ strict-origin-when-cross-origin` (saytlararo referer) — cross-domain-and-multisite.md.

## Sources
Shu papkadagi mavzu-fayllar va ulardagi rasmiy havolalar; ildiz marshrut — `../README.md`.

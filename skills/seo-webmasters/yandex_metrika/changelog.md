# Yandex Metrika — bilim bazasi o'zgarishlar jurnali

> Yangisi tepada. Har yozuv: sana — nima o'qildi/o'zgardi, qaysi fayllar yangilandi.

## 2026-11-30 — haftalik tekshiruv
- Rasmiy changelog'da 2026-05-29 dan keyin yozuv yo'q; b2b sahifalaridagi «changed» mazmuni alohida o'qilmadi. Bizga ta'sir topilmadi.

## 2026-11-23 — haftalik tekshiruv
- «Технические работы» banneri bu hafta ko'rinmadi.
- Sync: `general/source-tags.md` (metkalar qanday ishlanadi) o'zgargan — matnda UTM/Openstat/from/yclid jadvali; oldingi nusxa saqlanmagan,
  farq aniqlanmadi, `cross_tool/utm-standard.md` qoidalariga zid narsa ko'rinmadi.
- b2b yangiligi «Обновление моделей атрибуции» (2026-04-03, eski): «Первый переход», «Последний значимый переход» (kross-devaysiz) va
  Direkt-modellari 2026-05-20 da o'chirilgan; bizning hisobotlar standart «Последний значимый переход · к/д» bilan — ta'sir yo'q.

## 2026-11-16 — haftalik tekshiruv
- Hisobot sahifalarida banner: «Мы проводим технические работы. Данные собираются в полном объеме, но в отчетах могут временно быть
  недоступны или отображаться с задержкой» — haftalik raqamlar shu izoh bilan (`../audits/2026-11-16.md`).
- URL'dagi `segmentId=<id>` parametri saqlangan segmentni ochadi (`filter=` emas) — `ai-assistant-traffic.md` §3 ga qo'shildi.
- edustats: 11-11 dan desktop-Chrome bot-trafik (Singapur/Braziliya/AQSh/Xitoy, «/», 100 % rad, < 1 s) — ~10K vizit/5 kun; robot-filtr sozlamasi egasining qarori.

## 2026-11-08 — initial import

- Papka yaratildi: 12 mavzu fayli + README + manifest (`manifest.json`, 166 yozuv: 2 `llms.txt` indeks + 136 rasmiy yordam/dev sahifa (`.md`-versiyalar, sha256 = front-matter'siz matn, bo'shliqlar yig'ilgan; 102 to'liq / 29 skim / 5 list; 2 URL 404) + 19 rasmiy Yandex Реклама yangilik-posti + 6 ikkilamchi manba (HTML→matn hash) + 1 OpenAI sahifasi (403)).
- Manbalar: `https://yandex.ru/support/metrica/ru/llms.txt` (379 sahifa indeksi) va `https://yandex.ru/dev/metrika/ru/llms.txt` (382) — ikkalasi ham Diplodoc `.md`-versiyalar bilan; `https://b2b.yandex.ru/adv/news?tag=metrika`.
- Asosiy topilmalar (tafsilot README «eng muhim»):
  - 2026-10-08…20 Yandex DC-hujumlari → Metrika cheklangan rejimi; ma'lumot yig'ilgan, 10-11 dan kechikish (Logs API ham); bizning «Статистика… может временно не отображаться» banneri shu davrga to'g'ri keladi.
  - 2026-05-20: 4 atributsiya modeli o'chirildi; API 2026-06-25 dan analoglarga map.
  - Metrika'da AI-assistent manba turi YO'Q (2026-11-08); AI-trafik = referral/direct; segment-retsept yozildi.
  - 2025-12-17: Reporting API kvotasi 200 so'rov / 5 min; 2025-04-30: просмотр-hisoblash metodikasi o'zgargan.
  - 2026-08-27 Retention/kohorta hisobotlari; 2026-09-18 industriya-benchmarklar (opt-in); 2026-06-16 «Параметры»/Мультицель.
- Tekshirilmagan bo'lib qoldi: ChatGPT `utm_source` aniq qiymati (OpenAI sahifasi 403), Алиса AI referer'i, Logs API'da `cross_device_first` maydon-nomi yozilishi, «Принимать данные только…» rad etilgan hitlar hisobotsizligi (bizning kuzatuv), `currency=UZS` API'da.
- Sync-skript (`sync_docs.py` analogi) hali yozilmagan — `manifest.json`dagi URL+sha256 bo'yicha qo'lda qayta hash qilish mumkin (`ym_fetch.py` mantiqi README §«Yangilash»da).

## 2026-11-08 (kech) — tekshiruv-tuzatishlar
- whats-new §1: 10-13 b2b posti faqat Директ/Бизнес haqida — Metrika/AppMetrica (10-16) va Вебмастер (10-11) manbalari ajratildi.
- logs-api §1: «Pro: 100 GB» olib tashlandi (sahifada raqam yo'q); filters §4: «Pro: 60» olib tashlandi.
- utm-and-labels §3: Telegram `messenger` standarti bekor — yagona matritsa `../cross_tool/utm-standard.md` (GA4 bilan bir xil).
- ai-assistant-traffic: host-ro'yxat kanonik v1 ga moslandi (`../ai_search_geo/analytics-attribution.md` §6); ChatGPT-UTM da'vo egasi — ai_search_geo.
- Haftalik ro'yxat README'dan `weekly-checklist.md` ga ko'chdi; yangi `monitoring-reports.md`; barcha mavzu-fayllarga «Sources» bo'limi;
  «As of» → «Holat:».

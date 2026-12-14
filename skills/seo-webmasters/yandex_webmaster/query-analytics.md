# «Эффективность»: so'rov-analitikasi («Статистика запросов», «Мониторинг запросов», URL bo'yicha analitika β + API) — GSC bilan farqlar

> Holat: **2026-11-08**. Manbalar: Spravka «Статистика поисковых запросов» (service/statistics), «Мониторинг поисковых
> запросов» (service/popular-queries), blog 2025-10-09 (URL-analitika, API limitlari), blog 2026-06-25 (soatlik), «Подбор
> запросов и анализ рынка β» (service/queries-selection — sarlavha darajasida). Konspekt; weekly-checklist 13–14-qatorlari
> shu yerga tayanadi. «Рекомендованные запросы» va «Тренды» — alohida Spravka sahifasi topilmadi (Tekshirilmagan).

## 1. «Статистика поисковых запросов» [1]
- Metrikalar: **показы, клики, CTR, средняя позиция**; показы/klik **organik + динамические позиции (Direct reklama)** birga.
- **Показ qanday sanaladi:** 2-sahifa va keyingilarida potensial chiqish показ EMAS («Показом не является потенциальное появление
  ссылки на второй и последующих страницах результатов поиска») — faqat foydalanuvchi o'sha sahifani ochganda. **Pozitsiya** kun
  bo'yicha o'rtacha («В течение дня сайт может занимать разные позиции по одной поисковой фразе»).
- Guruhlar: servis-guruhlar, o'z guruhlari, «Популярные запросы» (oxirgi 3 oy, birinchi 3 000 so'rov), «Избранные».
- Filtrlar: hudud (faqat top-50 da ≥ 1 показ bo'lgan hududlar), qurilma turi. Kunlik yangilanish. Boshqa Yandex servislari bilan
  farq normal (hisoblash «Аналитика поисковых запросов»da).
- **GSC bilan farqlar:** GSC har SERP-sahifa ko'rsatilishini impression deb oladi (shu jumladan 2-sahifa ochilganda), pozitsiya —
  eng yuqori natija bo'yicha va Pacific-kun; Yandex Direct-ko'rinishlarni organik bilan qo'shadi; demak **CTR va pozitsiyalar
  to'g'ridan-to'g'ri taqqoslanmaydi** — faqat trend-trend.

## 2. «Мониторинг поисковых запросов» [2][4]
- 150 000 gacha so'rov; ikki ko'rinish — **Запрос** (ostida eng yaxshi URL) va **URL** (ostida top so'rov).
- Metrikalar: показы (organik + динамические; 2-sahifa faqat ochilganda), клики, CTR, позиция, **Спрос** (so'rov qanchalik ko'p
  kiritilgan — faqat so'rov-ko'rinishida; «Если он равен нулю, пользователи не вводили поисковый запрос»).
- Filtrlar: so'rov (содержит/не содержит/точно/regex/«в группе»), URL (ichki yo'l), metrik chegaralari (har kun uchun), interval:
  **oxirgi kun — soatlik** (2026-06-25; faqat eng ommabop so'rovlar, dastlabki raqamlar o'zgaradi), **2 hafta — kunlik**,
  **18 oy — o'rtacha**. Bir so'rovga bir nechta sahifa — показы/klik yig'iladi, pozitsiya o'rtacha, CTR qayta hisoblanadi.
- Uch ish-ssenariysi (Spravka): pozitsiya trendi (hudud/qurilma filtri bilan), **Спрос vs показы** (mavsum vs ko'rinish
  yo'qotish), o'sayotgan so'rovlar (Спрос orqali). XLS eksport.
- Bizning talqin: «Спрос o'zgarmay показы tushdi» → ko'rinish/pozitsiya muammosi (sahifa, sanksiya, dublikat); «ikkalasi tushdi» →
  mavsum (dekabr–yanvar DTM/sertifikat, mart–iyun kirish ballari).

## 3. URL bo'yicha kengaytirilgan analitika β + API (2025-10-09) [3]
- Har URL uchun so'rovlar, показы/klik, hududlar, 1,5 yil dinamika; UI + **API v4.1**: bazaviy **100 so'rov/kun** (1 URL × 1 kun
  = 1 so'rov; bitta so'rovda ≤ 100 URL; reset 00:00 MSK); kengaytirilgan 500 000/oy — pullik.
- Haftalik seo-measure skripti uchun manba-sxema: `GET /v4/user/{uid}/hosts/{host_id}/...` (OAuth, `client_id`) → 20 ta asosiy
  landing (kategoriya, nat-cert, multilevel, kontrakt-narxlari, yonalish) × 7 kun = 140 so'rov → ikki kunga bo'ling (100/kun).
  Hudud filtri «Узбекистан» (hudud so'rovi 10-25 navbatda — regionality.md). Natija `seo-measure-*` xotirasiga GSC bilan yonma-yon,
  lekin **alohida ustunlarda** (§1 farqlari).

## 4. «Подбор запросов и анализ рынка β» (2024-03 → 2025-11/12 kengaytmalar) [5]
- Hudud detallari, URL bo'yicha tahlil, klasterlash (2025-12-19) — RU/UZ so'rov-tadqiqoti (Ahrefs cheklangan — xotira
  `feedback_ahrefs_mcp_plan`). «Рекомендованные запросы»/«Тренды» tablari shu vosita ichida bo'lishi mumkin — Spravka sahifasi
  o'qilmadi (Tekshirilmagan).

## 5. Haftalik (weekly-checklist 13–14)
- «Статистика запросов», 2 hafta vs oldingi, hudud «Узбекистан»: o'rtacha pozitsiya 2 hafta ketma-ket > 2 punkt yomonlashsa — qizil.
- «Мониторинг запросов» → «Избранные» 20–30 brend/yo'nalish so'rovi; relizdan keyingi kun «По часам».
- Avariya (2026-10) davrida raqamlar «временно не обновляются» — taqqoslashdan chiqaring (outage-2026-10.md).

## Tekshirilmagan
- «Рекомендованные запросы» va «Тренды» — qaysi sahifa/vosita, Spravka manbasi.
- API v4.1 URL-analitika metodining aniq yo'li/parametrlari (blogda limitlar bor, referens o'qilmadi).

## Sources
1. https://yandex.ru/support/webmaster/ru/service/statistics — показ/позиция qoidalari, guruhlar, hudud
2. https://yandex.ru/support/webmaster/ru/service/popular-queries — Мониторинг: 150K, Спрос, intervallar, ssenariylar
3. https://webmaster.yandex.ru/blog/rasshirennaya-analitika-poiskovykh-zaprosov-v-yandeks-vebmastere — 2025-10-09, API 100/kun
4. https://webmaster.yandex.ru/blog/dannye-po-chasam-v-monitoringe-zaprosov — 2026-06-25 soatlik
5. https://yandex.ru/support/webmaster/ru/service/queries-selection — Подбор запросов β (sarlavha)

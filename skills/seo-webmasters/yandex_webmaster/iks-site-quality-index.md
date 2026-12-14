# ИКС — «Индекс качества сайта»

> Holat: **2026-11-08**. Manbalar: Spravka «Индекс качества сайта», «Отслеживание показателей качества», blog
> 2026-02-27 «Обновили алгоритм расчёта ИКС», jonli UI (bizning saytlar).

## 1. Ta'rif va signallar (rasmiy)

- ИКС — sayt foydalanuvchilar uchun **qanchalik foydali va qulay** ekanini Yandex nuqtai nazaridan ko'rsatuvchi
  ko'rsatkich. 2018-08-31 da тИЦ o'rnini egallagan; beta 2019-11-20 da tugagan (raqobatchilar grafigi shu sanadan).
- Hisobga olinadi: **auditoriya hajmi**, **foydalanuvchilar qoniqishi**, foydalanuvchilar va Yandex tomonidan
  **ishonch darajasi**; ma'lumot — Yandex servislaridan. Formula oshkor qilinmaydi; barcha saytlar teng.
- «Регулярно пересчитывается» — **aniq jadval yo'q** (Spravka ham, blog ham bermaydi). O'zgarish haqida
  bildirishnoma mavzusi bor: «обновление ИКС» (Уведомления).
- **Ranjirlashga ta'sir qilmaydi** — blog 2026-02-27 da ochiq yozilgan, xodim izohlarda takrorlagan. Pasayish —
  saytdagi muammo *signali* bo'lishi mumkin, jazo emas.
- Yandex istalgan payt algoritmni o'zgartirishi, qiymatni **nolga tushirishi yoki bekor qilishi** mumkin (ayniqsa ИКС ga
  sun'iy ta'sir urinishlarida); tiklash muddati/kafolati yo'q.

## 2. 2026-02-27 yangilanishi

- Hisoblash mexanizmi va ayrim komponentlar yangilandi — ko'rsatkich voqelikni «точнее и быстрее» aks ettirsin deb.
- Yaqinda ochilgan saytlarda qiymat **keskin** o'zgarishi mumkin.
- Xodim (platon, 02-28 / 03-03): formula hamma uchun bir xil, alohida omilning ta'sirini tushuntirib bo'lmaydi; loyiha
  rivojlangani sari ИКС o'sishi mumkin. Aniq pasayish/o'sish sabablari izohlarda tushuntirilmagan.

## 3. Qayerda ko'rinadi

| Joy | Izoh |
|---|---|
| «Мои сайты» | ro'yxatda ustun «ИКС» |
| «Оптимизация сайта → Показатели качества» (`/site/<host>/optimization/quality/`) | grafik (davr tanlanadi), «Сравнение с конкурентами» (20 tagacha sayt), «Достижения и статистика», tavsiyalar |
| «Информация о сайте» (webmaster.yandex.ru/siteinfo) | istalgan sayt, qo'shilmagan bo'lsa ham; qidiruv natijasidagi menyudan ham ochiladi |
| «Оптимизация сайта → Иконка ИКС» (`/site/settings/sqi/`) | saytga qo'yiladigan bedj-kodi (pastga joylash tavsiya) |

- Ma'lumot yetarli bo'lmasa — **prochérk «—»**. Sabablari (FAQ): noto'g'ri manzil, sayt qidiruvda qatnashmaydi,
  sayt yangi, hali hisoblanmagan.
- Zerkalolar/subdomenlar: ИКС **alohida** hisoblanadi; domen nomlari bir xil bo'lsa (www/https varianti) — asosiy
  manzil bilan teng.
- Taqqoslash jadvalidagi metrikalar: ИКС, do'kon reytingi (tovar qidiruvi), Yandex Biznesda faol tashkilot bormi,
  sharhlar reytingi (faqat >10 sharh; 1–3 yomon, 4–5 yaxshi), «Знаки» progressi (ba'zilari olinguncha yashirin;
  to'plam mamlakatga bog'liq).

## 4. ИКС o'zgarishining rasmiy sabablari (Spravka bo'limlari)

Mavsumiylik · posadka-sahifalar sifati pastligi · indeksatsiya muammolari (dubl, robots.txt) · kontent optimallashtirish ·
mobil moslik. Har biri «Рекомендации по созданию сайта» va «Дублирование страниц» sahifalariga yo'naltiradi.

## 5. Bizning holat (jonli, 2026-11-08)

| Sayt | ИКС | «Знаки» | Sharh reytingi | Izoh |
|---|---|---|---|---|
| uzexam.uz | **10** | — | — | «Показатели качества»: ma'lumot vaqtincha yangilanmaydi (avariya); dashboard grafigi «Invalid date» |
| jaysonkhan.com | **10** | (tekshirilmadi) | — | |
| edustats.uz | **—** | (tekshirilmadi) | — | 9 272 sahifa qidiruvda bo'lsa ham qiymat yo'q — «ma'lumot yetarli emas» holati |

Talqin: ИКС ning asosiy xomashyosi — Yandex servislaridagi auditoriya/ishonch signallari; bizning auditoriya asosan
Google/Telegram'dan, Yandex ulushi kichik → past/bo'sh qiymat kutilgan. Bu **ranjirlashga ta'sir qilmaydi**, shuning
uchun ИКС ni «ko'tarish» alohida maqsad emas; u faqat trend-indikator.

## 6. Nima qilamiz

1. «Уведомления»da «обновление ИКС» mavzusini yoqamiz (3 saytga) — o'zgarish sanasini bilish uchun.
2. «Сравнение с конкурентами»ga har sayt uchun 3–5 raqobatchi qo'shamiz (uzexam: IELTS/DTM tayyorlov saytlari;
   edustats: OTM reyting/statistika saytlari) — ИКС emas, **sharh reytingi va «Знаки» progressi** ustunlari foydali.
3. Avariyadan keyin (bannerlar yo'qolgach) qiymatlarni qayta yozib qo'yamiz; 2026-02-27 dan keyingi grafik sakrashini
   «algoritm o'zgarishi» deb belgilaymiz, sayt muammosi deb emas.
4. edustats «—» holati 2 oydan ko'p davom etsa — qo'llab-quvvatlash chatiga savol (sayt huquqi bor akkauntdan).

## 7. Tekshirilmagan

- Qayta hisoblash davriyligi (ikkilamchi manbalar «oyda bir» deydi — rasmiy tasdiq yo'q).
- Metrika-hisoblagich o'rnatilgani/ulangani ИКС ga ta'sir qiladimi — Spravka aytmaydi.
- edustats'da «—» sababi aynan qaysi FAQ bandi — javob yo'q.

## Sources
- https://yandex.ru/support/webmaster/ru/site-quality-index — ta'rif, signallar, prochérk, bedj, zerkalolar, FAQ
- https://yandex.ru/support/webmaster/ru/service/site-quality — «Показатели качества», taqqoslash (20 sayt, >10 sharh)
- https://webmaster.yandex.ru/blog/iks-update — 2026-02-27, algoritm yangilanishi, «ИКС не влияет на ранжирование»
- https://yandex.ru/support/webmaster/ru/service/about — 2018-08-31 (ИКС тИЦ o'rniga), 2026-01-28 (menyu)
- https://yandex.ru/support/webmaster/ru/search-results/tags — «Знаки» va «Информация о сайте»
- Jonli UI 2026-11-08: `/sites/`, `/site/https:uzexam.uz:443/optimization/quality/`

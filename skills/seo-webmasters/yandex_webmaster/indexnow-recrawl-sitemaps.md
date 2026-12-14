# Indeksatsiyani boshqarish: IndexNow, «Переобход страниц», Sitemap, «Скорость обхода»

> Holat: **2026-11-08**. Manbalar: Spravka IndexNow (index-now, indexnow/reference), «Переобход страниц», «Использование
> файла Sitemap», «Файлы Sitemap», «Скорость обхода», API «Проверка квоты на переобход», blog 2021-10-18, 2026-10.

## 1. IndexNow (Yandex'da 2021-10-18 dan)

- Endpoint **`https://yandex.com/indexnow`**. GET: `url`, `key`, ixtiyoriy `keyLocation`. POST JSON: `host`, `key`,
  `keyLocation?`, `urlList` — **≤ 10 000 URL / so'rov**.
- Kalit: 8–128 belgi `[a-zA-Z0-9-]`; fayl ildizda yoki `keyLocation` (ichki papkadagi kalit faqat shu papkaga ruxsat).
  Yandex kalitni **har so'rovda** tekshiradi.
- Javoblar: **200** qabul qilindi · **202** kalit hali tekshirilmagan (kutib qayta yuboring; doim 202 — kalit
  topilmadi) · 400 noto'g'ri body · **403** kalit yuklanmadi/mos emas · 405 · **422** validatsiya (URL, kalit uzunligi,
  bo'sh `urlList`, >10 000) · **429** bitta IP'dan ko'p so'rov.
- So'rovlar soniga limit yo'q, lekin anti-abuse algoritm; **bir URL'ni qayta yuborish — kamida 10 daqiqadan keyin**;
  faqat yangi/o'zgargan/o'chirilgan sahifalar (404/410 va redirectlar ham yuboriladi), **butun saytni emas**.
  Indeksatsiya **kafolatlanmaydi**. Kichik sayt → «Переобход страниц».
- Xodim izohlari (2021–2023): so'rov **daqiqalar ichida** qayta ishlanadi, lekin bu qayta indekslash emas; faollikni
  faqat Vebmaster kabinetida kuzatish mumkin (foydalanuvchi: yangi sahifa manbai «IndexNow» ko'rinadi).
- Bizda: IndexNow uzexam + edustats'da Bing/Yandex uchun ishlaydi (memoriya: batch 1K, birinchi yurishda 403 —
  kalit tekshiruvini kutish). Avariya paytida foydalanuvchilar «IndexNow ham tezlatmayapti» deb yozgan (11-05) — kutilgan.

## 2. «Переобход страниц» — kvota va statuslar

- **«Индексирование → Переобход страниц»**: sayt tanlanadi, URL'lar kiritiladi. **Kunlik limit** asosiy domen + barcha
  subdomenlar uchun umumiy, maydon ostida ko'rsatiladi, «обновляется ежедневно»; raqam saytga qarab hisoblanadi
  (xodim: sayt sifatiga bog'liq, qayta hisoblanadi). Hujjat 2025-02-28 da qo'shilgan.
- Statuslar: **«В очереди»** — keyingi tashrifda, ≤ 3 kun (odatda tezroq) · **«Заявка обработана»** — robot keldi,
  ma'lumot 2 hafta ichida; bu **indekslandi degani emas** · **«Ошибка»** — sahifa ochilmadi/sekin → qayta.
- Yuborish mumkin: HTML, PDF, MS Office, OpenOffice, RTF, TXT. Yubormang: `robots.txt` (bir necha soatda o'zi),
  `favicon.ico` (bosh sahifani yuboring), Sitemap/XML-fidlar («Файлы Sitemap» orqali).
- Katta hajm → «Обход по счётчикам» ([metrika-link-and-counter-crawl.md](metrika-link-and-counter-crawl.md)) yoki Sitemap.
- API: `GET https://api.webmaster.yandex.net/v4/user/{user-id}/hosts/{host-id}/recrawl/quota` → `daily_quota`,
  `quota_remainder` (404 `HOST_NOT_VERIFIED`, 403 `INVALID_USER_ID`). Reset vaqti hujjatda yo'q.
- Avariya: 2026-10-16 dan **«режим просмотра»** (yuborib bo'lmaydi); 10-29 postida tiklanganlar orasida yo'q;
  foydalanuvchi (11-06): API переобход bo'sh javob qaytaradi. Navbatdagi so'rovlar saqlanadimi — javobsiz.

## 3. «Скорость обхода»

«Индексирование → Скорость обхода»: default **«Доверять Яндексу»** (algoritm server quvvatiga qarab maksimal);
«Задать вручную» slayderi — faqat server sekinlashsa (Metrika yuklanish vaqti hisoboti, «Статистика обхода» → tez-tez
so'raladigan URL'lar, dubl/servis sahifalarni Disallow). Qiymat — robot uchun **tavsiya**. Host va har subdomen uchun
alohida. 2026-10-29 da tiklangan. Bizda tegmaymiz (9 worker gunicorn yetarli).

## 4. Sitemap — qoidalar

- Formatlar: **XML** (tavsiya) va **TXT**; RSS/Atom **qo'llanmaydi**. UTF-8; **≤ 50 000 URL va ≤ 50 MB** (siqilmagan)
  har faylda; URL ≤ 2 048 belgi (1 024 host + 1 024 yo'l); URL'lar fayl turgan domenniki; fayl 200 va robots'da ochiq.
- Sitemap-index: har fayl **alohida** qayta ishlanadi; tez o'zgaruvchi fayllarga indeksda `lastmod`; katta saytga
  faqat yangi/tez yangilanuvchi URL'larni alohida faylga.
- Teglar: `loc` (shart), `lastmod`, `changefreq`, `priority` (0.0–1.0, obxod tartibi uchun) — har biri ≤ 100 bayt;
  noma'lum teg → «Неизвестный тег» (e'tiborsiz, fayl ishlayveradi).
- Topshirish: robots.txt `Sitemap:` yoki **«Индексирование → Файлы Sitemap» → «Добавить»**. Qayta ishlash
  **2 haftagacha**; keyingi tekshiruv oxirgi so'rovdan ~2 hafta.
- Statuslar: **OK** · **Редирект** (olib tashlang) · **Ошибка** (format) · **Не проиндексирован** (200 emas — «Проверка
  ответа сервера») · robots.txt bilan yopiq. Protokol/www saytga mos bo'lsin.
- Majburiy qayta o'qish: yangilash ikonkasi — ma'lumot 3 kun ichida; **host uchun 10 marta**, keyin birinchi bosishdan
  30 kun qulf (sana UI'da). O'chirish: ikonka + robots'dagi direktivani olib tashlash (bir necha haftada yo'qoladi).
- Vosita «Анализ файлов Sitemap» — avariya paytida ham ishlagan. Avariya izohlari: yangi sitemap qo'shib bo'lmagan (10-16+).

## 5. Bizning amaliyot

| Sayt | Sitemap | IndexNow | Переобход |
|---|---|---|---|
| uzexam.uz | sitemap-index, chunk'langan (memoriya), kesh 6 soat | ha (Bing+Yandex) | reliz kunlari top-URL'lar; kvota UI'da |
| edustats.uz | sitemap-index ~6 465 URL (memoriya) | ha | yo'nalish/OTM sahifalari yangilanganda |
| jaysonkhan.com | bitta fayl | (tekshirilmadi) | kam |

Avariyadan keyin: «Файлы Sitemap»da barcha fayllar **OK** va sana yangi ekanini tekshirish; 10× qayta-o'qish kvotasini
behuda sarflamaslik; переобход kvotasi qaytgach eng muhim yangi sahifalarga (`/q/` yangi savollar, speaking topiclar,
edustats 2026 qabul sahifalari).

## 6. Tekshirilmagan

- Переобход kvotasining reset vaqti (MSK yarim tun deb taxmin qilinadi — hujjatda yo'q).
- IndexNow orqali yuborilgan URL'lar Vebmasterning qaysi hisobotida ko'rinadi (foydalanuvchi: «Страницы в поиске»
  manbai; rasmiy sahifa yo'q).
- Avariya davrida yuborilgan переобход so'rovlari navbatda saqlanadimi yoki qayta yuborish kerakmi.

## Sources
- https://yandex.ru/support/webmaster/ru/indexing-options/index-now — qachon ishlatish, kalit, CMS-plaginlar
- https://yandex.ru/support/webmaster/ru/indexnow/reference — endpoint, 10 000, kodlar, 10 daqiqa
- https://webmaster.yandex.ru/blog/indexnow-teper-poiskovye-sistemy-mogut-momentalno-uznavat-ob-izmeneniyakh-kontenta-na-sayte — 2021-10-18 + xodim izohlari
- https://yandex.ru/support/webmaster/ru/robot-workings/site-reindex — kvota, statuslar, 3 kun / 2 hafta
- https://yandex.ru/dev/webmaster/doc/ru/reference/host-recrawl-quota-get — API kvota
- https://yandex.ru/support/webmaster/ru/service/crawl-rate — «Скорость обхода»
- https://yandex.ru/support/webmaster/ru/controlling-robot/sitemap — formatlar, limitlar, teglar
- https://yandex.ru/support/webmaster/ru/indexing-options/sitemap — «Файлы Sitemap» statuslari, 10×/30 kun
- https://webmaster.yandex.ru/blog/yandeks-vebmaster-vosstanavlivaetsya — 2026-10-16 режим просмотра
- https://webmaster.yandex.ru/blog/webmater-update — 2026-10-29 tiklanganlar

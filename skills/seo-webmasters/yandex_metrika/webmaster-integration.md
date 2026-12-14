# Metrika ↔ Yandex Вебмастер: hisoblagichni bog'lash, «обход по счётчикам», qidiruv iboralari

> Holat: 2026-11-08. Manba: https://yandex.ru/support/metrica/ru/general/link-webmaster.md · general/search-query-sup · sources/search-queries · general/access (ko'chirish) · b2b news 2026-06-09. Вебмастер tomonidagi tafsilotlar — `yandex_webmaster` papkasida.

## 1. Bog'lash nima beradi

- Yandex roboti sahifalar haqida **Metrika hisoblagichidan** ham biladi: hisoblagich Вебмастерdagi tasdiqlangan saytga bog'lansa va «Обход по счётчикам» yoqilsa, robot hisoblagich turgan sahifalarni tezroq aylanib chiqadi (indeks tezlashadi).
- Qo'shimcha: Metrika → Вебмастер tezkor o'tish («Мои счётчики» menyusi), hisoblagichni boshqa akkauntga ko'chirishda egalik tasdig'i Вебмастер orqali.

## 2. Qadamlar

| Qadam | Qayerda | Kim |
|---|---|---|
| 1. Saytni Вебмастерга qo'shish, huquqni tasdiqlash | Вебмастер | sayt boshqaruvchisi |
| 2. So'rov yuborish | Metrika: Настройка → Счётчик → «Привязать к Вебмастеру» (yoki Вебмастер: Настройки → Привязка к Яндекс Метрике) | hisoblagichni tahrirlash/vakillik huquqi |
| 3. Tasdiqlash | Вебмастер: Настройки → Привязка к Яндекс Метрике → «Подтвердить» | sayt boshqaruvchisi (email bildirishnoma «Запросы от Метрики» yoqiq bo'lsa keladi) |
| 4. Обход yoqish | Вебмастер: Индексирование → **Обход по счётчикам** → hisoblagich qarshisida yoqish | — |

- Domen mosligi protokol va `www`siz tekshiriladi; qo'shimcha manzil/subdomen bo'lsa — Вебмастерga ham qo'shib (subdomen — soddalashtirilgan tasdiq), zerkalo bo'lsa **asosiy** manzilga bog'lang.
- Statuslar: «Ждет подтверждения» → «Привязан» (robot aylana boshlaydi) / «Не подтверждён» (bekor qilingan, qayta yuborish mumkin) / «Ошибка подтверждения» (sayt Вебмастерда yo'q, huquq yo'q, raqam xato).
- Обход yoqilgach robot nopublik sahifalarni ham topishi mumkin (savat, shaxsiy kabinet, dubllar `?id=`): Вебмастер «Примеры страниц» ro'yxatini tekshiring → `noindex`/robots/canonical; obxod ba'zan tekshiruv uchun to'xtaydi. Opsiya HTTP/HTTPS, www/bez-www hammasiga amal qiladi; o'chirilsa robot Metrika'dan URL olmaydi (boshqa manbalardan baribir topishi mumkin).

## 3. Bizning holat / tekshiruv

- 3 sayt ham Вебмастерда; har hisoblagich **«Привязан»** statusda bo'lishi va «Обход по счётчикам» yoqiq bo'lishi shart (uzexam'da tenant-subdomenlar: alohida Вебмастер-sayt sifatida qo'shish yoki asosiy saytga subdomen huquqi).
- ⚠️ uzexam'da hisoblagich hamma sahifada (shu jumladan auth-only /lk/ kabi) bo'lsa — robot ularni «topadi»; `noindex` va robots.txt tartibda bo'lsin (uzexam `staff noindex 2026-06-27` bor).
- Metrika'dan Вебмастерga o'tish «Мои счётчики» → ⋯ menyusi.

## 4. Qidiruv iboralari va Вебмастер ma'lumotlari farqi

Manba: https://yandex.ru/support/metrica/ru/sources/search-queries.md · https://yandex.ru/support/metrica/ru/general/search-query-sup.md

- Metrika iboralari — faqat **saytga o'tgan** tashriflar, referer + cookie + `ysclid` orqali, ≥ 10 foydalanuvchi; Google/Bing iboralarini bermaydi. Вебмастер «Поисковые запросы» — ko'rsatish/klik/pozitsiya (Yandex qidiruvi) — to'liqroq; impression-tahlil Вебмастерда, xulq (отказы, конверсия) Metrika'da.
- `ysclid` — Yandex qidiruvdan third-party-cookie cheklangan brauzerlarda tanlab qo'shiladi; hisobotda ko'rinmaydi; boshqa analitika/server-logda istisnoga qo'shing.
- Вебмастердаги «Видимость сайта в Алисе AI» — AI-javobda manba sifatida tilga olinish, trafik emas ([ai-assistant-traffic.md](ai-assistant-traffic.md) §2).

## 5. 2026 yangilik: egalikni Тег Менеджер orqali tasdiqlash

- 2026-06-09 (https://b2b.yandex.ru/adv/news/podtverzhdenie-prav-cherez-menedzher-tegov): Вебмастерда sayt egaligini **Yandex Tag Manager yoki Google Tag Manager** orqali tasdiqlash mumkin (kodga kirmasdan). Bizda kod o'zimizda — meta-teg/DNS usuli qoladi; bilish uchun.
- 2025-12-02: Турбо-страницы Вебмастерда o'chirilgan (Metrika statistikasi faqat Direct turbo-saytlari uchun).

## 6. Tekshirilmagan

- «Обход по счётчикам» yoqilganda robot hisoblagichdan URL'larni qanchalik tez oladi (hujjatda SLA yo'q).
- Tenant-subdomenlar uchun bitta hisoblagich bog'lanishi (asosiy sayt orqali) yetarlimi — Вебмастер papkasi bilan birga tekshirish.

## Sources
- https://yandex.ru/support/metrica/ru/general/link-webmaster.md
- https://yandex.ru/support/metrica/ru/sources/search-queries.md
- https://yandex.ru/support/metrica/ru/general/search-query-sup.md
- https://b2b.yandex.ru/adv/news/podtverzhdenie-prav-cherez-menedzher-tegov
- (sarlavha-izohdagi qisqa yo'llar — `yandex.ru/support/metrica/ru/` yoki `yandex.ru/dev/metrika/ru/` ostida)

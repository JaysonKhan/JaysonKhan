# Filtrlar, robotlar, kvotalar va «ma'lumot yo'qoldi» diagnostikasi

> Holat: 2026-11-08. Manba: yandex.ru/support/metrica (filters, robots, reports/robots, access-filters, how-it-works, check-counter, reports-fb, sampling), yandex.ru/dev/metrika (quotas, errors).

## 1. Filtrlar va operatsiyalar (Настройки → Фильтры)

Manba: https://yandex.ru/support/metrica/ru/general/filters.md

- Hisoblagichga ≤ 30 filtr va ≤ 30 operatsiya. Filtr **faqat yoqilgandan keyingi** ma'lumotga ta'sir qiladi; natija **qaytarib bo'lmaydi** (o'chirib tashlangan tashriflar tiklanmaydi).
- Turlari: **IP-адрес** (равно / в интервале: `192.168.0.0/24`, `192.168.*`, diapazon), **URL страницы** (содержит / начинается с / равно /
  «только сайт и дополнительные домены»), **Заголовок страницы**. Rejim: «Оставить только трафик» yoki «Исключить трафик».
- **Не учитывать мои визиты** — Metrika'ga egasi akkaunti bilan **kirilgan brauzer**dagi cookie'larni eslab qoladi; birinchi kirishdan **15 daqiqa** keyin ishlaydi (2025-03-10 izoh).
  Shuning uchun «men saytga kirdim, lekin hisobotda yo'q» — normal; inkognito'da tekshiring.
- Operatsiyalar (URL'ni o'zgartiradi, ma'lumotni emas): Вырезать параметр / все параметры / якорь, https→http, Заменить домен, Привести к нижнему регистру.
  Bizga foydali: `?utm_*`, `?ysclid=`, `?yclid=` kabi parametrlarni «Популярное»/«Страницы входа»da birlashtirish uchun «Вырезать параметр» (manbalar baribir UTM'dan aniqlanadi —
  operatsiya faqat ko'rinishga ta'sir qiladi; rasmiy sahifa buni alohida ta'kidlamaydi — amalda tekshiring).

## 2. Robotlar

Manba: https://yandex.ru/support/metrica/ru/general/robots.md · https://yandex.ru/support/metrica/ru/reports/robots.md

- Ikki sinf: (a) **o'zini tanishtirgan** (User-Agent ma'lum) — statistikadan **darhol chiqariladi**, faqat Отчёты → Мониторинг → **Роботы**da; (b) **xulq-atvor bo'yicha** aniqlangan —
  default statistikada BOR, hisobotda «Данные: без роботов / Сравнить с данными с роботами» rejimi bilan ajratiladi.
- «Роботы» hisobotida «Отфильтрованы по отсутствию JS и Referer» = JS yo'q va `noscript`-rasm so'rovida Referer kelmagan (robot deb olinadi).
- **Фильтровать роботов по поведению** (sozlama) — xulq-robotlarni **xom ma'lumotdan** o'chiradi, **qaytarib bo'lmaydi**, keyin rejim almashtirish ham yo'qoladi.
  Rasmiy tavsiya: faqat Logs API'da «robotsiz» xom ma'lumot kerak bo'lsa. Bizga: YOQMANG; Reporting API'da `filters=ym:s:isRobot=='No'` bilan ajrating
  (https://yandex.ru/dev/metrika/ru/stat/segmentation.md).
- Metrika va Direct'da robot-aniqlash tizimlari har xil. Metrika Pro'da qo'shimcha `ym:s:isRobotPro` (2025-06-24; Logs API/Data Streaming) — bizda Pro yo'q.
- Ro'yxatda bo'lmagan saytdagi hisoblagich tashriflari ham robot deb belgilanishi mumkin (robots.md) — tenant-subdomenlar ro'yxatda bo'lsin.
- Yuklama o'sganda: «Нагрузка на сайт» → «Роботы» (sana bo'yicha) — kim ko'proq so'rayapti: odam yoki robot.

## 3. «Hisobotda ma'lumot yo'q / kamaydi» — tekshiruv tartibi

Manba: https://yandex.ru/support/metrica/ru/general/check-counter.md · https://yandex.ru/support/metrica/ru/reports/reports-fb.md · https://yandex.ru/support/metrica/ru/troubleshooting/source.md

1. **Kod bormi?** Настройка → «Проверка счётчика» (URL kiriting) yoki sahifaga `?_ym_debug=2` → otladchik paneli, **Counters** tab (faqat `tag.js`); eski kodda — brauzer konsoli.
   Konsolda `PageView` bo'lsa, ma'lumot ketyapti.
2. **Ketyapti, lekin hisobotda yo'q:** (a) boshqa raqamli hisoblagichga ketyapti; (b) Фильтры — juda qattiq filtr; (c) «Не учитывать мои визиты»;
   (d) ⚠️ **«Принимать данные только с указанных адресов»** yoqiq va xost ro'yxatda yo'q (subdomen bo'lsa «Включая поддомены» kerak) — bizning 2026 hodisasi;
   (e) hisobot «Популярное»da sahifa segmenti bo'yicha tekshiring.
3. **Qayta ishlash kechikishi:** odatda hodisadan 10–15 daqiqa, ba'zan ko'proq (https://yandex.ru/support/metrica/ru/general/how-it-works.md). Tashrif 3 kungacha «yopilmasligi» mumkin (Logs API: 99 % tashrif 3 kunda tugaydi).
4. **Kvota oshdi** — Дашборды/отчётларда xabar chiqadi: bir vaqtda bir nechta vkladka/foydalanuvchi, API + interfeys parallel, brauzer-kengaytmalar, zararli PO.
   Agar «kimdir mening loginimdan so'rayapti» deb gumon qilsangiz: passport → «Выйти на всех устройствах» → parol → yana chiqish.
5. **Semplirovanie** — manba tanlovida > 500 000 tashrif (yoki 2 mln просмотр) bo'lsa; «Выборка» bilan boshqariladi, lekin > 500k da qo'lda oshirish cheklanishi mumkin
   (https://yandex.ru/support/metrica/ru/reports/sampling.md). Bizning hajmlarda (oyiga < 500k) deyarli bo'lmaydi.
6. **Blokirovka:** Adblock Plus, `hosts`da `mc.yandex.ru`, CSP (https://yandex.ru/support/metrica/ru/code/install-counter-csp.md), kod sahifa oxirida bo'lsa mobil
   foydalanuvchi yuklamay yopadi (Direct bilan farq 25 % gacha — https://yandex.ru/support/metrica/ru/general/direct.md).
7. **Xizmat sboyi:** 2026-10-08…16 Yandex DC-hujumlari — kabinet yopiq, ma'lumot **yig'ilgan**, 11-oktabrdan kechikib ko'rsatilgan ([whats-new-2025-2026.md](whats-new-2025-2026.md) §1).
8. «Не определено» ko'p bo'lsa — `noscript` qismi tegdan tashqarida (https://yandex.ru/support/metrica/ru/general/sources-qanda.md).
9. **Ikki tizim farqi** (Metrika vs GA4/server-log): robot-filtr, blokirovkalar, atributsiya modeli, hisoblagich hamma domenda emas — bu normal, ±10–25 %.

## 4. Kvotalar (interfeys + API)

Manba: https://yandex.ru/dev/metrika/ru/intro/quotas.md · https://yandex.ru/support/metrica/ru/general/how-it-works.md#quotas · https://yandex.ru/dev/metrika/ru/intro/errors.md

| Cheklov | Kvota | Ochilish |
|---|---|---|
| So'rov / IP | 30 s⁻¹ (API), **10 s⁻¹ Logs API** | oxirgi soniyada < limit bo'lganda |
| Parallel so'rov / `user_login` | 3 | < 3 bo'lganda |
| So'rov / `user_login` kuniga (va / hisoblagich) | 5 000 | 00:00 GMT |
| `/stat/v1/data/` / `user_login` | **200 / 5 daqiqa** (2025-12-17 dan) | 5 daqiqadan keyin |
| Interfeys hisobotlari | 400 / 5 daqiqa | ^ |
| Vakil/ruxsat qo'shish (hisoblagichga) | 3 / soat (Pro qiymati quotas.md da yo'q) | soat boshida (00 daqiqa) |

Oshganda HTTP **429** va tur: `quota_requests_by_uid`, `quota_requests_by_ip`, `quota_parallel_requests`, `quota_requests_by_counter_id`… Interfeys ham API-metodlardan
foydalanadi — API-kvotani yeyishi mumkin (2024-03-15 izoh). Bizning cron-skriptlar: kuniga ≤ 5 000 va 5 daqiqada ≤ 200 so'rov; 429 da eksponensial kutish.

## 5. Kirish-filtrlari (Фильтры доступа) va rollar

Manba: https://yandex.ru/support/metrica/ru/general/access-filters.md · https://yandex.ru/support/metrica/ru/general/access.md

- Rollar: Владелец, Редактирование, **Аналитика** (2024-10-02: maqsad/segment yaratadi, sozlamani o'zgartirmaydi), Просмотр; публичный доступ (qidiruv tizimlari/iboralar, Direct, e-com, Вебвизор ko'rinmaydi); представительский доступ (akkauntga to'liq).
- Kirish-filtri: oddiy hisoblagichda **1 ta** (Pro'da ko'proq); faqat «Аналитика»/«Просмотр» rollariga; API'da ham amal qiladi; filtrli foydalanuvchiga **Logs API yo'q**,
  haftalik hisobot yuborilmaydi; filtr yaratish — hisobotda segment → «Сохранить как фильтр доступа».
- Doступ-vkladkada ≤ 2 000 individual kirish ko'rinadi (to'liq ro'yxat — API).

## 6. Bizning tekshiruv ro'yxati (oyiga 1 marta, 3 hisoblagich)

- Настройки → Фильтры: ro'yxat bo'sh yoki faqat bizning ofis-IP; «Фильтровать роботов по поведению» O'CHIQ.
- Счётчик: «Принимать данные только…» holati va `mirrors2` ro'yxati (tenant/subdomenlar, `www`, yangi domenlar) — API `GET counter?field=mirrors` bilan.
- Мониторинг → Роботы: oxirgi 30 kun; «по поведению» ulushi keskin oshsa — manbani «Сайты»/«Страницы входа» bilan ko'ring (scraping/bot).
- API-skriptlar loglarida 429 sanog'i.

## 7. Tekshirilmagan

- «Вырезать параметр» operatsiyasi UTM-parametrni URL'dan kessa ham manba-aniqlash buzilmaydimi — rasmiy sahifa tasdiqlamaydi; amalda test hisoblagichda sinab ko'ring.
- Kirish-filtri «Pro'da ko'proq» — aniq son ko'rsatilmagan.

## Sources
- https://yandex.ru/support/metrica/ru/general/filters.md
- https://yandex.ru/support/metrica/ru/general/robots.md
- https://yandex.ru/support/metrica/ru/reports/robots.md
- https://yandex.ru/dev/metrika/ru/stat/segmentation.md
- https://yandex.ru/support/metrica/ru/general/check-counter.md
- https://yandex.ru/support/metrica/ru/reports/reports-fb.md
- https://yandex.ru/support/metrica/ru/troubleshooting/source.md
- https://yandex.ru/support/metrica/ru/general/how-it-works.md
- https://yandex.ru/support/metrica/ru/reports/sampling.md
- https://yandex.ru/support/metrica/ru/code/install-counter-csp.md
- https://yandex.ru/support/metrica/ru/general/direct.md
- https://yandex.ru/support/metrica/ru/general/sources-qanda.md
- https://yandex.ru/dev/metrika/ru/intro/quotas.md
- https://yandex.ru/support/metrica/ru/general/how-it-works.md#quotas
- https://yandex.ru/dev/metrika/ru/intro/errors.md
- https://yandex.ru/support/metrica/ru/general/access-filters.md
- https://yandex.ru/support/metrica/ru/general/access.md
- (sarlavha-izohdagi qisqa yo'llar — `yandex.ru/support/metrica/ru/` yoki `yandex.ru/dev/metrika/ru/` ostida)

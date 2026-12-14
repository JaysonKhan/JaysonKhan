# robots.txt — Yandex'ga xos qoidalar, `Clean-param`, «Настройка GET-параметров», AI-robotlar

> Holat: **2026-11-08**. Manbalar: Spravka «Использование файла robots.txt», «Директива Clean-param», «Настройка
> GET-параметров», «Как проверить, что робот принадлежит Яндексу», «Как запретить индексирование», blog 2018-02-15,
> 2018-03-20, 2025-12-11.

## 1. Yandex qo'llaydigan direktivalar

| Direktiva | Holat |
|---|---|
| `User-agent`, `Disallow`, `Allow`, `Sitemap` | qo'llanadi |
| `Clean-param` | qo'llanadi — **faqat Yandex** (Google e'tiborsiz) |
| `Host` | **2018-03-20 dan e'tiborsiz** — asosiy zerkalo 301 + «Переезд сайта» orqali; fayldan o'chirish shart emas |
| `Crawl-delay` | **2018-02-22 dan e'tiborsiz** — o'rniga «Индексирование → Скорость обхода» (default «Доверять Яндексу», qo'lda slayder; host va har subdomen uchun alohida) |

Fayl talablari: `robots.txt` ildizda, **≤ 500 KB**, HTTP 200 (boshqa robots.txt'ga redirect, hatto boshqa saytga,
kuzatiladi); talabga javob bermasa sayt **to'liq ochiq** hisoblanadi. Kirillcha taqiqlangan (domen — Punycode, yo'l —
percent-encoding). Yo'llar/robot nomlari **registrga sezgir**, direktiva nomlari — yo'q. Tekshirish: «Анализ robots.txt»
(avariya paytida ham ishlagan) va «Проверка ответа сервера».

## 2. `Clean-param` — spetsifikatsiya

- Sintaksis: `Clean-param: p0[&p1&..&pn] [yo'l-prefiks]`; prefiks bo'lmasa — butun sayt; prefiks oxiriga `*` o'zi
  qo'shiladi; ruxsat etilgan belgilar `A-Za-z0-9.-/*_`; registrga sezgir; **qator ≤ 500 belgi**.
- **Межсекционная** — faylning istalgan joyida; lekin Yandex uchun boshqa qoidalar ham bo'lsa, hammasi **bitta
  `User-agent: Yandex` seksiyasida** (Spravka: bu maqsadda `User-agent: *` satri hisobga olinmaydi).
- Robot faqat parametr bilan farq qiluvchi URL'larni **bitta manzilga** (parametrsiz) yig'adi; qidiruvda o'sha manzil;
  dubl kontent qayta yuklanmaydi → obxod samaradorligi.
- **Avtomatik olib tashlanadi** (robots'ga yozish shart emas): kontentni o'zgartirmaydigan analitik parametrlar —
  `ysclid`, `yrclid`, `utm_*` va h.k.; Vebmasterda status «Исключена по Clean-param».
- `Disallow` ustun: sahifa ham Disallow, ham Clean-param ostida bo'lsa — indekslanmaydi. Faqat parametr-variantlarni
  yo'qotish uchun Disallow **ishlatilmasin** (signal yo'qoladi).
- Misollar: `Clean-param: s /forum/showthread.php` · `Clean-param: s&ref /forum*/showthread.php`.

## 3. Yangi: «Индексирование → Настройка GET-параметров» (blog 2025-12-11, Spravka 2025-12-12)

- Robot saytda topgan GET-parametrlar ro'yxati; ustun **«Учитывать параметр?»**: belgilanmagan/«Да» → indekslanadi,
  «Нет» → indekslanmaydi va qidiruvda yo'q. Qo'lda parametr qo'shish — qamrov: «Все страницы» / «Главная» / bo'lim;
  robot topganini o'chirib bo'lmaydi, qo'lda qo'shilganini — mumkin.
- robots.txt'ni **almashtirmaydi**: `Clean-param` avvalgidek; ziddiyatda **taqiqlovchi qoida g'olib**. Kuchga kirish
  — bir hafta ichida. Konstruktor-saytlar uchun (robots tahrirlab bo'lmaganda) mo'ljallangan.
- Xodim izohlari: `?`-oxirli URL (parametrsiz) muammosini hal qilmaydi — 301 + переобход; ro'yxat bo'sh bo'lsa —
  qo'llab-quvvatlash; import/sort talablari «komandaga uzatildi».

## 4. AI-javoblar uchun robot: `YandexAdditional` / `YandexAdditionalBot`

- robots.txt'da `User-agent: YandexAdditionalBot` + `Disallow: /yo'l` → sahifa kontentining **«быстрые ответы»
  (YandexGPT) va «Поиск с Алисой»/Алиса AI javoblarida** ishlatilishi cheklanadi; **2–14 kun** ichida; faqat asosiy
  robot indekslagan sahifalarga taalluqli, o'zi indeks uchun obxod qilmaydi; umumiy qoidalarga (`*`) bo'ysunmaydi.
- Biz uchun qaror: **yopmaymiz** — Alice-javoblarida manba sifatida chiqish bizga kerak
  ([alice-ai-neuro-answers.md](alice-ai-neuro-answers.md)).
- `YandexRenderResourcesBot` — JS-render resurslari uchun; ruxsat etilgan HTML sahifa resurslari uchun robots'ni
  e'tiborsiz qoldiradi. `YandexMetrika/4.0` (Webvisor CSS) va `/2.0` ham robots'ni e'tiborsiz qoldiradi.
- Robot haqiqiyligi: rDNS → host `yandex.ru|yandex.net|yandex.com` → teskari DNS mos IP. Yoki **«Инструменты →
  Проверка IP-адреса»** (2025-10-01; IPv4; Yandex Cloud ijaradagi IP ham «Yandex» deb ko'rinishi mumkin).

## 5. Bizning saytlar uchun tekshiruv ro'yxati

1. `robots.txt` (3 sayt): `Host:`/`Crawl-delay:` qoldiqlari — zararsiz, lekin o'chirib «Анализ robots.txt»dan o'tkazish;
   `Sitemap:` satri mavjud va to'g'ri protokol.
2. Yandex'ga xos seksiya: `User-agent: Yandex` ichida `Clean-param` — bizning **o'z** parametrlarimiz uchun (masalan,
   `ref`, `src`, `tab`, `sort`, `from` — qaysilari borligini «Статистика обхода»ni `?` bo'yicha filtrlash yoki yangi
   «Настройка GET-параметров» ro'yxatidan olamiz). `utm_*`/`ysclid` yozish **shart emas** (avtomatik).
3. `page=` kabi **mazmunli** parametrlarni Clean-param'ga qo'ymaymiz (sahifalanish yo'qoladi).
4. Anti-skreping (memoriya: soxta Googlebot/UA → 6 soat ban): Yandex IP'larini ban qilishdan oldin IP-tekshiruv
   vositasi/rDNS; `YandexAdditionalBot`, `YandexRenderResourcesBot`, `YandexMetrika` ham oq ro'yxatda bo'lsin.
5. Private zonalarga (`/jk-panel/`, auth-only) robots **va** 403/302 — faqat robots yetmaydi (tashqi havola bo'lsa
   sahifa qidiruvda ko'rinishi mumkin — Spravka).
6. Avariyadan keyin «Настройка GET-параметров» sahifasini ochib, robot topgan parametrlarni «Да/Нет» belgilaymiz.

## 6. Tekshirilmagan

- `Clean-param` `User-agent: *` seksiyasida amalda ishlaydimi (Spravka matni ikki xil o'qiladi) — xavfsiz yo'l:
  alohida `User-agent: Yandex` seksiyasi.
- «Настройка GET-параметров»da parametrlar soni limiti (Spravka bermaydi).
- `X-Robots-Tag` — Yandex taqiqlash sahifasida tilga olinmagan (meta `noindex` va `noindex` elementi bor).

## Sources
- https://yandex.ru/support/webmaster/ru/controlling-robot/robots-txt — direktivalar, 500 KB, redirect, kodlash
- https://yandex.ru/support/webmaster/ru/robot-workings/clean-param — spetsifikatsiya, avtomatik parametrlar, Disallow ustunligi
- https://yandex.ru/support/webmaster/ru/indexing-options/get-parameters — yangi vosita, ustunlik, 1 hafta
- https://webmaster.yandex.ru/blog/clean-param — 2025-12-11 e'lon + xodim izohlari
- https://webmaster.yandex.ru/blog/301-y-redirekt-polnostyu-zamenil-direktivu-host — 2018-03-20, Host bekor
- https://webmaster.yandex.ru/blog/skorost-obkhoda-ili-ob-izmeneniyakh-v-uchete-direktivy-crawl-delay — 2018-02-15 (22-fevraldan)
- https://yandex.ru/support/webmaster/ru/service/crawl-rate — «Скорость обхода»
- https://yandex.ru/support/webmaster/ru/robot-workings/check-yandex-robots — robotlar ro'yxati, rDNS
- https://yandex.ru/support/webmaster/ru/indexing-options/ip-check — IP tekshiruvi
- https://yandex.ru/support/webmaster/ru/adding-site/indexing-prohibition — `YandexAdditionalBot` misoli, 2–14 kun

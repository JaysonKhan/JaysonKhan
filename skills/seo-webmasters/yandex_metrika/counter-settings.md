# Hisoblagich (счётчик) sozlamalari

> Holat: 2026-11-08. Manba: yandex.ru/support/metrica (RU, `.md`-versiyalar), yandex.ru/dev/metrika (Management API).
> Bizning holat: uzexam.uz, edustats.uz, jaysonkhan.com — har biri ALOHIDA hisoblagich; uzexam'da Вебвизор/карта кликов ATAYLAB O'CHIQ.

## 1. Hisoblagich yaratish va asosiy maydonlar

Manba: https://yandex.ru/support/metrica/ru/general/creating-counter.md · https://yandex.ru/support/metrica/ru/general/counter-general.md

- Bitta foydalanuvchi ≤ 100 000 hisoblagich. 2025-07-22 dan yaratish — bosqichli «мастер» + 4-qadam «Профиль сайта»
  (sayt turi, industriya, CMS, CRM, rol) — undan interfeysdagi «рекомендации» shakllanadi (https://yandex.ru/support/metrica/ru/general/site-profile.md).
- **Имя счётчика** — ro'yxat va selektorda ko'rinadi; bo'sh bo'lsa «Адрес сайта» olinadi.
- **Адрес сайта** (majburiy) — asosiy domen, `http(s)://` va `www`siz; `path` ko'rsatish mumkin (`example.com/category/`), `#` va `?`-parametrlar — yo'q.
  Kirill domen — kirillcha (Punycode emas).
- **Часовой пояс и Валюта** — statistika hisoblagich poyasida yig'iladi; keyin poyas o'zgartirilsa **tarixiy ma'lumotlardagi vaqt o'zgarmaydi**.
  Valyuta (ISO 4217) daromad ko'rsatish uchun default.
- **Дополнительные адреса сайтов** — (a) bitta sayt bir nechta manzildan javob bersa, (b) bir hisoblagich bilan bir nechta sayt.
  Barcha ko'rsatilgan manzillar orasidagi o'tishlar **ichki (Внутренние переходы)** hisoblanadi — ya'ni ikki saytni bitta hisoblagichga qo'shsangiz, ular orasidagi trafik «источник» sifatida yo'qoladi.
- **Принимать данные только с указанных адресов сайтов** — faqat `Адрес` + `Дополнительные адреса`dan kelgan hitlar qabul qilinadi; **Включая поддомены** — subdomenlar ham.
  Rasmiy sabablar: kimdir sizning raqamingiz bilan hisoblagichni o'z saytida ishga tushirgan, proksi orqali ko'rilgan, kontent nusxasi. Filtr faqat **yangi** ma'lumotga ta'sir qiladi.
  ⚠️ Bizning hodisa: bu opsiya yoqiq, lekin real xost (masalan, tenant-subdomen yoki yangi domen) ro'yxatda yo'q bo'lsa — hisoblagich **xatosiz, jimgina nolga tushadi**. Qarang: [filters-robots-and-data-gaps.md](filters-robots-and-data-gaps.md).
- Sozlamada ro'yxatda bo'lmagan saytdan kelgan hitlar (opsiya o'chiq bo'lsa) baribir yig'iladi — «Популярное»da kulrang URL bo'lib ko'rinadi
  (https://yandex.ru/support/metrica/ru/quick-start.md); robots-sahifasiga ko'ra bunday tashriflar **robot** deb ham belgilanishi mumkin
  (https://yandex.ru/support/metrica/ru/general/robots.md).

## 2. Opsiyalar (Настройки → Счётчик)

| Opsiya | Nima qiladi | Bizga |
|---|---|---|
| Автоматические цели | `tel:`/`mailto:`/forma/tugma/messenger-o'tish/yuklab olish va h.k. uchun maqsadlar o'zi yaratiladi; umumiy 200 limitga kirmaydi | Yoqiq qoldiring (bepul konversiya-signal) — [goals-and-conversions.md](goals-and-conversions.md) |
| Вебвизор, карта скроллинга, аналитика форм | Tashrif yozuvi + karta kliklar/ssilkalar/skroll + forma analitikasi; yozuvlar **15 kun** saqlanadi; 6 oy yozuv ko'rilmasa **o'zi o'chadi** | uzexam: O'CHIQ (egasi qarori); boshqa saytlarda ham kerak emas |
| Электронная коммерция | `dataLayer` (nomi o'zgartiriladi) orqali e-com hodisalar | Hozircha yo'q |
| Контентная аналитика | Maqola-hisobotlar (muallif, mavzu, doskroll) | edustats maqolalari uchun nomzod |
| Тег менеджер | Yandex Tag Manager (2025) | Yo'q — kod o'zimizda |
| Не сохранять полные IP-адреса | IPv4 oxirgi oktet / IPv6 oxirgi 64 bit nolga; **geo-aniqlik pasayadi** (https://yandex.ru/support/metrica/ru/general/ip-masking.md) | ⚠️ uzexam hududiy reyting/geo-tahlil uchun aniq geo kerak — yoqishdan oldin o'ylang |
| Договор об обработке данных (GDPR) | EU/Shveytsariya kompaniyalari uchun | Shart emas (O'zbekiston) |

## 3. Qo'shimcha sozlamalar

- **Тайм-аут визита** — 30…360 daqiqa (default 30). Uzoq o'qish/test ilovasi uchun oshirish «Внутренние переходы»ni kamaytiradi, lekin sessiya-modeli o'zgaradi.
- **Удаление дублей событий** (2025-06-16) — bir xil foydalanuvchi+summa+purchase-id e-com xaridlari dublini olib tashlaydi.
- **Отслеживание хеша** — SPA/AJAX (`#`) uchun. **Для XML-сайтов**. **Альтернативный CDN** — Metrika cheklangan hududlar uchun, kod yuklanishi sekinlashadi.
- **Информер** — saytda statistika vidjeti; qo'shimcha domenda ko'rinishi uchun domen ro'yxatda bo'lishi shart.
- **Безопасность и использование данных:**
  - «Получать доступ к отчётам по рынку» — benchmark hisobotlar (Средние показатели по рынку / по индустрии, 2026-09-18) faqat shu opsiya yoqiq bo'lsa ko'rinadi — «goh bor, goh yo'q» hisobotning sababi shu.
  - **Ограниченный режим** — faqat first-party cookie, HTTPS'da; yo'qotadi: Direct ma'lumotlari, kross-devays, Вебвизор, sots-dem, robotlik, **qidiruv iboralari**. Yoqmang.
  - «Использовать дополнительные настройки отслеживания» (kontakt ma'lumotlari, hash) va «Запоминать маскированные данные» (2025-07-18) — reklama algoritmlari uchun; bizga kerak emas.
  - «Разрешить вендорам использовать e-com события» (2025-07-18), **Measurement Protocol** (server→Metrika HTTP; 2024-10-11), so'rovnomalarga ruxsat.

## 4. Kod versiyasi va init-parametrlar

Manba: https://yandex.ru/support/metrica/ru/general/tag-info.md · https://yandex.ru/support/metrica/ru/code/counter-initialize.md

- Joriy kutubxona `tag.js` (`function(m,e,t,r,i,k,a)`, metod `ym`). Eski `watch.js` (`yaCounter`) — Вебвизор, kontent-statistika va `_ym_debug=2` ishlamaydi. Alternativ domen: `https://mc.yandex.com/metrika/tag.js` (https://yandex.ru/support/metrica/ru/general/alternative-domain.md).
- `ym(ID, "init", {...})` parametrlari (default): `accurateTrackBounce:true` (15 000 ms; raqam berish mumkin), `clickmap:true`, `trackLinks:true`,
  `webvisor:false`, `trackHash:false`, `ecommerce:false|"dataLayer"`, `params`, `userParams`, `defer:false`, `triggerEvent:false` (`yacounterXXXXinited` hodisasi),
  `sendTitle:true` (sarlavhada shaxsiy ma'lumot bo'lsa `false`), `childIframe`, `trustedDomains`, `ssr:true` (2025-10-02, texnik).
- Bizga: uzexam'da `webvisor:false, clickmap:false` (karta kliklar ham yig'ilmasin), `accurateTrackBounce:true`, `trackLinks:true` (tashqi ssilka/fayl hodisalari).
  Kod o'zgarsa — **hamma sahifada** almashtiring; eski ma'lumot qayta hisoblanmaydi.

## 5. Вебвизор qoidalari (agar biror saytda yoqilsa)

Manba: https://yandex.ru/support/metrica/ru/webvisor/settings.md · https://yandex.ru/support/metrica/ru/webvisor/requirements.md

- Yoqish: Счётчик-tabda opsiya → Вебвизор-tabda «Вкл» → yangilangan kodni hamma sahifaga. Bir saytda bir nechta hisoblagich bo'lsa — Вебвизор faqat bittasida.
- Maxfiylik: maxfiy maydonlar avtomatik `*`; «Записывать все поля» o'chiq bo'lsa hamma maydon yashirin; CSS-klasslar `ym-record-keys` / `ym-disable-keys` (input/textarea),
  `ym-hide-content` / `ym-show-content` (ixtiyoriy element). Parol maydoni hech qachon yozilmaydi.
- Cheklovlar: 15 kun saqlash; kunlik yozuv soni algoritm bilan; Shadow DOM va canvas yozilmaydi; runtime-stillar buziladi; robot tashriflari ham yozilishi mumkin; 2.0 versiya 2025-03-31 dan asosiy.

## 6. Management API'dagi mos maydonlar (audit uchun)

Manba: https://yandex.ru/dev/metrika/ru/management/openapi/counter/counter.md · https://yandex.ru/dev/metrika/ru/intro/quick-start.md

`GET https://api-metrika.yandex.net/management/v1/counter/{id}?field=mirrors,filters,operation,goals` qaytaradi: `site`, `site2.domain`, `mirrors2[]` (qo'shimcha manzillar),
`time_zone_name` / `time_zone_offset`, `visit_threshold` (soniya, 1800 = 30 min), `filter_robots`, `code_options{async, clickmap, track_hash, ecommerce, ecommerce_object, alternative_cdn, informer}`,
`webvisor{wv_version, wv_forms, arch_type}`, `gdpr_agreement_accepted`, `code_status`, `activity_status`, `permission`, `pro`.
Haftalik «sozlama-drift» tekshiruvini shu bitta so'rov bilan skriptlash mumkin (token: `metrika:read`).

## 7. Tekshirilmagan / ochiq

- «Принимать данные только с указанных адресов» yoqiq bo'lganda rad etilgan hitlar **qayerda ham ko'rinmaydi** — rasmiy sahifada «otkaz» hisoboti yo'q; bizning kuzatuv: hisoblagich 0 ga tushdi, ogohlantirish bo'lmadi.
- `filter_robots` qiymatlari (1/2) ma'nosi — OpenAPI sxemasida bor, bu faylga ko'chirilmadi (kerak bo'lsa `editCounter.md`ni o'qing).

## Sources
- https://yandex.ru/support/metrica/ru/general/creating-counter.md
- https://yandex.ru/support/metrica/ru/general/counter-general.md
- https://yandex.ru/support/metrica/ru/general/site-profile.md
- https://yandex.ru/support/metrica/ru/quick-start.md
- https://yandex.ru/support/metrica/ru/general/robots.md
- https://yandex.ru/support/metrica/ru/general/ip-masking.md
- https://yandex.ru/support/metrica/ru/general/tag-info.md
- https://yandex.ru/support/metrica/ru/code/counter-initialize.md
- https://mc.yandex.com/metrika/tag.js
- https://yandex.ru/support/metrica/ru/general/alternative-domain.md
- https://yandex.ru/support/metrica/ru/webvisor/settings.md
- https://yandex.ru/support/metrica/ru/webvisor/requirements.md
- https://yandex.ru/dev/metrika/ru/management/openapi/counter/counter.md
- https://yandex.ru/dev/metrika/ru/intro/quick-start.md
- https://api-metrika.yandex.net/management/v1/counter/{id}?field=mirrors
- (sarlavha-izohdagi qisqa yo'llar — `yandex.ru/support/metrica/ru/` yoki `yandex.ru/dev/metrika/ru/` ostida)

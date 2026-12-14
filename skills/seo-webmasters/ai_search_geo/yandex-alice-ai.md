# Yandex: Алиса AI (eks-Нейро), YandexAdditional va «Видимость сайта в Алисе AI»

> Holat: **2026-11-08**. Manbalar: Yandex Webmaster yordam (what's new, alice-answers, robot-ro'yxati), Metrika yordam. O'z so'zimiz bilan.
> Yandex Metrika'da AI-trafik atributsiyasi — [analytics-attribution.md](analytics-attribution.md).

## 1. Alice AI javoblari qanday tuziladi (rasmiy)
Manba: https://yandex.ru/support/webmaster/ru/service/alice-answers.md.
- Javob joriy qidiruv natijalaridan **yangidan** generatsiya qilinadi: asosiy va smejniy so'rovlar bo'yicha **yuqori o'rindagi**, ekspert/foydali/original
  sahifalar; manbalar tartibi ixtiyoriy; manba-to'plam vaqt, yangi sahifalar va algoritmga qarab o'zgaradi. Vosita kirishni «to'g'ridan-to'g'ri boshqarmaydi».
- Demak Alice-ko'rinish = Yandex organik pozitsiya + kontent sifati; alohida «AI-indeks» yo'q.

## 2. Robots: YandexAdditional / YandexAdditionalBot
Manba: https://yandex.ru/support/webmaster/robot-workings/check-yandex-robots.html.
- Maqsad (asl matn): «Учитывается при обработке robots.txt для ограничения отображения контента страницы в быстрых ответах с YandexGPT» — YandexBot
  indekslagan sahifalar uchun; **o'zi crawl qilmaydi**; `User-agent: *` qoidalariga **bo'ysunmaydi** → cheklash uchun aniq `User-agent: YandexAdditional` guruhi kerak.
  UA: `Mozilla/5.0 (compatible; YandexAdditional/1.0; +http://yandex.com/bots)` va `YandexAdditionalBot/1.0`.
- Boshqa AI-ga yaqin robotlar: YandexOntoDB / YandexOntoDBAPI (obyekt-javoblar), YandexDialogs (Alice ko'nikmalari), YandexRenderResourcesBot (JS-render).
- Tasdiq: rDNS `*.yandex.ru|.net|.com` + forward; AS13238/AS208722/AS212066; Webmaster'da IP-tekshiruv vositasi (2025-10-01). IP-ro'yxat e'lon qilinmaydi.
- **Bizda:** uchala robots.txt'da YandexAdditional **yozilmagan** → Alice/YandexGPT javoblarida kontent ishlatilishi ruxsatli (ataylab — biz ko'rinishni xohlaymiz).
  Cheklash kerak bo'lsa faqat shu token bilan, YandexBot'ga tegmasdan.

## 3. «Видимость сайта в Алисе AI» (2026-04-07, Webmaster → Эффективность)
Manbalar: https://yandex.ru/support/webmaster/ru/service/about.html (yangiliklar) + alice-answers.md.
- URL: `https://webmaster.yandex.ru/site/<https:domain:443>/efficiency/alice/`. Ma'lumot **oxirgi 3 oy**, **haftada bir** yangilanadi; faqat sayt qidiruvda
  yetarli yuqori chiqadigan so'rovlar.
- Ko'rsatkichlar: **Share of Voice** (Alice javoblarining necha %ida sayt manba) va dinamikasi; top-3/10/20 band (ulush bo'yicha); «Примеры → Запросы и страницы»
  (so'rov, iqtibos olgan sahifalar, «Посмотреть в ответе»), «Примеры → Сайты» (bir xil so'rovlarda tez-tez keltiriladigan saytlar — raqobatchi va sharh-OAV).
- **Klik/ko'rsatish yo'q** — faqat javobdagi ko'rinish. «Пока недостаточно данных» sabablari: kam ko'rsatish, past pozitsiya, kam matn, Alice kam javob beradi.
- **Bizda (2026-11-08):** uzexam ham, edustats ham «Пока недостаточно данных» + banner «данные могут обновляться с задержкой» (Yandex nosozligi) — ya'ni hozircha
  hisobot bo'sh; hudud-sozlama «Узбекистан» (10-25 so'rov) va Yandex-pozitsiyalar oshgach qayta qarash. Chap menyuda yangi «Нейровебмастер» bo'limi ham bor
  (mazmuni bu hujjatda o'rganilmagan).

## 4. Boshqa 2025–2026 Webmaster yangiliklari (AI-ga bilvosita)
- 2025-10-09 URL bo'yicha kengaytirilgan so'rov-analitikasi; 2025-12-12 GET-parametr sozlamasi; 2026-01-28 menyu qayta tuzildi («Оптимизация сайта»: sifat
  ko'rsatkichlari, sharhlar, ИКС); IndexNow 2021-10 dan (`../bing_webmaster_tools/` papkasi). 2025–2026 da robots-direktiva yoki structured-data yangiligi yo'q.

## 5. Alice/ya.ru referer va trafik
- Rasmiy hujjat yo'q. Ikkilamchi (habr 1058796): Alice chatidan o'tishlar ko'pincha **referer'siz (Direct)**; qidiruv ichidagi Alice-javobdan klik referer'i
  `yandex.ru/search` — organikdan **ajratib bo'lmaydi**. Bizning loglar (8 kun): `ya.ru` referer 4 tashrif (uzexam `/c/nat-cert/` 2, edustats maktab-sahifasi 2) —
  bu Yandex bosh sahifa/Alice ekanligi noaniq.
- 3dnews (2026-07-26, Digital Budget): RF saytlariga AI-trafik 9× o'sgan, Alice ulushi 0,2 % — Yandex rad etgan; faqat kontekst uchun.

## 6. Bizga tavsiya
- Alice-ko'rinish uchun alohida ish yo'q: Yandex organik TOP-10 ga chiqqan sahifalar (nat-cert, yonalish, kontrakt-narxlari) avtomatik nomzod; hisobot
  bo'sh bo'lsa ham haftalik 1 marta ochib «недостаточно данных» holati o'zgarganini qayd qiling.
- Metrika'da «ya.ru» va «yandex.ru/search» ni AI deb hisoblamang — Alice-ni Metrika orqali o'lchab bo'lmaydi; faqat Webmaster SoV.

## 7. Tekshirilmagan
- «Нейровебмастер» bo'limi nima beradi (menyuda «8» belgisi) — o'rganilmadi.
- Alice AI javoblari O'zbekiston IP/`yandex.uz` uchun qaysi hajmda ko'rsatiladi — rasmiy ma'lumot yo'q.
- Yandex Metrika'da AI-manba turi — 2026-11-08 holatida rasmiy hujjatlarda **yo'q** (sources-tracking.md 14 tur).

## Sources
yandex.ru/support/webmaster/ru/service/about.html · …/service/alice-answers.md · …/robot-workings/check-yandex-robots.html · yandex.ru/support/metrica/ru/general/sources-tracking.md ·
b2b.yandex.ru/adv/news?tag=metrika (2025–2026 da AI-manba yangiligi yo'q). Ikkilamchi: habr.com/ru/articles/1058796, 3dnews.ru/1132691, sostav.ru (YandexAdditional SMI-keysi, 2024-04).

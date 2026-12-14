# Yandex Нейро → «Поиск с Алисой» → Алиса AI: AI-javoblar, manbalar, atributsiya, «Видимость сайта в Алисе AI»

> Holat: **2026-11-08**. Manbalar: Vebmaster blogi (2024-04-16, 2024-10-03, 2025-05-22, 2026-04-07), Yandex yangiliklari
> (2025-12-25, 2026-04-07 ×3, 2026-09-11), Spravka «Как формируются ответы Алисы AI», «ЭПОС», «Видимость сайта в
> Алисе AI», «Алиса AI в Поиске», Metrika «Как Метрика определяет источник трафика», jonli UI.

## 1. Xronologiya (faqat rasmiy)

| Sana | Nima |
|---|---|
| 2024-04-16 | **Нейро** ishga tushdi: javob veb-manbalardan (YandexGPT 3), havolalar bloki matn **ustida**; manba bo'lish uchun qidiruvda yuqori turish kerak; opt-out — `YandexAdditional` (2–14 kun), bu «быстрые ответы»dan ham chiqaradi |
| 2024-10-03 | **«Поиск с Нейро»**: javoblar foydali so'rovlarda SERP'da, dialog; xodim: manbalarni algoritm tanlaydi — javob uchun eng foydalilar |
| 2025-05-22 | Qidiruv Alisa texnologiyalari bilan «рассуждать» va generatsiya qiladi; Alisa Нейро imkoniyatlarini «унаследует и расширит»; javob — kichik maqola (sarlavhachalar, video, rasm) + manba havolalari; Pro — YandexGPT 5 Pro |
| 2025-12-25 | SERP ostida **«Алиса AI»** tugmasi → chat; klassik 10 havola + tez javoblar qoladi; noyabrda 51 mln kishi neyro-funksiyalardan foydalangan; kuniga **137 mln** gacha tez javob |
| 2026-04-07 | Yagona interfeys (dialog ↔ klassik natijalar); tez javoblarni yangi yengil **Alice AI Search** modellari yozadi — tez javobli so'rovlar ulushi **×1,5**, ko'r-taqqoslashda 67 % yaxshiroq; **«ИИ-блендер»** SERP'dagi >40 blokni 50 ms da teradi (foydalilik + relevantlik); Vebmasterda **«Видимость сайта в Алисе AI»** (tez javoblar oyiga 46,5 mln kishi) |
| 2026-09-11 | **Alice AI Search Pretrain** ochiq kodda (HF, Apache 2.0; 35B MoE, ~0,6B faol); fine-tune versiyasi tez javoblarni **2026-iyuldan** beri yozadi; oylik auditoriya >49 mln |

## 2. Manbalar qanday tanlanadi (Spravka «Как формируются ответы Алисы AI» + «ЭПОС»)

- Alisa so'rovni kerak bo'lsa kichik savollarga bo'lib **Qidiruvga** murojaat qiladi va natijalardan foydalanadi;
  javob bloklarga bo'linadi (qisqa javob → tafsilot); sahifa matni **so'zma-so'z takrorlanmaydi** (to'g'ri nutq
  iqtibosidan tashqari).
- Manba bo'lish ehtimoli yuqori: sahifa **qidiruvda yuqori** va kontent **sifatli, foydali, ekspert** —
  «ЭПОС»: Экспертность (muallif/sayt reputatsiyasi, shaffof rekvizitlar), Полезность (vazifani hal qilish, UX),
  Оригинальность (AI matn o'z-o'zidan salbiy emas, lekin yangilik/ekspertizasiz qayta yozish samarasiz),
  Содержательность (zich, to'liq, «suv»siz).
- Havolalar **ranjirlanmaydi**, javob mantig'iga qarab joylashadi; klassik SERP'dagidan ko'p bo'lishi mumkin; bitta
  saytning bir necha sahifasi; arifmetika kabi holatlarda havola yo'q; javob vaqt va personalizatsiyaga qarab o'zgaradi.
- Foydalanuvchi tomoni («Алиса AI в Поиске»): javob SERP tepasida yoki «алиса» tabida; «Посмотреть источники» /
  «Источники»; ko'p funksiya akkauntsiz; bolalar akkauntida yo'q.
- Opt-out: `User-agent: YandexAdditionalBot` + `Disallow: /yo'l` → 2–14 kun ([robots-txt-clean-param.md](robots-txt-clean-param.md)).
  **Biz yopmaymiz.**
- Spravka Microsoft Clarity 2025 tadqiqotiga ishora qiladi (AI-javobdan kelganlar maqsadli harakatni ko'proq qiladi) —
  uchinchi tomon ma'lumoti.

## 3. Vosita «Видимость сайта в Алисе AI» (2026-04-07)

- Menyu **«Эффективность → Видимость сайта в Алисе AI»**, URL `/site/<host>/efficiency/alice/` (default
  `dateFrom=2026-08-03&dateTo=2026-11-01`, `onlyWithMySites=ON`). Sayt qo'shilgan + huquq tasdiqlangan bo'lsin.
- Metrikalar: **«Упоминания»** (Alisa saytni manba qilgan javoblar), **Share of Voice** = sayt eslatilgan so'rovlar /
  Alisa javob bergan barcha so'rovlar (%). Tepada diapazon xabari (top-3/10/20) — yetarli eslatma bo'lsa.
- Bo'limlar: «Динамика Share of Voice»; «Примеры → Запросы и страницы» (filtr **«Запросы с моим сайтом»**, yuklab
  olish ikonkasi, «Посмотреть в ответе», «Показать ещё»); «Примеры → Сайты» (shu so'rovlarda tez-tez eslatiladigan
  saytlar — raqobatchi yoki hamkor-media).
- Ma'lumot: faqat sayt **allaqachon yetarlicha yuqori** turgan so'rovlar; **oxirgi 3 oy**, **haftada bir** yangilanadi.
  Kliklar/ko'rsatuvlarni **hisoblamaydi**, kirishni boshqarmaydi, o'tmishdagi chiqib ketishni tushuntirmaydi.
- **«Пока недостаточно данных»** sabablari: saytda ko'rsatuv kam; pozitsiyalar past; taqqoslash uchun eslatma kam;
  matn kam; Alisa bu so'rovlarga kam javob beradi.
- Xodim (2026-04-07): SoV eksportini «ko'rib chiqamiz»; muammolar — qo'llab-quvvatlash chatiga.

**Jonli, 2026-11-30:** vosita yangi **«AI-аналитика»** bo'limiga ko'chgan (`/ai-analytics/summary/`; eski URL redirect), yonida «Рекомендации»
(`/ai-analytics/recommendations/`) — ЭПОС mezonlari bo'yicha umumiy ro'yxat. uzexam, edustats hamon «Пока недостаточно данных», kechikish banneri yo'q.

**Jonli, 2026-11-08:** uzexam.uz, edustats.uz, jaysonkhan.com — uchalasi **«Пока недостаточно данных»** («У сайта мало
показов в Поиске, или Алиса AI редко отвечает…») + banner «данные могут обновляться с задержкой» (avariya).

## 4. AI-javoblardan trafik — atributsiya (egasining «UTM/ChatGPT» savoliga Yandex qismi)

- Metrika manbani **birinchi ko'rishdagi teg** (UTM/Openstat/yclid) bo'yicha, bo'lmasa **referrer** bo'yicha aniqlaydi.
  Rasmiy turlar ro'yxatida **AI-yordamchilar alohida tur emas**; referrer yo'q → «Прямые заходы».
- Demak: Alisa **tez javobi** SERP ichida (yandex.ru/ya.ru) → klik referrer'i Yandex qidiruvi → Metrikada
  **«Переходы из поисковых систем → Яндекс»** ichida eriydi (rasmiy tasdiq yo'q — §6); **Alisa chati**
  (alice.yandex.ru / ilova) → referrer bo'lsa «Переходы по ссылкам на сайтах» (sayt = alice.yandex.ru), bo'lmasa
  «Прямые». Yandex o'z havolalariga UTM qo'ymaydi — biz boshqarolmaymiz.
- Boshqa AI (chatgpt.com `utm_source=chatgpt.com`, perplexity.ai, gemini.google.com, copilot.microsoft.com,
  claude.ai) — Metrikada «Переходы по ссылкам на сайтах»/«Метки UTM» hisobotlari; umumiy qoidalar boshqa papkalarda
  (metrika/GA4). Yandex Vebmaster uchun xulosa: **Alisa-trafikni Metrikada ajratib bo'lmaydi**, faqat Vebmaster SoV
  vositasi «manba bo'ldikmi» savoliga javob beradi.
- Amaliy: Metrikada segment «referrer содержит alice.yandex.ru ИЛИ ya.ru/alice» (kam bo'ladi) + Vebmaster SoV
  haftalik.

## 5. Bizning saytlar uchun strategiya

1. Alisa klassik SERP ustiga qurilgan → avval **Yandex pozitsiyalari** (RU so'rovlar: «сертификат тест саволлари 2026»
   kabi aralash so'rovlar uzexam top-so'rovlarida bor). O'zbekcha so'rovlarga Alisa javob beradimi — §6.
2. Sahifa tuzilmasi: savol → qisqa javob → tafsilot (Alisa blok mantig'iga mos); FAQ-bloklar; muallif/ekspert
  bloki; «so'nggi yangilanish» sanasi; edustats — unikal raqamlar (originallik kuchli tomoni).
3. `YandexAdditionalBot`ni **bloklamaslik**; paywall/noindex sahifalar manba bo'lolmaydi (uzexam `/sat/learn/*`
   «Premium talab qilinadi» — [titles-descriptions-duplicates.md](titles-descriptions-duplicates.md)).
4. SoV vositasida ma'lumot paydo bo'lgach: «Примеры → Сайты» dan raqobatchilar; «Запросы с моим сайтом» ni GSC/Metrika
   so'rovlari bilan solishtirish.

## 6. Tekshirilmagan

- Alisa AI javoblari **o'zbek tilidagi** so'rovlar va yandex.uz'da chiqadimi — rasmiy ma'lumot yo'q.
- Tez javob kliki Metrikada aynan «Яндекс» qidiruv manbasi bo'lib tushishi — ikkilamchi manbalar shunday deydi
  (referrer `yandex.ru/search`), Yandex rasmiy yozmagan.
- Alisa chati havolalarining referrer'i (alice.yandex.ru?) — tekshirilmagan.
- «Видимость» uchun minimal ko'rsatuv chegarasi — e'lon qilinmagan.

## Sources
- https://webmaster.yandex.ru/blog/yandeks-zapustil-neyro-kak-on-rabotaet — 2024-04-16
- https://webmaster.yandex.ru/blog/new-search-neuro-updates — 2024-10-03
- https://webmaster.yandex.ru/blog/yandex-search-alice — 2025-05-22 (+ IR: https://ir.yandex.ru/press-releases?id=01-22-05-2025&year=2025)
- https://yandex.ru/company/news/25-12-2025-01 — 2025-12-25
- https://yandex.ru/company/news/07-04-2026-02 — 2026-04-07 yagona interfeys, Alice AI Search
- https://ir.yandex.ru/press-releases?year=2026&id=07-04-2026-03 — 2026-04-07 ИИ-блендер
- https://ir.yandex.ru/press-releases?year=2026&id=07-04-2026-01 — 2026-04-07 biznes-ko'rinish, 46,5 mln
- https://ir.yandex.ru/press-releases?year=2026&id=11-09-2026-01 — 2026-09-11 ochiq model
- https://webmaster.yandex.ru/blog/efficiency-alice — 2026-04-07 vosita e'loni + xodim izohlari
- https://yandex.ru/support/webmaster/ru/service/alice-answers — SoV, 3 oy, haftalik, «недостаточно данных»
- https://yandex.ru/support/webmaster/ru/alice — javob shakllanishi, havolalar, fikr-mulohaza
- https://yandex.ru/support/webmaster/ru/epos — ЭПОС
- https://yandex.ru/support/search/ru/alice — foydalanuvchi tomoni
- https://yandex.ru/support/webmaster/ru/adding-site/indexing-prohibition — opt-out
- https://yandex.ru/support/metrica/ru/general/sources-tracking — manba aniqlash qoidalari
- Jonli UI 2026-11-08: `/site/https:<host>:443/efficiency/alice/` (3 sayt)

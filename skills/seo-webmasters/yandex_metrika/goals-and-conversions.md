# Maqsadlar va konversiyalar: JS-maqsad, «Параметры», мультицель, avto-maqsadlar, offline-konversiyalar (CSV/API), Telegram-bot konversiyalari

> Holat: 2026-11-08. Manba: general/goals, goal-js-event, objects/reachgoal, parameters-goal, multi, goal-steps, check-goal, auto-goals, data/offline-conversion(-data), reports/offline-conversions, data/offline-params, clientid-userid, user-params, reports/goals; b2b news 2026-06-16, 2026-06-18, 2026-06-26.

## 1. Maqsad turlari va limitlar

Manba: https://yandex.ru/support/metrica/ru/general/goals.md · https://yandex.ru/support/metrica/ru/general/goal-js-event.md

- Turlar: Целевое событие (JS/API/CSV), Количество просмотров, Посещение страниц, Клик на email/телефон/кнопку, Отправка формы, Переход в мессенджер/соцсети, Скачивание файлов, Поиск по сайту, Возврат из платёжной системы, Звонки, Чаты (2025-11-05), **Параметры** (2026), **Мультицель** (2026), Составная цель.
- Limitlar: **200 maqsad/hisoblagich** (avto-maqsadlar kirmaydi; Pro 1000); bitta tashrifda ≤ **400 online** va ≤ 1 000 offline достижение; bir maqsad ≤ 1 marta/soniya; maqsad o'chirilsa uning tarixi hisobotlardan yo'qoladi; tahrir o'tmishni o'zgartirmaydi.
- Metrikalar: достижение, целевой визит, конверсия (целевые визиты / визиты), конверсия посетителей, доход по цели. Hisobotlar: Конверсии + istalgan tashrif-hisobotda «Выберите цель» / maqsad-metrikalari; segment «Поведение → Достижение цели».
- **Избранные цели** — hisobotlarda avtomatik ko'rinadi (preset metrikalar `ym:s:favoriteGoalsReaches`…). Bizda: Premium xarid, Click to'lov muvaffaqiyati, test yakunlandi, ro'yxatdan o'tish, Telegram ulash.
- Direct'ga ruxsat: Цели → «Разрешить в рекламных кампаниях оптимизацию по целям без доступа к счётчику» (yangi hisoblagichlarda default yoqiq) — reklama yo'q bo'lsa o'chirib qo'yish mumkin.

## 2. JS-maqsad (`reachGoal`) qoidalari

Manba: https://yandex.ru/support/metrica/ru/objects/reachgoal.md

```js
ym(ID, 'reachGoal', 'premium_paid', {order_price: 50000, currency: 'UZS'});   // currency — ISO 4217; noma'lum valyuta → 0
```
- Identifikatorda `/ \ & # ? = "` bo'lmasin; `+` → `%2B`. Shart turlari: совпадает / содержит / regexp (OR bilan).
- Bir xil harakat ko'p joyda → bitta maqsad, har joyda `reachGoal`; har xil hodisa → alohida maqsad.
- `params` argumenti — tashrif parametrlariga ham yoziladi; agar JS-maqsad hisoblagichda yaratilmagan (yoki faqat составная ichida) bo'lsa — «Параметры событий»ga tushmaydi (2024-11-15).
- Tekshirish: `?_ym_debug=2` → Events tab / konsolda `Reach goal` (https://yandex.ru/support/metrica/ru/general/check-goal.md).

## 3. 2026 yangiliklari: «Параметры» va «Мультицель»

Manba: https://yandex.ru/support/metrica/ru/general/parameters-goal.md · https://yandex.ru/support/metrica/ru/general/multi.md · https://b2b.yandex.ru/adv/news/novye-vozmozhnosti-yandeks-metriki-tseli-parametry-multitseli (2026-06-16)

- **Параметры**: `ym(ID,'params',{...})` bilan yuborilgan hodisa-parametrlari maqsad sharti bo'ladi — `param_1.param_2.param_3` (`.` daraja ajratuvchi; `@` — содержит, `~` — regexp); parametr ≤ 2 KB; daromad `order_price`+`currency` bilan. Bizga: `{"test":{"finished":{"subject":"ielts"}}}` kabi parametr-daraxt → bitta «test tugadi» maqsadi, fanlar bo'yicha segment.
- **Мультицель**: ≤ 10 turli shart (JS-hodisa, URL, forma, tugma, tel/email, звонок, чат, messenger, soc, to'lov qaytishi, fayl, параметры) **ИЛИ** bilan; har mos hodisa alohida достижение; daromad shart orqali yoki statik.
- Avto-maqsadlar 2026-06-18: «Автосбор: Заказ оформлен», «Автосбор: Покупка» (internet-do'konlar; bizda e-com yo'q).

## 4. Avto-maqsadlar (auto-goals)

Manba: https://yandex.ru/support/metrica/ru/general/auto-goals.md

- Yangi/maqsadsiz hisoblagichlarda default yoqiq; `tel:`/`mailto:`, tugma (`a/button/div/input`), forma (`form` + id/name/DOM-path; **validatsiya** kerak), messenger/soc-ssilkalar, fayl yuklash (PDF, DOCX, APK, ZIP…), поиск (`q|text|query|search`), to'lov qaytishi, kontakt kiritish/yuborish, «Залогинен Яндекс ID», Jivo va boshqa integratsiyalar.
- Faqat nom/daromad tahrirlanadi; o'chirsangiz qayta avto-yaratilmaydi (qo'lda mumkin). Составная цель ichida ishlatib bo'lmaydi. Bizning APK (avtotest/dtm ilovalari) yuklanishi — «Скачивание файлов» avto-maqsadi orqali ko'rinadi.

## 5. Offline-konversiyalar — Telegram-bot / Click to'lovlari uchun

Manba: https://yandex.ru/support/metrica/ru/data/offline-conversion.md · https://yandex.ru/support/metrica/ru/data/offline-conversion-data.md · https://yandex.ru/support/metrica/ru/reports/offline-conversions.md · https://yandex.ru/support/metrica/ru/data/offline-params.md

- Mexanizm: saytda tashrif bo'lgan; keyin saytdan tashqarida (bot, kassa, CRM) konversiya; biz CSV/API bilan **identifikator + maqsad + vaqt** yuboramiz; Metrika tashrifga bog'laydi → manba/kampaniya/kalit so'zga konversiya yoziladi.
- Identifikatorlar (kamida bittasi): `ClientID` (Metrika beradi — `getClientID`), `UserID` (biz beramiz — `setUserID`; faqat foydalanuvchi saytda shu UserID bilan bo'lganidan keyin bog'lanadi), `yclid` (Direct), `PurchaseId`.
- CSV: `ClientID|UserID|yclid|PurchaseId, Target, DateTime (Unix, hisoblagich poyasida), Price, Currency`; ≤ 1 GB, UTF-8; Настройка → Загрузка данных → «Загрузка офлайн-конверсий» (bog'lash turi = identifikator turi). Hisobotlarda ≤ 3 soatda.
- **Oyna: 21 kun** — oxirgi tashrifdan yuklashgacha > 21 kun bo'lsa bog'lanmaydi; CRM-buyurtmalar uchun 111 kun tahrir oynasi. Maqsad — turi «Целевое событие», `Target` = uning identifikatori.
- API: `POST /management/v1/counter/{id}/offline_conversions/upload` (scope `metrika:offline_data` yoki `metrika:write`; hujjat: https://yandex.ru/dev/metrika/ru/management/conversion); Albato ham bor.
- **Diagnostika (2026-06-26):** Отчёты → Сквозная аналитика → **Офлайн-конверсии** — har konversiya: bog'landimi, bo'lmasa sabab («Не найдена подходящая цель», «Конверсия не попадает в период учёта», «Визиты с такими идентификаторами не найдены», «Указано время в будущем»…).
  ⚠️ 2026-11-08 holatida sahifada ogohlantirish: statuslar **noto'g'ri ko'rsatilishi mumkin** (2026-10 sboyidan keyin), real ulush — Настройки → Загрузка данных.
- Alternativ: **Импорт чатов** (2025-11-05, https://yandex.ru/support/metrica/ru/data/chat.md) — messenger dialoglarini konversiya sifatida; «Чаты» maqsadi; hisobotlar «Источники чатов», «Чаты по мессенджерам и меткам».

**Bizning retsept (uzexam ⇄ @UzExamUzBot):**
1. Saytda `ym(ID,'getClientID', cid => …)` — `cid`ni foydalanuvchi yozuviga yoki `t.me/UzExamUzBot?start=cid_<cid>` deep-link'ga qo'shish (PII emas).
2. Telegram ulanganda saytda `setUserID('<ichki_user_id>')` — keyingi tashriflar UserID bilan.
3. Botda/Click webhook'da konversiya (to'lov, test yakuni) → kunlik cron CSV (`ClientID` yoki `UserID`, `Target=premium_paid`, `DateTime`, `Price`, `Currency=UZS`) → API upload (≤ 21 kun!).
4. Metrika'da «Офлайн-конверсии» hisobotida bog'lanish ulushini haftalik ko'rish; bog'lanmaganlar sababi bo'yicha tuzatish.
5. Shaxsiy ma'lumot (telefon, tg username) — hech qachon identifikator sifatida emas (https://yandex.ru/support/metrica/ru/general/confidential-data.md).

## 6. Параметры посетителей / визитов

Manba: https://yandex.ru/support/metrica/ru/objects/user-params.md · https://yandex.ru/support/metrica/ru/data/user-params-data.md

- `userParams` — tashrifdan tashrifga o'zgarmaydigan xususiyat (plan: free/premium, rol); ≤ 512 parametr/tashrif, 10 daraja, hisobotda bir necha soatda; **2 yil** saqlanadi (oxirgi yuklashdan); CSV orqali ham (ClientID/UserID, 90 kun ichidagi tashriflarga bog'lanadi).
- Tashrif parametrlari (`params`) — hodisaga bog'liq (test boshlandi/tugadi) — hisobot «Параметры визитов / событий», 2026 dan maqsad sharti.

## 6.1 Bizdagi maqsadlar (2026-11-14 da yaratildi, egasi ruxsati bilan)

| Hisoblagich | Maqsad (identifikator, «Совпадает») | Goal ID |
|---|---|---|
| uzexam 110054001 | `signup` | 681305241 |
| uzexam 110054001 | `first_test` | 681305795 |
| uzexam 110054001 | `paywall_view` | 681305814 |
| uzexam 110054001 | `begin_checkout` | 681305816 |
| uzexam 110054001 | `purchase` | 681305851 |
| edustats 110060210 | `uzexam_click` (UzExam havolasi bosildi; param `placement` = utm_campaign) | 681305928 |

- Turi: «Целевое событие • ex JS-событие»; kod `ym(<id>,'reachGoal','<ident>', params)`. uzexam'da manba —
  `backend/apps/analytics/events.py` (GA4 nomi `sign_up` ↔ Metrika `signup`, qolganlari bir xil); edustats'da —
  `dashboard/base.html` dagi bitta delegatsiyalangan click-listener.
- UI yo'li: `metrika.yandex.ru/settings?id=<ctr>&tab=goals` endi «Конверсии → Цели» sahifasiga yo'naltiradi →
  «Добавить цель» → tur → nom → operatorni **«Содержит» dan «Совпадает» ga** almashtirish (standart «Содержит»
  `purchase` va `purchase_x` ni aralashtiradi) → identifikator. Maqsad yaratilmagan bo'lsa `reachGoal` jimgina tashlanadi.
- Maqsad retroaktiv emas: hisobotlar yaratilgan kundan boshlanadi (uzexam hodisalari kod deploy bo'lgach keladi).

## 7. Tekshirilmagan

- Offline-konversiya API'ning aniq payload maydonlari — dev-sahifa (`management/conversion`) bu bazaga o'qilmadi; CSV-format yordamdan.
- «Составная цель» qadam limiti (≤ 5?) — sahifa to'liq o'qilmadi; 2024-06-21: qadam sifatida «продолжительность визита» ishlatib bo'lmaydi.

## Sources
- https://yandex.ru/support/metrica/ru/general/goals.md
- https://yandex.ru/support/metrica/ru/general/goal-js-event.md
- https://yandex.ru/support/metrica/ru/objects/reachgoal.md
- https://yandex.ru/support/metrica/ru/general/check-goal.md
- https://yandex.ru/support/metrica/ru/general/parameters-goal.md
- https://yandex.ru/support/metrica/ru/general/multi.md
- https://b2b.yandex.ru/adv/news/novye-vozmozhnosti-yandeks-metriki-tseli-parametry-multitseli
- https://yandex.ru/support/metrica/ru/general/auto-goals.md
- https://yandex.ru/support/metrica/ru/data/offline-conversion.md
- https://yandex.ru/support/metrica/ru/data/offline-conversion-data.md
- https://yandex.ru/support/metrica/ru/reports/offline-conversions.md
- https://yandex.ru/support/metrica/ru/data/offline-params.md
- https://yandex.ru/dev/metrika/ru/management/conversion
- https://yandex.ru/support/metrica/ru/data/chat.md
- https://yandex.ru/support/metrica/ru/general/confidential-data.md
- https://yandex.ru/support/metrica/ru/objects/user-params.md
- https://yandex.ru/support/metrica/ru/data/user-params-data.md
- (sarlavha-izohdagi qisqa yo'llar — `yandex.ru/support/metrica/ru/` yoki `yandex.ru/dev/metrika/ru/` ostida)

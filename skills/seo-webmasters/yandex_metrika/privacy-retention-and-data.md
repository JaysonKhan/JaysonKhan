# Maxfiylik, saqlash muddatlari, cookie'lar, o'chirish va bildirishnomalar

> Holat: 2026-11-08. Manba: general/gdpr, confidential-data, notification (predupreждение), ip-masking, cookie-usage, opt-out, user-opt-out, delete-data, my-counters, how-it-works, limits, notifications (obuna), reports/telegram, webvisor/requirements, data/user-params-data, data/offline-params, reports/offline-conversions.

## 1. Saqlash muddatlari (bir jadvalda)

| Nima | Muddat | Manba |
|---|---|---|
| Tashrif/hit statistikasi | Muddat ko'rsatilmagan (hisoblagich yashar ekan saqlanadi; Logs API 1 yil/so'rov) | https://yandex.ru/support/metrica/ru/general/how-it-works.md |
| Hodisa → hisobotda | odatda 10–15 daqiqa | ^ |
| Tashrif tugashi | tayм-aut 30–360 min; tashrif ≤ 48 soat; ≤ 1 000 hodisa/tashrif; hodisa yuborilishi ≤ 12 soat kechikish | https://yandex.ru/support/metrica/ru/general/limits.md |
| Вебвизор yozuvlari | 15 kun (joriy kun bilan) | https://yandex.ru/support/metrica/ru/webvisor/requirements.md |
| Параметры посетителей (yuklangan) | 2 yil oxirgi yuklashdan; 90 kun ichidagi tashriflarga bog'lanadi | https://yandex.ru/support/metrica/ru/data/user-params-data.md |
| Offline-konversiya bog'lash oynasi | 21 kun; CRM-buyurtma tahriri 111 kun | https://yandex.ru/support/metrica/ru/reports/offline-conversions.md · data/offline-params |
| O'chirilgan hisoblagich | «Удалённые» vkladkasida 3 oy tiklanadi, keyin yo'q | https://yandex.ru/support/metrica/ru/general/my-counters.md |
| Akkauntdagi barcha Metrika ma'lumotlari (passport → «Ваши данные на Яндексе» → Удаление) | 14 kun ichida support orqali tiklanadi, keyin yo'q; maqsad/segmentlar ham o'chadi | https://yandex.ru/support/metrica/ru/general/delete-data.md |
| Atributsiya tarixi | 90 kun uzilishdan keyin yangidan | https://yandex.ru/support/metrica/ru/reports/attribution-model.md |
| Logs API tayyor fayllar | o'zimiz `clean` qilmaguncha (10 GB kvota) | https://yandex.ru/dev/metrika/ru/logs/index.md |

## 2. Cookie'lar va identifikatorlar

Manba: https://yandex.ru/support/metrica/ru/general/cookie-usage.md

- Identifikatorlar cookie **va** localStorage'da, **yuqori darajali domenga** (`.uzexam.uz`) qo'yiladi: `_ym_uid` (tashrifchini ajratish, **1 yil**; localStorage'da ham — 2024-04-27), `_ym_d` (birinchi tashrif sanasi), `_ym_isad` (adblock aniqlash), `_ym_visorc_*` (Вебвизор), `_ym_debug`/`_ym_sup_debug` (otladka).
  Yandex domenidagi: `yandexuid` (1 yil, ba'zi mamlakatlarda ko'proq), `i` (1 yil), `ymex` (1 yil), `yabs-sid` (sessiya), `is_gdpr`/`is_gdpr_b` (≤ 2 yil, barcha domenlarga).
- 2024-03-11 dan jadvalda tur: analitik / texnik. Siyosat sahifamizda ro'yxatni shu sahifaga havola bilan yozish mumkin.
- Safari/Firefox third-party cheklovi → Yandex qidiruv iboralari uchun `ysclid` ([traffic-sources-reports.md](traffic-sources-reports.md) §3); «серверное перевыставление cookie» (https://yandex.ru/support/metrica/ru/general/safari-cookie.md — o'qilmadi) ITP'da `_ym_uid` umrini uzaytiradi — Tekshirilmagan.

## 3. GDPR / 152-ФЗ / bizning O'zbekiston konteksti

Manba: https://yandex.ru/support/metrica/ru/general/gdpr.md · https://yandex.ru/support/metrica/ru/general/confidential-data.md · https://yandex.ru/support/metrica/ru/general/notification.md

- GDPR shartnomasi — faqat EU/Shveytsariya yoki majbur bo'lsa; 2024-04-15 dan sahifada DSA eslatmasi. Bizga formal majburiyat yo'q, lekin «yaxshi amaliyot»: cookie-bildirishnoma + maxfiylik siyosatida Metrika; ISO/IEC 27001 va 27701 (2025-08-28, qayta 2026-07-27) — Yandex tomonidan.
- **Taqiq:** Metrika'ga identifikatsion ma'lumot yuborish (FIO, pasport, karta, pochta indeksi, telefon, email, manzil, GPS, INN, tibbiy, parol) — `UserID`, params/userParams, `reachGoal` argumentlari, UTM, URL/title orqali ham. Istisno — CRM-import kabi maxsus funksiyalar (hash).
  Bizga: `setUserID` = ichki raqam; URL'da `?phone=`/`?email=` bo'lmasin (bo'lsa — operatsiya «Вырезать параметр» + kodni tuzatish); `sendTitle:false` agar sarlavhada ism bo'lsa.
- Вебвизор yoqilsa: maxfiy maydonlar avtomatik `*`, lekin kafolat yo'q — CSS `ym-disable-keys`/`ym-hide-content` ([counter-settings.md](counter-settings.md) §5).
- **Предупреждение о сборе статистики** (consent): kodni foydalanuvchi roziligigacha kechiktirish namunasi (`cookie-notification` + `ym` init rozilikdan keyin); matn uchun Yandex javobgar emas — yurist. 2025-02-07 namuna yangilangan.
- Foydalanuvchi tomonidan rad etish: Блокировщик Яндекс Метрики (Firefox; Chrome 2025-07-14) yoki sahifada `window['disableYaCounterXXXXXXXX'] = true` kod init'dan oldin (https://yandex.ru/support/metrica/ru/general/user-opt-out.md) — «Do not track» tugmamiz uchun tayyor mexanizm.
- IP maskalash — [counter-settings.md](counter-settings.md) §2 (geo aniqligi pasayadi); «Ограниченный режим» — faqat first-party, juda ko'p hisobot yo'qoladi.

## 4. Hisoblagichlar ro'yxati va o'chirish

Manba: https://yandex.ru/support/metrica/ru/general/my-counters.md

- «Мои счётчики»: joriy kun statistikasi + 8 kunlik diagramma (hisoblagich poyasida, robotsiz), birinchi 5 maqsad, saralash; RSЯ/gostevoy/o'chirilgan/avtomatik hisoblagichlar ham ko'rinadi («chujoy» hisoblagich = kimdir доступ bergan yoki Yandex-servis avto-hisoblagichi).
- ⚠️ 2026-10-16 dan ma'lum vaqt sahifada «ограниченный режим» — ro'yxatdagi statistika ko'rinmasligi mumkin edi ([whats-new-2025-2026.md](whats-new-2025-2026.md) §1).

## 5. Ma'lumot-limitlar (yuborish)

Manba: https://yandex.ru/support/metrica/ru/general/limits.md

- ≤ 1 000 hodisa/tashrif (oshsa yangi tashrif), hodisa parametrlari ≤ 8 KB, tashrif ≤ 48 soat, hodisa ≤ 12 soat kechikish; tashrif parametrlari ≤ 512/tashrif, 10 daraja; maqsadlar: 200 (Pro 1 000), 400 online/1 000 offline достижение; dashboardlar: 3 standart + 5 o'zimizniki (Pro 100), vidjet ≤ 30/dashboard; segmentlar 500 UI + 500 API.

## 6. Bildirishnomalar — nimaga obuna bo'lish

Manba: https://yandex.ru/support/metrica/ru/general/notifications.md · https://yandex.ru/support/metrica/ru/reports/telegram.md · https://yandex.ru/support/metrica/ru/general/insights.md

- Настройка аккаунта → Уведомления: **«Рекомендации и советы по вашим счётчикам»** (profilga qarab; «goh keladi, goh yo'q» — faqat tavsiya bo'lsa), **«Новые возможности Метрики»**, **«Изменения в API Метрики»** (Reporting/Logs API o'zgarishlari — biz uchun majburiy), «Предложения от других сервисов». Email bitta; o'chirish — xatdan yoki sozlamadan.
- **Еженедельный отчёт в Telegram** — dushanba, o'tgan hafta: визиты, посетители, глубина, отказы, корзина/покупка, konversiyalar/maqsadlar (tanlanadi), ≤ 200 hisoblagich; egasi yoki редактирование huquqi; vakillar olmaydi. Bizda: 3 hisoblagich + sevimli maqsadlar.
- **Инсайты** (2025-06-18): interfeysdagi avtomatik anomaliya-bildirishnoma — «Инсайты» bo'limi + «Обзор» dashboard lentasi; faqat ≥ 100 tashrif/kesim, 2 haftalik baza, haftada ≥ 4 anomal kun bo'lsa paydo bo'ladi → **har hafta ham bo'lavermaydi**, bu normal.
- Yandex Реклама yangiliklari `?tag=metrika` (https://b2b.yandex.ru/adv/news?tag=metrika) va yordam «История изменений» (https://yandex.ru/support/metrica/ru/changelog.md) — oyiga bir ko'rish.

## 7. Tekshirilmagan

- Agregat statistikaning saqlash muddati (cheksizmi) — rasmiy raqam topilmadi.
- `_ym_d`, `_ym_isad` aniq muddatlari — sahifada jadval bor, bu yerga faqat `_ym_uid` va Yandex-domen cookie'lari ko'chirildi.

## Sources
- https://yandex.ru/support/metrica/ru/general/how-it-works.md
- https://yandex.ru/support/metrica/ru/general/limits.md
- https://yandex.ru/support/metrica/ru/webvisor/requirements.md
- https://yandex.ru/support/metrica/ru/data/user-params-data.md
- https://yandex.ru/support/metrica/ru/reports/offline-conversions.md
- https://yandex.ru/support/metrica/ru/general/my-counters.md
- https://yandex.ru/support/metrica/ru/general/delete-data.md
- https://yandex.ru/support/metrica/ru/reports/attribution-model.md
- https://yandex.ru/dev/metrika/ru/logs/index.md
- https://yandex.ru/support/metrica/ru/general/cookie-usage.md
- https://yandex.ru/support/metrica/ru/general/safari-cookie.md
- https://yandex.ru/support/metrica/ru/general/gdpr.md
- https://yandex.ru/support/metrica/ru/general/confidential-data.md
- https://yandex.ru/support/metrica/ru/general/notification.md
- https://yandex.ru/support/metrica/ru/general/user-opt-out.md
- https://yandex.ru/support/metrica/ru/general/notifications.md
- https://yandex.ru/support/metrica/ru/reports/telegram.md
- https://yandex.ru/support/metrica/ru/general/insights.md
- https://b2b.yandex.ru/adv/news?tag=metrika
- https://yandex.ru/support/metrica/ru/changelog.md
- (sarlavha-izohdagi qisqa yo'llar — `yandex.ru/support/metrica/ru/` yoki `yandex.ru/dev/metrika/ru/` ostida)

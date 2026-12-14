# «Безопасность и нарушения» + «Страницы в поиске → Исключённые»: sanksiya-taksonomiyasi va chiqarilish statuslari (2025–2026)

> Holat: **2026-11-08**. Manbalar: Spravka «Безопасность сайта и нарушения» (service/security-threats), «Малополезный контент»
> (threat/useless-content), «Недобросовестные действия» (threat/unfair-actions), «Почему страницы исключены из поиска»
> (site-indexing/excluded-pages), «Малоценные или маловостребованные страницы» (site-indexing/low-demand), «Страницы в поиске»
> (service/searchable). Konspekt; weekly-checklist 4- va 6-qatorlari shu faylga tayanadi. UI'dagi «МПК» yorlig'i
> («малополезный контент, спам, избыток рекламы») — egasi/ikkilamchi manbalarda uchraydigan nom; Spravka sahifasi **«Малополезный
> контент»** deb ataydi — pastda ikkalasi ko'rsatilgan.

## 1. «Оптимизация сайта → Безопасность и нарушения» [1]

Spravka ro'yxatidagi **9 tur** (2026-11-08): Использование SEO-текстов · Неожиданное перенаправление · Мимикрия · Клоакинг ·
Нежелательное программное обеспечение · Социальная инженерия и обман пользователей (fishing shu toifada) · **Недобросовестные
действия** · **Малополезный контент** · Имитация действий пользователей. «Спам», «избыток рекламы», «неоригинальный контент»,
«нарушение правил площадки» — bu sahifada alohida tur sifatida **yo'q** (eski/ikkilamchi nomlar; UI'da ko'rsangiz, qaysi rasmiy
turga tegishli ekanini xabar matnidan oling).

- **Малополезный контент** [2]: «информация, которая не несет дополнительную ценность пользователю» — ko'chirilgan/qayta
  yozilgan matn, avto-generatsiya/«bo'sh» matn (neyroset, mashina-tarjima, kalit-so'z shablonlari, tekshirilmagan faktlar),
  avto-yig'ilgan kataloglar (buzuq kategoriya/filtrlar, eskirgan). Malopolezniy EMAS: original mahsulot-tavsiflar, rasmiy
  hujjatlar, press-relizlar, o'z matnlarimizning boshqa platformadagi nusxasi. **UzExam uchun eng yaqin xavf**: AI-regen
  savollar/yechimlar — inson-tekshiruv va foyda-signallari (manba, muallif, xato-hisoboti) ko'rinsin; `/u/<id>/` profil
  sahifalari (bir xil/bo'sh) — avto-katalog belgisi (titles-descriptions-duplicates.md).
- **Недобросовестные действия** [3]: foydalanuvchini tizimli aldash — pullik xizmatni bermaslik/yomon berish, shartlarni
  keyin yomonlashtirish (yashirin to'lov, e'lon qilinmagan narx). Sharh-manipulyatsiyasi algoritm tomonidan hisobga olinadi.
  UzExam Premium/Click oqimida: narx va shartlar to'lovdan oldin to'liq va o'zgarmas bo'lsin.
- **Jarayon** (Spravka): tuzat → o'zgarishlarni yoz (fayl ilova qilish mumkin) → belgi **«Нарушение исправлено»** →
  **«Отправить на проверку»** → statuslar «Отправлено на проверку» / «На проверке» / «Ограничение снято» / «Ограничение не снято».
  «Срок проверки — в течение 30 дней»; rad etilsa qayta yuborish **faqat 30 kundan keyin** («Вы можете повторно сообщить об
  устранении нарушения только через 30 дней…»), tugma shu davrda o'chiq. Alohida apellyatsiya tartibi yo'q — qo'llab-quvvatlash chati.
  («Я всё исправил» tugmasi — **Диагностика сайта**dagi tavsiyalar uchun, 30 kun; nomlar aralashmasin.)
- Bildirishnoma mavzusi «ошибки сайта» + email/Telegram (weekly-checklist §2); 2026-10 avariyasida bo'lim 10-29 da tiklangan.

## 2. «Индексирование → Страницы в поиске → Исключённые» — sabablar [4][5][6]

| UI matni (Spravka) | API/eksport kodi (kuzatilgan; Spravka kod bermaydi) | Ma'nosi | Nima qilish | Xavf darajasi |
|---|---|---|---|---|
| Страница признана малоценной или маловостребованной | `LOW_DEMAND` | **Jazo emas** («не являются ограничениями для сайта в поиске»); algoritm deyarli har kun qayta baholaydi — sahifa chiqib, qaytib kirishi mumkin. Ikki sabab: **malotsenniy** (dublikat yoki robot ko'radigan kontent yo'q) / **malovostrebovanniy** (xato yo'q, lekin so'rov yo'q) | Kontent robotga ko'rinadimi (title/H1, rasm/JS/iframe ichida emas, to'liq HTML); qiymatsiz bo'lsa `canonical`/`Clean-param`/301/`noindex`; talab yo'q bo'lsa matnni so'rovga moslash (Wordstat, «Статистика запросов») | past (lekin **uzexam `/q/` 163K sahifada ulush** — kuzatiladi) |
| Страница дублирует содержание другой страницы | `DUPLICATE` | boshqa sahifa nusxasi deb olingan | «Дублирование страниц» yo'riqnomasi: `canonical`, 301, farqli kontent | o'rta (`/q/` o'xshash stem'lar, `/u/` profillar) |
| Страница не является канонической | `NOT_CANONICAL` | `rel=canonical` boshqa URL'ga | kanonik to'g'rimi — tekshirish, aks holda normal | past |
| Ошибка при загрузке или обработке страницы роботом | `HTTP_ERROR` | 3XX/4XX/5XX | «Проверка ответа сервера»; Sitemap'da bormi; robots faqat xizmat/dublikatni yopsin | **yuqori** (anti-scraping 403 YandexBot'ga; tungi 5xx) |
| Страница перенаправляет робота | `REDIRECT` | 3xx | ataylabmi — tekshirish | past |
| Индексирование запрещено в robots.txt / noindex | `ROBOTS` / `NOINDEX` (kuzatilgan nom) | direktiva | ataylab bo'lmasa olib tashlash; registrator/hosting o'zgartirgan bo'lishi mumkin | o'rta |
| Адрес сайта признан неглавным | `NOT_MAIN_HOST` (kuzatilgan nom) | zerkalo guruhida asosiy emas | «Разгруппировка сайтов» | past (www→non-www 301 bor) |
| На сайте обнаружены нарушения | `SECURITY_VIOLATION` (kuzatilgan nom) | §1 bo'limiga qarang | §1 jarayoni | **yuqori** |
| `CLEAN_PARAMS` (eski eksportlarda uchraydi) | — | Clean-param bilan birlashtirilgan URL | normal | — |
| `HOST_ERROR` (eski eksportlarda) | — | host darajasidagi xato (DNS/ulanish) | server/DNS | yuqori |

Tuzatilgach: «Переобход страниц» bilan yuborish; robot o'zgarishni sezgach sahifa **2 haftagacha** qaytadi [4]. «Последние
изменения» jadvali — 3 oy, ≤ 50 000 qator, XLS/CSV [6].

## 3. Haftalik delta-mezonlar (uzexam 163K `/q/` + `/u/`, edustats 10K, jaysonkhan 75)

- **Normal:** haftalik chiqarilgan URL'lar < 2 % «Страниц в поиске»dan; `LOW_DEMAND` chiqish/qaytish bir-birini qoplaydi;
  `HTTP_ERROR` ≈ 0; «Безопасность и нарушения» bo'sh.
- **Sariq:** `LOW_DEMAND` bir yo'nalishda 2 hafta ketma-ket o'sadi (masalan `/q/` bitta fan) → kontent-sifat/dublikat tekshiruvi;
  `DUPLICATE` ↑ `/u/` profillarda → `noindex`/unikal title.
- **Qizil:** bir haftada > 5 % chiqib ketish; `HTTP_ERROR` sakrashi (anti-scraping YandexBot'ni ban qilgan — IP-tekshiruv
  vositasi, inv. 143) ; «Безопасность и нарушения»da istalgan yozuv → §1 jarayoni darhol, Telegram-bildirishnoma yoqiq bo'lsin.
- Yozib borish: haftalik `Страниц в поиске` soni (11-08 baza: uzexam 29 869, edustats 9 272, jaysonkhan 42 — weekly §5) va
  chiqarilganlar taqsimoti (eksport CSV → `LOW_DEMAND`/`DUPLICATE`/`HTTP_ERROR` sonlari).

## Tekshirilmagan
- Eksport/API dagi aniq kod nomlari (`LOW_DEMAND` kabi) — Spravka matni kodlarni bermaydi; bizning CSV'lardan tasdiqlang.
- «МПК» qisqartmasi va «спам, избыток рекламы» yorlig'i UI'da aynan qanday ko'rinadi (bo'lim bo'sh bo'lgani uchun jonli ko'rilmadi).

## Sources
1. https://yandex.ru/support/webmaster/ru/service/security-threats — 9 tur, «Отправить на проверку», 30 kun
2. https://yandex.ru/support/webmaster/ru/threat/useless-content — малополезный контент ta'rifi
3. https://yandex.ru/support/webmaster/ru/threat/unfair-actions — недобросовестные действия
4. https://yandex.ru/support/webmaster/ru/site-indexing/excluded-pages — chiqarilish sabablari, 2 hafta
5. https://yandex.ru/support/webmaster/ru/site-indexing/low-demand — LOW_DEMAND: jazo emas, deyarli kunlik qayta baholash
6. https://yandex.ru/support/webmaster/ru/service/searchable — «Страницы в поиске», 50 000, eksport
7. https://yandex.ru/support/webmaster/ru/service/site-diagnostics — «Я всё исправил» (Диагностика), 30 kun

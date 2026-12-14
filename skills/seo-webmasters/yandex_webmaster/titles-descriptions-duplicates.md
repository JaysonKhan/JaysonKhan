# «Заголовки и описания» — bir xil title/description (dubl) vositasi

> Holat: **2026-11-08**. Manbalar: Spravka «Одинаковые заголовки и описания (дубли)», blog 2026-10 avariya postlari,
> jonli UI (uzexam.uz).

## 1. Vosita (rasmiy)

- Menyu: **«Индексирование → Заголовки и описания»**; URL `/site/<host>/indexing/double-descriptions/`.
  Kiritilgan: 2021-03-25 («Новые возможности»: takrorlanuvchi title/description hisobotlari + bildirishnoma).
- Ko'rsatadi: bir xil **title** va **description** bo'lgan sahifalar **ulushi (%) va soni**; «title» / «description»
  tablarida — guruhlar (har guruhda 3 namuna + «Показать еще», robot obxod sanasi). «Сводка»da ham blok bor.
- Ko'p dubl bo'lsa «Оптимизация сайта → Диагностика сайта»da ogohlantirish («Рекомендации» toifasi, 2025-11-27 dan).
  **Chegara raqami e'lon qilinmagan.**
- Yangilanish: robot sahifani qayta kelib ko'rgach **bir hafta ichida**. Tezlashtirish: «Переобход страниц» yoki
  «Обход по счётчикам».
- Eksport: UI'da «Скачать таблицу с title» — **XLS / CSV** (Spravka matnida eksport tasvirlanmagan, UI'da bor).
  2026-11-08: «временно недоступна выгрузка данных» (avariya banneri).

## 2. Rasmiy tuzatish usullari

| Sabab | Tuzatish |
|---|---|
| Avto-generatsiya title | sahifa raqami, tovar/obyekt xususiyatini qo'shish |
| URL'da GET-parametr | `Clean-param` (yoki «Настройка GET-параметров») — [robots-txt-clean-param.md](robots-txt-clean-param.md) |
| URL'da registr farqi | `rel="canonical"` yoki 301 |
| Umumiy | title/description bo'yicha tavsiyalar; CMS maydonlaridan (hajm, og'irlik, mavjudlik) unikal description |

Tuzatgach: muhim sahifalarni переобходга; «Проверить статус URL» bilan bazadagi versiya sanasini solishtirish.

## 3. uzexam.uz — jonli natija (2026-11-08)

- **1 347 (5 %) sahifa bir xil title**, **4 110 (14 %) — bir xil description**; «Диагностика»da 23.06.2026 dan.
- Title-guruhlar (eng kattalari) — deyarli hammasi **foydalanuvchi profillari `/u/<id>/`**:
  - «M — Profil · UzExam» (22 ta), «Azizbek — Profil · UzExam» (11), «S — …» (9), «Ozodbek», «Marjona», «Sardor» (9),
    «Sevinch» (8) — ism bir xil bo'lgan profillar bitta title oladi;
  - «ᅠᅠᅠ — Profil · UzExam» (20), «ᅠ — Profil · UzExam» (15) — ism **Hangul-filler belgilari** (U+115F/U+3164 ko'rinishi)
    bilan to'ldirilgan «bo'sh» profillar;
  - «Premium talab qilinadi — UzExam» (8): `/sat/learn/subject-verb-agreement/`, `/sat/learn/percent-ratio-word-problems/`,
    `/sat/learn/quadratic-forms/` … — robotga **paywall sahifasi** bitta umumiy title bilan beriladi.
- Description 14 % — guruhlar eksport qaytgach ko'riladi (UI'da faqat title-tabi o'qildi).

### Nima degani va nima qilamiz (uzexam)
1. **Profillar `/u/<id>/`** — qidiruv uchun qiymati past, 1 300+ dubl beradi va «Малоценная» statusiga nomzod.
   Variantlar: (a) `noindex` (eng sodda; ochiq reyting/profil sahifalari SEO maqsadi bo'lmasa); (b) title'ga ID/unikal
   kontekst: «Azizbek (#19796) — 12 ta test, IELTS 6.5 — Profil · UzExam». Bo'sh/filler ismlarni serverda
   normalizatsiya qilish (filler Unicode → «Foydalanuvchi #id»).
2. **`/sat/learn/*`** — robot Premium-devorni ko'ryapti. Qaror kerak: yo sahifaning haqiqiy title/description + teaser
   (birinchi abzats) botlarga ham beriladi (memoriya: bot-UA kvota-darvozadan o'tadi, lekin Premium-darvoza
   boshqa), yo bu sahifalar `noindex`. Hozirgi holat — ikkalasi ham emas: indeksda «Premium talab qilinadi» title bilan.
3. Eksport ochilgach `title.csv` + `description.csv` ni yuklab, guruhlarni URL-prefiks bo'yicha hisoblaymiz
   (`/u/`, `/sat/learn/`, `/q/`, `/speaking/`), har prefiks uchun shablon tuzatiladi.
4. Tuzatishdan so'ng: 100 ta eng muhim sahifa переобходга (kvota), 1–2 haftada % pasayishini kuzatamiz;
   «Диагностика»da «Я всё исправил».

## 4. edustats.uz / jaysonkhan.com

Jonli tekshirilmadi (dashboard: edustats «Рекомендации • 4», jaysonkhan «Рекомендации • 3» — ichida dubl bormi,
aniqlanmagan). Haftalik tekshiruvga kiritildi — [weekly-checklist.md](weekly-checklist.md).
edustats uchun xavf: OTM/yo'nalish sahifalari shablon-title (memoriya: 2026-08 GSC auditida title=intent-yil qilingan),
Yandex nusxasini ham tekshirish kerak.

## 5. Tekshirilmagan

- Dubl ulushi qaysi chegaradan «Диагностика»ga tushadi (uzexam 5 %/14 % — tushgan).
- Dubl title to'g'ridan-to'g'ri ranjirlashga ta'sir qiladimi — Spravka aytmaydi; «Страницы в поиске»da DUPLICATE /
  LOW_DEMAND statuslari orqali bilvosita.
- Description eksporti ichida qaysi prefikslar yetakchi — eksport ochilgach.

## Sources
- https://yandex.ru/support/webmaster/ru/indexing-options/title-description-doubles — vosita, yangilanish, tuzatishlar
- https://yandex.ru/support/webmaster/ru/service/about — 2021-03-25 (hisobot), 2025-11-26 (Диагностика)
- https://webmaster.yandex.ru/blog/diagnostika — 2025-11-27, «Ошибки»/«Рекомендации»
- https://webmaster.yandex.ru/blog/yandeks-vebmaster-vosstanavlivaetsya — 2026-10-16: eksport vaqtincha yo'q
- Jonli UI 2026-11-08: `/site/https:uzexam.uz:443/indexing/double-descriptions/`

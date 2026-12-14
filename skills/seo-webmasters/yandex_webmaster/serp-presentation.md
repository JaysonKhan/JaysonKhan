# «Представление в поиске»: snippet/description, «Быстрые ссылки», favicon, mikrorazmetka-validatori

> Holat: **2026-11-08**. Manbalar: Spravka «Оформление результатов поиска» (search-results/site-description), «Просмотр и
> изменение быстрых ссылок» (quick-links-result), «Формирование быстрых ссылок» (quick-links), «Фавиконка» (favicon),
> «Валидатор микроразметки» (yandex-indexing/validator). Konspekt; weekly-checklist 17-qator shu yerga tayanadi.
> «Регистр имени сайта» va «Ответы» bloklari — Spravka sahifasi topilmadi (Tekshirilmagan).

## 1. Snippet [1]
- Snippet = sarlavha + tavsif (+ qo'shimcha: быстрые ссылки, manzil, rasm). Tavsif uchun **`<meta name="description">`**
  («Чтобы задать желаемое описание… используйте метатег description»). Razmetka (Schema.org / Open Graph / JSON-LD /
  mikroformatlar) qo'llab-quvvatlanadi, lekin majburiy emas — «на показ страниц в поиске это не повлияет»; razmetka ~2 haftada
  qo'llanadi, xato razmetka o'tkazib yuboriladi.
- Ko'rish/boshqarish — **«Представление в поиске»** (`/site/<host>/serp-snippets/`). Manzil-snippet — Yandex Kartalar kartochkasi
  («Исправить», ~1 hafta; sayt top-30 da + to'liq kontakt bo'lsa).
- Bizda: uzexam `/sat/learn/*` robotga «Premium talab qilinadi» title bilan beriladi — snippet shu bo'ladi
  (titles-descriptions-duplicates.md); yechim: haqiqiy title + teaser yoki `noindex`.

## 2. «Быстрые ссылки» (sitelinks) [2][3]
- Robot o'zi shakllantiradi (nom — `title` va boshqa ma'lumotdan). «Представление в поиске → Быстрые ссылки»: har havolani
  **ko'rsatish/yashirish**, nomni **faqat robot bir nechta variant taklif qilganda** tanlash («chg» belgisi), «new» = yangi;
  butun blokni o'chirish — «Показывать в результатах поиска» belgisini olib tashlash. O'z havolangizni qo'shib bo'lmaydi.
- Keyingi crawl'da robot havolani olib tashlashi mumkin (yaxshiroq sahifa, tuzilma o'zgarishi) — chizilgan ko'rinadi.
- O'zgarishlar qidiruvda **2 hafta ichida**.
- Bizda: uzexam uchun kutilgan sitelinks — /c/ kategoriyalar, /ielts/, /sat/, /multilevel/; «Premium» yoki `/u/` profil
  havolasi chiqsa — yashirish.

## 3. Favicon [4]
- Format: **SVG tavsiya**; ICO/GIF/JPEG/PNG/BMP ham; animatsiya yo'q. O'lcham **120×120, 32×32 yoki 16×16** (120×120/SVG — aniqroq).
- `favicon` nomi bilan ildizda + bosh sahifa `<head>`da `<link rel="icon"|"shortcut icon" type="image/svg+xml|image/png|image/x-icon">`;
  bir nechta `link` bo'lsa robot istalganini oladi; `apple-touch-icon`ni ham olishi mumkin; fayl 200 OK va robots'da yopiq emas.
- Qidiruvda **2 hafta ichida**; «Переобход страниц» bilan bosh sahifani yuborsangiz **3 kun**. Tekshirish: «Диагностика сайта» →
  favicon ogohlantirishi (200 emas / redirect / `type` mos emas) → «Посмотреть всё, что проверяет Вебмастер» → «Всё в порядке».
- Qorong'i/yorug' fonda ko'rinadigan rasm tanlang (fon shaffof yoki to'ldirilgan bo'lishi mumkin).

## 4. Mikrorazmetka [1][5]
- «Валидатор микроразметки» (`webmaster.yandex.ru/tools/microtest/`) — Schema.org/OG/JSON-LD xatolarini ko'rsatadi; qo'llab-quvvatlanadigan
  turlar Spravka «Семантическая разметка страниц»da. Yandex Alice AI uchun structured data roli aytilmagan (ai_search_geo).
- Bizda: Organization/WebSite/Course/FAQPage/BreadcrumbList (uzexam), JSON-LD har sahifada (edustats) — Google tomonida FAQ rich
  result 2026-05 dan yo'q (GSC papkasi), Yandex'da FAQ snippet qoidasi topilmadi.

## 5. Haftalik (weekly-checklist 17)
- Normal: быстрые ссылки barqaror, favicon «Всё в порядке», yangi sharh javob olgan.
- Qizil: «new/chg» havola noto'g'ri nomda → tanlash/yashirish; favicon ogohlantirishi; snippet'da xizmat-matn («Premium talab
  qilinadi», «Войдите»).

## Tekshirilmagan
- «Регистр имени сайта» vositasi (domen nomini qidiruvda katta-kichik harf bilan ko'rsatish) — Spravka sahifasi topilmadi.
- «Ответы» (tez javoblar) bloklari qaysi razmetka/matnga asoslanadi — rasmiy sahifa yo'q; Alice AI tez javoblari —
  alice-ai-neuro-answers.md.

## Sources
1. https://yandex.ru/support/webmaster/ru/search-results/site-description — snippet, description, razmetka 2 hafta
2. https://yandex.ru/support/webmaster/ru/search-results/quick-links-result — быстрые ссылки boshqaruvi, 2 hafta
3. https://yandex.ru/support/webmaster/ru/search-results/quick-links — shakllanish shartlari
4. https://yandex.ru/support/webmaster/ru/search-results/favicon — formatlar, o'lchamlar, 2 hafta / 3 kun
5. https://yandex.ru/support/webmaster/ru/yandex-indexing/validator — валидатор микроразметки

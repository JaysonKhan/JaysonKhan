# «Привязка к Яндекс Метрике» va «Обход по счётчикам»

> Holat: **2026-11-08**. Manbalar: Spravka Vebmaster «Индексирование сайта с помощью счетчика Метрики», Spravka
> Metrika «link-webmaster», blog 2026-10-29, jonli UI (3 sayt).

## 1. Ikki alohida qadam (ko'p chalkashadigan joy)

**Qadam A — hisoblagichni bog'lash («Привязка»)**
- Vebmasterdan: **«Настройки → Привязка к Яндекс Метрике» → «Добавить счетчик»** → raqam. Sayt qo'shilgan va huquq
  tasdiqlangan bo'lishi shart.
- Yoki Metrikadan: **«Настройка → вкладка «Счетчик» → «Привязать к Вебмастеру»** (hisoblagichda tahrir huquqi kerak).
- Sayt va hisoblagich egasi bitta akkaunt bo'lsa — **avtomatik tasdiqlanadi**. Domen solishtirishda protokol va «www»
  e'tiborga olinmaydi. Subdomen uchun — avval huquqni (soddalashtirilgan sxema) tasdiqlash; zerkalo — asosiy manzilga.
- Statuslar (ikkala servisda): «Ждет подтверждения» · «Связан» (Metrika'da «Привязан») — robot obxodni boshlaydi ·
  «Не подтвержден» (bekor qilingan, qayta yuborish mumkin) · «Ошибка подтверждения» (sayt qo'shilmagan / huquq yo'q /
  raqam xato).
- Bildirishnoma: «Запросы от Метрики» mavzusi (email).

**Qadam B — obxodni yoqish**
- **«Индексирование → Обход по счётчикам»** → bog'langan hisoblagich uchun yoqish. **Bog'lashning o'zi obxodni
  boshlamaydi.** Barcha versiyalarga (http/https, www) taalluqli.

## 2. Robot nima qiladi (rasmiy)

- Hisoblagich o'rnatilgan sahifalar haqida ma'lumot oladi va ular ichidan **qidiruvga tushishi mumkin bo'lganlarini**
  izlaydi (ya'ni Metrika ko'rgan har URL — potentsial obxod).
- Obxod **ko'rib chiqish uchun to'xtatilishi** mumkin: Vebmaster «Примеры страниц» tugmasi bilan katta to'plamdan
  namunalar ko'rsatadi; bildirishnoma sozlamasiga ko'ra xabar keladi.
- Yopiq/ichki sahifalar uchun tavsiya: indeksatsiyani taqiqlash (`noindex`/robots), avtorizatsiya, yoki afzal dubl
  (canonical). Ochiq sahifalarda title/description/kontent tekshirilib, obxod yoqiladi.
- Sitemap'ga qo'shish baribir tavsiya etiladi.
- O'chirilsa: robot Metrikadan yangi URL olmaydi, lekin boshqa manbalardan topganini indekslashi mumkin; **indeksdagi
  sahifalar o'chmaydi** (buning uchun «Удаление страниц из поиска»).
- Spravka tezlik/kvota raqamini **bermaydi**; robots.txt/noindex hurmat qilinishi haqida faqat «если индексирование
  не запрещено» (ya'ni taqiqlar amal qiladi).

## 3. Tarix va holat

- 2018-12-12: Metrika hisoblagichi obxod so'rashi mumkin («Новые возможности»). 2018 blog: avval Metrikadagi opsiya
  robotga ma'lumot berishni taqiqlar edi — endi boshqaruv **Vebmasterda**.
- 2026-10-29 blog: avariyadan keyin «Привязка счётчика Метрики» **tiklangan** funksiyalar ro'yxatida.

## 4. Bizning holat (jonli, 2026-11-08)

| Sayt | «Обход по счётчикам Метрики» («Мои сайты») | Диагностика |
|---|---|---|
| uzexam.uz | **«Подключить»** (yoqilmagan) | «Не включён обход по счётчикам» — 25.10.2026 dan |
| edustats.uz | «Подключить» | (tekshirilmadi) |
| jaysonkhan.com | «Подключить» | (tekshirilmadi) |

«Показатели качества» ham «Разрешите обход по счетчикам Метрики» tavsiyasini beradi. Bog'lash statusi («Настройки →
Привязка») jonli ochilmadi — birinchi navbatda shu sahifani ko'rish kerak (bog'langan, lekin obxod yoqilmagan bo'lishi
mumkin).

**2026-11-08 kech — egasi «yoqilsin» dedi:** 3 saytda hisoblagich «Связан с Метрикой» (uzexam 110054001, edustats 110060210, jaysonkhan
108550200), lekin `/indexing/crawl-metrika/` tugmasi Yandex tomonidan BLOKLANGAN («Инструмент «Обход по счётчикам» временно недоступен»,
`disabled`) — yoqib bo'lmadi. Oldindan tekshiruv o'tdi: uzexam robots.txt Yandex uchun shaxsiy yo'llarni yopadi (`/profile/ /settings/ /billing/
/jk-panel/ /t/ /my-results/ /webapp/` …), shaxsiy sahifalar anonimga 302, `Clean-param` utm_* ni qamraydi. **Vosita tiklangach 3 saytda yoqish.**

**2026-11-16 — holat o'zgarmagan:** uzexam `/indexing/crawl-metrika/` hali ham «Инструмент «Обход по счётчикам» временно недоступен»; hisoblagich
110054001 «Связан с Метрикой», Обход «Выключен». «Видимость сайта в Алисе AI» — «данные могут обновляться с задержкой» banneri + «Пока
недостаточно данных». Вебмастер blogida 10-29 «Продолжаем восстанавливать сервис» dan keyin yangi post yo'q.

## 5. Qaror uchun tahlil (saytlarga xos)

- **uzexam.uz** — foyda: yangi `/q/`, `/speaking/`, `/sat/learn/` sahifalari tezroq topiladi, «Диагностика»
  tavsiyasi yopiladi. **Xavf:** Metrika avtorizatsiyalangan sahifalarni ham ko'radi (profil `/u/`, test-sessiyalar,
  natija sahifalari, admin `/jk-panel/`, Telegram-miniapp URL'lari, `?`-parametrli sessiya URL'lari). Robot «qidiruvga
  tushishi mumkin» deb hisoblagan URL'lar faqat `noindex`/robots/auth bilan to'silgan bo'lsa xavfsiz. Yoqishdan oldin:
  (1) robots.txt'da yopiq prefikslar ro'yxatini tekshirish; (2) yopiq sahifalar 200+`noindex` emas, **302/403** bilan
  auth'ga yuborilishini tekshirish; (3) «Примеры страниц» ro'yxati kelganda ko'rib chiqib, keyin yoqish.
- **edustats.uz** — deyarli hamma sahifa ochiq va statistik → xavf past, foyda bor (10 716 qo'shilgan / 9 272
  qidiruvda farqi). Yoqish tavsiya etiladi (avariya bannerlari ketgach).
- **jaysonkhan.com** — 75 sahifa; ta'siri kichik, lekin zararsiz; xohlasak yoqamiz.
- Alternativ (barcha saytlar): **IndexNow** allaqachon ishlaydi (memoriya) — yangi URL'larni biz o'zimiz yuboramiz;
  «Обход по счётчикам» esa biz unutgan/dinamik URL'larni ham topadi — aynan shu «kashfiyot» xususiyati xavf manbai.

## 6. Tekshirilmagan

- Metrika orqali topilgan URL'lar qanchalik tez obxod qilinadi (Spravka: «быстрее», raqam yo'q).
- Robot `Disallow` bilan yopiq URL'ni Metrika signalidan keyin ham so'raydimi (Spravka: taqiq bo'lsa qidiruvga
  tushmaydi — obxod so'rovi haqida aniq emas).
- Bizning hisoblagichlar hozir bog'langanmi («Настройки → Привязка к Яндекс Метрике» jonli ochilmadi).

## Sources
- https://yandex.ru/support/webmaster/ru/indexing-options/link-metrica — bog'lash, statuslar, «Обход по счетчикам», o'chirish
- https://yandex.ru/support/metrica/ru/general/link-webmaster — Metrika tomonidagi qadamlar, huquqlar, subdomen/zerkalo
- https://yandex.ru/support/webmaster/ru/service/about — 2018-12-12 yozuvi
- https://webmaster.yandex.ru/blog/webmater-update — 2026-10-29: bog'lash tiklandi
- https://yandex.ru/support/webmaster/ru/service/notifications — «Запросы от Метрики», «обход по счётчикам не включён» mavzulari
- Jonli UI 2026-11-08: `/sites/`, `/site/https:uzexam.uz:443/optimization/checklist/`, `/optimization/quality/`

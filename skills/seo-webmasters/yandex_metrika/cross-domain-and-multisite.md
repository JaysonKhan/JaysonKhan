# Bir nechta domen/subdomen: «Учёт доменов», kross-domen o'tishlar, guruh-hisobot, ClientID/UserID

> Holat: 2026-11-08. Manba: creating-counter («Сбор статистики по разным доменам и поддоменам»), counter-general, report-tag, tag-counter, cookie-usage, clientid-userid, set-user-id, get-client-id, sources-qanda, quick-start.
> Bizning savol: uzexam.uz ⇄ edustats.uz ⇄ jaysonkhan.com o'tishlarini qanday ko'rish; uzexam B2B tenant-subdomenlari.

## 1. Rasmiy ikki yo'l

Manba: https://yandex.ru/support/metrica/ru/general/creating-counter.md#one

| Yo'l | Nima beradi | Cheklov |
|---|---|---|
| **Bitta hisoblagich hamma manzilga** (`Адрес сайта` + `Дополнительные адреса`, kod hamma saytda) | Umumiy statistika; saytlararo **составные цели**; Вебвизор/kartalar umumiy | Saytlar orasidagi o'tish **bitta tashrif ichida** va «Внутренние переходы» bo'ladi — ya'ni «edustats'dan uzexam'ga qancha keldi» manba-hisobotida **ko'rinmaydi** |
| **Har saytga alohida hisoblagich** + **Отчёт по группе счётчиков** (metka orqali) | Har sayt o'z manbalari, maqsadlari; guruh-hisobotda umumiy ko'rsatkichlar | Guruh-hisobotda maqsadlar, Вебвизор, kartalar YO'Q; faqat egasi/vakil ko'radi; bir kunda hamma saytga kirgan tashrifchi **bir marta** sanaladi; faqat o'z metkalar (tizimli emas) |

Rasmiy maslahat: ikkalasini birga ishlatish mumkin (ikkita hisoblagich bir sahifada — https://yandex.ru/support/metrica/ru/code/install-several-counters.md).

**Bizning qaror:** 3 sayt = 3 alohida hisoblagich (hozirgidek). Saytlararo oqim — **UTM + «Сайты» hisoboti** ([utm-and-labels.md](utm-and-labels.md) §3). Umumiy ko'rinish kerak bo'lsa — metka `jaysonkhan-sites` → «Статистика по метке» (https://yandex.ru/support/metrica/ru/reports/report-tag.md · https://yandex.ru/support/metrica/ru/general/tag-counter.md; metka ≤ 100 hisoblagich).

## 2. «Дополнительные адреса» semantikasi (muhim nozikliklar)

Manba: https://yandex.ru/support/metrica/ru/general/counter-general.md

- Ro'yxatdagi manzillar orasidagi o'tish = **ichki**. Shuning uchun **boshqa saytimizni bu ro'yxatga qo'shmang** (aks holda u referer sifatida yo'qoladi).
- Subdomenlar (`*.uzexam.uz` tenantlar, `m.`, `api.`): hisoblagich ular uchun ham ishlaydi; «Принимать данные только с указанных адресов» yoqiq bo'lsa **«Включая поддомены»** majburiy, aks holda tenant trafigi jimgina tashlanadi.
- Informer boshqa domenda ko'rinishi uchun domen ro'yxatda bo'lishi kerak.
- Ro'yxatda yo'q domen → tashriflar baribir yig'iladi (opsiya o'chiq bo'lsa), «Популярное»da kulrang; robots.md bo'yicha robot deb belgilanish ehtimoli.
- Domen → subdomenga o'tishda manba yo'qolmasligi — Metrika blogi «Как не терять источник трафика при переходе с домена на поддомен» (https://yandex.ru/blog/metrika-club/kak-ne-teryat-istochnik-trafika-pri-perekhode-s-osnovnogo-domena-na-poddomen; rasmiy blog, mazmuni bu bazaga ko'chirilmadi).

## 3. Identifikatorlar: ClientID, `_ym_uid`, UserID

Manba: https://yandex.ru/support/metrica/ru/general/clientid-userid.md · https://yandex.ru/support/metrica/ru/general/cookie-usage.md · https://yandex.ru/support/metrica/ru/objects/set-user-id.md · https://yandex.ru/support/metrica/ru/objects/get-client-id.md

- **ClientID** — brauzerga avtomatik, anonim; cookie/localStorage `_ym_uid` (1 yil) **yuqori darajali domenga** (`.uzexam.uz`) qo'yiladi → **subdomenlar bitta ClientID**ni bo'lishadi, lekin `edustats.uz` ↔ `uzexam.uz` — **har xil ClientID** (cookie domenlari har xil).
  Metrika'da GA'dagi `_gl`-linker kabi rasmiy **kross-domen linker yo'q** (hujjatlarda topilmadi — Tekshirilmagan). Kross-devays/kross-sayt bog'lash Metrika ichida Крипта (atributsiya) orqali, bizga ochiq emas.
- **UserID** — bizning identifikator: `ym(ID,'setUserID','<id>')` yoki `userParams({UserID:...})`; faqat shu tashrifdagi ClientID bilan bog'lanadi; **shaxsiy ma'lumot bo'lmasin** (telefon/email emas — ichki raqam/hash).
  Bitta foydalanuvchi ikki saytimizda bir xil UserID bilan kirsa — hisobotlarda (Параметры посетителей, `visits_by_client_user_id` preset) va Logs API'da bog'lash mumkin.
- `getClientID` — ClientID'ni olib o'z bazamizga/Telegram-botga uzatish (offline-konversiya uchun) — [goals-and-conversions.md](goals-and-conversions.md) §5.
- Guruh-hisobotda «bir kunda hamma saytga kirgan tashrifchi bir marta» — Metrika ichki identifikator bilan (bizga ochiq emas).

## 4. Hisoblagichni ko'chirish / egalik

Manba: https://yandex.ru/support/metrica/ru/general/access.md#move

- Boshqa akkauntga: Настройка → Счётчик → «Перенести на другой аккаунт»; akkauntga kirish yo'qolgan bo'lsa — Вебмастерda huquq tasdiqlab, maxsus forma (hisoblagich faqat shu saytni yig'sa).
- Vakillik (представительский доступ) — bir nechta akkauntdan teng boshqaruv; 2025-12-17 dan pasport-tashkilot akkaunti vakil bo'la oladi.

## 5. Bizning tekshiruv

- uzexam hisoblagichida `mirrors2` = `www.uzexam.uz` + tenant-subdomenlar (yoki opsiya o'chiq + «Включая поддомены»); edustats/jaysonkhan ro'yxatida **boshqa saytlar yo'q**.
- «Сайты» hisobotida `edustats.uz` / `uzexam.uz` / `jaysonkhan.com` referer-qatorlari bor-yo'qligi — bo'lmasa saytlararo ssilkalarda UTM/`referrer-policy` ni tekshiring (Django `SECURE_REFERRER_POLICY` = `same-origin` bo'lsa referer ketmaydi! `strict-origin-when-cross-origin` kamida domen beradi).
- `ym:s:isNewUser` + `cross_device_first` bilan «edustats'dan birinchi kelganlar» kohortasi — Logs API.

## 6. Tekshirilmagan

- Rasmiy kross-domen linker yo'qligi (hujjat topilmadi; «yo'q» deb qat'iy aytib bo'lmaydi).
- Guruh-hisobotda atributsiya va segmentlar qanday birlashadi (sahifa «основные возможности» deydi, tafsilot yo'q).

## Sources
- https://yandex.ru/support/metrica/ru/general/creating-counter.md#one
- https://yandex.ru/support/metrica/ru/code/install-several-counters.md
- https://yandex.ru/support/metrica/ru/reports/report-tag.md
- https://yandex.ru/support/metrica/ru/general/tag-counter.md
- https://yandex.ru/support/metrica/ru/general/counter-general.md
- https://yandex.ru/blog/metrika-club/kak-ne-teryat-istochnik-trafika-pri-perekhode-s-osnovnogo-domena-na-poddomen
- https://yandex.ru/support/metrica/ru/general/clientid-userid.md
- https://yandex.ru/support/metrica/ru/general/cookie-usage.md
- https://yandex.ru/support/metrica/ru/objects/set-user-id.md
- https://yandex.ru/support/metrica/ru/objects/get-client-id.md
- https://yandex.ru/support/metrica/ru/general/access.md#move
- (sarlavha-izohdagi qisqa yo'llar — `yandex.ru/support/metrica/ru/` yoki `yandex.ru/dev/metrika/ru/` ostida)

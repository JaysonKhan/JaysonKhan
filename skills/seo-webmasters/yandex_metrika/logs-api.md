# Logs API: xom tashrif/hit eksporti (first-touch atributsiya, o'z DB bilan birlashtirish)

> Holat: 2026-11-08. Manba: https://yandex.ru/dev/metrika/ru/logs/index.md · logs/param.md · logs/fields/visits.md · logs/fields/hits.md · logs/practice/quick-start.md · intro/quotas.md · intro/changelog.md · support: uploading-data/logs-api, pro/logs-api-migration, uploading-data/cloud, general/robots.

## 1. Nima beradi va cheklovlar

- Agregatsiyasiz ikki jadval: **визиты** (`ym:s:*`) va **хиты/события** (`ym:pv:*`). Maqsad: o'z atributsiya modeli, sквозная аналитика, interfeysda yo'q hisobotlar.
- **Joriy kun yo'q** (to'liq emas) — kecha va oldingisi. Tashrif ma'lumoti yangilanib boradi: 99 % tashrif boshlanganidan **3 kun** ichida yopiladi → T−3 kunni qayta yuklab ustiga yozish kerak.
- Limitlar: bitta so'rov ≤ **1 yil**; `fields` ≤ **3 000 belgi**; hisoblagich uchun saqlanayotgan+so'ralayotgan loglar ≤ **10 GB** (Metrika Pro bilan oshiriladi — «подключите Метрику Про»; raqam sahifada yo'q, Tekshirilmagan); tayyor fayllarni `clean` bilan o'chirib turing (qolgan joy = `getLogRequests` dagi `size` yig'indisi).
- Kvota: **10 so'rov/s** bir IP'dan (Logs API uchun alohida), 5 000/kun/`user_login` umumiy ([filters-robots-and-data-gaps.md](filters-robots-and-data-gaps.md) §4).
- Interfeys bilan farq normal: interfeysda qo'shimcha qayta ishlash; ba'zi maydonlar koeffitsientli (IEEE 754): `ym:s:goalsPrice` ×1000, `ym:s:productsPrice`/`purchaseTax`… ×1 000 000, `purchaseRevenue` ×1.
- Robotlar: Logs API'da xulq-robotlar **bor**; ularsiz xom ma'lumot kerak bo'lsa rasmiy yo'l — hisoblagichda «Фильтровать роботов по поведению» (qaytarib bo'lmaydi). Biz yoqmaymiz; robot ulushini Reporting API'dan olamiz. `ym:s:isRobotPro` — faqat Pro (2025-06-24).
- Kirish-filtri bilan berilgan foydalanuvchiga Logs API **yopiq**.

## 2. Ish tartibi (endpointlar)

Manba: https://yandex.ru/dev/metrika/ru/logs/practice/quick-start.md

1. `GET /management/v1/counter/{id}/logrequests/evaluate?date1&date2&fields&source=visits|hits` — yuklab bo'ladimi (ixtiyoriy).
2. `POST /management/v1/counter/{id}/logrequests?date1=…&date2=…&fields=…&source=visits` → `request_id` (status `created`, navbat).
3. `GET /management/v1/counter/{id}/logrequest/{request_id}` → `processed` + `parts[]`.
4. `GET /management/v1/counter/{id}/logrequest/{request_id}/part/{n}/download` — TSV (UTF-8).
5. `POST /management/v1/counter/{id}/logrequest/{request_id}/clean` — joy bo'shatish.
Xost `api-metrika.yandex.net`, sarlavha `Authorization: OAuth <token>` (scope `metrika:read` yetarli). Yuklama vaqtga bog'liq — bo'lmasa keyinroq/tunda.

## 3. Atributsiya parametri (2026 o'zgarishi)

Manba: https://yandex.ru/dev/metrika/ru/logs/param.md

- Maydon shabloni `ym:s:<attribution>TrafficSource`; qiymatlar: `last`, `cross_device_first`, `cross_device_last_significant`, `automatic`.
- **2026-06-25 dan** eski `first` / `lastsign` / `lastDirectClick…` so'ralsa yaqin analog qaytadi (first→cross_device_first, lastsign→cross_device_last_significant, Direct→automatic). Skriptlardagi `ym:s:lastsignTrafficSource` kabi nomlarni yangilang.
- ⚠️ Aniq birikma yozilishi (`ym:s:lastTrafficSource` — ma'lum; `cross_device_first` uchun `ym:s:cross_device_firstTrafficSource`mi) — sahifada misol yo'q; **test so'rov bilan tekshiring** (Tekshirilmagan).

## 4. Bizga kerak maydonlar — визиты (`source=visits`)

Manba: https://yandex.ru/dev/metrika/ru/logs/fields/visits.md

| Guruh | Maydonlar |
|---|---|
| Kalitlar/vaqt | `ym:s:visitID` (yil ichida unikal), `ym:s:counterID`, `ym:s:date`, `ym:s:dateTime` (hisoblagich poyasi), `ym:s:dateTimeUTC` (**UTC+3** deb yozilgan!), `ym:s:watchIDs` (≤ 500 hit) |
| Foydalanuvchi | `ym:s:clientID` (first-party), `ym:s:counterUserIDHash` (interfeysdagi unikal tashrifchi), `ym:s:isNewUser` |
| Sahifalar/xulq | `ym:s:startURL`, `ym:s:endURL`, `ym:s:pageViews`, `ym:s:visitDuration`, `ym:s:bounce` |
| Manba (atributsiyali) | `ym:s:<a>TrafficSource`, `<a>AdvEngine`, `<a>ReferalSource`, `<a>SearchEngineRoot`, `<a>SearchEngine`, `<a>SocialNetwork(Profile)`, `<a>Messenger`, `<a>RecommendationSystem`, `ym:s:referer` (xom), `<a>UTMSource/Medium/Campaign/Content/Term`, `ym:s:from`, `<a>openstat*`, `<a>HasGCLID/GCLID`, `<a>HasSBCLID/SBCLID`, Direct-maydonlar (`<a>DirectClickOrder`…) |
| Geo/qurilma | `ym:s:regionCountry` (ISO), `ym:s:regionCity` (EN), `regionCountryID/CityID`, `ym:s:ipAddress`, `deviceCategory` (1 desktop, 2 phone, 3 tablet, 4 TV), `operatingSystem(Root)`, `browser`, `browserLanguage`, `clientTimeZone` (min), `mobilePhone(Model)`, ekran maydonlari |
| Maqsadlar | `ym:s:goalsID[]`, `goalsSerialNumber[]`, `goalsDateTime[]` (UTC+3), `goalsPrice[]` (×1000), `goalsOrder[]`, `goalsCurrency[]` |
| Parametrlar | `ym:s:parsedParamsKey1…10[]` |
| E-com/звонки | `purchase*`, `product*`/`purchasedProduct*` (2025-10-15 nomlari; `eventsProduct`/`products` eskirgan), `impressions*`, `promotion*`, `offlineCall*` |

Hitlar (`source=hits`, https://yandex.ru/dev/metrika/ru/logs/fields/hits.md): `ym:pv:watchID`, `dateTime`, `URL`, `referer`, `title`, `clientID`, `goalsID` (offline-konversiyalar ham, 2025-08-12 dan), `params`, `ecommerce`, `pageViewID`, `isPageView`, `link/download/notBounce/artificial`, **`VisitID`** (2025-12-02 — hitni tashrifga bog'lash).

## 5. First-touch eksport retsepti (haftalik cron)

- `source=visits`, `date1=date2-7…T−1`, fields: `visitID, dateTime, clientID, counterUserIDHash, isNewUser, startURL, referer, lastTrafficSource, lastReferalSource, lastSearchEngineRoot, lastUTMSource, lastUTMMedium, lastUTMCampaign, <cross_device_first-analoglari>, regionCountry, regionCity, deviceCategory, goalsID, goalsDateTime` (3 000 belgi ichida).
- ClickHouse/Postgres'ga `visitID` bo'yicha upsert; T−3 oynasini qayta yuklash; `clean` har safar.
- AI-trafik: `referer`/`lastReferalSource` regexp (`chatgpt|perplexity|gemini|copilot|claude|deepseek`) — [ai-assistant-traffic.md](ai-assistant-traffic.md).
- O'z DB bilan birlashtirish: saytda `getClientID` → user yozuviga (ichki, PII emas) → `clientID` orqali Premium/Click to'lovlari kohortasi.

## 6. Data Streaming (Metrika Pro) — biz uchun emas, lekin bilish kerak

Manba: https://yandex.ru/support/metrica/ru/uploading-data/cloud.md · https://yandex.ru/support/metrica/ru/pro/logs-api-migration.md · https://yandex.ru/support/metrica/ru/pro/price.md

- Pro paketi (≥ 300–350 000 ₽/oy) — real vaqtda (≤ 15 min) Yandex Cloud ClickHouse'ga oqim + arxiv (≥ 7 kundan eski) yuklash; Logs API'dan formati **mos emas** (maydon nomlari boshqa, tashrif versiyalari qatorlar bo'lib keladi, atributsiya massivlar `TrafficSource.Model` 1/5/6/11 + `TrafficSource.ID` kodlari).
- Rasmiy ko'chirish sahifasi (2026) — Logs API'ni almashtirish emas, Pro-mijozlar uchun; Logs API bepul qoladi. 2025-12-22: Pro kabinetda «Объём логов Logs API» ustuni.

## 7. Tekshirilmagan

- `ym:s:dateTimeUTC` «UTC+3» deb yozilgan — nomiga zid; Toshkent (UTC+5) uchun `ym:s:dateTime` (hisoblagich poyasi) ishlatish xavfsizroq; amalda tekshiring.
- Logs API so'rovining maksimal kutish vaqti/`expired` holati hujjatda yo'q.

## Sources
- https://yandex.ru/dev/metrika/ru/logs/index.md
- https://yandex.ru/dev/metrika/ru/logs/practice/quick-start.md
- https://yandex.ru/dev/metrika/ru/logs/param.md
- https://yandex.ru/dev/metrika/ru/logs/fields/visits.md
- https://yandex.ru/dev/metrika/ru/logs/fields/hits.md
- https://yandex.ru/support/metrica/ru/uploading-data/cloud.md
- https://yandex.ru/support/metrica/ru/pro/logs-api-migration.md
- https://yandex.ru/support/metrica/ru/pro/price.md
- (sarlavha-izohdagi qisqa yo'llar — `yandex.ru/support/metrica/ru/` yoki `yandex.ru/dev/metrika/ru/` ostida)

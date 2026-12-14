# Reporting API (API отчётов): OAuth, metrikalar/guruhlashlar, segmentlar, kvotalar

> Holat: 2026-11-08. Manba: https://yandex.ru/dev/metrika/ru/stat/index.md · stat/openapi/data_1.md · stat/segmentation.md · stat/param.md · stat/presets/preset_sources.md · stat/attributes/visits/source/source.md · intro/authorization.md · intro/quick-start.md · intro/quotas.md · intro/errors.md · intro/changelog.md; support: uploading-data/api-reports.

## 1. Token (OAuth)

Manba: https://yandex.ru/dev/metrika/ru/intro/authorization.md · https://yandex.ru/dev/metrika/ru/intro/quick-start.md

1. https://oauth.yandex.ru/?dialog=create-client-entry → «Для доступа к API или отладки» → nom, email, доступы: `metrika:read` (statistika, hisoblagich parametrlari, ro'yxat), `metrika:write` (yaratish/o'zgartirish, har qanday yuklash), ixtiyoriy `metrika:expenses`, `metrika:user_params`, `metrika:offline_data` (write bo'lsa kerak emas); tashkilot-login bo'lsa `passport:business`.
2. `https://oauth.yandex.ru/authorize?response_type=token&client_id=<ClientID>` → tokenni ko'chiring. Token **so'rov paytida kirilgan akkauntniki** (ilova egasiniki emas); parol o'zgarsa yoki muddati tugasa — qayta chiqaring (aniq muddat sahifada yo'q).
3. Har so'rovda `Authorization: OAuth <token>`, xost `api-metrika.yandex.net`. 401 — sarlavha yo'q/noto'g'ri; 403 — scope yo'q, boshqa akkaunt/ilova tokeni, hisoblagichga kirish yo'q (kerak: egasi, gostevoy просмотр/редактирование).
- Bizda: bitta «uzexam-seo-bot» ilovasi, token serverda `.env`da (`YM_OAUTH_TOKEN`), 3 hisoblagich uchun bitta akkaunt yoki gostevoy доступ.

## 2. Endpointlar va parametrlar

Manba: https://yandex.ru/dev/metrika/ru/stat/index.md · https://yandex.ru/dev/metrika/ru/stat/openapi/data_1.md

| Endpoint | Shakl |
|---|---|
| `GET /stat/v1/data` (`.csv` qo'shish mumkin) | jadval |
| `/stat/v1/data/drilldown` | daraxtning bitta shoxi |
| `/stat/v1/data/bytime` | vaqt bo'yicha (grafik) |
| `/stat/v1/data/comparison`, `/comparison/drilldown` | segmentlarni solishtirish |

Parametrlar (`data_1`): `ids` (vergul bilan bir nechta hisoblagich), `metrics` (majburiy), `dimensions`, `filters`, `date1`/`date2` (`YYYY-MM-DD`, `today`, `yesterday`, `NdaysAgo`), `preset`, `sort` (`-ym:s:visits`), `limit`/`offset`, `accuracy` (`full`, `low`…, yoki ulush) va `proposed_accuracy=true` (kichik jadvalda API accuracy'ni tavsiya qilinganicha oshiradi), `lang` (`ru`/`en` — filtr qiymatlari tiliga ta'sir qiladi), `timezone`, `include_undefined` («Не определено» qatorini qo'shish), `attribution`/`goal_id`/`currency`/`group` (parametrizatsiya, §3).
- Prefikslar: `ym:s:` (визиты) va `ym:pv:` (хиты) — bitta so'rovda aralashtirib bo'lmaydi (faqat `filters`da boshqa prefiks mumkin). UTF-8; JSON default, CSV `.csv`.
- Maxfiylik: sots-dem ko'rsatkichlar ≤ 10 tashrifchi bo'lsa yashiriladi, javobda `contains_sensitive_data: true`.
- Semplirovanie API'da ham (> 500k tashrif); `accuracy=full` so'rang, lekin og'ir so'rov `timeout (504)` / `too_much_rows (400)` berishi mumkin — davrni bo'ling.

## 3. Parametrizatsiya (atributsiya!)

Manba: https://yandex.ru/dev/metrika/ru/stat/param.md

- `<attribution>`: `last` (default), `cross_device_first`, `cross_device_last_significant`, `automatic`. **2026-06-25 dan** eski `first/lastsign/…` → analoglar ([traffic-sources-reports.md](traffic-sources-reports.md) §5). Yozilishi: ifodada to'g'ridan-to'g'ri (`ym:s:lastTrafficSource`) yoki `&dimensions=ym:s:<attribution>TrafficSource&attribution=cross_device_first`.
- `<goal_id>`: `ym:s:goal<goal_id>visits`, `ym:s:goal12345conversionRate` yoki `&goal_id=12345`.
- `<group>`: `day|week|month|quarter|year` (`ym:s:datePeriod<group>`); `<currency>`: `RUB|USD|EUR|YND` (UZS yo'q — daromadni so'mda ko'rsatish uchun hisoblagich valyutasi; API ro'yxati tor — Tekshirilmagan).

## 4. Segmentlar (`filters`)

Manba: https://yandex.ru/dev/metrika/ru/stat/segmentation.md

- `attribute operator 'value'`; operatorlar guruhlash turiga qarab: `==`, `!=`, `=@` (подстрока), `!@`, `=~` (regexp), `!~`, `=*` (wildcard `*`), `=.`/`!.` (ro'yxat, ≤ 100 qiymat), `<`, `>`… (`ReferalSource`, `AdvEngine` — hammasi; `TrafficSource`, `Messenger` — faqat `==`/`!=`/`=.`/`!.`).
- Mantiq: `AND`, `OR`, `NOT`, qavslar; guruhlash- va metrika-filtrlar faqat yuqori darajada `AND` bilan. Limitlar: ≤ 10 unikal guruhlash+metrika, ≤ 20 filtr, satr ≤ 10 000 belgi.
- Множества: `EXISTS(...)`, `ALL(...)`, `NONE(...)` — parametrlar/просмотрлар bo'yicha: `filters=EXISTS(ym:pv:URL=@'/ielts/')`.
- Robotsiz: `filters=ym:s:isRobot=='No'`.
- Qiymatlar `lang`ga bog'liq: `ym:s:trafficSourceName=='Переходы из поисковых систем'` (ru) — barqarorroq: id-guruhlash `ym:s:lastTrafficSource=='organic'`.

## 5. Bizga kerak guruhlash/metrika va presetlar

Manba: https://yandex.ru/dev/metrika/ru/stat/presets/preset_sources.md · https://yandex.ru/dev/metrika/ru/stat/attributes/visits/source/source.md

- Manbalar: `ym:s:<a>TrafficSource` (+`…Name`), `ym:s:<a>SourceEngine` (2-daraja: `organic.google`…), `ym:s:<a>AdvEngine`, `ym:s:<a>ReferalSource` (sayt), `ym:s:<a>SearchEngineRoot`, `ym:s:<a>SearchPhrase`, `ym:s:<a>SocialNetwork`, `ym:s:<a>Messenger`, `ym:s:<a>RecommendationSystem`, `ym:s:<a>UTMSource/Medium/Campaign/Content/Term`, `ym:s:<a>From`, `ym:s:<a>HasGCLID`, `ym:s:externalRefererPathLevel1Hash…5`, `ym:s:externalRefererHash`.
- Metrikalar: `ym:s:visits`, `ym:s:users`, `ym:s:pageviews`, `ym:s:bounceRate`, `ym:s:pageDepth`, `ym:s:avgVisitDurationSeconds`, `ym:s:percentNewVisitors`, `ym:s:goal<id>reaches|visits|conversionRate|users`, `ym:s:favoriteGoalsReaches`, `ym:s:favoriteGoalsUserConversionRate`, `ym:s:sumParams(...)`.
- Presetlar: `sources_summary`, `sources_sites`, `search_engines`, `sources_search_phrases`, `sources_social`, `sources_messenger`, `sources_recommend`, `tags_u_t_m`, `tags_openstat`, `tags_from`, `tags_gclid`, `adv_engine`, `visits_by_client_user_id`, `visits_by_user_param`.
- Kodli qiymatlarni rus nomiga o'girish: https://yandex.ru/dev/metrika/ru/stat/localize.md; to'liq ro'yxat: https://yandex.ru/dev/metrika/ru/stat/attrandmetr/dim_all.md (bu bazaga ko'chirilmagan — katta).

## 6. Namuna so'rovlar (haftalik hisobot)

```
# Manbalar sводкаси, hafta, ikki atributsiya bilan solishtirish uchun ikki so'rov
GET /stat/v1/data?ids=<uzexam>&date1=7daysAgo&date2=yesterday
  &dimensions=ym:s:lastTrafficSource,ym:s:lastSourceEngine
  &metrics=ym:s:visits,ym:s:users,ym:s:bounceRate,ym:s:favoriteGoalsUserConversionRate
  &filters=ym:s:isRobot=='No'&accuracy=full&limit=200&lang=ru

# Saytlararo oqim: edustats → uzexam
GET /stat/v1/data?ids=<uzexam>&date1=30daysAgo&date2=yesterday
  &dimensions=ym:s:lastUTMCampaign,ym:s:startURL&metrics=ym:s:visits,ym:s:goal<ID>conversionRate
  &filters=(ym:s:lastReferalSource=@'edustats.uz' OR ym:s:lastUTMSource=='edustats.uz')

# Qidiruv tizimlari ulushi (Yandex/Google/Bing) vaqt bo'yicha
GET /stat/v1/data/bytime?ids=<id>&date1=90daysAgo&date2=yesterday&group=week
  &dimensions=ym:s:lastSearchEngineRoot&metrics=ym:s:visits&filters=ym:s:lastTrafficSource=='organic'
```
- 3 hisoblagichni `ids=a,b,c` bilan birga so'rash mumkin (natija yig'indi; kesim kerak bo'lsa alohida).

## 7. Kvotalar va xatolar

Manba: https://yandex.ru/dev/metrika/ru/intro/quotas.md · https://yandex.ru/dev/metrika/ru/intro/errors.md · https://yandex.ru/dev/metrika/ru/intro/changelog.md

- 5 000 so'rov/kun/`user_login` (va /hisoblagich), 3 parallel, 30/s/IP, **200 / 5 min `/stat/v1/data/`** (2025-12-17 dan), interfeys 400 / 5 min. 429 + `quota_*` turi; `backend_error` 503 → keyinroq; `filter_limits`/`query_error`/`too_much_rows` — so'rovni soddalashtiring; `timeout` 504.
- E-mail obuna «Изменения в API Метрики» (Настройка аккаунта → Уведомления) — API o'zgarishlari haqida rasmiy xabar ([privacy-retention-and-data.md](privacy-retention-and-data.md) §6).
- Yangiliklar: 2025-02-24 «Загрузки файлов» metrikalari; 2024-07-24 hodisa-parametr guruhlashlari (`event_params` preset); 2024-10-02 `analyst`/`analyst_access_filter` rollar + access-filter API; 2024-10-11 Measurement Protocol.

## 8. Tekshirilmagan

- `date1/date2` default qiymatlari (`6daysAgo`/`today` deb taxmin — sahifadan tasdiqlanmadi); `limit` maksimal qiymati.
- `currency` parametrida UZS yo'qligi — ro'yxat `RUB, USD, EUR, YND`; so'mdagi daromad qanday qaytadi — test kerak.

## Sources
- https://yandex.ru/dev/metrika/ru/stat/index.md
- https://yandex.ru/dev/metrika/ru/intro/authorization.md
- https://yandex.ru/dev/metrika/ru/intro/quick-start.md
- https://oauth.yandex.ru/?dialog=create-client-entry
- https://oauth.yandex.ru/authorize?response_type=token&client_id=
- https://yandex.ru/dev/metrika/ru/stat/openapi/data_1.md
- https://yandex.ru/dev/metrika/ru/stat/param.md
- https://yandex.ru/dev/metrika/ru/stat/segmentation.md
- https://yandex.ru/dev/metrika/ru/stat/presets/preset_sources.md
- https://yandex.ru/dev/metrika/ru/stat/attributes/visits/source/source.md
- https://yandex.ru/dev/metrika/ru/stat/localize.md
- https://yandex.ru/dev/metrika/ru/stat/attrandmetr/dim_all.md
- https://yandex.ru/dev/metrika/ru/intro/quotas.md
- https://yandex.ru/dev/metrika/ru/intro/errors.md
- https://yandex.ru/dev/metrika/ru/intro/changelog.md
- (sarlavha-izohdagi qisqa yo'llar — `yandex.ru/support/metrica/ru/` yoki `yandex.ru/dev/metrika/ru/` ostida)

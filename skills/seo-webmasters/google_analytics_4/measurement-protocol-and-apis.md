# Measurement Protocol, Data Manager API, Admin API, Data API

> Holat: 2026-11-08. Manbalar: https://developers.google.com/analytics/devguides/collection/protocol/ga4 (MP umumiy),
> .../protocol/ga4/sending-events (yuborish), .../protocol/ga4/reference (referens), .../protocol/ga4/validating-events,
> https://developers.google.com/data-manager/api/devguides/events/analytics/measurement-protocol/upgrade,
> https://developers.google.com/data-manager/api/devguides/events/analytics/recommended-custom-events,
> https://developers.google.com/analytics/devguides/config/admin/v1 (+ /changelog),
> https://developers.google.com/analytics/devguides/reporting/data/v1/changelog, .../data/v1/api-schema,
> https://developers.google.com/tag-platform/gtagjs/reference. O'z so'zimiz bilan.

## 1. Measurement Protocol (MP) — server→GA4 eventlar

- Maqsad: gtag/GTM/Firebase yig'ishini **to'ldirish** (offline/server hodisalar), o'rnini bosish emas: faqat MP bilan
  yuborilsa hisobotlar qisman bo'ladi; event yaratish/qayta nomlash qoidalari MP eventlariga ishlamaydi.
- Endpoint: `POST https://www.google-analytics.com/mp/collect?measurement_id=G-XXXX&api_secret=...`
  (`Content-Type: application/json`; EU uchun `region1.google-analytics.com`). Sinov: `/debug/mp/collect` →
  `validationMessages[]` (`fieldPath`, `description`, `validationCode`: VALUE_INVALID, VALUE_REQUIRED, NAME_INVALID,
  NAME_RESERVED, VALUE_OUT_OF_BOUNDS, EXCEEDED_MAX_ENTITIES, NAME_DUPLICATED). **Prod endpoint xato qaytarmaydi**
  (2xx = qabul qilindi); `validation_behavior: ENFORCE_RECOMMENDATIONS` dev'da, prod'da default RELAXED.
- API secret: Admin → Data streams → web stream → **Measurement Protocol API secrets** → Create; faqat serverda saqlanadi
  (oshkor bo'lsa property'ga istalgan ma'lumot yuborish mumkin).
- Body: `client_id` (brauzerdagi bilan bir xil: `gtag('get','G-XXXX','client_id', cb)`; `session_id` ham `get` bilan),
  ixtiyoriy `user_id`, `timestamp_micros` (≤**72 soat** orqaga; RELAXED'da eskisi 72 soatga «qisqartiriladi»,
  ENFORCE'da rad), `user_properties`, `consent {ad_user_data, ad_personalization}` (`non_personalized_ads` deprecated),
  `user_data` (SHA-256 email/telefon…), `user_location`/`ip_override`/`device` (sana ko'rsatilmagan), `events[]`.
  Sessiyaga bog'lash: `session_id` + sessiya boshidan ≤24 soat; standart hisobotlarda ko'rinishi uchun
  `engagement_time_msec` ham yuboriladi (gtag tab'i; amaliy qoida).
- Limitlar: 25 event/so'rov, 25 param/event, 25 user property, nomlar ≤40 belgi (harf bilan boshlanadi), qiymat ≤100
  (360: 500), user property nomi ≤24 / qiymati ≤36, body <130 kB, soatiga 100M non-conversion so'rov. Reserved:
  `session_start`, `first_visit`, `user_engagement`, `_`/`firebase_`/`ga_`/`google_`/`gtag.` prefikslari;
  `screen_view`/`in_app_purchase`/`ad_impression` faqat app (web: `page_view`, `purchase`).
- Filtrlar bilan: IP-ichki filtr MP'ni ko'rmaydi (xohlasangiz `traffic_type` paramini o'zingiz qo'shing); hostname
  **Include only** filtri MP eventlariga tegmaydi (What's new 2026-09-21).

## 2. Data Manager API — MP'ning «yangi» muqobili (What's new 2026-05-07)

| | Data Manager API | Measurement Protocol |
|---|---|---|
| Auth | api_secret **kerak emas** («Not required» — upgrade sahifasi); OAuth — boshqa Data Manager hujjatidan (upgrade sahifasida yo'q) | api_secret |
| Ma'lumot modeli | «Unified data model across all Google advertising products» | faqat GA4 |
| Manzil | bitta so'rovda bir nechta destination («multiple destinations in a single request») | bitta stream |
| Xato | «fast-fail model» (upgrade sahifasi); `validateOnly`/`requestStatus.retrieve` — boshqa Data Manager hujjatidan (upgrade sahifasida yo'q) | faqat debug endpoint |
| User data | SHA-256 + shifrlash («Supports encryption») | hash |
| Cheklov | o'sha «faqat to'ldirish» qoidasi; reserved nomlar; event-qoidalar ishlamaydi | — |
- MP deprecation haqida rasmiy bayonot **topilmadi** (ikkala hujjat ham parallel turibdi). Bizdek kichik hajm uchun MP
  yetarli; Data Manager API — Google Ads/Customer Match kerak bo'lganda.

## 3. Admin API (v1beta/v1alpha)

- Resurslar: accounts, properties (+subproperties alpha), data streams + MP secrets, data retention settings
  (`userDataRetention` 2025-01-20), Google signals settings (alpha), key events (`conversionEvents` deprecated),
  custom dimensions/metrics, links (Ads/Firebase/BigQuery/DV360/SA360), access bindings, audiences (alpha), reporting
  data annotations (alpha, 2025-04-16 — **annotatsiyani API bilan qo'yish mumkin**), data access reports.
- 2025–2026 changelog: 2025-08-20 `GetReportingIdentitySettings` + UA-qoldiq metodlar olib tashlandi; 2025-06-12
  subproperty sync; 2026-04-14 `GetUserProvidedDataSettings`; 2026-06-18 `UpdateReportingIdentitySettings`,
  `PropertySummary.can_edit`. Data filter / channel group / Search Console link uchun 2025–26 da yangi metod **yo'q**
  (channel groups 2023-05-31 dan bor). 2026-10-05 User Groups — bu **Marketing Platform Admin API**
  (developers.google.com/marketing-platform/devguides/api/admin/v1), GA Admin API emas.

## 4. Data API

- 2026-04-23 conversion hisoboti (alpha, `ConversionSpec`, `AttributionModel`); 2026-09-14 **`properties.chat`** —
  tabiiy tilda so'rov (alpha, scope `analytics.chatbot.read`) va `dataTruncationReasons`. 2025 da yozuv yo'q.
- Sxema: `sourceGroup` **yo'q** (UI'dagi Source group hali API'da emas); `sourcePlatform` UTM-trafik uchun `Manual` →
  `(not set)` ga o'tadi (sana yo'q); `defaultChannelGroup` ro'yxatida hali «AI Assistant» yozilmagan (eskirgan matn).
  `pageReferrer`, `hostName`, `testDataFilterName`, `manualSource/Medium/CampaignName/Term/AdContent/SourcePlatform`.
- Kvotalar sahifada yo'q; 2024-11-07 dan GA UI'da «Data access and API quota history» hisoboti bor.

## 5. Bizga tegishli

- Nomzodlar: Click to'lovi muvaffaqiyati (webhook server→server) → `purchase` MP orqali (`client_id`ni login
  paytida `gtag('get')` bilan olib userga saqlash kerak; bo'lmasa sessiya/atributsiya bog'lanmaydi); bot-ichidagi muhim
  harakatlar — MP bilan **alohida** `user_id` (Telegram ID emas — PII siyosati; xeshlangan ichki ID).
- Avval `/debug/mp/collect` + `ENFORCE_RECOMMENDATIONS`; prod'da 2xx ga ishonmang — DebugView/Realtime'da ko'ring.
- Annotatsiya avtomatlashtirish: deploy skripti Admin API `reportingDataAnnotations.create` (alpha) bilan reliz
  sanasini qo'yishi mumkin — ochiq taklif.
- Data API `properties.chat` — kelajakda haftalik hisobotni tabiiy tilda olish; hozir alpha.

## Sources
- https://developers.google.com/analytics/devguides/collection/protocol/ga4
- https://developers.google.com/data-manager/api/devguides/events/analytics/measurement-protocol/upgrade
- https://developers.google.com/data-manager/api/devguides/events/analytics/recommended-custom-events
- https://developers.google.com/analytics/devguides/config/admin/v1
- https://developers.google.com/analytics/devguides/reporting/data/v1/changelog
- https://developers.google.com/tag-platform/gtagjs/reference
- https://www.google-analytics.com/mp/collect?measurement_id=G-XXXX&api_secret=

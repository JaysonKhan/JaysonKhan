# Key events (eski «conversions») va atributsiya

> Holat: 2026-11-08. Manbalar: https://support.google.com/analytics/answer/9267568 (key events),
> https://support.google.com/analytics/answer/13128484 (mark as key event),
> https://support.google.com/analytics/answer/12844695 (create/modify events),
> https://support.google.com/analytics/answer/12229528 (limitlar), https://support.google.com/analytics/answer/10597962
> (attribution settings), https://support.google.com/analytics/answer/11080067 (traffic-source scope'lari),
> What's new 2026 https://support.google.com/analytics/answer/9164320 va arxiv /answer/13420269. O'z so'zimiz bilan.

## 1. Atama: 2024-03-27 dan «conversion» → **key event**

- GA4'da muhim harakat = **key event**; «conversion» endi faqat Google Ads o'lchovi/bidding uchun ishlatiladigan
  harakat (arxiv, 2024-03-27). Google Ads conversion'lari GA4 standart hisobotlarida ko'rinmaydi (faqat Advertising).
- Data API'da 2024-05-06 dan `conversions*` metrikalari deprecated → `keyEvents*`; Admin API'da `conversionEvents`
  resursi deprecated → `keyEvents` (`measurement-protocol-and-apis.md`).

## 2. Raqamlar va qoidalar

| Qoida | Qiymat | Manba |
|---|---|---|
| Limit | **30** key event (standard), 50 (360); yaqinlashganda arxivlash mumkin | 12229528, 13128484 |
| Mavjud eventni belgilash | Admin → Data display → **Events** → event qatorida **yulduzcha** (eski matnlarda «Mark as key event» toggle) — Editor+ | 13128484 |
| Yangi event + key event | Admin → Data display → Events → **+ Create event** → nom (maxsus belgisiz) → «Mark as key event» → default qiymat + counting method — Marketer+ | 13128484, 12844695 |
| Retroaktivlik | **yo'q** — tarix qayta hisoblanmaydi; belgilangan paytdan | 13128484 |
| Kechikish | standart hisobotlarda 24 soatgacha; Realtime bir necha daqiqa | 13128484 |
| Bekor qilish | Key events tabida yulduzchani olib tashlash; yig'ilgan ma'lumot key event bo'lib qoladi | 13128484 |
| Default key eventlar | `purchase` (web+app); app: `first_open`, `in_app_purchase`, `app_store_subscription_convert/renew`; Ads personalization + bog'langan Google Ads bo'lsa: `add_to_cart`, `begin_checkout`, `view_item` va h.k. | 13128484 |
| Counting method | yaratishda «once per event / once per session» tanlanadi (keyin qayerdan o'zgarishi — sahifada yo'q, Tekshirilmagan) | 12844695 |
| `value`/`currency` | ikkalasi to'g'ri bo'lmasa event sanaladi, lekin Google Ads'ga ketmaydi | 12844695 |
| 2025-06-12 | Lead generation maqsadi tanlansa qualified/converted lead eventlari o'zi key event bo'ladi (o'chirish mumkin) | arxiv |

## 3. Atributsiya sozlamalari (Admin → Data display → Attribution settings)

- **Reporting attribution model**: data-driven (event-scope o'lchovlar uchun default) yoki paid & organic last click;
  o'zgartirish **tarixga ham** qo'llanadi; faqat **event-scope** (Source/Medium/Campaign/Default channel group)
  o'lchovlarga ta'sir qiladi — Session*/First user* o'lchovlar o'zgarmaydi (ular doim paid&organic last click).
- **Lookback**: acquisition key eventlar (`first_open`, `first_visit`) 30 kun (7 ham bor); qolganlari 90 (30/60 ham).
  Oyna **sessiya atributsiyasiga ham** qo'llanadi → to'g'ridan-to'g'ri (direct) boshlangan sessiya shu oyna ichidagi
  oxirgi kampaniyaga yoziladi («Sessions initiated by direct entrance are attributed to the UTM values for that user»).
  Sessiya o'rtasida yangi UTM kelsa sessiya manbasi o'zgarmaydi (event-scope'da ko'rinadi).
- **Channels that can receive credit**: GA4 hisobotlarida default *Paid and organic*; Google Ads hisobotlarida
  *Google paid channels* (o'zgartirsa bo'ladi).
- 2024-06-10/26: Paid Search atributsiyasi aniqlashtirildi (gclid+UTM → google/cpc).

## 4. 2026 yangiliklari (conversion = Google Ads kontekstidagi atama)

| Sana | Nima | Izoh |
|---|---|---|
| 2026-01-16 | Web conversion management (Beta): har conversion uchun alohida atributsiya sozlamasi; cross-channel hisobot filtrlari | «may not be available to your property» |
| 2026-01-16 | Conversion attribution analysis hisoboti (Beta): Assisted conversions (last click) + Refined funnel (DDA: Early/Mid/Late) | beta, property'ga qarab |
| 2026-05-04 | Data API'da conversion hisoboti (alpha, `ConversionSpec`) | — |
| 2026-08-11 | Conversion window: engaged-view 1–30 kun, click-through 1–90 kun (butun son) | — |
| 2026-09-29 | App conversion'lar hisobotlarda + alohida atributsiya | — |
| 2025-08-06 | 2+ bog'langan Google Ads akkaunt bo'lsa conversion kam hisoblanish xatosi tuzatildi | — |

## 5. Bizga tegishli

- Google Ads yuritmaymiz → conversion'ga oid 2026 beta'lar bizga tegmaydi; Task Assistant'dagi «Link to Google Ads»
  vazifasini skip qiling. Bizga kerak qism — **key events** va **Session key event rate**.
- Har saytda ≤30 limit ichida eng muhim 5–8 ta key event bo'lsin (UzExam: ro'yxatdan o'tish/Telegram ulash, birinchi
  test yakuni, Click to'lovi `purchase`; EduStats: sharh yuborish, bot'ga o'tish; jaysonkhan: kontakt/CTA) —
  aniq nomlar property'da tekshiriladi (`weekly-checklist.md`).
- Trafik sifatini solishtirish: Reports → Acquisition → Traffic acquisition → Session default channel group ×
  **Session key event rate** — AI Assistant vs Organic Search vs Referral (edustats↔uzexam) vs Organic Social (Telegram).
- Key event qo'shish retroaktiv emas → yangi key event qo'shilgan kunni **annotation** qilib qo'ying (2025-03-20 dan
  grafikda annotatsiya bor; 2025-07-01 dan Analyst+ yaratadi).

### 5.1 Haqiqiy holat (2026-11-14, egasi ruxsati bilan sozlandi)

- **uzexam.uz (web)** — property `560685412` (akkaunt «UzExam Products» `404586259`): key event'lar
  `sign_up`, `first_test`, `begin_checkout`, `purchase` (`purchase` — GA4 standart key event'i edi; qolgan 3 tasi
  2026-11-14 da qo'shildi). `paywall_view` ATAYLAB oddiy hodisa (voronka qadami, konversiya emas — key event
  hisobini shishirmasin). Hammasi «standart qiymatsiz» (`Не задавать ценность…`), «bir hodisaga bir marta».
  Kod manbai: `uzexam/backend/apps/analytics/events.py` (server navbatga qo'yadi → `base.html` `gtag("event", …)`).
- **Maxsus parametrlar (event-scoped, 2026-11-14):** `reason` → «Paywall reason», `item` → «Purchase item»,
  `category` → «Test category» (Admin → «Просмотр данных» → «Специальные определения»). Ularsiz parametr
  hisobot/Explore'da ko'rinmaydi; retroaktiv emas (yaratilgan kundan). `method` (sign_up) — GA4'ning tayyor o'lchami.
- **UI yo'li (2026 yangi interfeys):** Admin → «Просмотр данных» → «События» → «Создание события» → nom +
  «Отметить как ключевое событие» + pastda **«Создать с кодом»** (standart tanlov «без кода» — u `page_view`dan
  yasama hodisa yaratadi, bizga kerak emas). Alohida «Key events» sahifasi yo'q — «События» ichidagi tab.
  Hodisa hali kelmagan bo'lsa ham oldindan yaratsa bo'ladi («Поток данных не обнаружен» — normal).
- **edustats / jaysonkhan GA4 — 2026-11-15 da YANGI resurslar** (egasi: «ulanmagan, yangi yaratishing mumkin»). Eski
  `G-8WGMR74MDY` / `G-F9LQBHWGJZ` Chrome'dagi Google-loginning hech bir GA-akkauntida yo'q edi (teg-detektor
  jaysonkhan'da «Portfolio» nomli begona resursni ko'rsatdi). Endi ikkalasi ham «UzExam Products» (`404586259`) ichida:
  - **edustats.uz (web)** — property `564347109`, stream `16343146628`, **`G-4ZE8XPYEFT`**; key event `partner_click`
    (qiymatsiz, har hodisaga bir marta, «Создать с кодом»), event-scoped parametr `placement` → «Partner placement».
  - **jaysonkhan.com (web)** — property `564382191`, stream `16343197316`, **`G-9F7G0KQ0ZH`**.
  Vaqt mintaqasi Toshkent; edustats valyutasi UZS deb tanlangan, lekin key-event oynasi USD ko'rsatdi — tekshirilmagan.
  Saytlarda ID bazadagi `SiteSettings.google_analytics_id` (edustats `/bot/site/settings/`, jaysonkhan admin) — 11-15 da
  almashtirildi, brauzerda ikkala sayt yangi ID bilan `collect` yuborishi ko'rildi. Tarix eski resurslarda qoldi
  (bizga ko'rinmaydi) — hisobotlar 2026-11-15 dan boshlanadi.
- **uzexam `_tma` redaction (2026-11-15, egasi «ha»):** Admin → Поток данных → uzexam.uz → «Удаление данных» →
  «Параметры запросов URL» yoqildi, kalit `_tma` (Telegram initData). Kod tomoni — uzexam inv. 187.

## Sources
- https://support.google.com/analytics/answer/9267568
- https://support.google.com/analytics/answer/13128484
- https://support.google.com/analytics/answer/12844695
- https://support.google.com/analytics/answer/12229528
- https://support.google.com/analytics/answer/10597962
- https://support.google.com/analytics/answer/11080067
- https://support.google.com/analytics/answer/9164320

# GA4 ↔ Firebase: 7 Flutter ilova, ilova→web UTM, Play Install Referrer, FCM push, `user_id` izchilligi

> Holat: 2026-11-08. Manbalar: https://support.google.com/analytics/answer/10311900 (app key events / install attribution),
> https://support.google.com/analytics/answer/9756891 (Mobile Push Notifications kanali: `source firebase` yoki medium `*push*`),
> https://support.google.com/analytics/answer/10917952 (UTM); bizning kod — `mobiles/` (7 app, Firebase), uzexam
> `mobile_api/family_apps.py` (Play install referrer `utm_source=uzexam_<app>&utm_medium=app`). Konspekt; jonli GA4/Firebase
> konsoli tekshirilmadi (property-tuzilma quyida — tekshirish kerak, Tekshirilmagan).

## 1. Property-tuzilma (tekshiriladigan savol)
- Firebase-loyihadagi har ilova (ielts/multilevel/sat/dtm/milliy/avtotest/intervyu, Android+iOS) GA4'da **app data stream**.
  Ular qaysi GA4 property'da — uzexam web property `G-5YW06GGM6B` ichidami (bitta property = web + app stream'lar) yoki alohida
  Firebase-property'mi — **Firebase Console → Project settings → Integrations → Google Analytics** dan o'qiladi. Tavsiya: web + 7
  ilova **bitta** property'da bo'lsa, «Platform» o'lchovi bilan ajratiladi va `user_id` izchil bo'lsa cross-platform user ko'rinadi;
  alohida bo'lsa — hech qachon birlashmaydi.
- Data retention (14 oy), reporting identity, key events — app stream'larga ham tegishli (consent… §4, key-events…).

## 2. Ilova o'rnatilishi va atributsiyasi [1]
- O'rnatish GA4'da **`first_open`** sifatida (SDK ilova ochilgandagina ishlaydi — «App installs are tracked in Google Analytics
  as first_opens»); kech ochilsa atributsiya kech.
- **Android / Google Play:** Play-sahifaga havolada `&referrer=…` bo'lsa, `first_open` shu referrer bo'yicha (source `google-play`
  ham organik Play-qidiruv, ham referrer'li deep-link bo'lishi mumkin); referrer'siz Play-link → **(direct)**. Referrer ichidagi
  qiymatlar URL-encode (`%3D`, `%26`) bo'lishi shart — aks holda Play uni tashlab yuboradi (amaliy qoida, ikkilamchi).
  Bizning `family_apps.py`: `utm_source=uzexam_<app>&utm_medium=app` → GA4 (app stream)da `uzexam_<app> / app` → kanal **Referral**
  (`app` medium Referral ro'yxatida) — OK; matritsa bilan moslash: `utm_source=uzexam.uz&utm_medium=app&utm_campaign=family_carousel`
  (`../cross_tool/utm-standard.md`).
- **iOS:** auto-tagging yo'q; universal links UTM bilan; Apple Search Ads → `firebase_campaign` (Apple/search/keywordId, AdServices
  framework kerak).
- **Qo'lda atributsiya:** o'rnatishdan keyin darhol `campaign_details` eventi (source/medium/campaign) → `first_open` shunga yoziladi.

## 3. Ilova → web deep-link (web property'da qanday ko'rinadi)
- WebView/in-app browser → web'ga referrer **yo'q** → Direct. Shuning uchun ilovadan ochiladigan web-URL'lar doim UTM bilan:
  `utm_source=app_<slug>&utm_medium=app&utm_campaign=<ekran>` (GA4: Referral; Metrika: tur source bo'yicha) — matritsa qatori.
- Ichki ilova-ekranlari uchun UTM emas (ular app stream'da `screen_view`).

## 4. FCM push → «Mobile Push Notifications» kanali [2]
- GA4 default kanal qoidasi: **source `firebase`** YOKI medium `*push*`/`*notification*`/`*mobile*` → Mobile Push Notifications.
  Firebase Cloud Messaging orqali yuborilgan push'lar (Firebase konsoli/API) app stream'da `notification_receive/open` eventlari bilan,
  source `firebase` — avtomatik shu kanal. Push ichidagi **web**-havola bo'lsa UTM `utm_source=telegram|app&utm_medium=push`
  (matritsa) — aks holda web'da Direct.
- uzexam bot-push (Telegram) — bu Firebase emas: `utm_source=telegram&utm_medium=push` → GA4 Mobile Push Notifications (medium
  `push`); Metrika — tur `telegram` source bo'yicha (Tekshirilmagan) — `../cross_tool/telegram-attribution.md`.

## 5. `user_id` izchilligi va PII
- Web (gtag `user_id`) va ilova (Firebase `setUserId`) **bir xil ichki ID** (xeshlangan, Telegram ID emas — PII siyosati;
  measurement-protocol… §5) → reporting identity «Blended/Observed»da cross-platform user. Bir property sharti (§1).

## 6. Firebase/Play «Acquisition» vs GSC
- Play Console «Store listing acquisition» — Play-ichidagi qidiruv/konversiya; Firebase/GA4 User acquisition — `first_open` manbasi;
  GSC — faqat web (Play-sahifalar GSC'da yo'q; ilova nomi bo'yicha web-trafik = brend so'rovlar). Uchalasi alohida; haftalik
  faqat GA4 User acquisition → First user source/medium (app stream) + web property `app_*` source.

## Tekshirilmagan
- Property-tuzilma (web + app bitta property'mi) va app stream'lar soni — Firebase Console'da ko'rish kerak.
- Play referrer'da URL-encode talabi — faqat ikkilamchi manba.

## Sources
1. https://support.google.com/analytics/answer/10311900 — [GA4] How app key events are attributed (first_open, Play referrer, campaign_details, iOS)
2. https://support.google.com/analytics/answer/9756891 — Default channel group (Mobile Push Notifications: source firebase / medium push)
3. https://support.google.com/analytics/answer/10917952 — UTM (custom URLs)

# Consent mode v2, maxfiylik bayroqlari, Google signals, data retention

> Holat: 2026-11-08. Manbalar: https://developers.google.com/tag-platform/security/guides/consent,
> https://support.google.com/analytics/answer/9976101, https://support.google.com/analytics/answer/14275483 (Consent settings),
> https://support.google.com/analytics/answer/11161109 (behavioral modeling), https://www.google.com/about/company/user-consent-policy/,
> https://developers.google.com/tag-platform/security/guides/privacy, https://developers.google.com/analytics/devguides/collection/ga4/reference/config,
> https://support.google.com/analytics/answer/9445345 (Google signals), https://support.google.com/analytics/answer/10976610 (reporting identity),
> https://support.google.com/analytics/answer/7667196 (retention), https://support.google.com/analytics/answer/2763052 (IP). O'z so'zimiz bilan.

## 1. Consent mode — qisqa

- To'rt tur: `ad_storage`, `analytics_storage` + **2023-11 da qo'shilgan** `ad_user_data`, `ad_personalization`
  («v2»). `gtag('consent','default',{...})` tag'dan **oldin**, har sahifada; o'zgarish `gtag('consent','update',…)`;
  `region: ['AT','DE',…]` bilan faqat kerakli hududga default; `wait_for_update` (ms). Default qiymatlar o'zi
  o'rnatilmaydi (tag consent'siz odatdagidek ishlaydi).
- Basic (tag consent'gacha yuklanmaydi → model yo'q) vs Advanced (cookie'siz ping → modeling). Consent banner'ni
  Google bermaydi — CMP kerak.
- **Kimga majburiy:** Google EU User Consent Policy — **EEA, UK, Shveytsariya** foydalanuvchilari. 2024-03 boshidan
  consent signali bo'lmasa, bog'langan reklama mahsulotlari auditoriyalariga faqat EEA'dan **tashqari** foydalanuvchilar
  kiradi. O'zbekiston auditoriyasi uchun Google siyosati talab qilmaydi; mahalliy qonun — alohida masala (yuridik
  maslahat emas).
- GA4 **Consent settings** sahifasi (Admin → Data collection and modification → Consent settings; hub 2025-01-13,
  Tag Diagnostics 2025-06-06): EEA trafik/conversion ulushi, har stream bo'yicha signal holati. Bizda EEA ulushi
  kichik → ogohlantirish chiqsa ham ta'siri faqat EEA foydalanuvchilar/Ads auditoriyalariga (Ads yuritmaymiz).
- Behavioral modeling (ma'lumot to'ldirish) shartlari: advanced consent mode + kuniga ≥1 000 `analytics_storage=denied`
  event 7 kun + 28 kunning 7 ida ≥1 000 consent bergan user + Reporting identity = **Blended**. UZ-saytlar uchun
  amalda yo'q.
- Tag Manager/consent'siz saytda `default` buyrug'ini «hamma denied» qilib qo'yish → `session_start` yo'qoladi →
  `(not set)` (13504892). Bizda consent kodi yo'q — shunday qolsin yoki region-cheklangan qilib qo'shilsin.

## 2. gtag maxfiylik bayroqlari (bizda uzexam ikkalasini `false` qilgan — `base.html:472-474`)

| Bayroq | Default | `false` nima qiladi | Natija bizda |
|---|---|---|---|
| `allow_google_signals` | `true` | Google signals asosidagi **demografiya/qiziqish hisobotlari** va reklama-personalizatsiya signallarini o'chiradi (join beacon'lar yuborilmaydi); UI sozlamasidan ustun | Demographics hisobotlari bo'sh/kam; thresholding kamroq; remarketing yo'q — Ads yo'q, OK |
| `allow_ad_personalization_signals` | `true` | faqat **reklama personalizatsiyasi** (`&npa=1`); demografiya qolishi mumkin | — |
| `restricted_data_processing` | — | remarketing ro'yxatlariga qo'shmaslik (`&rdp=1`) | ishlatmaymiz |
| `window['ga-disable-G-XXX']=true` | — | sahifada GA'ni butunlay o'chirish (opt-out) | — |
Google yangi loyihalar uchun bu bayroqlar o'rniga consent mode'ni tavsiya qiladi. Ikkala bayroq `false` bo'lsa
Google signals yoqilgan bo'lsa ham **ma'lumot kelmaydi** — Task Assistant «Turn on Google signals» deb turaveradi.
- `anonymize_ip: true` (edustats `dashboard/base.html:139`) — GA4'da **ta'sirsiz**: GA4 IP manzilni yozmaydi va saqlamaydi
  (2763052: «IP addresses are not logged or stored»). Zarari yo'q, olib tashlash shart emas.
- jaysonkhan: oddiy `gtag('config', ID)` — bayroqsiz (signals UI sozlamasiga bog'liq).

## 3. Google signals va reporting identity

- Yoqish: Admin → Data collection → «Enable Google signals data collection»; hududlar bo'yicha o'chirish mumkin;
  ma'lumot ≤26 oy (retention qisqa bo'lsa — qisqasi). Foydasi: demografiya/qiziqish, cross-device (Ads
  personalization yoqqan userlar), Google Ads auditoriyalari.
- Reporting identity (Admin → Data display → Reporting identity): **Blended** (User-ID → device → modeling),
  **Observed** (User-ID → device), **Device based**. Google signals 2024-02-12 dan identity'ga kirmaydi (ikkilamchi
  manbalar; rasmiy arxivda yozuv topilmadi — **Tekshirilmagan sana**); user-provided data 2025-11-05 dan identity emas
  (rasmiy arxiv). Thresholding = signals/demografiya kiritilgan hisobotlarda qatorlar yashirinishi.

## 4. Data retention (Admin → Data settings → Data retention)

| | Standard | 360 |
|---|---|---|
| Event-level | **2 yoki 14 oy** | 2/14/26/38/50 |
| User-level | 2 yoki 14 | 2 yoki 14 |
| Yosh/jins/qiziqish | doim 2 oy | 2 |
- Ta'sir qiladi: **Explorations**, funnel/path, user explorer, segmentlar (event/user-level). Ta'sir qilmaydi: standart
  agregat hisobotlar (Traffic acquisition va h.k. — 14 oydan eskini ham ko'rsatadi).
- «Reset user data on new activity» — faqat user-level; o'chirish oyda bir; sozlama 24 soatdan keyin kuchga kiradi;
  qisqartirish eski ma'lumotni keyingi oylik tozalashda o'chiradi; uzaytirish allaqachon yig'ilganlarga ham qo'llanadi.
- Default sahifada yozilmagan (yangi property odatda 2 oy) → **uchala property'da 14 oy** turganini hozir tekshiring:
  aks holda yil-yilga exploration qilib bo'lmaydi.

## 5. Yana: data redaction va maxfiylik sozlamalari

- Data redaction (2023-10): Admin → Data streams → Configure tag settings → **Redact data** — URL query'dagi email va
  boshqa PII avtomatik yashiriladi; yoqilganini tekshiring (Telegram-login/`?email=` qaytishlari).
- `user_id` — PII bo'lmasin (Telegram ID ham shaxsiy identifikator — xeshlangan ichki ID yuboring).

## Sources
- https://developers.google.com/tag-platform/security/guides/consent
- https://support.google.com/analytics/answer/9976101
- https://support.google.com/analytics/answer/14275483
- https://support.google.com/analytics/answer/11161109
- https://www.google.com/about/company/user-consent-policy/
- https://developers.google.com/tag-platform/security/guides/privacy
- https://developers.google.com/analytics/devguides/collection/ga4/reference/config
- https://support.google.com/analytics/answer/9445345
- https://support.google.com/analytics/answer/10976610
- https://support.google.com/analytics/answer/7667196
- https://support.google.com/analytics/answer/2763052

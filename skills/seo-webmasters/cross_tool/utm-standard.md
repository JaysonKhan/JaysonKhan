# Yagona UTM-standart (source × medium → GA4 kanal / Metrika tur) — 3 sayt, botlar, kanal, ilovalar

> Holat: 2026-11-08. Rasmiy qoidalar: GA4 default channel group — https://support.google.com/analytics/answer/9756891,
> GA4 UTM — https://support.google.com/analytics/answer/10917952, Metrika metkalar — https://yandex.ru/support/metrica/ru/general/source-tags.md,
> Metrika «Мессенджеры» — https://yandex.ru/support/metrica/ru/sources/messenger.md («messenger yoki social» medium). Bu fayl GA4 va Metrika
> papkalaridagi ikki xil «standart»ni (Telegram `social`/`push` vs `messenger`) **bitta** qiladi; o'sha fayllar endi shu yerga havola beradi.
> Koddagi noto'g'ri UTM'lar ro'yxati — `../google_analytics_4/utm-and-campaign-tagging.md` §4 (tuzatish shu matritsa bo'yicha).

## 1. Printsip
`utm_source` = **qayerdan** (o'z mulklarimiz uchun BREND: `uzexam` · `edustats` · `jaysonkhan` — deploy qilingan kontrakt, uzexam `docs/UTM-ATTRIBUTION.md`; tashqi platforma — nomi, kichik harf, yangi nom o'ylab topilmaydi) · `utm_medium` = **kanal turi, faqat matritsadan**
(GA4 va Metrika ikkalasida tanilgan qiymat) · `utm_campaign` = `yyyymm_mavzu` yoki barqaror joy nomi · `utm_content` = element/variant ·
`utm_term` — faqat kalit so'z · `utm_id` = marketing `CampaignLink` PK. Hammasi kichik harf, `_` ajratuvchi, **PII yo'q** (tg_user_id, telefon —
Metrika shartnomasi taqiqlaydi). O'z sayt ichidagi havolalarga UTM **qo'yilmaydi** (GA4'da sessiya manbasini buzadi) — `?ref=` yoki event-parametr.

## 2. Matritsa (yagona)

| Oqim | `utm_source` | `utm_medium` | `utm_campaign` namunasi | GA4 kanal (rasmiy qoida) | Metrika tur (rasmiy qoida) | Izoh |
|---|---|---|---|---|---|---|
| EduStats → UzExam havola (DEPLOY 2026-11-08) | `edustats` | `referral` | `yonalish_detail`, `university_detail`, `footer` (ads.uzexam.uz) | **Referral** (medium ∈ referral/app/link) | referer bo'lsa **Переходы по ссылкам**; «Метки UTM»da `edustats` qatori | kod: edustats `web/apps/dashboard/tests_partner_links_1108.py` |
| EduStats sahifasidagi UzExam reklama-plitkasi → uzexam (DEPLOY) | `edustats` | `referral` | plitka-joylashuvi kichik harfda: `edustats_yonalish_inline`, `edustats_uni_detail_bottom`… | Referral | Переходы по ссылкам | uzexam `apps/marketing/acquisition.py:tile_destination`; UZEXAM_* (o'z sayt) plitkasiga UTM yo'q |
| UzExam → EduStats / jaysonkhan havola (DEPLOY) | `uzexam` | `referral` | `university_detail`, `otish_ball`, `mentors`, `footer` | Referral | Переходы по ссылкам | uzexam `{% partner_url %}` tegi |
| jaysonkhan.com → loyihalar (DEPLOY) | `jaysonkhan` | `referral` | `project_detail` | Referral | Переходы по ссылкам | jaysonkhan_v2 `partner_utm` filtri; `footer`/`social_proof`/`tile` medium **BEKOR** (GA4 Unassigned) |
| **Telegram kanal/guruh posti** (ochiq havola) | `telegram` | `social` | `channel_<soha>` (DEPLOY 11-14: uzexam `channel_clan_season`, `channel_daily_mock`, `channel_org_leaderboard`; edustats `channel_<soha>`) | **Organic Social** (medium ∈ social…) | **Соцсети** (`social` medium → соцсети; `telegram` source Metrika «Мессенджеры» ro'yxatida — medium `messenger` bo'lsa Мессенджеры) | Qaror: GA4 uchun `social` (GA4'da `messenger` = Unassigned); Metrika'da Соцсети'ga tushishi qabul qilinadi |
| **Telegram bot xabari / inline tugma / push** | `telegram` | `push` | `bot_<soha>` (DEPLOY 11-14: `bot_menu`, `bot_login`, `bot_notify_<tur>`, `bot_broadcast`, `bot_release`, `bot_org_assignment`…; yordamchi uzexam `bot/bot/core/links.py`, edustats `bot/bot/core/utm.py`) | **Mobile Push Notifications** (medium `*push*`) | tur: `push` medium ro'yxatda yo'q → `utm_source=telegram` bo'yicha **Мессенджеры** (kutilmoqda, **Tekshirilmagan** — «Метки UTM» × «Источник трафика» bilan tasdiqlang) | bot linki referer bermaydi → UTM majburiy |
| **Telegram Mini App** ichidan web'ga (webview) | `telegram` | `app` | `miniapp_<soha>` (DEPLOY 11-14; UTM URL-kodlangan `next` ichida; `next`siz ochilish: `miniapp_startapp_<param>` / `miniapp_direct`; edustats (11-14, `63892c8`): kirish yuklanishi hisoblagichga hit yubormaydi, keyin bir marta belgilangan manzilga almashadi — `miniapp_startapp_<home|universities|reviews|report>`, boshqa param `miniapp_startapp`, paramsiz `miniapp_direct`) | Referral (medium `app`) | tur source bo'yicha Мессенджеры (Tekshirilmagan) | `tgWebAppStartParam` → to'liq UTM — `telegram-attribution.md` §3 |
| Email | `<provider>` yoki `email` | `email` | `<rassilka>` | Email | Почтовые рассылки (`utm_medium=email`) | |
| QR (ofis, flayer) | `flyer` / `banner_<joy>` | `qr` | `<tadbir>` | **Unassigned** (GA4'da `qr` qoidasi yo'q — qabul qilinadi; kerak bo'lsa custom-kanal) | **QR** (`qr`/`qrcode`) | hajm kichik |
| Flutter ilova → web | `app_<slug>` (yoki `uzexam_app`) | `app` | `in_app_browser` (ichki brauzer handoff'i), plitkalar — joylashuv kichik harfda (DEPLOY 11-14) | Referral | tur source bo'yicha (Tekshirilmagan) | Play install referrer: `utm_source=uzexam.uz&utm_medium=app&utm_campaign=family_carousel` (hozir `uzexam_<app>` — `../google_analytics_4/firebase-apps-and-web.md`) |
| FCM push (ilova) → web | `firebase` yoki `app_<slug>` | `push` | `<kampaniya>` | Mobile Push Notifications (source `firebase` yoki medium push) | — | |
| Pullik: Google Ads / Meta (⚠️ **Telegram Ads UTM'ni TAQIQLAYDI** — egasi 2026-11-13: reklama faqat bot deep-link'iga `t.me/<bot>?start=utm_<kod>`; muhr `User.acq_*` ga bot-signup paytida, `§ Telegram Ads` pastda) | `google` / `facebook` | `cpc` (yoki `cpm`) | `<kampaniya>` | Paid Social / Paid Search (source ro'yxatda + medium cp*) | Рекламные системы (`telegram_ads|tg_ads|tgads`, `google`, `facebook`) | gclid auto-tag ustun |
| YouTube tavsif havolasi | `youtube` | `social` (yoki `video`) | `<video_id>` | Organic Social / Organic Video | Соцсети | |
| AI-yordamchilar | **o'zimiz qo'ymaymiz** (ChatGPT o'zi `utm_source=chatgpt.com` qo'shadi, medium'siz) | — | — | **AI Assistant** (o'lchov 2026-11-08: `chatgpt.com / ai-assistant`) | **Прямые заходы** (98 % — referer yo'q; o'lchov 2026-11-08) — AI'ni faqat «Метки UTM» ko'rsatadi | `utm_medium=ai-assistant` qo'yish taqiq (GA4 ichki belgisi) |

## 3. Qoidalar, nima qilinmasin
### Telegram Ads (2026-11-13)
Telegram Ads kabineti havolada UTM'ga ruxsat bermaydi. Yechim (uzexam, DEPLOY 2026-11-14): jk-panel UTM-generatori
«Telegram Ads» joylashuvida veb-manzilni bot deep-link'iga almashtiradi (`CampaignLink.telegram_deep_link` →
`t.me/UzExamUzBot?start=utm_<kod>`); shu kod bilan YARATILGAN bot-foydalanuvchi `acquisition.stamp_bot_campaign`
orqali bir marta muhrlanadi (kanal `paid`). O'qish: `manage.py acquisition_report`, jk-panel filtrlari.
Kanalga (botga emas) yo'naltirilgan reklamani o'lchab bo'lmaydi — faqat kanal obunachilari o'sishi bilan.

- Medium faqat: `referral`, `social`, `push`, `app`, `email`, `qr`, `cpc`/`cpm`, `video`. `messenger`, `post`, `footer`, `social_proof`, `banner_x` — **taqiq**
  (GA4 Unassigned). Admin UTM-generator (`templates/admin/utm_generator.html`, botproxy `utm_dashboard`) select = shu ro'yxat, kichik harfga majburlash.
- Registr: `Telegram` ≠ `telegram` (ikkalasida ikki qator). Redirect-zanjirlar (`/go/<x>`) parametrlarni o'tkazsin.
- `t.me` referer (desktop/web-klient) GA4'da Organic Social, Metrika'da Мессенджеры — UTM'siz Telegram-trafik shu yerda; mobil ilova referer bermaydi → Direct
  (shuning uchun hamma bot/kanal havolasi UTM bilan).
- Tekshiruv: GA4 Reports → Manual → Session manual medium; Metrika «Метки UTM» (90 kun); «Другая реклама/соцсеть: по меткам» qatori = xato.

## 4. Tekshirilmagan (bir martalik tasdiq: dushanba, Metrika «Метки UTM» × «Источник трафика»)
- `telegram` + `push` va `telegram` + `app` Metrika'da qaysi turga tushadi (Мессенджеры deb kutilmoqda).
- `app_<slug>` + `app` Metrika turi.

## Sources
- https://support.google.com/analytics/answer/9756891 — GA4 default channel group qoidalari (Referral/Organic Social/Mobile Push/Email/Unassigned)
- https://support.google.com/analytics/answer/10917952 — UTM parametrlari, yetishmagan parametr → (not set)
- https://yandex.ru/support/metrica/ru/general/source-tags.md — Metrika manba-turini belgilovchi juftliklar
- https://yandex.ru/support/metrica/ru/sources/messenger.md — «Мессенджеры»: `utm_medium=messenger` yoki `social` + source ro'yxati
- https://yandex.ru/support/metrica/ru/general/confidential-data.md — PII taqiqi

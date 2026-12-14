# Telegram (bot, kanal, Mini App) → GA4 / Metrika atributsiyasi — UzExam asosiy yuzasi uchun

> Holat: 2026-11-08. Manbalar: Telegram Mini Apps hujjati (https://core.telegram.org/bots/webapps — `startapp` → `start_param` /
> `tgWebAppStartParam`, `openLink`), GA4 default channel group (9756891: `t.me` SOCIAL ro'yxatida; referer yo'q → Direct — 15258820),
> Metrika «Мессенджеры» (sources/messenger.md) va metkalar (source-tags.md), Metrika maqsad «Переход в мессенджер» (goals). Referer xulqi —
> brauzer/ilova amaliyoti (rasmiy Telegram hujjatida referer siyosati yozilmagan — Tekshirilmagan deb belgilangan). Konspekt.

## 1. Uch yuza, uch xil referer

| Yuza | Web'ga qanday chiqadi | Referer | GA4 (UTM'siz) | Metrika (UTM'siz) | Xulosa |
|---|---|---|---|---|---|
| **Mini App** (uzexam.uz Telegram ichida, `web_app` tugma / `t.me/bot/app`) | Telegram **in-app webview** (iOS WKWebView / Android WebView / Desktop) — sahifamiz o'zi webview ichida | sahifaga kirish — referer **yo'q** (webview boshlang'ich yuklash); ichki navigatsiya — o'z referer'imiz | sessiya manbasi **Direct** | **Прямые заходы** | Mini App trafigi = Direct deb ko'rinadi — **ajratish faqat UTM/start-param bilan** |
| **Bot xabari**dagi oddiy URL-tugma | In-app brauzer (Telegram ichki brauzer) yoki tashqi brauzer | ko'pincha **yo'q** (mobil), ba'zan `t.me` emas, bo'sh | Direct | Прямые | UTM majburiy |
| **Kanal/guruh posti** havolasi | o'sha | mobil — yo'q; **desktop/web-klient** (`web.telegram.org`) — `web.telegram.org` yoki `t.me` referer | `t.me` → **Organic Social** (SOCIAL ro'yxatda); `web.telegram.org` ro'yxatda **yo'q** → Referral | `t.me`/`telegram` → **Мессенджеры** (Metrika Telegram'ni taniydi); `web.telegram.org` — Tekshirilmagan | UTM'siz kanal-trafikning faqat desktop qismi ko'rinadi |

Natija: UTM'siz Telegram → asosan **Direct**. Shuning uchun matritsa (`utm-standard.md`): kanal `telegram`+`social`, bot `telegram`+`push`, Mini App `telegram`+`app`.

## 2. `t.me` vs `telegram` source qiymatlari
- **Referer sifatida** `t.me` keladi (GA4 SOCIAL ro'yxati, Metrika — Telegram deb taniydi). **UTM sifatida** biz `utm_source=telegram` yozamiz (Metrika
  «Мессенджеры» ro'yxatidagi qiymat: `telegram|tg`); GA4'da source `telegram` ro'yxatda emas, lekin medium (`social`/`push`) kanalni hal qiladi.
- Hisobotlarda ikkita qator bo'ladi: `t.me / referral` (UTM'siz desktop) va `telegram / social|push` (UTM'li) — ikkalasi «Telegram». GA4 Source group
  (2026-06-11) ularni birlashtirmaydi (Tekshirilmagan) — custom-kanal «Telegram» = source regex `^(t\.me|telegram|web\.telegram\.org)$`.

## 3. `?start=` / `startapp` / `tgWebAppStartParam` → to'liq UTM qoidasi
- Mini App havolasi `https://t.me/<bot>/<app>?startapp=<kod>` (yoki `t.me/<bot>?startapp=<kod>`) → ilova `start_param` maydonida **va** GET
  `tgWebAppStartParam=<kod>` oladi (rasmiy). Bot deep-link `t.me/<bot>?start=<kod>` → `/start <kod>` xabari.
- Qoida: `<kod>` qisqa kalit (masalan `ch_main_20261108`, `p_daily`), serverda **jadval** (`CampaignLink`) → birinchi web-sahifa yuklanishida GA4
  `gtag('config', …, {campaign_source:'telegram', campaign_medium:'social'|'push'|'app', campaign_name:<kod>})` / Metrika `ym(id,'params',{utm_source:…})`
  yoki URL'ga UTM qo'shib `history.replaceState`. Sessiya ichida UTM keyin kelsa GA4 sessiya manbasini **o'zgartirmaydi** → birinchi hit'dan oldin.
- Mini App ichidan **tashqi** havola (`Telegram.WebApp.openLink`) — tashqi brauzerda ochiladi, referer yo'q → UTM bilan.
- Matritsa: kanal-post `?startapp=ch_<nom>` → `telegram`+`social`; bot-push `?startapp=p_<kampaniya>` → `telegram`+`push`; Mini App menyu/ichki →
  `telegram`+`app` (`miniapp_<ekran>`).

## 4. Bot ↔ web ↔ Mini App matritsasi (UzExam @UzExamUzBot, EduStats @TalabaOvvoziBot)

| Hodisa | Kim | Qayerda o'lchanadi | UTM/param |
|---|---|---|---|
| Kanal postidan web'ga | foydalanuvchi | GA4 Organic Social / Metrika Соцсети | `telegram`+`social`+`channel_<nom>`+`post_<id>` |
| Bot kunlik push → web/mock | bot | GA4 Mobile Push Notifications / Metrika (Tekshirilmagan) | `telegram`+`push`+`bot_<nom>`+`daily_push` |
| Mini App ochildi | foydalanuvchi | GA4 Referral (medium app) / Metrika | `telegram`+`app`+`miniapp_<ekran>`; `start_param` → CampaignLink |
| Web'dan botga («Telegramga ulash», «Kanalga qo'shil») | foydalanuvchi | Metrika maqsad **«Переход в мессенджер»** (avto) yoki `reachGoal`; GA4 `click` → key event | havola `t.me/...` — UTM yo'q (Telegram tarafida o'lchanmaydi) |
| Bot ichidagi konversiya (to'lov, test) | bot/server | GA4 Measurement Protocol (`client_id` login paytida saqlangan) / Metrika offline-konversiya CSV/API (21 kun) | `../google_analytics_4/measurement-protocol-and-apis.md` §5, `../yandex_metrika/goals-and-conversions.md` §5 |
| EduStats @TalabaOvvoziBot → edustats.uz sharh/universitet sahifasi | bot | edustats GA4/Metrika | `telegram`+`push`/`social`+`bot_talabaovvozi` |

## 5. Tekshiruv (bir martalik + haftalik)
- Bir martalik: Metrika «Метки UTM» → `utm_source=telegram` × «Источник трафика» (tur) — `push`/`app` medium qaysi turga tushganini §1 jadvaliga yozing;
  GA4 Traffic acquisition → `telegram` source × medium → kanal.
- Haftalik: Direct ulushi (Telegram-trafik UTM'sizligining belgisi) — Direct > 40 % uzexam'da = Mini App/bot havolalari UTM'siz.

## Tekshirilmagan
- Telegram in-app webview'ning aniq `Referrer-Policy` xulqi platformalar bo'yicha (iOS/Android/Desktop) — rasmiy hujjat yo'q; o'z nginx-logimizda `Referer`
  taqsimoti bilan tasdiqlang.
- Metrika'da `telegram`+`push` / `telegram`+`app` turi; GA4 Source group `t.me`/`telegram`ni birlashtiradimi.

## Sources
- https://core.telegram.org/bots/webapps — `startapp` → `start_param` + `tgWebAppStartParam`; `openLink` (tashqi brauzer)
- https://support.google.com/analytics/answer/9756891 — SOCIAL ro'yxat (`t.me`), Referral/Mobile Push qoidalari
- https://support.google.com/analytics/answer/15258820 — (direct)/(none): referer yo'qligi
- https://yandex.ru/support/metrica/ru/sources/messenger.md — «Мессенджеры» aniqlash (referer / `utm_medium=messenger|social`)
- https://yandex.ru/support/metrica/ru/general/source-tags.md — metkalar

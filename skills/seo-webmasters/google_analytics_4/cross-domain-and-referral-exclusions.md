# Cross-domain o'lchov va «unwanted referrals» (edustats.uz ↔ uzexam.uz)

> Holat: 2026-11-08. Manbalar: https://support.google.com/analytics/answer/10071811 (cross-domain),
> https://support.google.com/analytics/answer/10327750 (unwanted referrals),
> https://support.google.com/analytics/answer/11242841 (self-referral avtomatik), gtag config
> https://developers.google.com/analytics/devguides/collection/ga4/reference/config. Bizning kod: 2026-11-08 grep. O'z so'zimiz bilan.

## 1. Cross-domain measurement — nima va qachon

- Bir foydalanuvchi ikki domen orasida o'tganda **bitta** client/session ID saqlanadi: havola/forma URL'iga `_gl`
  parametri qo'shiladi, boshqa domen uni o'qiydi. **Shart:** ikkala domenda **bir xil `G-` ID / bitta web data stream**.
- Yo'l: Admin → Data collection and modification → Data streams → web stream → Configure tag settings →
  **Configure your domains** → shart qo'shish (match type + domen; OR; ≤100 ta) → Save. Editor+.
- Tekshirish: havola bosilganda manzilda `_gl=` bor. Buzuvchilar: query'ni tashlaydigan redirect, JS-navigatsiya /
  `stopPropagation()`. Subdomenlar: cookie domeni har xil bo'lsa tavsiya etiladi (aks holda self-referral).
  Enhanced measurement'ning outbound click eventi sozlangan domenlarga chiqishni hisoblamaydi.
- Qo'lda: `gtag('get', ID, 'client_id')` + `session_id` ni URL'ga qo'shib, qabul qiluvchida `config`da berish —
  faqat maxsus holatlar.

## 2. Bizning javob: uzexam.uz ↔ edustats.uz uchun cross-domain **YOQILMAYDI**

- Uch sayt = uch **alohida property** (uzexam: `GA4_MEASUREMENT_ID` sozlamasi, `base.html:467`; edustats va
  jaysonkhan: `SiteSettings.google_analytics_id`). Cross-domain faqat bitta stream ichida ishlaydi — texnik jihatdan
  ham qo'llanmaydi.
- Maqsad aksincha: edustats'dan uzexam'ga kelgan odam uzexam property'sida **`edustats.uz / referral`** bo'lib
  ko'rinsin (va teskarisi). Shuning uchun bu domenlar **unwanted referrals ro'yxatiga qo'shilmaydi** va UTM'da
  `utm_medium=referral` bilan belgilanadi (`utm-and-campaign-tagging.md` §4–5).
- Agar kelajakda ikkala sayt bitta stream'ga o'tkazilsa (roll-up 360'da; standard'da bitta `G-` bilan ikkita domen) —
  shundagina «Configure your domains» + ro'yxatga ikkala domen; lekin o'shanda saytlararo trafik «manba» bo'lishdan
  chiqadi (bitta sessiya). Bu bizning savolga zid — tavsiya etilmaydi.
- Subdomenlar bitta stream ichida (masalan `uzexam.uz` ↔ `ads.uzexam.uz` bir xil `G-` bo'lsa): `cookie_domain: 'auto'`
  → cookie `uzexam.uz`ga yoziladi, self-referral GA4 tomonidan **avtomatik** chiqariladi — qo'shimcha ish yo'q.

## 3. Unwanted referrals ro'yxati — qachon KERAK

Yo'l: Admin → Data streams → web → Configure tag settings → Settings → Show all → **List unwanted referrals**;
stream'ga **≤50** shart (OR, match type tanlanadi). Mos kelgan eventga `ignore_referrer=true` qo'shiladi → referrer
manba sifatida ko'rsatilmaydi (sessiya oldingi/boshqa manbaga yoziladi; qaytgan foydalanuvchi lookback ichida
avvalgi manbasini saqlaydi). Avtomatik chiqariladi: o'z domeni/subdomenlari va `_gl`li cross-domain o'tishlar.

| Qo'shish KERAK | Qo'shish MUMKIN EMAS |
|---|---|
| To'lov qaytishlari: Click (`my.click.uz`, `click.uz`), Payme (`checkout.paycom.uz`) — aks holda xarid sessiyasi «click.uz / referral»ga yoziladi | `edustats.uz`, `uzexam.uz`, `jaysonkhan.com`, `ads.uzexam.uz` — bu bizning saytlararo trafik |
| Auth qaytishlari: `oauth.telegram.org`, `accounts.google.com` (agar ko'rinsa) | `t.me`, `web.telegram.org` — Telegram manba |
| Server IP referrer `144.91.69.225` (contains) — `internal-and-developer-traffic-filters.md` §5 | `chatgpt.com`, `gemini.google.com`, `claude.ai`, `perplexity.ai` — AI manbalar |

Aniq hostname'larni avval ma'lumotda ko'ring: Traffic acquisition → Session source/medium → `referral` filtri → 90 kun.
`ignore_referrer`ni hamma sahifaga qo'lda qo'ymang (manba ma'lumoti yo'qoladi). Ro'yxat retroaktiv emas.

## 4. Tekshiruv ro'yxati (oylik)

1. Referral top-20 da o'z domenlarimiz yo'q (bo'lsa — subdomen cookie muammosi yoki IP-host).
2. To'lov/auth hostlari yo'q (bo'lsa — ro'yxatga).
3. `edustats.uz`, `uzexam.uz` ko'rinadi va trend o'sib boradi (saytlararo havolalar ishlayapti).
4. ikkala property'da bir xil davrda `edustats.uz → uzexam.uz` sessiyalari ≈ edustats'dagi outbound click soni
   (enhanced measurement `click` eventi, `link_domain`) — katta farq bo'lsa referrer yo'qolyapti (redirect/`noreferrer`).

## Sources
- https://support.google.com/analytics/answer/10071811
- https://support.google.com/analytics/answer/10327750
- https://support.google.com/analytics/answer/11242841
- https://developers.google.com/analytics/devguides/collection/ga4/reference/config

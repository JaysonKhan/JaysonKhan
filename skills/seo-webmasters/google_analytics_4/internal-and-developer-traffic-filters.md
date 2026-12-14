# Ichki (internal) / developer / hostname trafik filtrlari

> Holat: 2026-11-08. Manbalar: https://support.google.com/analytics/answer/10108813 (data filters),
> https://support.google.com/analytics/answer/10104470 (internal traffic),
> https://support.google.com/analytics/answer/13296761 (developer traffic),
> https://support.google.com/analytics/answer/16608575 (web hostname filtri),
> What's new 2026-06-11 / 2026-09-21: https://support.google.com/analytics/answer/9164320. O'z so'zimiz bilan.

## 1. Data filter — umumiy qoidalar

| Qoida | Qiymat |
|---|---|
| Turlari | **Internal traffic** (IP), **Developer traffic** (debug mode), **Web hostname traffic** (Exclude — 2026-06-11; **Include only** — 2026-09-21) |
| Soni | property'ga **10 ta** filtr |
| Holatlar | **Testing** (ma'lumot «Test data filter name» o'lchovi bilan belgilanadi, Explore'da ko'rinadi) → **Active** → **Inactive** |
| Ta'sir | faqat yaratilgandan keyingi ma'lumotga; **qaytarib bo'lmaydi** — chiqarib tashlangan event GA4'da ham, BigQuery'da ham bo'lmaydi |
| Kechikish | 24–36 soat |
| Tartib | avval hamma Active «Include only» filtrlar birlashtirilib qo'llanadi, keyin Exclude'lar ketma-ket |
| Huquq | property'da Editor |
| App | IP bo'yicha internal filtr app-foydalanuvchilarga ishlamaydi |
| Vaqtincha yashirish kerak bo'lsa | data filter emas, **report filter** (hisobot ichidagi filtr) |

## 2. Internal traffic (IP bo'yicha)

1. Admin → Data collection and modification → **Data streams** → web stream → Configure tag settings → Show more →
   **Define internal traffic** → qoida nomi, `traffic_type` qiymati (default `internal`, o'zgartirsa bo'ladi, masalan
   `office`), IP shart: equals / begins with / ends with / contains / **is in range (CIDR)** / regex; IPv4 va IPv6; bir
   necha shart = OR.
2. Admin → **Data filters** → Create filter → Internal Traffic → nom (≤40 belgi) → Exclude → holat **Testing**.
3. 24–36 soatdan keyin Explore → Free form → qator: `Test data filter name`, `Event name`; metrika: `Event count`;
   filtr: Test data filter name contains <filtr nomi> → faqat kutilgan trafik tushganini tekshirib → **Active**.
- `traffic_type` parametrni tag o'zi qo'shadi (IP mos kelsa); **qo'lda ham yuborish mumkin** — masalan staff/admin
  sessiyalarida `gtag('config', ID, {traffic_type: 'internal'})` — IP dinamik bo'lganda eng barqaror usul.

## 3. Developer traffic (debug mode)

- Debug mode = `debug_mode` parametri, GA Debugger kengaytmasi yoki Tag Assistant preview. Filtr: Data filters →
  Create → **Developer Traffic** → Exclude. DebugView ishlayveradi, hisobotlarga tushmaydi.

## 4. Web hostname filtri (2026)

- **Exclude** (2026-06-11): ko'rsatilgan hostname'dan kelgan eventlar tashlanadi. **Include only** (2026-09-21):
  faqat ro'yxatdagi hostname'lar qabul qilinadi; **Measurement Protocol eventlari bunga tushmaydi**; hostname bo'sh
  eventlar bloklanadi (What's new 2026-09-21). Match: exactly / begins with / ends with / contains (regex yo'q).
- Yo'l: Admin → Data filters → Create filter → Web hostname traffic filter → Testing → Explore tekshiruvi → Active.

## 5. Bizning holat: 144.91.69.225 (server IP)

Ikki **turli** muammo — chalkashtirmaslik kerak:

| Holat | Nima ko'rinadi | Sabab | Chora |
|---|---|---|---|
| IP **tashrif buyuruvchi** sifatida | ichki/sinov sessiyalari | serverdagi headless-brauzer/Playwright sinovlari (curl gtag yubormaydi, faqat brauzer) | Internal traffic qoidasi: IP equals `144.91.69.225` → Exclude; egasining uy/ofis IP'lari ham (admin allowlist IP'lari) |
| IP **referrer** sifatida (`page_referrer` = `http://144.91.69.225/...`) | Referral kanalida `144.91.69.225 / referral` | sayt xom IP-host orqali ochilgan (hostname = IP) yoki bot shu hostdan link bosgan | (1) nginx: xom IP uchun `default_server` → 444/301 (sahifa IP ostida umuman render bo'lmasin); (2) GA4: hostname **Include only** filtri = `uzexam.uz`, `www.uzexam.uz`, kerakli subdomenlar; (3) «List unwanted referrals»ga `144.91.69.225` (contains) — `cross-domain-and-referral-exclusions.md` |
| IP **hostname** sifatida (`hostName` = IP) | sahifa yo'llari IP ostida | yuqoridagi bilan bir xil | hostname filtri (Exclude `144.91.69.225` yoki Include only) |

Tekshirish: Explore → Free form → `Page referrer` contains `144.91` ; alohida `Hostname` = `144.91.69.225` — 28 kun.
Filtr faqat kelajakka ishlaydi: eski ma'lumot hisobotlarda qoladi (report filter bilan yashiring).

## 6. Haftalik/oylik

- Oyda 1: Admin → Data filters — holatlar (Testing'da unutilib qolgan filtr ishlamaydi!), 10 ta limit.
- Deploy'dan keyin sinov-skript sayt ochsa (Playwright), u `debug_mode` bilan yoki ichki IP'dan ishlasin.

## Sources
- https://support.google.com/analytics/answer/10108813
- https://support.google.com/analytics/answer/10104470
- https://support.google.com/analytics/answer/13296761
- https://support.google.com/analytics/answer/16608575
- https://support.google.com/analytics/answer/9164320
- http://144.91.69.225/

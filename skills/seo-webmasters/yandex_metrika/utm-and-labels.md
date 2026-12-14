# Metkalar: UTM, Openstat, from, yclid/ysclid/ymclid/gclid va bizning nomlash standarti

> Holat: 2026-11-08. Manba: https://yandex.ru/support/metrica/ru/general/source-tags.md (asosiy), reports/tags-utm, tags-openstat, tags-from, ad-systems, confidential-data, troubleshooting/source.

## 1. Metrika tanigan metkalar

| Metka | Kim qo'yadi | Qayerda ko'rinadi |
|---|---|---|
| `utm_source/medium/campaign/content/term` | biz | Метки UTM; manba-turini ham belgilaydi (reklama/soc/messenger/rec/email/qr/organic) |
| `_openstat=service;campaign;ad;source` (`;` bilan) | biz / eski RU-reklama | Метки Openstat; `openstat_service` manba |
| `from=<qiymat>` | biz | Метки From; `from=email` → почтовые рассылки |
| `yclid` | Yandex Direct (avtomatik, kampaniya hisoblagichga ulansa) | Директ-* hisobotlar (faqat antifrod o'tkazgan kliklar) |
| `ymclid` | Yandex Market | Рекламные системы |
| `yzclid` | Yandex ПромоСтраницы | Рекламные системы |
| `ysclid` | Yandex qidiruv (3rd-party-cookie cheklangan brauzerlar) | hisobotda **ko'rinmaydi**, iboralarni aniqlashga xizmat qiladi — boshqa analitika tizimlarida istisnoga qo'shing |
| `gclid` | Google Ads | «Метка gcl» preset / segment `HasGCLID` |
| `yqrid` | Yandex QR | Источники, сводка |
| `SBCLID` | (Logs API maydoni `ym:s:<attr>SBCLID`) | — |

- Metka **birinchi просмотр**dan olinadi; birinchi просмотрda yo'q bo'lsa — butun tashrif uchun yo'q.
- Qiymatlar **registrga sezgir** (`Vkontakte` ≠ `vkontakte`); UTF-8; `%2B` kabi ortiqcha belgilar bo'lmasin; birinchi parametr `?`, keyingilari `&`.
- `utm_referrer=<manba-domen>` — JS-redirect yoki HTTPS→HTTP da yo'qolgan referer o'rniga (to'liq URL bo'lsa URL-encode).

## 2. Manba-turini belgilaydigan juftliklar

| Tur | Qaysi parametrlar | Qoida |
|---|---|---|
| Рекламные системы | `utm_source`, `utm_medium`, `openstat_service`, `gclid` | `utm_source` ro'yxatdan (`google (adwords, adsense)`, `bing`, `telegram_ads|tg_ads|tgads`, `tiktok`, `vk_ads`, `mytarget`, `ozon`, `mts`, `criteo`, `taboola`, `youtube`…) **yoki** noma'lum source + `utm_medium` ∈ `cpc, ppc, paidsearch, cpv, cpa, cpp, display, cpm, banner` → «Другая реклама: определено по меткам» |
| Почтовые рассылки | `from`, `utm_medium`, `openstat_service` | `utm_medium=email` (yoki `openstat_service=email`, `from=email`) |
| Соцсети, сайты | `utm_source`, `utm_medium`, `utm_referrer` | `utm_medium` ∈ `social, social-network, social-media, sm, social network, social media`; `utm_source` ro'yxatdan — noma'lum bo'lsa «Другая социальная сеть: по меткам» |
| Поисковые системы, мессенджеры | `utm_source`, `utm_medium` | `utm_medium=organic` + `yandex|google|go.mail.ru`; `utm_medium=messenger` + `telegram|tg|whatsapp|viber|skype|wechat` |
| Рекомендательные системы | `utm_source`, `utm_medium` | `utm_medium=rec` + `mirtesen|rambler`… |
| QR | `utm_medium` | `qr` yoki `qrcode` |

- `utm_source` tavsiya ro'yxatidan, `utm_medium` ro'yxatdan tashqari bo'lsa — manba `utm_source` bo'yicha (medium ixtiyoriy turlar uchun).
- Noma'lum `utm_source` + `utm_medium` yo'q → tur **referer** bo'yicha (referral/direct), lekin «Метки UTM» hisobotida qator baribir bo'ladi (bu kombinatsiya rasmiy matnda yozilmagan — [ai-assistant-traffic.md](ai-assistant-traffic.md) §6).

## 3. Bizning standart — YAGONA matritsa ildizda

Printsip: `utm_source` = **qayerdan** (domen/platforma), `utm_medium` = **kanal turi** (GA4 **va** Metrika ikkalasida tanilgan
qiymat!), `utm_campaign` = **nima/qaysi joy**, `utm_content` = **qaysi element**, `utm_term` — faqat kalit so'z. Kichik harf,
`_` ajratuvchi, PII yo'q.

**Jadvalning o'zi (source × medium → GA4 kanal / Metrika tur) bitta joyda: [`../cross_tool/utm-standard.md`](../cross_tool/utm-standard.md)** —
GA4 papkasi ham shunga havola beradi; admin UTM-generator select-ro'yxati ham undan olinadi. Bu faylda oldin bo'lgan
`utm_medium=messenger` varianti **bekor** — GA4'da `messenger` Unassigned bo'lgani uchun Telegram kanal-posti `telegram`+`social`
(Metrika: `social` ro'yxatda → Соцсети; «Мессенджеры» turi faqat `messenger` medium bilan — qarang matritsa izohi), bot-push
`telegram`+`push` (GA4 Mobile Push; Metrika — tur source bo'yicha, Tekshirilmagan).

Metrika-xos eslatma: `utm_medium=referral` Metrika ro'yxatida manba-tur belgilamaydi — tashrif referer bo'yicha `referral`
bo'ladi (HTTPS→HTTPS, referer bor), UTM esa kampaniyani ajratadi; referer yo'qolsa ham `utm_source` saqlanadi (§6).

## 4. Nima qilmaslik

- Parametrlarga shaxsiy ma'lumot (telefon, email, ism, `tg_user_id`) yozmaslik — Пользовательское соглашение taqiqlaydi (https://yandex.ru/support/metrica/ru/general/confidential-data.md).
- Bir xil ssilkani boshqa platformaga «metka o'zgartirmasdan» ko'chirmaslik — trafik noto'g'ri tizimga yoziladi.
- Redirect (301/JS) zanjirida UTM yo'qolmasin: `uzexam.uz/go/<x>` kabi qisqartirgichlar bo'lsa parametrlarni **o'tkazsin**; AMP/alt-domen o'tishlarida ham.
- UTM'li URL'lar «Популярное»da alohida qator bo'lib ketmasin — operatsiya «Вырезать параметр utm_*» (ko'rinishgagina ta'sir qiladi; [filters-robots-and-data-gaps.md](filters-robots-and-data-gaps.md) §1, tekshirilmagan).
- Katta-kichik harf aralashmasin (`Telegram` vs `telegram` — ikki qator).

## 5. Tekshirish

- Отчёты → Источники → **Метки UTM** (davr 90 kun) → qaysi `utm_source` qiymatlari aslida kelyapti; «Другая реклама/соцсеть: по меткам» qatorlari — ro'yxatdan tashqari qiymat belgisi.
- Сравнение: segment `utm_source=edustats.uz` vs `Внешний реферер содержит edustats.uz` — farq = referer yo'qolgan/UTM'siz ssilkalar ulushi.
- API: preset `tags_u_t_m` (`ym:s:<attr>UTMSource, UTMMedium, UTMCampaign, UTMContent, UTMTerm`) — [reporting-api.md](reporting-api.md).
- Yo'qotish sabablari ro'yxati (metka xato, redirect UTM'ni kesadi, sahifa yuklanmay yopildi, kod yo'q sahifa, blokirovka) — https://yandex.ru/support/metrica/ru/troubleshooting/source.md.

## 6. Tekshirilmagan

- `utm_medium=referral` bo'lganda Metrika tashrifni qaysi turga yozishi (`referral` bo'lishi kutiladi; «Сайты» sahifasi `utm_medium=referral`ni «aniqlashtirish» deb ataydi, tur ro'yxatida yo'q).
- `from=` metkasi `utm_*` bilan birga kelsa ustuvorlik qaysida — hujjatda yo'q.

## Sources
- https://yandex.ru/support/metrica/ru/general/source-tags.md
- https://yandex.ru/support/metrica/ru/general/confidential-data.md
- https://yandex.ru/support/metrica/ru/troubleshooting/source.md
- (sarlavha-izohdagi qisqa yo'llar — `yandex.ru/support/metrica/ru/` yoki `yandex.ru/dev/metrika/ru/` ostida)

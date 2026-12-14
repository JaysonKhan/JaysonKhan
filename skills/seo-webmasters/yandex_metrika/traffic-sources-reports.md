# Trafik manbalari: qanday aniqlanadi va qaysi hisobotda ko'rinadi

> Holat: 2026-11-08. Manba: yandex.ru/support/metrica (sources-tracking, sources-summary, websites, search-engines, search-queries, social, messenger, recommend-system, ad-systems, sources-qanda, troubleshooting/source, attribution-model, search-query-sup), yandex.ru/dev/metrika (management/table-source, stat/attributes/visits/source/source).

## 1. Aniqlash qoidasi (eng muhimi)

Manba: https://yandex.ru/support/metrica/ru/general/sources-tracking.md

- Manba **tashrifning BIRINCHI просмотр**idagi **metka** (UTM/Openstat/from/yclid…) bo'yicha; metka bo'lmasa — **Referer** bo'yicha. Keyingi просмотрlardagi metka tashrif manbasini o'zgartirmaydi
  (misol: zakladkadan kirdi, 30 daqiqa ichida email-ssilka bilan qaytdi → butun tashrif «Прямые заходы»).
- Referer yo'q holatlar → **Прямые заходы**: manzil qo'lda, zakladka, yangi-vkladka plitkasi, HTTPS→HTTP o'tish, ilovalar (Telegram/ChatGPT mobil) referer bermasa.
- Referer bor, lekin Metrika uni qidiruv/soc/messenger/rec deb tanimasa → **Переходы по ссылкам на сайтах** (hisobot «Сайты»). AI-assistentlar aynan shu yerga tushadi — [ai-assistant-traffic.md](ai-assistant-traffic.md).

## 2. Manba turlari (interfeys nomi · API `TrafficSource` · Data Streaming kodi · default hisobot)

Manba: https://yandex.ru/dev/metrika/ru/management/table-source.md · https://yandex.ru/support/metrica/ru/pro/logs-api-migration.md (kodlar)

| Interfeys | API id | DS kod | Aniqlash | Hisobot |
|---|---|---|---|---|
| Прямые заходы | `direct` | 0 | referer yo'q | Источники, сводка |
| Переходы по ссылкам на сайтах | `referral` | 1 | referer (+UTM) | Сайты, Метки UTM |
| Переходы из поисковых систем | `organic` | 2 | referer (ro'yxat) yoki `utm_medium=organic` | Поисковые системы / запросы |
| Переходы по рекламе | `ad` | 3 | `yclid` (Direct), `ymclid`, `yzclid`, UTM/Openstat (`utm_source` ro'yxatdan yoki `utm_medium` ∈ cpc/ppc/paidsearch/cpv/cpa/cpp/display/cpm/banner), `gclid` | Рекламные системы, Директ-* |
| Переходы с сохранённых страниц | `saved` | 4 | `file:///`, `localhost`, `127.*` | Источники, сводка |
| Не определено | `undefined` | 5 | — | — |
| Переходы по внешним ссылкам | — | 6 | (DS'da bor) | — |
| Переходы с почтовых рассылок | `email` | 7 | `utm_medium=email`, `openstat_service=email`, `from=email` | Метки UTM/Openstat/From |
| Переходы из социальных сетей | `social` | 8 | referer yoki `utm_medium=social…` | Социальные сети |
| Переходы из рекомендательных систем | `recommend` | 9 | referer (Дзен, Google Discover…) yoki `utm_medium=rec` | Рекомендательные системы |
| Переходы из мессенджеров | `messenger` | 10 | referer (Skype, Telegram, Viber, WeChat, WhatsApp; API: + `yandex_chats`, `facebook`, `vk`) yoki `utm_medium=messenger` | Мессенджеры |
| Переходы по QR-коду | `qrcode` | 11 | `utm_medium=qr|qrcode`, `yqrid` | Источники, сводка |
| Внутренние переходы | `internal` | −1 | referer = o'z domen/qo'shimcha domen | Источники, сводка |

**2025–2026 da «ИИ-ассистенты» / «нейросети» turi YO'Q** — yordam markazi, `table-source` va `stat/attributes/.../source` sahifalarida bunday qiymat yo'q (2026-11-08 grep).

## 3. Hisobotlar bo'yicha qaydlar

- **Источники, сводка** (https://yandex.ru/support/metrica/ru/sources/sources-summary.md): daraxt — tur → tizim → kampaniya; har qanday segment/metrika; maqsadlar bilan konversiya; «Не определено» qatori = tashrif hisoblangan, lekin ba'zi atribut tanilmagan (Direct'da `yclid` va tashrif orasida vaqt uzilishi, redirect).
- **Сайты** (https://yandex.ru/support/metrica/ru/sources/websites.md): tashqi referer 5 daraja (domen → yo'l → to'liq URL). `utm_referrer=<manba>` bilan referer o'rnini bosish mumkin; `utm_medium=referral` — aniqlashtirish.
- **Поисковые системы** (https://yandex.ru/support/metrica/ru/sources/search-engines.md): ~100 tizim (Google, Bing, DuckDuckGo, Yahoo, Яндекс, Mail.ru…). Majburlash: `utm_medium=organic` + `utm_source=yandex|google|go.mail.ru`, boshqa qiymat → «Другая поисковая система: определено по меткам».
  Qidiruv iborasi: davr ichida < 10 tashrifchi bo'lsa yoki deanonim guruhlash/segment (Страница входа, Возраст…) qo'shilsa ko'rinmaydi; qidiruv tizimi refererga ibora bermasa ham yo'q (Google!).
  Yandex iboralari referer + cookie (qidiruvdan o'tilgan domenga qo'yiladi, muddatli) + `ysclid` (third-party-cookie cheklangan brauzerlar uchun; hisobotda ko'rinmaydi — https://yandex.ru/support/metrica/ru/general/search-query-sup.md).
  **2026-05-29:** «Поисковые системы (детально)» guruhlashi hisobotdan olib tashlandi (https://yandex.ru/support/metrica/ru/changelog.md).
- **Поисковые запросы** (https://yandex.ru/support/metrica/ru/sources/search-queries.md): faqat > 10 foydalanuvchi o'tgan iboralar; brend istisno: `!@brend` (≤ 20 ta) yoki `!~(brend|brend.uz)`.
- **Социальные сети** (https://yandex.ru/support/metrica/ru/sources/social.md): `utm_source` ∈ vk/vkontakte/facebook/fb/twitter/ok/odnoklassniki/linkedin/instagram/pinterest.com/reddit/tumblr/…; `utm_medium` ∈ social, social-network, social-media, sm, «social network», «social media». Noma'lum `utm_source` → «Другая социальная сеть: определено по меткам».
- **Мессенджеры** (https://yandex.ru/support/metrica/ru/sources/messenger.md): `utm_medium=messenger` (tavsiya) yoki `social`; `utm_source=telegram|tg|whatsapp|viber|skype|wechat`; metkasiz Telegram in-app brauzer ko'pincha **referer bermaydi → Прямые заходы**. (MAX 2025-12-16 da «Переход в мессенджер» MAQSADI ro'yxatiga qo'shildi, manba-ro'yxatida hali yo'q.)
- **Рекомендательные системы** (https://yandex.ru/support/metrica/ru/sources/recommend-system.md): Дзен, Google Discover (iOS'dagi o'tishlar hisoblanmaydi), Мир тесен, Рамблер, Flipboard, Opera News, Pulse, Sony News Suite, Toutiao; boshqalar `utm_medium=rec` bilan «Другая…».
- **Рекламные системы** (https://yandex.ru/support/metrica/ru/reports/ad-systems.md): Direct kampaniyasi hisoblagichga ulanmagan bo'lsa — «Чужие кампании»; boshqa tizimlar — faqat metkalar (ro'yxat: `google (adwords, adsense)`, `bing`, `telegram_ads|tg_ads|tgads` (2025-04-08), `tiktok`, `vk_ads`, `ozon`, `mts`…). 
- **Метки UTM / Openstat / From** — [utm-and-labels.md](utm-and-labels.md).

## 4. «Внутренние переходы» va «Прямые заходы» ko'payishi

Manba: https://yandex.ru/support/metrica/ru/general/sources-qanda.md · https://yandex.ru/support/metrica/ru/troubleshooting/source.md

- Ichki o'tish: tashrif o'z domenimiz sahifasidan referer bilan boshlangan — (a) foydalanuvchi tayм-aut (30 min)dan uzoq turdi, (b) kirish sahifasida kod yo'q, (c) JS-redirect (A/B-test), (d) hosting DDoS-himoyasi redirekt qo'shadi.
  Qidiruv: segment «Страница входа» + «Реферер» — kodi yo'q sahifani topish.
- Прямые заходы ko'p: robotlar (Роботы hisoboti), HTTPS→HTTP, ilovalar, referer-policy. Tavsiya: saytni HTTPS'da tuting (bizda bor) va o'zimiz joylagan ssilkalarga UTM.
- Boshqa tizim bilan farq: Metrika faqat saytga **yetib kelgan**larni sanaydi; kabinetda «klik» ≠ tashrif; atributsiya modeli farqi; filtr/robot farqi; hisoblagich hamma domenda emasligi.

## 5. Atributsiya modellari (2026-05-20 dan yangi holat)

Manba: https://yandex.ru/support/metrica/ru/reports/attribution-model.md · https://b2b.yandex.ru/adv/news/ustarevshie-modeli-atribycii (2026-04-03) · https://yandex.ru/dev/metrika/ru/stat/param.md · https://yandex.ru/dev/metrika/ru/logs/param.md

- **O'chirilgan (2026-05-20):** «Первый переход», «Последний значимый переход», «Последний переход из Директа», «…из Директа кросс-девайс». Saqlangan hisobotlardagi eski modellar avtomatik almashtiriladi.
- **Qolgan 4 model:** Последний переход (`last`) · Первый переход кросс-девайс (`cross_device_first`) · Последний значимый переход кросс-девайс (`cross_device_last_significant`) · Автоматическая (`automatic`, ma'lumot 2023-04-08 dan).
- Atributsiya oynasi — tashriflar orasida **90 kun** uzilish bo'lsa tarix yangidan boshlanadi; oynani o'zgartirib bo'lmaydi.
- API: 2026-06-25 dan eski qiymatlar so'ralsa eng yaqin analog qaytadi (`first`→`cross_device_first`, `lastsign`→`cross_device_last_significant`, Direct-modellar→`automatic`).
  Reporting API default `attribution=last` (param.md); troubleshooting-sahifada ham «по умолчанию Последний переход». Skriptlarda modelni **doim aniq yozing**.
- «Значимый» = konversiya nuqtai nazaridan: Прямые заходы/ichki o'tish kabi «незначимые» tashriflar oldingi muhim manbaga yoziladi. Haftalik tahlilda ikkalasini (last + cross_device_last_significant) yonma-yon ko'ring.

## 6. Bizga tatbiq

- uzexam ⇄ edustats o'tishlari: `utm_source=<domen>&utm_medium=referral&utm_campaign=<joy>` bilan — «Сайты» + «Метки UTM»da aniq ko'rinadi; metkasiz ham referer orqali «Сайты»da bo'ladi (agar ikkala sayt HTTPS bo'lsa — ha).
- Telegram-bot/kanal ssilkalari UTM bilan — aks holda «Прямые заходы»ga eriydi; qiymatlar **yagona matritsadan** (`../cross_tool/utm-standard.md`:
  kanal `telegram`+`social`, bot-push `telegram`+`push`; `messenger` medium GA4'da Unassigned bo'lgani uchun ishlatilmaydi).
- Google/Bing qidiruv iboralari Metrika'da ko'rinmaydi (referer bermaydi) — iboralar GSC/Bing WMT'da; Metrika'da faqat Yandex iboralari.
- Haftalik: Источники, сводка (hafta vs o'tgan hafta, `last` + `cross_device_last_significant`), Сайты (yangi referer domenlari), Поисковые системы ulushlari (Yandex/Google/Bing).

## 7. Tekshirilmagan

- Yandex Нейро/Алиса AI javoblaridan o'tish referer'i `yandex.ru/search` sifatida kelib **organic Яндекс**ga qo'shiladi degan kuzatuv — faqat ikkilamchi manba (Habr, 2026); rasmiy tasdiq yo'q ([ai-assistant-traffic.md](ai-assistant-traffic.md)).
- «Переходы по внешним ссылкам» (DS kod 6) interfeysdagi qaysi qatorga mos — hujjatda izoh yo'q.

## Sources
- https://yandex.ru/support/metrica/ru/general/sources-tracking.md
- https://yandex.ru/dev/metrika/ru/management/table-source.md
- https://yandex.ru/support/metrica/ru/pro/logs-api-migration.md
- https://yandex.ru/support/metrica/ru/sources/sources-summary.md
- https://yandex.ru/support/metrica/ru/sources/websites.md
- https://yandex.ru/support/metrica/ru/sources/search-engines.md
- https://yandex.ru/support/metrica/ru/general/search-query-sup.md
- https://yandex.ru/support/metrica/ru/changelog.md
- https://yandex.ru/support/metrica/ru/sources/search-queries.md
- https://yandex.ru/support/metrica/ru/sources/social.md
- https://yandex.ru/support/metrica/ru/sources/messenger.md
- https://yandex.ru/support/metrica/ru/sources/recommend-system.md
- https://yandex.ru/support/metrica/ru/reports/ad-systems.md
- https://yandex.ru/support/metrica/ru/general/sources-qanda.md
- https://yandex.ru/support/metrica/ru/troubleshooting/source.md
- https://yandex.ru/support/metrica/ru/reports/attribution-model.md
- https://b2b.yandex.ru/adv/news/ustarevshie-modeli-atribycii
- https://yandex.ru/dev/metrika/ru/stat/param.md
- https://yandex.ru/dev/metrika/ru/logs/param.md
- (sarlavha-izohdagi qisqa yo'llar — `yandex.ru/support/metrica/ru/` yoki `yandex.ru/dev/metrika/ru/` ostida)

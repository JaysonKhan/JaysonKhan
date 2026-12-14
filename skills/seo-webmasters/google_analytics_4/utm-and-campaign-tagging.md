# UTM va kampaniya belgilash (bizning standart)

> Holat: 2026-11-08. Manbalar: https://support.google.com/analytics/answer/10917952 (custom URLs),
> https://support.google.com/analytics/answer/11242841 (kampaniya qayta ishlash),
> https://developers.google.com/analytics/devguides/collection/ga4/reference/config (`campaign_*`),
> URL builder https://ga-dev-tools.google/ga4/campaign-url-builder/, What's new arxivi 2024-02-08 (manual dimensions).
> Bizning kod: `uzexam`, `edustats`, `jaysonkhan_v2` repolarida 2026-11-08 grep. O'z so'zimiz bilan.

## 1. Parametrlar va qoidalar

| Parametr | Ma'nosi | Izoh |
|---|---|---|
| `utm_source` | kim yubordi (`uzexam.uz`, `telegram`, `newsletter`) | **doim** |
| `utm_medium` | kanal turi (`referral`, `social`, `email`, `cpc`, `push`) | **doim** — kanal shu bo'yicha aniqlanadi |
| `utm_campaign` | kampaniya/joy (`university_detail`, `202611_push_mock`) | **doim** |
| `utm_id` | kampaniya ID (import bilan bir xil) | Google «qattiq tavsiya» |
| `utm_source_platform` | platforma (`Search Ads 360`) | tavsiya; bizga kam |
| `utm_term`, `utm_content` | kalit so'z / variant (joy, tugma) | ixtiyoriy |
| `utm_creative_format`, `utm_marketing_tactic` | hozircha hisobotlarda ko'rinmaydi | — |

- Qiymatlar **katta-kichik harfga sezgir** (`google` ≠ `Google`) → hamma joyda kichik harf.
- Yetishmagan parametr → hisobotda `(not set)`; faqat `utm_source` bo'lsa medium `(not set)` → kanal **Unassigned**
  (`channel-grouping-and-ai-traffic.md` §6).
- UTM «Landing page + query string» va «Page path + query string» o'lchovlaridan **olib tashlanadi**, «Page location»da
  qoladi.
- gtag `config`dagi `campaign_source/medium/name/id/term/content` URL'dagi `utm_*`ni **ustidan yozadi** (legacy
  `campaign` obyekti tavsiya etilmaydi).
- Sessiya bitta manbaga ega: sessiya ichida yangi UTM kelsa sessiya manbasi o'zgarmaydi, lekin o'sha eventlarga
  (event-scope atributsiya) yoziladi → **ichki havolalarga UTM qo'ymang** (o'z saytimiz ichidagi bannerlar uchun
  `utm_*` emas, `?ref=`/`?src=` yoki event-parametr).
- 2024-02-08 dan 8 ta platforma-mustaqil «Manual …» o'lchovi (Manual source/medium/campaign/term/ad content/source
  platform/creative format/marketing tactic) va «Manual» hisoboti — UTM qiymatlarini «toza» ko'rish uchun.
- URL builder: `https://ga-dev-tools.google/ga4/campaign-url-builder/` (JS-ilova; Play va iOS variantlari bor).

## 2. Medium → kanal jadvali (shu ro'yxatdan tashqari medium = Unassigned)

| medium | Kanal |
|---|---|
| `referral` / `app` / `link` | Referral |
| `social` (`social-network`, `social-media`, `sm`) | Organic Social |
| `email` | Email |
| `organic` | Organic Search |
| `cpc`/`ppc`/`paid*`/`retargeting` | Paid Search/Social/Video (source ro'yxatda bo'lsa) yoki Paid Other |
| `display`/`banner`/`cpm` | Display |
| `*push`, `*notification*` | Mobile Push Notifications |
| `affiliate`, `audio`, `sms`, `video` | Affiliates, Audio, SMS, Organic Video |
| `ai-assistant` | AI Assistant (GA4 o'zi qo'yadi; biz qo'ymaymiz) |

## 3. ChatGPT va boshqa AI'lar nimani qo'shadi

- ChatGPT havolalarga `utm_source=chatgpt.com` qo'shadi deb keltiriladi (OpenAI «Publishers and Developers FAQ» — 2026-11-08 da
  https://help.openai.com/en/articles/12627856 403 / Atlas-retirement maqolasiga yo'naltiradi; o'qiladigan rasmiy OpenAI
  sahifasi `developers.openai.com/api/docs/bots` UTM haqida hech narsa demaydi → **Tekshirilmagan**; da'vo egasi —
  `../ai_search_geo/openai-chatgpt.md` §3, o'lchov — `../ai_search_geo/analytics-attribution.md` §7; ikkilamchi manbalar:
  2025-06 dan ko'proq havolaga, 2026-10 da qisqa uzilish). `utm_medium` yo'q → GA4'da `chatgpt.com / (not set)` yoki referrer-qoidasi bilan `ai-assistant`
  (`channel-grouping…` §3). Gemini/Claude/Copilot/Perplexity rasmiy UTM qo'shishi haqida hujjat **topilmadi** —
  ular referrer orqali tanilgan.

## 4. Bizning kodda topilganlar (2026-11-08) va natijasi

> **TUZATILDI va DEPLOY 2026-11-08** (uzexam f54155a/3e4e097e/+generator, edustats f87eb19/bffca86, jaysonkhan d0e5d9a): hamma saytlararo havola
> `utm_medium=referral` (source brend nomi — `uzexam`/`edustats`/`jaysonkhan`, domen emas), social-proof CTA sayt ichida → `?ref=`,
> generator medium = kanal turi (`social`/`cpc`/`push`/`referral`), joylashuv `utm_content`. Quyidagi jadval — tuzatishgacha holat (tarix).

| Joy | Hozirgi UTM | GA4'da | Tuzatish |
|---|---|---|---|
| `uzexam/.../universities/detail.html:318` → edustats.uz | `?utm_source=uzexam` | edustats GA4: `uzexam / (not set)` → **Unassigned** | `utm_source=uzexam.uz&utm_medium=referral&utm_campaign=university_detail` |
| `uzexam/.../components/footer.html:101` → ads.uzexam.uz | `utm_source=uzexam&utm_medium=footer` | Unassigned | `utm_medium=referral&utm_campaign=footer` |
| `edustats/.../components/footer.html:25` → ads.uzexam.uz | `utm_source=edustats&utm_medium=footer` | Unassigned | `utm_source=edustats.uz&utm_medium=referral&utm_campaign=footer` |
| `uzexam/.../components/social_proof.html` CTA | `utm_source=uzexam&utm_medium=social_proof&utm_campaign=video_story` | Unassigned | `utm_medium=referral` (saytlararo) yoki ichki bo'lsa UTM'siz |
| Marketing redirect (`apps/marketing`, testlar) | `utm_source=telegram&utm_medium=post` | Unassigned | `utm_medium=social` (kanal posti) yoki `push` (bot xabari) |
| Play install referrer (`mobile_api/family_apps.py`) | `utm_source=uzexam_<app>&utm_medium=app` | Referral (Play tomonida) | OK |
| Admin UTM generator (`templates/admin/utm_generator.html`, botproxy `utm_dashboard`) | erkin matn | — | medium'ni §2 ro'yxatidan **select** qilib, kichik harfga majburlash |

Natija: edustats↔uzexam o'zaro trafik hozir asosan **Unassigned**'da yoki (UTM'siz havolalarda) `edustats.uz /
referral` sifatida ko'rinadi. Tuzatilgandan keyin Traffic acquisition → Session source = `edustats.uz` / `uzexam.uz`
to'liq rasmni beradi (ikkala property'da).

## 5. Bizning standart — YAGONA matritsa ildizda

Jadvalning o'zi (source × medium → **GA4 kanal / Metrika tur**, saytlararo, Telegram kanal/bot-push/Mini App, email, QR, cpc,
ilova) — **[`../cross_tool/utm-standard.md`](../cross_tool/utm-standard.md)**; Metrika papkasi ham shunga havola beradi, admin
UTM-generator select-ro'yxati ham undan olinadi. Qisqa qoidalar (matritsa bilan bir xil):
- `utm_source` = aniq domen/platforma, kichik harf (`uzexam.uz`, `edustats.uz`, `jaysonkhan.com`, `ads.uzexam.uz`, `telegram`,
  `instagram`, `youtube`, `email`); `utm_medium` = faqat matritsadagi qiymat (saytlararo `referral`; Telegram kanal/guruh posti
  `social`; bot xabari/bildirishnoma `push`; email `email`; pullik `cpc`); `utm_campaign` = `yyyymm_mavzu` yoki barqaror joy
  (`footer`, `university_detail`); `utm_content` = element; `utm_id` = marketing `CampaignLink` PK.
- Telegram bot `?start=utm_<kod>` / Mini App `tgWebAppStartParam` → web'ga chiqishda to'liq UTM'ga aylantiriladi (in-app webview
  referrer bermaydi) — `../cross_tool/telegram-attribution.md`.
- Tekshiruv (haftalik): Manual hisoboti → Session manual medium — matritsadan tashqari qiymat bo'lsa, manbasini toping.

## Sources
- https://support.google.com/analytics/answer/10917952
- https://support.google.com/analytics/answer/11242841
- https://developers.google.com/analytics/devguides/collection/ga4/reference/config
- https://ga-dev-tools.google/ga4/campaign-url-builder/
- https://help.openai.com/en/articles/12627856

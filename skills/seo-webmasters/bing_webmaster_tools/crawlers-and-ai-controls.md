# Bing crawler'lari, tasdiqlash, crawl-boshqaruv va AI-kontent nazorati (NOARCHIVE/NOCACHE → AI Training / AI Grounding)

> Holat: 2026-11-08. Manbalar: WMT help `which-crawlers-does-bing-use-8c184ec0`, `how-to-verify-bingbot-3905dc26`,
> `new-ai-preferences-2t1cc16d`, `how-to-permanently-remove-…-37c07477`, `content-removal-cb6c294d`,
> `webmaster-guidelines-30fba23a` §10 (2026-11-06); Bing blog 2023-09-22, 2025-10-15, **2026-10-30**; IETF aipref WG
> va draft-kelley-aipref-training-preference-signal-00; bizning robots.txt/shablonlar (2026-11-08 tekshiruvi).

## 1. Crawler'lar (rasmiy ro'yxat)

| Crawler | Vazifa | UA (qisqartirilgan) |
|---|---|---|
| **Bingbot** | asosiy indeks crawler'i; desktop + mobil; render-dvijok — oxirgi barqaror Edge («Chrome/W.X.Y.Z») | `Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm) Chrome/W.X.Y.Z Safari/537.36`; `Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)`; Android-mobil variant |
| AdIdxBot | Bing Ads reklama/landing sifat-nazorati | `…(compatible; adidxbot/2.0; …)` desktop/mobil |
| BingPreview | sahifa snapshot'lari | bingbot/2.0 satri bilan (!) |
| MicrosoftPreview | Microsoft mahsulotlari uchun snapshot | `…(compatible; MicrosoftPreview/2.0; +https://aka.ms/MicrosoftPreview)…` |
| BingVideoPreview | video preview | `…(compatible; BingVideoPreview/1.0; +https://aka.ms/microsoftbots)…` |

- **Alohida «Copilot crawler» yo'q** — Copilot/grounding Bing indeksidan oziqlanadi; Copilot'ni boshqarish = meta/header
  (pastda). «msnbot» — eski nom, faqat rDNS host-nomlarida qoladi (`msnbot-157-55-33-18.search.msn.com`), UA emas.
- **Tasdiqlash:** UA soxtalanadi → rDNS: IP → `*.search.msn.com` + forward lookup o'sha IP; yoki WMT «Verify Bingbot»
  / `bing.com/toolbox/verify-bingbot`; yoki IP ro'yxati `https://www.bing.com/toolbox/bingbot.json`
  (`creationTime` 2024-01-03; 157.55.39.0/24, 207.46.13.0/24, 40.77.167.0/24, 13.66.139.0/24 …) — **kuniga yangilab
  turing, qattiq kodlamang**. Bizning uzexam crawler-tasdiq (inv. 143, `9c087abd`) shu usulda — egasining Mac'idan
  bot-UA yuborish = SPOOFED → 6 soat ban (xotira `feedback_live_check_no_crawler_ua`).
- Site Scan vositasi bingbot UA bilan, lekin **Bing IP'dan emas** → tasdiqdan o'tmasligi mumkin (qarang
  `recommendations-site-scan-inspection.md` §2).
- Crawl tezligi: robots.txt `Crawl-delay` (ustun) yoki WMT Crawl control (soatlik naqsh). Muammo bo'lsa «How to report
  an issue with Bingbot» help (`how-to-report-an-issue-with-bingbot-25c19802`). HTTPS cipher-suite talablari —
  `https-which-cipher-suites-can-i-use-for-bingbot-2f1ee16d`.

## 2. Direktivalar: nima Bing qidiruvga, nima Copilot/grounding'ga ta'sir qiladi (guidelines §10, 2026-02)

| Direktiva | Bing qidiruv | Copilot / grounding |
|---|---|---|
| robots.txt `Disallow` | crawl'ni to'xtatadi (indeksni emas) | crawl bo'lmasa grounding'ga ham tushmaydi |
| `NOINDEX` (meta / `X-Robots-Tag`) | indeksdan chiqaradi | **Copilot va grounding API natijalaridan ham** |
| `NOARCHIVE` | natijada qoladi | Copilot javoblari va grounding'dan **chiqaradi** (2023-09-22 post: Bing Chat'da ko'rinmaydi, o'qitishga ishlatilmaydi) |
| `NOCACHE` | natijada qoladi | Copilot faqat **URL, title, snippet**'ni ishlatadi → iqtibos chuqurligi pasayadi; Bing: Copilot uchun mo'ljallangan kontentda NOCACHE ishlatmang |
| `nosnippet` / `max-snippet` | snippet cheklanadi | **data-nosnippet / nosnippet — Copilot iqtibos sifatini pasaytiradi** |
| `data-nosnippet` (HTML atribut, 2025-10-15) | belgilangan bo'lak snippet'ga chiqmaydi | AI-javob/xulosaga ham chiqmaydi; sahifa indeks/reytingda qoladi; bir necha soniyadan bir haftagacha (crawl jadvaliga qarab) kuchga kiradi |
| `data-snippet` (guidelines §10'da) | «ko'rsatilishi/iqtibos qilinishi mumkin bo'lgan matnni belgilash» | — (Tekshirilmagan: alohida hujjati yo'q) |
| `max-image-preview`, `max-video-preview` | preview o'lchami | — |

## 3. YANGI — AI Preferences (e'lon 2026-10-30; kuchga kirishi 2027-02-01)

Manba: blog «Your content, your choice…» (Krishna Madhavan) + WMT FAQ `new-ai-preferences-2t1cc16d`.

- **AI Training** (generativ model parametrlarini o'zgartirish uchun ishlatish): robots.txt'da sanoat-umumiy token
  (IETF aipref draft) **sayt/yo'l** darajasida + Microsoft'ning sahifa darajasidagi kengaytmasi (meta/header, robots'dan
  ustun). Qiymatlar: Allow (sukut) / Disallow.
- **AI Grounding** (javob tuzishda kontentdan foydalanish — AI Mode, AI Overviews, Copilot, Microsoft 365): **faqat
  sahifa darajasida** (robots.txt'da yo'q). Qiymatlar: **Allow** (sukut, hech narsa qilish shart emas) /
  **DisallowExtended** (faqat Microsoft-operated yuzalarda ruxsat; **Web IQ va Foundry grounding API** kabi uchinchi
  tomonga berilmaydi) / **Disallow**.
- Training va grounding **mustaqil**; ikkalasi ham Bing qidiruv natijalariga ta'sir qilmaydi; `Allow` robots.txt
  crawl-blokini bekor qilmaydi; litsenziya/to'lov/kafolat bermaydi.
- **Sintaksis:**
  ```
  # robots.txt — faqat AI Training
  User-Agent: __usage_ai-training
  Disallow: /              # yoki Disallow: /example-path/   (Allow: / — ixtiyoriy aniq ruxsat)
  # sahifa darajasi (meta)
  <meta name="Bingbot" content="ai-training:disallow">
  <meta name="Bingbot" content="ai-grounding:disallowextended">
  # HTTP header
  X-Robots-Tag: Bingbot: ai-training:disallow
  X-Robots-Tag: Bingbot: ai-grounding:disallow
  ```
  (`__usage_ai-training` — draft-kelley-aipref-training-preference-signal-00, 2026-10-30, muallif Anthropic'dan
  K. Kelley; Microsoft/Google/Cloudflare minnatdorchilikda; RFC 9309 yo'l-moslash qoidalari; `*` guruhi hisobga olinmaydi.)
- **Jadval (faqat NOARCHIVE/NOCACHE ishlatuvchilar uchun o'tish):** 2026-12-15 — BWT'da vaqtinchalik grounding-afzallik
  ochiladi (shu kungacha NOARCHIVE/NOCACHE ishlatgan saytlar uchun); **2027-02-01** — yangi afzalliklar crawl bilan
  kuchga kiradi; **2027-03-01** — NOARCHIVE/NOCACHE training/grounding uchun **hurmat qilinmaydi** (o'z preferences'ingizni
  shu kungacha e'lon qiling, grounding uchun BWT'da vaqtinchalik yozuv); 2027-09-30 — vaqtinchalik afzalliklar tugaydi.
  Yangi preferences topilgan saytda qolgan NOARCHIVE/NOCACHE e'tiborsiz; vaqtinchalik yozuvsiz sahifalar qayta crawl'gacha
  Allow hisoblanadi.
- IETF aipref WG: `draft-ietf-aipref-vocab` va `-attach` — IESG'ga 2026-08-31 muddat; sintaksis standart yakunlanganda
  o'zgarishi mumkin (Microsoft oldindan xabar beradi).

### Bizning holat (2026-11-08 tekshiruvi)
- Public shablonlarda **NOARCHIVE/NOCACHE yo'q** (faqat uzexam `templates/admin/403|404|500.html` da `NONE,NOARCHIVE` —
  admin xato sahifalari, ahamiyatsiz) → **o'tish-amallari kerak emas**; ikkala afzallik sukut `Allow` — egasining
  2026-10-19 qarori (AI-botlar ochiq, iqtibos olishni xohlaymiz) bilan mos.
- edustats `base.html`: `index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1` — iqtibos uchun
  yaxshi. uzexam robots.txt: AI-javob botlari ochiq (OAI-SearchBot, ChatGPT-User, PerplexityBot, Claude-*, GPTBot,
  ClaudeBot, Google-Extended) umumiy qoidalar bloki bilan; yopiq: anthropic-ai (eski), Bytespider, CCBot,
  Applebot-Extended, Meta-ExternalAgent, **Amazonbot** (IndexNow ishtirokchisi bo'lsa ham — URL ulashish robots'ga
  bog'liq emas, crawl yopiq qoladi; egasi qarori). jaysonkhan robots: Bingbot uchun `Crawl-delay: 1`.
- Agar kelajakda «faqat Microsoft yuzalarida iqtibos, uchinchi tomon agentlarga emas» kerak bo'lsa — faqat
  `ai-grounding:disallowextended` meta/header (2027-02-01'dan kuchga kiradi).

## 4. Olib tashlash (Bing + Copilot)

- Doimiy: 404/410, `NOINDEX`, `X-Robots-Tag: noindex` (PDF/rasm; robots'da yopmang — Bingbot header'ni o'qiy olsin),
  redirect; qayta crawl kerak — darhol emas. Tezlashtirish: IndexNow + yangilangan sitemap.
- Vaqtinchalik: Block URLs (90 kun, < 12 soat). Egasi bo'lmaganlar: Content Removal Tool (o'lik havola / eskirgan nusxa).

## Tekshirilmagan
- `data-snippet` atributining rasmiy spetsifikatsiyasi (faqat guidelines'da bir qator).
- Bingbot IP ro'yxati `creationTime` 2024-01 — amalda yangilanib turadimi.

## Sources
- https://www.bing.com/webmasters/help/which-crawlers-does-bing-use-8c184ec0 · https://www.bing.com/webmasters/help/how-to-verify-bingbot-3905dc26 · https://www.bing.com/toolbox/bingbot.json
- https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a (§8, §10, §21)
- https://blogs.bing.com/webmaster/september-2023/Announcing-new-options-for-webmasters-to-control-usage-of-their-content-in-Bing-Chat (2023-09-22)
- https://blogs.bing.com/webmaster/2025/10/Bing-Introduces-Support-for-the-data-nosnippet-HTML-Attribute/ (2025-10-15)
- https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/ (2026-10-30) · https://www.bing.com/webmasters/help/new-ai-preferences-2t1cc16d
- https://datatracker.ietf.org/wg/aipref/about/ · https://datatracker.ietf.org/doc/draft-kelley-aipref-training-preference-signal/
- https://www.bing.com/webmasters/help/how-to-permanently-remove-a-url-or-page-from-bing-or-copilot-37c07477 · https://www.bing.com/webmasters/help/content-removal-cb6c294d · https://www.bing.com/webmasters/help/block-urls-264e560b

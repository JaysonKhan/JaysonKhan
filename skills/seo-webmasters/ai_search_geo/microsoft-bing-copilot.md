# Microsoft Bing / Copilot: AI Performance hisoboti, iqtibos-nazorati, crawler'lar

> Holat: **2026-11-08**. Manbalar: Bing Webmaster blog (statik, fetch bilan o'qildi), Bing Webmaster help (JS-sahifalar — Chrome orqali o'qildi),
> Microsoft Learn (Clarity), Microsoft Advertising blog. IndexNow tafsiloti — `../bing_webmaster_tools/` papkasi. O'z so'zimiz bilan.

## 1. Vaqt-chizig'i (2025–2026)

| Sana | O'zgarish | Manba |
|---|---|---|
| 2025-03-18 | Copilot (yordamchi) Bing Webmaster Tools ichida hammaga | https://blogs.bing.com/webmaster/ (ro'yxat) |
| 2025-07-31 | «Sitemaps in AI-powered search»: `lastmod` aniq bo'lsin, `changefreq/priority` e'tiborsiz; IndexNow = real-vaqt to'ldiruvchi; yangiliklar AI-javoblarga tezroq tushadi | https://blogs.bing.com/webmaster/2025/7/Keeping-Content-Discoverable-with-Sitemaps-in-AI-Powered-Search/ |
| 2025-10-08 | Microsoft Advertising: «Optimizing your content for inclusion in AI search answers» — tuzilma, JSON-LD, xatolar | https://about.ads.microsoft.com/en/blog/post/october-2025/optimizing-your-content-for-inclusion-in-ai-search-answers |
| 2025-10-15 | **`data-nosnippet` qo'llab-quvvatlanadi** — belgilangan matn snippet'dan ham, **AI-javob va AI-xulosalardan** (Copilot, Bing) ham chiqadi; indeks/ranking saqlanadi | https://blogs.bing.com/webmaster/2025/10/Bing-Introduces-Support-for-the-data-nosnippet-HTML-Attribute/ |
| 2025-11-20 | «How AI Search Is Changing the Way Conversions are Measured»: klikdan tashqari ko'rsatish/iqtibos signallari; Clarity AI-referral'ni to'g'ridan-to'g'ri ko'rsatadi (1 200 sayt: +155 % 8 oyda, lekin <1 % tashrif) | https://blogs.bing.com/webmaster/2025/11/How-AI-Search-Is-Changing… |
| **2026-02-10** | **AI Performance** (Public Preview) — Copilot + Bing AI-xulosalari + tanlangan hamkor-integratsiyalar bo'yicha iqtiboslar | https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/ |
| 2026-03-24 | Grounding query ↔ page mapping (ikkilamchi: blog.mean.ceo; help-sahifada tasdiqlangan funksiya) | https://www.bing.com/webmasters/help/ai-performance-9f8e7d6c |
| 2026-06-16 | Intents, Topics, Citation Share, Compare preview'lari (blogdagi «Related stories»; help-sahifada FAQ) | o'sha help |
| **2026-10-13** | **Topics Portfolio (Beta)** — mavzu-klasterlar, Topic Size, Sites Cited, Opportunity Queries; faqat yetarli ma'lumotli saytlarda | https://blogs.bing.com/webmaster/2026/10/introducing-topics-portfolio-beta-in-ai-performance/ |

## 2. AI Performance — nima o'lchaydi, nima YO'Q

Manba: help-sahifa (Chrome, 2026-11-08) + blog 02-10.
- Metrikalar: **Total Citations** (kontent AI-javobda ko'rinadigan manba sifatida ko'rsatilgan soni), **Avg. Cited Pages** (kuniga o'rtacha unikal sahifa),
  **Grounding queries** (AI kontentni olishda ishlatgan qisqa iboralar — **to'liq prompt emas**, namuna), sahifa-kesimi, vaqt-chizig'i, Compare.
- Yo'q: **klik/trafik**, ranking/authority, ChatGPT va boshqa tashqi yordamchilar («select partner AI integrations» kimligi aytilmaydi).
- Ma'lumot **namuna** (sampled), kunlik yangilanadi, ko'rinishlar orasida jami farq qilishi mumkin; kam faollikdagi saytda grounding query ko'rinmasligi «jazo emas».
- Intent-taksonomiya: Informational, Media, Navigational, Commercial, Learn and Solve, Research, Live Event, Local, Comparison, Planning, Utility, Creation, Conversational, Other.
- **Citation Share** = shu grounding query bo'yicha barcha iqtiboslar ichida bizning ulush (raqobatchi domenlar ko'rsatilmaydi).
- URL: `https://www.bing.com/webmasters/aiperformance?siteUrl=https%3A%2F%2F<domain>%2F`; eksport CSV/Excel.

**Bizda (2026-11-08, 3 oy 08.08–05.11):** uzexam **17,2 ming iqtibos**, 24 o'rtacha sahifa/kun, 141 grounding query — asosiy: «ingliz tilidan testlar» (1,6K, ulush 11,8 %),
«ingliz tili test» (670, 20,8 %), IELTS reading passage nomlari («the origins of tennis ielts reading» 552, **73,2 %** ulush), «biologiya fanidan testlar» (292);
Topic Portfolio tabi bor. edustats **1,1 ming**, 4 sahifa/kun, 6 query («bulung'ur tumani 18-maktab» 84, «yangi asr universiteti» 16, «diplomatiya universiteti
kirish ballari 2025» 8 — ulush 100 %). jaysonkhan tekshirilmadi.

## 3. Copilot'dan chiqarish / cheklash
- `data-nosnippet` (2025-10) — AI-javobdan ham chiqaradi; `nosnippet` — snippet va preview yo'q (AI haqida aniq aytilmagan).
- Doimiy olib tashlash: 404/410 yoki `<meta name="robots" content="noindex">`, PDF/rasm uchun `X-Robots-Tag: noindex` (robots.txt'da yopmang — header ko'rinmaydi);
  Bing-indeks + «Copilot experiences that rely on Bing's index» birga yangilanadi; darhol yo'q — Block URLs vositasi 90 kun yashiradi; IndexNow/sitemap aniqlashni tezlatadi —
  https://www.bing.com/webmasters/help/how-to-permanently-remove-a-url-or-page-from-bing-or-copilot-37c07477
- AI Performance «robots.txt va boshqa nazoratlarga hurmat qiladi» — faqat indeksga yaroqli kontent iqtibos oladi.

## 4. Crawler'lar
Manba: https://www.bing.com/webmasters/help/which-crawlers-does-bing-use-8c184ec0 (Chrome). Bingbot (asosiy, Edge render), AdIdxBot (reklama), BingPreview
(snapshot), MicrosoftPreview (`MicrosoftPreview/2.0`, Microsoft mahsulotlari uchun snapshot), BingVideoPreview. **Copilot uchun alohida crawler yo'q** —
Copilot Bing-indeksni ishlatadi; tasdiq: UA soxta bo'lishi mumkin → Verify Bingbot vositasi / `bingbot.json` / rDNS `*.search.msn.com` (uzexam `crawlers.py`).

## 5. Microsoft Clarity — AI-kanal (bepul analitika, o'rnatilmagan)
Manba: https://learn.microsoft.com/en-us/clarity/insights/ai-channel-group (ms.date 2025-09-23, yangilangan 2025-12-05). Kanal-guruhlar **AIPlatform** (organik
AI-havola) va **PaidAIPlatform** (AI ichidagi reklama); manbalar: Claude, Microsoft Copilot, Gemini, ChatGPT, Perplexity — **faqat standalone saytlari**
(copilot.microsoft.com, chatgpt.com…); qidiruvga o'rnatilgan AI (Bing/Google AI) kirmaydi; referer yashirilsa Direct. Bizda Clarity yo'q — xohlasak
Metrika/GA4 o'rniga emas, qo'shimcha (egasi qarori).

## 6. Bizning holat / tavsiya
- Bing Webmaster'da uchala sayt verifikatsiyalangan (SEO memory). AI Performance uzexam uchun eng boy AI-ko'rinish manbai — haftalik ko'rish
  ([our-sites-audit-weekly.md](our-sites-audit-weekly.md)).
- IELTS reading-passage nomlari bo'yicha 25–73 % ulush — Copilot bizni IELTS reading mocklari uchun manba deb biladi; inglizcha IELTS/SAT savollarida
  ChatGPT/Perplexity 0/3 edi (GEO-hisobot) → Bing/Copilot bu bo'shliqni yopadi.
- `data-nosnippet`ni pullik javob-kalitlari/yechimlar atrofida ishlatish mumkin (Google + Bing ikkalasi tan oladi) — kontent-himoya uchun nomzod, SEO-ta'sirini oldin o'lchang.

## 7. Tekshirilmagan
- «Select partner AI integrations» ro'yxati (ChatGPT Bing-hamkor — OpenAI help shuni aytadi, Microsoft aytmaydi).
- Copilot referer qiymatlari (`copilot.microsoft.com`, `bing.com/copilotsearch`) rasmiy hujjatda yo'q; loglarda 8 kunda `copilot.microsoft.com` 1 so'rov (edustats favicon).

## Sources
blogs.bing.com (2025/7, 2025/10, 2025/11, 2026/2, 2026/10, index) · bing.com/webmasters/help (ai-performance-9f8e7d6c, which-crawlers-8c184ec0, remove-…-37c07477; Chrome) ·
learn.microsoft.com/clarity/insights/ai-channel-group · about.ads.microsoft.com 2025-10 post. Ikkilamchi: SMX Munich 2025 «schema helps our LLMs» (Canel) — [structured-data-indexnow.md](structured-data-indexnow.md).

# Bing Webmaster Tools — changelog (papka tarixi + Bing xronologiyasi)

> Holat: 2026-11-08. Yuqorida — shu papkaga kiritilgan o'zgarishlar; pastda — Bing/IndexNow/Clarity yangiliklarining
> sanali ro'yxati (eng yangisi birinchi). **Qalin** = bizning saytlarga bevosita ta'sir qiladi.

## Papka tarixi

- **2026-11-30 — haftalik sync.** Webmaster va Search bloglarida yangi post yo'q (oxirgilari 10-13 va 11-11); «changed» 12 tasi — ikkilamchi
  saytlar, o'qilmadi. Kabinetga kirilmadi (Chrome'da sessiya yo'q, 2-hafta).

- **2026-11-23 — haftalik sync.** Bing blog: **Web IQ umumiy foydalanishga chiqdi (2026-11-17)** — AI-agentlar uchun Bing grounding API
  (2026-06-02 e'lon qilingan). Webmaster tomonida yangi hisobot/tugma yo'q; bizga ta'siri — faqat AI-iqtiboslar manbalari ko'payishi
  mumkin. `turn-ai-answers-on-or-off` posti (11-11) sync'da «removed» — JS sahifa, Chrome'da qayta tekshirish kerak. Kabinetga kirilmadi
  (Chrome'da Bing sessiyasi chiqib ketgan; OAuth tanlov egasida).

- **2026-11-08 — initial import.** 25 ta rasmiy help-sahifa (Chrome), 26 ta Bing Webmaster/Search blog posti,
  2 ta Microsoft Advertising posti, indexnow.org (3 sahifa + searchengines.json), Learn (Webmaster API 6, Clarity 5,
  lifecycle 1), IETF (2), microsoft.com/webiq, 16 ta ikkilamchi maqola o'qildi; uchala saytning WMT hisobotlari
  (home, Recommendations, AI Performance + Topics Portfolio, IndexNow + Insights, Search Performance) 2026-11-06
  holatida yozib olindi. 10 mavzu-fayl + README + manifest.

- **2026-11-16 — haftalik yangilash.** Bing Search blog 2026-11-11 (AI-javoblarni o'chirish: kengaytma + `-ai` operatori) xronologiyaga va
  `search-performance-and-ai-attribution.md` §2 ga; jonli raqamlar (AI Performance 30D, Recommendations) `ai-performance.md` §5 ga.
  Jonli kuzatuv: Search Performance «7D» tanlovi aslida 5 kunlik oynani ko'rsatadi (09.11–13.11 vs 02.11–06.11); Recommendations sahifasi
  `/webmasters/seoreports` (eski `/recommendations` — «No pages found»); sahifa ba'zan «momentary issue» beradi — qayta yuklash yetadi.

## Bing / IndexNow / Clarity xronologiyasi (2024 → 2026)

| Sana | Nima | Manba | Bizga |
|---|---|---|---|
| 2026-11-11 | Bing'da AI-javoblarni o'chirish tanlovi: «Microsoft Bing AI Search Choice» kengaytmasi (preview, Chrome/Edge; Bing'ni default qiladi) va `-ai` so'rov-operatori | https://blogs.bing.com/search/2026/11/your-choice-turn-ai-answers-on-or-off-in-bing | AI-iqtiboslar/Web-kliklar nisbatiga kichik ta'sir; amal yo'q |
| **2026-10-30** | **AI Preferences e'loni**: robots.txt `__usage_ai-training` (IETF draft bilan), sahifa darajasida `ai-training` va **yangi `ai-grounding` (Allow / DisallowExtended / Disallow)**; NOARCHIVE/NOCACHE o'rnini bosadi; jadval 2026-12-15 / **2027-02-01** / 2027-03-01 / 2027-09-30 | https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/ · help `new-ai-preferences-2t1cc16d` | NOARCHIVE/NOCACHE ishlatmaymiz → amal yo'q; sukut Allow |
| 2026-10-13 | **Topics Portfolio (Beta)** AI Performance'da: mavzular (Topic Size / Sites Cited / Queries) + Opportunity Queries (diapazonlar), 1–3 oy, faqat yetarli ma'lumotda | https://blogs.bing.com/webmaster/2026/10/introducing-topics-portfolio-beta-in-ai-performance/ | uzexam: 7 mavzu, 50 opportunity (duolingo english test 5K–10K) |
| 2026-08-31 | **SOAP/POX Webmaster API o'chirildi → JSON/REST** | help `soap-pox-api-deprecation-s0appox01` | API ishlatmaymiz |
| 2026-06-16 | **AI Performance: Intents, Topics, Citation Share, Compare** (preview, global) | https://blogs.bing.com/search/June-2026/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare | Citation Share — asosiy haftalik metrika |
| 2026-06-02 | **Web IQ** — AI-agentlar uchun Bing grounding API'lari (REST+MCP, Browse $1 / Web $7 per 1k) | https://blogs.bing.com/search/June-2026/Announcing-Microsoft-Web-IQ · microsoft.com/webiq | Indeks = AI-manba bo'lish; DisallowExtended bilan boshqariladi |
| 2026-05-13 | Clarity **AI Visibility → Citations GA** (BWT/GSC orqali tasdiq; Share of authority, AI referral %) | docs 2026-09-12; ppc.land 2026-05-14 | Clarity o'rnatilsa — ikkinchi iqtibos manbai |
| 2026-05-12 | WMT http/https bitta mulk (Madhavan) | SER 41299 | ta'sir yo'q |
| 2026-04-28 | SEO Week: 4 AI-funksiya preview (citation share, intent, topic, GEO recs) | SER 41227 | — |
| 2026-03-23 | AI Performance **Grounding Query ↔ Page mapping** | Microsoft Ads blog | — |
| **2026-02 (≈25)** | **Webmaster Guidelines qayta yozildi**: Copilot + grounding API qamrovi, GEO, prompt injection, «Automatically Generated Content at Scale», NOARCHIVE/NOCACHE ta'siri | help `webmaster-guidelines-30fba23a`; SEJ 2026-02-27 | title/description qoidalari bizning Recommendations'dagi xatolar bilan bog'liq |
| **2026-02-10** | **AI Performance public preview** (citations, grounding queries, pages) | https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/ | uzexam 17.2K iqtibos/90 kun |
| 2025-12-19 | Dublikat kontent va AI-qidiruv (jazo yo'q, signal bo'linadi; AI bittasini tanlaydi) | https://blogs.bing.com/webmaster/2025/12/Does-Duplicate-Content-Hurt-SEO-and-AI-Search-Visibility/ | /q/ dublikat stem'lar, canonical |
| 2025-11 | 2019 batch-API postiga izoh: **IndexNow — asosiy usul**, Adaptive URL Submission «advanced» uchun qoladi | https://blogs.bing.com/webmaster/june-2019/bingbot-Series-Introducing-Batch-mode-for-Adaptive-URL-submission-API | — |
| 2025-11-20 | AI-qidiruv konversiya o'lchovini o'zgartiradi (zero-click; impressions/citations; Clarity AI referral +155 %) | https://blogs.bing.com/webmaster/2025/11/How-AI-Search-Is-Changing%E2%80%AFthe%E2%80%AFWay%E2%80%AFConversions%E2%80%AFare-Measured/ | o'lchov falsafasi |
| 2025-10-15 | **`data-nosnippet`** qo'llab-quvvatlanadi (snippet + AI-javoblardan bo'lak chiqarish) | https://blogs.bing.com/webmaster/2025/10/Bing-Introduces-Support-for-the-data-nosnippet-HTML-Attribute/ | ishlatmaymiz (iqtibos xohlaymiz) |
| 2025-10-08 | Microsoft Ads: «Optimizing your content for inclusion in AI search answers» (snippable, JSON-LD, xatolar) | https://about.ads.microsoft.com/en/blog/post/october-2025/optimizing-your-content-for-inclusion-in-ai-search-answers | qo'llanma shabloni |
| 2025-08-29 | Clarity **AIPlatform / PaidAIPlatform** kanallari (ChatGPT, Claude, Copilot, Gemini, Perplexity) | https://clarity.microsoft.com/blog/ai-channel-groups/ | AI-trafik atributsiyasi |
| 2025-08-11 | **Bing Search API'lari o'chirildi** → Grounding with Bing Search | Learn lifecycle | SERP-API skriptlari yo'q |
| 2025-07-31 | Sitemap'lar AI-qidiruvda: `lastmod` ISO 8601 (vaqt bilan), changefreq/priority e'tiborsiz, kuniga ≥ 1 o'qish, IndexNow bilan to'ldiruvchi | https://blogs.bing.com/webmaster/2025/7/Keeping-Content-Discoverable-with-Sitemaps-in-AI-Powered-Search/ | sitemap lastmod intizomi |
| 2025-07-31 | Canel (X): «Optimize for AI Search by following SEO guidelines» | SER 2025-08-01 | — |
| 2025-06-17 | «Start using BWT» — vositalar sharhi (GSC import, 16 oy, Site Scan, Robots tester, Crawl control) | https://blogs.bing.com/webmaster/2025/6/Start-Using-Bing-Webmaster-Tools-to-Improve-Your-Site-Visibility/ | — |
| 2025-06 (≈09) | **PubHub retired** (yangi arizalar yo'q); yangiliklar indeksi avtomatik | SER 39552; help bannerlari | ta'sir yo'q |
| 2025-05-19 | IndexNow: Shopify / Milestone / Amazon (iyun) qo'shiladi; Shopping/Ads uchun IndexNow + Product schema | ikki blog post | — |
| 2025-04-02 | Microsoft Accelerate: AI-qidiruv — kamroq, lekin qimmatroq kliklar | blog | — |
| 2025-03-20 | Canel (SMX Munich): schema Copilot LLM'lariga yordam beradi; IndexNow | SER 39093 | JSON-LD saqlansin |
| 2025-03-18 | **Copilot in WMT hammaga** (faqat ingliz); Search Performance 16 oy + Compare sharhi | ikki blog post | — |
| 2024-12-12 | IndexNow > 3.5 mlrd URL/kun; GoDaddy, Internet Archive, Condé Nast | blog | — |
| 2024-10-29 | **«Batch mode is not recommended…»** tavsiyasi WMT'da ko'rina boshladi (Moderate); Canel: kunlik paket kerak emas | SER 38293 | uzexam 2026-10-25 soatlikka o'tdi; edustats hali emas |
| 2024-10-16/17 | Search Performance **16 oy**; Insights → **Recommendations**; Copilot in WMT yopiq preview; Copilot kliklari alohida ko'rsatilmaydi | bloglar; SER 38246 | — |
| 2024-09-12 | IndexNow: qachon xabar berish (sayt turlari bo'yicha; UGC inkremental jadval) | blog | — |
| 2024-08-20 | BWT vs GSC: BWT performance chat/Copilot, news, images, videos, KP'ni qamraydi | blog | «Web and Chat» talqini |
| 2024-03-21 | Pubcon: Top Insights, IndexNow Insights, Yep/Ahrefs IndexNow'da, navigatsiya | blog | — |
| 2024-03-03 | **IndexNow Insights** (submitted/crawled/indexed, 1 000 URL, Important URLs Missing, xato toifalari) | blog | haftalik ko'rish |
| 2023-09-22 | Bing Chat uchun NOCACHE / NOARCHIVE (2027-03-01'gacha amal qiladi) | blog | — |
| 2020-12-14 | Clarity ↔ WMT (WMT ichidan ro'yxatdan o'tish) | blog | — |

### 2026-11-08 (kech) — tekshiruv-tuzatishlar
- Web IQ da'volari aniq matnga keltirildi («sub-165ms p95», «nearly 2.5×»; token-% matnda yo'q; GDSAT raqamsiz).
- data-nosnippet kuchga kirish muddati: «bir necha soniyadan bir haftagacha (crawl jadvaliga qarab)».
- Clarity Bot Activity: CDN-integratsiya talab qiladi; bizda CDN yo'q → mavjud emas. (Tuzatish 11-08: oldingi «egasi Bunny CDN qo'shgan» yozuvi xato — egasi Bunzy blog-xizmatini nazarda tutgan.)
- `snapshots/` — 3 ta JS-render help-sahifaning matn-snapshoti; manifestga `snapshot` maydoni.
- Sarlavha uslubi: «As of» → «Holat:», «Manbalar» → «Sources» (6 papka bir xil).

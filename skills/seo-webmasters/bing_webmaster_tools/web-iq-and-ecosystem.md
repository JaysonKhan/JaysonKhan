# Web IQ (grounding API'lar), Bing Search API o'chirilishi, PubHub, http/https mulk — ekotizim yangiliklari

> Holat: 2026-11-08. Manbalar: Bing blog 2026-06-02 (Web IQ), microsoft.com/webiq, Learn lifecycle (Bing Search API
> retirement), WMT help `pubhub-publisher-guidelines-32ce5239` va `bing-news-pubhub-support-e85a0280`, SER 2025-06-09,
> SEJ/SEL 2026-06-02, WMT bosh sahifa kartalari (2026-11-06).

## 1. Microsoft Web IQ — nima u va bizga nega muhim

- **E'lon:** 2026-06-02 (Knut Risvik, Distinguished Engineer, Bing blog). «AI tizimlari uchun qidiruv tizimi»: Bing
  indeksiga asoslangan **grounding/qidiruv API'lari agentlar uchun** — to'liq sahifa emas, **passage'lar va
  «structured evidence» obyektlari** qaytaradi (token tejaydi). Qatlamlar: Bing indeksi → model qatlami (ochiq-manba
  embedding, ranking) → DiskANN asosidagi retrieval → orkestratsiya (query talqini, fan-out, merge, evidence).
  Da'volar (blog 2026-06-02): p95 < 165 ms («sub-165ms p95 latency»), «nearly 2.5×» tezroq (ichki solishtirish, oldingi
  raqobatchi-kohortaga nisbatan); token tejash — faqat grafikda («fewer tokens in, better answers out»), raqam matnda yo'q;
  «GDSAT» (grounding satisfaction) — postda metrika sifatida ta'riflangan («consistently achieves higher grounding
  satisfaction»), lekin raqamli qiymat matnda yo'q (faqat ustunli grafik) — foiz/raqam sifatida Tekshirilmagan.
- **Mahsulot sahifasi (microsoft.com/webiq):** API'lar — Browse, Web, News, Images, Video; **REST va MCP**; narx
  (1 000 chaqiruvga): Browse **$1**, Web/News/Images/Video **$7**; Azure mijozlari (Xitoydan tashqari), maqsad va
  hisob tarixiga qarab; litsenziyalangan uzun-format kontent (nashriyot kelishuvlari) alohida.
- **Nashriyot nazorati:** robots.txt va Microsoft taniydigan boshqa publisher-signallarini hurmat qiladi; IETF bilan
  standartlar ustida ish. **2026-10-30 AI Preferences** bilan bog'liq: `ai-grounding:disallowextended` — kontent
  Microsoft yuzalarida (Copilot, AI Mode, AI Overviews, M365) ishlatiladi, lekin **Web IQ va Foundry grounding API**
  orqali uchinchi tomonga **berilmaydi** (2027-02-01'dan kuchga kiradi) — qarang `crawlers-and-ai-controls.md` §3.
- **Bizga ahamiyati:** Bing indeksida yaxshi turish = Copilot'dan tashqari **ko'plab uchinchi tomon agentlar** ham
  bizni manba qilishi (Microsoft Ads blogi 2026-03-23: «Microsoft grounding powers nearly every major AI assistant on
  the market» — Microsoft da'vosi). Biz iqtibos olishni xohlaymiz → sukut `Allow` qoladi; o'lchov — WMT AI
  Performance («Partners» qamrovida, hamkorlar nomlanmaydi).
- Tarix: **Bing Search API'lari 2025-08-11'da o'chirilgan** (Learn lifecycle, 2025-05-15 e'lon) → «Grounding with Bing
  Search» (Azure AI Agents) → endi Web IQ (Grounding with Bing mavjud mijozlarda qoladi). Xom qidiruv natijasi API
  sifatida endi yo'q — Bing'dan «SERP olish» skriptlari ishlamaydi.

## 2. PubHub (Bing News) — tugatilgan

- 2016'da alohida portal → 2022'da WMT ichiga → **2025-06: yangi arizalar qabul qilinmaydi** (SER 2025-06-09, help
  `pubhub-deprecation-9e8ed542` — 2026-11-06'da bu sahifa **xato sahifasi** qaytaradi). Hozir help-sahifalarda
  banner: «Bing PubHub is retired» (publisher-guidelines) / «is being retired» (support). WMT bosh sahifasida «Reach
  millions with Bing PubHub» kartasi va `/webmasters/pubhub` yo'li hamon ko'rinadi — eskirgan UI.
- Yangiliklar indeksiga kiritish endi **avtomatik** (avtoritet, originallik, dolzarblik, yangilik, joy, til); a'zolik
  reytingga ta'sir qilmasdi; thumbnail — Open Graph. Bizning saytlar yangilik emas — ahamiyatsiz; uzexam `/blog/`
  uchun ham amal kerak emas (OG teglari bor).

## 3. http / https — bitta mulk

Krishna Madhavan (2026-05-12, SER): WMT http va https'ni **farqlamaydi**, bitta mulk; https kutiladi, bo'lmasa http
yoki boshqa portga tushadi; GSC'dan import qilingan ikkala variant birlashadi; http/https'da turli kontent «juda kam
va muammoli». Bizda hammasi https + 301 — ta'sir yo'q; GSC'da esa URL-prefiks mulklar alohida (boshqa papka).

## 4. Boshqa 2025–2026 ekotizim belgilari

- **Monetizatsiya piloti** (bosh sahifa kartasi 2026-11-06): «Monetize your site with Microsoft» — saytga mos reklama;
  tafsilot sahifasi o'qilmadi (Tekshirilmagan).
- **Dynamic search ads** — Bing indeksidagi sahifalardan avtomatik reklama (Microsoft Advertising).
- **Bing Places** — lokal bizneslar uchun (AI Performance posti tavsiya qiladi); bizga tegishli emas.
- Blog yangiliklari uchun kuzatish nuqtalari: https://blogs.bing.com/webmaster (webmaster), https://blogs.bing.com/search
  (ba'zi muhim e'lonlar — Web IQ, AI Preferences, iyun-2026 AI insights — **search** blogida chiqqan!) va WMT bosh
  sahifadagi «Latest updates» karuseli (5 slayd).

## Tekshirilmagan
- Web IQ'ning amaldagi hamkorlari va AI Performance «partners» ro'yxati — oshkor emas.
- PubHub to'liq o'chirilish sanasi (faqat «retired» banneri).
- Monetizatsiya pilotining shartlari.

## Sources
- https://blogs.bing.com/search/June-2026/Announcing-Microsoft-Web-IQ (2026-06-02) · https://www.microsoft.com/en-us/webiq
- https://learn.microsoft.com/en-us/lifecycle/announcements/bing-search-api-retirement (2025-05-15; o'chirilish 2025-08-11)
- https://www.bing.com/webmasters/help/pubhub-publisher-guidelines-32ce5239 · https://www.bing.com/webmasters/help/bing-news-pubhub-support-e85a0280
- Ikkilamchi: https://searchenginejournal.com/microsoft-web-iq-gives-ai-agents-bing-grounding-apis/577736/ (2026-06-02) · https://searchengineland.com/microsoft-releases-web-iq-powered-by-bing-but-designed-for-how-ai-agents-search-479194 (2026-06) · https://www.seroundtable.com/bing-pubhub-retired-39552.html (2025-06-09) · https://www.seroundtable.com/bing-webmaster-tools-http-and-https-41299.html (2026-05-12)
- https://about.ads.microsoft.com/en/blog/post/march-2026/the-ai-performance-dashboard-your-view-into-where-your-brand-appears-across-the-ai-web (2026-03-23)

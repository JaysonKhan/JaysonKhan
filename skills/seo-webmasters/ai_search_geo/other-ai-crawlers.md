# Boshqa AI-crawler'lar: Apple, Common Crawl, Meta, Amazon, Bytespider, ShapBot va boshqalar

> Holat: **2026-11-08**. Har operator o'z hujjati bo'yicha; Bytespider rasmiy sahifasi topilmadi (Tekshirilmagan). O'z so'zimiz bilan.
> Qoida (RFC 9309, uzexam robots sarlavhasi): crawler **faqat eng aniq mos guruhni** o'qiydi, `*`ni e'tiborsiz qoldiradi — nomlangan guruhga to'liq qoida-blok kerak.

## 1. Jadval

| Operator / token | Vazifa | robots.txt | Tasdiq | Bizning robots (uz / edu / jk) | Manba |
|---|---|---|---|---|---|
| **Applebot** | Spotlight/Siri/Safari qidiruvi; **AI-javoblarga kontekst** ham; Apple Intelligence o'qitishi ham mumkin | Rioya; Applebot qoidasi yo'q bo'lsa **Googlebot qoidalariga tushadi**; `Crawl-delay` e'tiborsiz; render qiladi (CSS/JS yopmang) | rDNS `*.applebot.apple.com` yoki `applebot.json` | ochiq / ochiq / ochiq | https://support.apple.com/en-us/119829 (2026-09-04) |
| **Applebot-Extended** | Faqat token: Apple'ning umumiy generativ modellarini **o'qitish**dan opt-out; crawl qilmaydi; qidiruvga ta'sir yo'q | `Disallow /` = o'qitishdan chiqish | — | **yopiq** / ochiq / (yo'q=ochiq) | o'sha |
| Apple sahifa-nazorati | `nosnippet` → AI-javobdan chiqadi (qidiruvda qoladi); JSON-LD `isAccessibleForFree:false` → AI-kontekst emas; `X-Robots-Tag: applebot: nosnippet` | | | uzexam IELTS paywall markup bor | o'sha |
| **CCBot** (Common Crawl) | Ochiq web-arxiv (tadqiqot; sayt AI-o'qitishni aytmaydi — ko'p LLM'lar CC datasetlarini ishlatishi umumiy ma'lum, **ikkilamchi**) | Rioya; `Crawl-delay` qo'llanadi; so'rovlar orasida bir necha soniya; opt-out registry | rDNS `*.crawl.commoncrawl.org`; IPv4 3.41.188.32/29, 18.97.9.168/29, 18.97.14.80/29, 18.97.14.88/30; IPv6 2600:1f28:365:8000::/56 (2026-08-11); `index.commoncrawl.org/ccbot.json` | **yopiq** / ochiq / ochiq | https://commoncrawl.org/ccbot · https://commoncrawl.org/faq |
| **facebookexternalhit** `facebookexternalhit/1.1` | Facebook/Instagram/Messenger havola-preview | Xavfsizlik-tekshiruvi uchun chetlab o'tishi mumkin | UA/IP allowlist (IP e'lon qilinmaydi) | ochiq | https://developers.facebook.com/docs/sharing/webmasters/web-crawlers |
| **Meta-WebIndexer** `meta-webindexer/1.1` | **Meta AI qidiruvi** uchun indeks; ruxsat = Meta AI javoblarida iqtibos/havola | robots bilan | — | yopilmagan (uchalasida) — lekin edustats'da 2026-08 da robots+nofollow'ni mensimay 33k `/login?next=` yutgan (commit 5a510ba) | o'sha |
| **Meta-ExternalAgent** `meta-externalagent/1.1` | Asos-model **o'qitish** / mahsulot yaxshilash | robots bilan (24 soat kesh) | — | **yopiq** / ochiq / ochiq | o'sha |
| **Meta-ExternalFetcher** | Foydalanuvchi so'ragan havolani olish (agentik) | **Chetlab o'tishi mumkin** | — | — | o'sha |
| Meta-ExternalAds | Reklama-mahsulotlar uchun crawl | robots bilan | — | — | o'sha |
| **Amazonbot** | Amazon xizmatlari; **AI-o'qitishga ham** ishlatilishi mumkin | RFC 9309; robots **30 kun** keshlanadi; `Crawl-delay` yo'q; `noarchive` meta = o'qitishda ishlatma; `nofollow`/`noindex` hurmat | IP-ro'yxatlar (`/amazonbot/ip-addresses/` va h.k.) | **yopiq** / ochiq / ochiq | https://developer.amazon.com/amazonbot (2026-10-26) |
| Amzn-SearchBot / Amzn-User | Alexa va qidiruv / jonli so'rov (o'qitish uchun emas; Amzn-User robots'ga to'liq bo'ysunmasligi mumkin) | | alohida IP-ro'yxat | sozlanmagan (= `*`) | o'sha |
| **Bytespider** (ByteDance) | Rasmiy sahifa topilmadi; ikkilamchi manbalar: robots'ga «rioya qiladi» deb yozilgan (zhanzhang.toutiao.com), lekin bajarmaslik holatlari ko'p; verifikatsiya usuli yo'q | **Tekshirilmagan** | yo'q | **yopiq** / **yopiq** / **yopiq** | ikkilamchi: ppc.land/bytespider |
| ShapBot (Parallel) | AI-qidiruv indeksi; hujjati robots'ga rioya deydi, prod'da 7 kunda robots.txt 0 marta, headless, `/q/` 3 116 | — | `shapbot.json` + Web Bot Auth | uzexam **DENIED_UA** (2026-11-03) | uzexam CRAWLER-POLICY §2, §8 |
| DuckAssistBot / DuckDuckBot | DuckDuckGo AI-javoblar / qidiruv | — | IP-ro'yxat `duckduckgo.com/duckassistbot.json` | ochiq (`*`) | uzexam `crawlers.py` |
| Grok/xAI, Kimi, Qwen, YouBot, Lightpanda | Prod'da ko'rilgan, rasmiy hujjat o'rganilmadi; Lightpanda headless 2026-11-07 dan uzexam DENIED | — | — | — | CRAWLER-POLICY §2, CLAUDE.md inv. 143 |

## 2. Xulosalar bizga
- **Siyosat farqi**: uzexam «o'qitish/dataset-botlar» (CCBot, Meta-ExternalAgent, Amazonbot, Applebot-Extended, anthropic-ai) yopiq, lekin GPTBot/ClaudeBot/Google-Extended
  ochiq (egasi 10-19); **edustats va jaysonkhan** CCBot/Meta/Applebot-Extended'ni ham ochiq qoldirgan. Bu ataylabmi — egasi tasdiqlasin (edustats
  `seo_views.py` izohi «AI answer engines — we WANT them», lekin CCBot/meta-externalagent javob-bot emas, o'qitish-botlar).
- Meta-WebIndexer'ni yopmang — Meta AI (WhatsApp/Instagram AI) javoblarida iqtibos uchun kerak; edustats'da uning `/login?next=` zanjiri 301-kollaps bilan hal qilingan.
- Amazonbot robots'ni 30 kun keshlaydi — o'zgarish darhol ko'rinmaydi.
- Applebot Googlebot qoidalariga tushadi: Googlebot uchun yopilgan yo'l Applebot uchun ham yopiq (biz Applebot'ni alohida nomlaganmiz — to'liq blok bilan).

## 3. Tekshirilmagan
- Bytespider rasmiy hujjati; CC datasetlari qaysi modellarda (sayt aytmaydi); Meta IP-diapazonlari (e'lon qilinmaydi).
- `facebookexternalhit`ning edustats/uzexam rate-limit'dagi holati — shu hujjat doirasida tekshirilmadi.

## Sources
support.apple.com/119829 · commoncrawl.org/ccbot, /faq · developers.facebook.com/docs/sharing/webmasters/web-crawlers (WebFetch bilan o'qildi; oddiy fetch 400) ·
developer.amazon.com/amazonbot · uzexam CRAWLER-POLICY-2026-10 · ikkilamchi: ppc.land/bytespider.

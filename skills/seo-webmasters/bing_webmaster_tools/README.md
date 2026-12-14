# Bing Webmaster Tools (+ IndexNow, Clarity'ning WMT qismi) — UzExam / EduStats / jaysonkhan bilim bazasi

> **Holat: 2026-11-08** (birinchi yig'ish). Manbalar: rasmiy help-markaz `bing.com/webmasters/help/*` (JS-render,
> 25 sahifa Chrome orqali o'qildi), Bing Webmaster blogi (2024-03 → 2026-10, 26 post), Bing Search blogi (Web IQ,
> iyun-2026 AI insights, 2026-10-30 AI Preferences), Microsoft Advertising blogi (2025-10, 2026-03), indexnow.org
> (documentation / faq / searchengines.json), learn.microsoft.com (Webmaster API, Clarity, lifecycle), IETF aipref;
> ikkilamchi (sana/kontekst uchun) — Search Engine Roundtable, SEJ, SEL, ppc.land. Hamma sahifa ro'yxati + hash:
> [`manifest.json`](manifest.json). Bizning uchta saytning jonli WMT hisobotlari 2026-11-06 o'qildi.
> Konspekt o'z so'zimiz bilan; sahifalar so'zma-so'z ko'chirilmagan.

## Fayllar

| Fayl | Ichida nima |
|---|---|
| [ai-performance.md](ai-performance.md) | AI Performance (public preview 2026-02-10): citations / grounding queries / pages; 2026-03 query↔page mapping; 2026-06-16 Intents, Topics, Citation Share, Compare; 2026-10-13 Topics Portfolio (Beta) + Opportunity Queries; «goh bor, goh yo'q» qoidalari; bizning raqamlar (uzexam 17.2K iqtibos / 141 query / 7 mavzu, edustats 1.1K, jaysonkhan 0) va nima qilish |
| [indexnow.md](indexnow.md) | Protokol (kalit, ≤10 000 URL/so'rov, javob kodlari, nimani yuborish), 7 ishtirokchi (searchengines.json), WMT IndexNow hisoboti/Insights/«Important URLs Missed», **batch vs streaming** — rasmiy matn va bizning o'lchov (uzexam soatlik change-only → qoida yo'qoldi; edustats kunlik 1.2K → hali yonadi), bizning kod sxemasi |
| [url-submission-and-api.md](url-submission-and-api.md) | Manual/API URL Submission kvotasi (10 000/domen/kun, 500/paket), Content Submission API (robots'ni chetlab o'tadi!), Webmaster API (OAuth 2.0 / API key, JSON URL naqshi, metodlar ro'yxati), **SOAP/POX 2026-08-31 o'chirildi** |
| [recommendations-site-scan-inspection.md](recommendations-site-scan-inspection.md) | Recommendations (High/Moderate/Low, 50 URL + CSV, raqamli rule ID yo'q) + bizda uchragan qoida-matnlari jadvali; Site Scan (scope, kvota, Errors/Warnings/Notices, 5 skan, **Bing IP'dan emas**), URL Inspection (qizil/sariq/ko'k), Site Explorer filtrlari, Robots tester, Sitemaps, Crawl control, Block URLs (90 kun) |
| [search-performance-and-ai-attribution.md](search-performance-and-ai-attribution.md) | Search Performance manbalari (**Web and Chat** — Copilot kliklari web bilan aralash, ajratilmaydi; News/Images/Videos/KP), 16 oy tarix, bizning 90-kunlik raqamlar; **AI-trafik atributsiyasi**: copilot.microsoft.com referer, Bing-ichidagi Copilot, Edge/Direct, Clarity AIPlatform/PaidAIPlatform va AI Visibility (Citations, Share of authority, AI referral %) |
| [crawlers-and-ai-controls.md](crawlers-and-ai-controls.md) | Bingbot/AdIdxBot/BingPreview/MicrosoftPreview/BingVideoPreview UA'lari (Copilot crawler yo'q; msnbot faqat rDNS), tasdiqlash (rDNS, bingbot.json), direktivalar jadvali (NOINDEX/NOARCHIVE/NOCACHE/nosnippet/data-nosnippet → qidiruv vs Copilot), **2026-10-30 AI Preferences** (`__usage_ai-training`, `ai-grounding:disallowextended`, 2027-02-01 / 03-01 / 09-30 jadvali), bizning holat (NOARCHIVE/NOCACHE yo'q → amal kerak emas), olib tashlash |
| [guidelines-geo-ai-content.md](guidelines-geo-ai-content.md) | 2026-02 qayta yozilgan guidelines (22 band + suiiste'mol ro'yxati), GEO ta'rifi, **AI-yaratilgan kontent**: taqiq emas — «nazoratsiz ommaviy» xavf, prompt injection; Microsoft'ning «qanday yozish» qo'llanmasi (2025-10-08); dublikat kontent; **llms.txt — rasmiy pozitsiya yo'q** |
| [keywords-backlinks-clarity.md](keywords-backlinks-clarity.md) | Keyword Research (related/question/newly discovered, 6 oy), Backlinks limitlari + «Backlinks to any site»/Similar sites filtrlari, Clarity ↔ WMT (tasdiq orqali), Clarity AI Visibility/Topic Insights, Copilot in WMT (2025-03, faqat ingliz) |
| [web-iq-and-ecosystem.md](web-iq-and-ecosystem.md) | **Web IQ** (2026-06-02: agentlar uchun grounding API, REST+MCP, $1/$7 per 1k, robots hurmat; DisallowExtended bilan aloqasi), Bing Search API o'chirilishi (2025-08-11), PubHub retired (2025-06), http/https bitta mulk, monetizatsiya piloti |
| [weekly-checklist.md](weekly-checklist.md) | Haftalik 8 ta tekshiruv (URL'lar, baza-raqamlar, signal→harakat), oylik ishlar, sanali kalendar (2026-12-15, 2027-02-01…), shu auditdan chiqqan 6 ta aniq ish |
| [changelog.md](changelog.md) | Papka tarixi + Bing/IndexNow/Clarity yangiliklarining sanali xronologiyasi (2024 → 2026-10-30), bizga ta'siri bilan |
| `snapshots/` | JS-render help-sahifalarning (ai-performance, soap-pox, url-submission) 2026-11-08 matn-snapshoti — kelajakdagi diff uchun |

---

## UzExam/EduStats uchun eng muhim (2026-11-08)

| # | Nima | Qayerda | Harakat / xavf |
|---|---|---|---|
| 1 | **AI Performance** bizda ishlaydi va katta: uzexam 90 kunda **17.2K iqtibos**, 24 sahifa/kun, 141 grounding query (ko'pi IELTS Reading passage nomlari + «ingliz tilidan testlar» 1.6K); edustats 1.1K; jaysonkhan 0. Topics Portfolio tabi uzexam/edustats'da bor (7 mavzu, 50 opportunity query), jaysonkhan'da yo'q — **«goh bor, goh yo'q» = ma'lumot yetarliligi, sozlama emas** | `ai-performance.md` §4–§6 | Haftalik 30D Compare; hajmi katta/ulushi past query'lar («ingliz tilidan testlar» 11.8 %) landinglari; oylik Opportunity Queries (duolingo english test 5K–10K — sahifa yo'q) |
| 2 | **IndexNow batch-mode**: uzexam 2026-10-25'dan soatlik change-only → qoida **yo'qoldi**; edustats hali kunlik 1.2K paket → «IndexNow is in batch mode» **Moderate yonib turibdi**; jaysonkhan IndexNow **yo'q** (High) | `indexnow.md` §3, §6 | edustats'ni uzexam naqshiga o'tkazish; jaysonkhan'ga kalit + buyruq |
| 3 | **Copilot kliklari alohida ko'rinmaydi**: WMT Search Performance'da «Web and Chat» bitta manba; AI Performance faqat iqtibos (klik emas); Copilot standalone referer `copilot.microsoft.com`, Bing-ichidagi Copilot → `bing.com` organik, Edge sidebar → Direct; Clarity AIPlatform faqat standalone AI-saytlar | `search-performance-and-ai-attribution.md` | Metrika/GA'da AI-segment; Clarity o'rnatish qarori (bepul, Citations BWT-tasdiq bilan) |
| 4 | **2026-10-30 AI Preferences**: NOARCHIVE/NOCACHE o'rniga `ai-training` (robots.txt `__usage_ai-training` + meta) va `ai-grounding` (faqat sahifa; Allow / DisallowExtended / Disallow); 2027-02-01 kuchga kiradi, 2027-03-01 eskilari o'qilmaydi; DisallowExtended = Web IQ/Foundry'ga bermaslik | `crawlers-and-ai-controls.md` §3 | Bizda NOARCHIVE/NOCACHE yo'q → **hech narsa qilinmaydi** (sukut Allow — egasi qarori bilan mos); kelajakda faqat-Microsoft rejimi kerak bo'lsa bitta meta |
| 5 | **Guidelines 2026-02 qayta yozildi** (GEO rasmiy, Copilot + grounding API qamrovi): title/description yo'q/dublikat/qisqa → grounding yaroqliligi pasayadi; bir URL — bir mavzu; faktlar sahifa boshida; «Automatically Generated Content at Scale» (nazoratsiz) xavf; prompt injection taqiq | `guidelines-geo-ai-content.md` | uzexam «Title too long» 87 sahifa (High) va edustats 2 ta description yo'q — shu band bilan bog'liq |
| 6 | Recommendations'da **rule ID yo'q**, faqat matn; bizda 7 xil qoida uchradi; ro'yxat dinamik (08-dagi 525 dublikat-description yo'qolgan) | `recommendations-site-scan-inspection.md` §1 | Haftalik ko'rish + oylik CSV |
| 7 | **Site Scan Bing IP'dan emas** (bingbot UA, «Non-Bingbot IP») — uzexam crawler-tasdiq (inv. 143) uni SPOOFED deb ban qilishi mumkin | o'sha fayl §2 | Skan oldidan sinov / vaqtinchalik istisno |
| 8 | **Search Performance**: uzexam 2.6K klik / 42.6K imp / CTR 6.21 % (90 kun) — Google'ning ~6 %i, lekin iqtibos 17.2K; «exam uz»/«exams uz»/«ona tili test» 0 % CTR | `search-performance-…` §1 | Title/snippet; brend-sinonim |
| 9 | **Web IQ** (2026-06): Bing indeksi → uchinchi tomon agentlar uchun pullik grounding API; Bing Search API 2025-08-11 o'chgan | `web-iq-and-ecosystem.md` | Bing indeksida yaxshi turish = ko'p AI-yordamchida manba bo'lish; o'lchov faqat AI Performance «Partners» |
| 10 | **llms.txt**: Bing/Microsoft rasmiy bayonoti yo'q (qidirildi 2026-11-08); Canel: «AI-qidiruv uchun SEO qoidalari + IndexNow + schema» | `guidelines-geo-ai-content.md` §4 | Fayl zararsiz, qoladi; tayanch emas |
| 11 | **SOAP/POX API 2026-08-31 o'chirildi**; Webmaster API'da AI Performance / IndexNow Insights / Recommendations metodi yo'q — faqat UI CSV | `url-submission-and-api.md` | Avtomat-hisobot kerak bo'lsa JSON API (GetRankAndTrafficStats, GetQueryStats) |
| 12 | WMT **http/https'ni farqlamaydi** (bitta mulk); PubHub retired (karta hamon ko'rinadi); Clarity Bot Activity **CDN/server-log integratsiyasi talab qiladi** — onboarding ro'yxati (hujjat 2026-10-14): Cloudflare, Fastly, CloudFront, Azure Front Door (+ WordPress-plagin); bizda CDN yo'q (DNS → nginx to'g'ridan-to'g'ri) → mavjud emas | `web-iq-…`, `keywords-…`, `search-performance-…` §3 | nginx-log tahlili o'zimizda qoladi |
| 13 | **Site Scan «Non-Bingbot IP»**, Bingbot-tasdiq va IndexNow izohlari — bizda CDN yo'q, nginx haqiqiy IP'ni ko'radi; kelajakda proksi qo'yilsa real IP sarlavhadan olinishi shart | `recommendations-…` §2, `crawlers-…` §1 | — |

## Egasining 4 savoliga qisqa javob

1. **2025–2026'da yangi/o'zgargan:** AI Performance (02-10) → mapping (03-23) → Intents/Topics/Citation Share/Compare
   (06-16) → Topics Portfolio (10-13); guidelines qayta yozildi (02, GEO); data-nosnippet (2025-10-15); Web IQ (06-02);
   AI Preferences (10-30, 2027'da kuchga kiradi); SOAP/POX o'chdi (08-31); PubHub retired (2025-06); Bing Search API
   o'chdi (2025-08-11); Clarity AI channels (2025-08-29) va AI Visibility Citations (2026-05-13). To'liq sanali ro'yxat —
   `changelog.md`.
2. **«Goh ishlaydi, goh yo'q»:** Topics Portfolio tabi — faqat yetarli ma'lumotda; grounding queries jadvali — kam
   iqtibosda bo'sh («not a penalty»); Intent/Topic «—» — klassifikator/xavfsizlik filtri; preview funksiyalar global
   rollout'da; Recommendations qoidalari qayta crawl bilan paydo bo'lib yo'qoladi; Compare — oldingi davr bo'lsa.
   Hammasi `ai-performance.md` §4 va `recommendations-…` §1 da rasmiy sabab bilan.
3. **AI-trafik atributsiyasi (Microsoft tomoni):** Copilot standalone → `copilot.microsoft.com` referer; Bing ichidagi
   Copilot → WMT «Web and Chat» + `bing.com` organik; Edge/Windows Copilot → ko'pincha Direct; UTM yo'q; Clarity
   AIPlatform/PaidAIPlatform (ChatGPT, Claude, Copilot, Gemini, Perplexity — faqat standalone) va Citations (Share of
   authority, AI referral %). ChatGPT/Perplexity/Google tomonlari — boshqa papkalar.
4. **Har hafta nimani tekshiramiz:** `weekly-checklist.md` — 8 ta hisobot URL bilan, baza-raqamlar 2026-11-06, oylik
   ishlar va sanali kalendar.

## Tekshirilmagan (shu papkada «fakt» deb yozilmagan)

- Batch-mode qoidasining aniq hajm/chastota chegarasi; qoida yo'qolish muddati (bizda ≈ 2 hafta).
- Bing Copilot Search / Edge sidebar kliklarining aniq referer xulqi (vendor manbalari; o'z loglarimizda tasdiqlash).
- AI Performance «partners» ro'yxati; 6 oylik oyna tarixi; «GEO-focused recommendations» alohida qoida sifatida.
- SOAP/POX amalda o'chganmi (biz ishlatmaymiz); Bingbot IP ro'yxati yangilanish chastotasi (`creationTime` 2024-01).
- `data-snippet` atributi spetsifikatsiyasi; Clarity bizda o'rnatilganmi; Monetizatsiya piloti shartlari.
- llms.txt bo'yicha Microsoft bayonoti yo'qligi — «topilmadi», «yo'q» emas.

## Yangilash tartibi

1. Manbalar ikki xil: **statik** (bloglar, learn.microsoft.com, indexnow.org — `manifest.json`dagi sha256 oddiy
   fetch + teg-tozalash matnidan) va **JS-render help-sahifalar** (`hash_of: body.innerText (Chrome)` — Chrome'da
   `crypto.subtle.digest` bilan). Qayta tekshirishda shu usul bilan hash solishtiriladi; farq → sahifani qayta o'qish →
   mavzu-fayl + manifest `fetched_at` + `changelog.md`.
2. Tezkor signal manbalari: WMT bosh sahifa «Latest updates» karuseli, https://blogs.bing.com/webmaster,
   https://blogs.bing.com/search (muhim e'lonlar shu yerda chiqadi!), Recommendations'dagi yangi qoida matni.
3. Jonli tekshiruvda **crawler UA soxtalanmaydi** (uzexam ban), WMT'da sozlama o'zgartirilmaydi — faqat o'qiladi.
4. Umumiy vosita: `python3 -I /Users/mac/Documents/Skills/seo-webmasters/tools/sync_docs.py bing_webmaster_tools`
   (statik sahifalar; `hash_of: body.innerText (Chrome)` yozuvlari o'tkazib yuboriladi — ularni Chrome'da qo'lda).
5. **JS-render help-sahifalarning matn-snapshoti** `snapshots/` papkasida (2026-11-08: `ai-performance-9f8e7d6c.txt`,
   `soap-pox-api-deprecation-s0appox01.txt`, `url-submission-62f2860b.txt`) — oddiy fetch bilan qayta tekshirib bo'lmaydigan
   FAQ-jumlalar (masalan «Do citations represent clicks or traffic? No.») shu yerdan diff qilinadi; manifestda `snapshot` maydoni.

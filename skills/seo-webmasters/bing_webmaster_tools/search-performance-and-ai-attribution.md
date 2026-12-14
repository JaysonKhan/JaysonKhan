# Search Performance (Web vs Chat manbalari) va AI-yordamchi trafigini atributsiya qilish

> Holat: 2026-11-08. Manbalar: WMT help `search-performance-c680da36` (2026-11-06), Bing blog 2024-08-20 (GSC
> taqqoslash), 2024-10-16 (16 oy), 2025-11-20 (konversiyalar); Clarity hujjatlari (ai-channel-group 2025-09-23,
> citations-dashboard 2026-09-12, FAQ 2026-10-16); SER 2024-03-29 va 2024-10-17; bizning WMT raqamlar (2026-11-06).

## 1. Search Performance hisoboti — nimalar bor

- Metrikalar: Impressions, Clicks, Avg. CTR, **Avg. Position (faqat Web manbasi)**, Crawl Requests, Crawl Errors,
  Indexed Pages. Jadvallar: Keywords, Pages, Device, Country — **faqat Web trafigi uchun** («not applicable to Chat and
  other verticals», UI izohi 2026-11-06).
- **Manbalar (Source):** All · **Web and Chat** · News · Images · Videos · Knowledge Panel · Crawl and Indexing.
  «Web and Chat» ga kiradi: web-natijalar, **web-qidiruvdagi Chat-javobdagi «Learn more» havolalari va Chat-javobning
  o'zidagi «Learn more» havolalari** — ya'ni Bing Copilot/Chat kliklari **Web bilan bitta manbaga qo'shilgan, alohida
  ajratilmaydi** (SER 2024-10-17: Bing Copilot impressions/clicks'ni alohida ko'rsatmaydi). Yangi manbalar 2023-03-24'dan
  qo'shilgan — o'sha sanadan impressions/CTR o'zgargan.
- Tarix: help-sahifa «6 oy» deydi (eskirgan), blog 2024-10-16: **16 oy**; UI'da (2026-11-06) 7D/30D/3M/6M/12M/18M/**24M**
  tanlovlari bor (Tekshirilmagan: 24 oy to'liq ma'lumot bormi). Compare — oldingi davr. Ma'lumot sayt WMT'ga
  qo'shilgan kundan boshlanadi.
- Eksport CSV; jadval yig'indisi grafikdan farq qilishi mumkin (ba'zi qatorlar tashlab ketiladi).
- GSC bilan farq (Bing blog 2024-08-20): BWT performance **chat/Copilot javoblari, news, images, videos, knowledge
  panel**ni ham qamraydi; GSC — web/image/news.

Bizning 90 kun (2026-08-08 → 11-05): uzexam **2.6K klik / 42.6K ko'rinish / CTR 6.21 %**, 1 032 kalit so'z; top:
«ingliz tilidan testlar» 296 imp / 2 klik / 0.68 % / poz 7.6; «multilevel» 63 / 23 / 36.5 % / 1.37; «multilevel mock
test» 142 / 18 / 12.7 %; «uzexam» 80 / 19; **«exam uz» 79 / 0 / 0 %, «exams uz» 65 / 0 / 0 %, «ona tili test» 31 / 0**
(sarlavha/snippet ishi); IELTS passage so'rovlari 17–46 % CTR. edustats 665 / 11.6K; jaysonkhan 1 / 82.
Taqqos: Google (GSC) uzexam ~460 klik/kun — Bing ≈ 29 klik/kun (~6 %), lekin **AI-iqtiboslar 17.2K** (qarang
`ai-performance.md`) — Bing'ning asosiy qiymati biz uchun Copilot/ChatGPT-ekotizimdagi ko'rinish.

> **2026-11-16:** Bing foydalanuvchiga AI-javoblarni o'chirish imkonini berdi (kengaytma preview + `-ai` operatori, blog 2026-11-11) — bunday
> so'rovlarda faqat klassik natijalar; AI Performance iqtiboslari va Search Performance kliklari nisbatini talqin qilishda hisobga oling.

## 2. AI-yordamchilar trafigi qanday keladi va kim qanday hisoblaydi (Microsoft tomoni)

| Kanal | Referer / belgi | WMT'da | Clarity'da | Metrika/GA'da |
|---|---|---|---|---|
| **Copilot standalone** (copilot.microsoft.com, ilova) | `copilot.microsoft.com` referer (GA'da 2024-03-29'dan kuzatilgan — SER; Microsoft e'lon qilmagan) | ko'rinmaydi (WMT faqat Bing yuzalarini sanaydi) — AI Performance'da iqtibos sifatida | **AIPlatform** kanali (rasmiy ro'yxat: Claude, Copilot, Gemini, ChatGPT, Perplexity — faqat standalone saytlar) | referer bo'yicha; UTM yo'q |
| **Bing ichidagi Copilot / AI-xulosa** («Copilot Search», Chat «Learn more») | `bing.com` referer (vendor da'volari — Tekshirilmagan) | **Web and Chat** manbasida, Web bilan aralash | AIPlatform'ga **kirmaydi** («AI features embedded in search engines… are not included») → Organic Search | «bing» organik |
| **Edge sidebar / Windows Copilot** | ko'pincha referer yo'q (vendor da'vosi) | — | Direct («If the source is hidden, the traffic might appear as Direct» — rasmiy) | Direct |
| Copilot'dagi pullik reklama kliklari | — | — | **PaidAIPlatform** | — |
| Web IQ / Foundry orqali uchinchi tomon agentlar | agentga bog'liq | — | — | — |

- Microsoft **UTM qo'shmaydi** (hujjatlarda yo'q; Tekshirilmagan — loglarda `utm_source=copilot` kuzatilmagan).
  Solishtiring: ChatGPT havolalariga `utm_source=chatgpt.com` qo'shadi (boshqa papka: OpenAI/GSC).
- Rasmiy pozitsiya (Bing blog 2025-11-20): AI-qidiruvda ta'sir klikdan oldin yuz beradi — **impressions, AI-javobdagi
  o'rin va iqtiboslarni** o'lchang; AI-referral tashriflar ulushi kichik, lekin konversiyasi yuqori (Clarity: 1 200
  nashriyot saytida 8 oyda AI-referral +155 %); Clarity AI-referral'ni to'g'ridan-to'g'ri kuzatadi, BWT + Clarity birga
  «yuqori oqim ko'rinish → sayt ichidagi xulq» zanjirini beradi.
- Guidelines §22 (2026-02): kliklar pasayishi = ko'rinish yo'qolishi emas; Impressions, Indexing status, Grounding
  and citation eligibility kuzatilsin.

## 3. Clarity — rasmiy atributsiya vositalari

- **AIPlatform / PaidAIPlatform kanal guruhlari** (2025-08-29 blog; doc 2025-09-23): Dashboard → Traffic → Channels;
  filtr, segment, watchlist; faqat standalone AI-saytlardan to'g'ridan-to'g'ri tashriflar; chiqishdan oldingi ma'lumot
  qayta tasniflanmaydi.
- **AI Visibility → Citations** (GA 2026-05-13 — ppc.land; doc 2026-09-12): domen tasdiqlash — Clarity tegi **yoki GSC yoki
  Bing Webmaster Tools orqali ulash** (bir martalik, admin). Metrikalar: Page citations; **Share of authority** = bizning
  iqtiboslar ÷ barcha domenlar iqtiboslari (kunlik darajada, biz qatnashgan kunlar — shuning uchun BWT Citation Share'dan
  yuqoriroq chiqishi mumkin); branded / non-branded SoA; **AI referral traffic** = AI-yordamchilardan kelgan sessiyalar
  ulushi; Query topics (LLM-klasterlar); grounding queries (branded/non-branded); My cited pages. Manba — Microsoft AI
  yuzalari (Copilot/Bing); ChatGPT/Gemini/Perplexity iqtiboslari yo'q (SEJ 2026-05-21, ikkilamchi).
- **Bot Activity** (doc 2026-06-09, yangilangan 2026-10-14): server-log asosida AI-botlar ulushi — faqat qo'llab-quvvatlanadigan
  CDN/server integratsiyasi bilan (onboarding ro'yxati: Cloudflare, Fastly, CloudFront, Azure Front Door; WordPress-plagin);
  **bizda CDN yo'q → mavjud emas**; AI-bot ulushini nginx loglaridan o'zimiz hisoblaymiz (`uzexam_safe` log, inv. 143, `daily_health_report` «🤖 Botlar»).
- **Topic Insights** (FAQ 2026-10-16): mavzu + 10–15 prompt → AI-javoblar simulyatsiyasi, raqobatchilar bilan
  citation-share; limit 10 hisobot/hafta/loyiha, 1 hisobot/mavzu/hafta.

## 4. Biz uchun ish rejasi (atributsiya)

1. Metrika (har sayt) va GA4'da «AI-yordamchilar» segmenti — host ro'yxati **kanonik v1** dan (`../ai_search_geo/analytics-attribution.md`
   §6; 18 host: chatgpt.com, chat.openai.com, gemini.google.com, claude.ai, copilot.microsoft.com, perplexity.ai, chat.deepseek.com,
   deepseek.com, grok.com, x.ai, kimi.com, chat.qwen.ai/qwen.ai, chat.mistral.ai, meta.ai, giga.chat, you.com, poe.com, alice.yandex.ru)
   + `utm_source=chatgpt.com`. Bing Copilot Search kliklari ajratib bo'lmaydi — «bing» organik ichida qoladi; ularning yuqori
   chegarasi = WMT «Web and Chat» − (keywords/pages jadvalidagi Web yig'indisi) taxmini.
2. Clarity'ni uzexam + edustats'ga o'rnatish (bepul; WMT ichidan «Microsoft Clarity» → project → `<head>` tegi) →
   AIPlatform kanali + Citations dashboard (BWT orqali tasdiqlash). Hozir o'rnatilganmi — Tekshirilmagan (xotira:
   Metrika bor, Clarity haqida yozuv yo'q).
3. Haftalik: WMT Search Performance 30D Compare (All va «Web and Chat») + AI Performance citations → bitta jadval:
   iqtibos → klik → sessiya (Clarity AI referral %).
4. 0 % CTR'li yuqori ko'rinishli kalit so'zlar («exam uz», «exams uz», «ona tili test», «ingliz tilidan testlar» 0.68 %)
   — title/description va brend-sinonim (`exam uz` → bosh sahifa title'ida «Exam UZ» variantini ko'rib chiqish).

## Tekshirilmagan
- Bing Copilot Search va Edge sidebar'dan kelgan kliklarning aniq referer xulqi — Microsoft hujjati yo'q (vendor
  blogi asosida); o'z nginx loglarimizda `copilot.microsoft.com` va `bing.com` referer'larini sanab tasdiqlash kerak.
- 24 oylik tarix UI'da ko'rsatilsa ham ma'lumot borligi.

## Sources
- https://www.bing.com/webmasters/help/search-performance-c680da36
- https://blogs.bing.com/webmaster/2024/8/Bing-Webmaster-Tools-or-Google-Search-Console-A-Comparison/ · https://blogs.bing.com/webmaster/2024/10/Bing-Webmaster-Tools-Extends-Search-Performance-Data-to-16-Months/
- https://blogs.bing.com/webmaster/2025/11/How-AI-Search-Is-Changing%E2%80%AFthe%E2%80%AFWay%E2%80%AFConversions%E2%80%AFare-Measured/
- https://learn.microsoft.com/en-us/clarity/insights/ai-channel-group · https://clarity.microsoft.com/blog/ai-channel-groups/
- https://learn.microsoft.com/en-us/clarity/ai-visibility/ai-citations-overview · https://learn.microsoft.com/en-us/clarity/ai-visibility/citations-dashboard · https://learn.microsoft.com/en-us/clarity/ai-visibility/bot-activity-overview · https://learn.microsoft.com/en-us/clarity/faq (AI Visibility bo'limi)
- Ikkilamchi: https://www.seroundtable.com/microsoft-copilot-referrer-data-in-google-analytics-37133.html (2024-03-29) · https://www.seroundtable.com/bing-webmaster-tools-new-38246.html (2024-10-17) · https://www.searchenginejournal.com/microsoft-clarity-now-shows-grounding-queries-behind-ai-citations/575279/ (2026-05-21) · https://ppc.land/microsoft-clarity-citations-goes-ga-now-track-how-ai-answers-cite-your-site/ (2026-05-14)

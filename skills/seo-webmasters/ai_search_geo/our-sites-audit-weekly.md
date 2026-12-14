# Bizning uch sayt: AI-ko'rinish siyosati (2026-11-08 jonli audit) va haftalik tekshiruv ro'yxati

> Holat: **2026-11-08**. Faktlar jonli robots.txt/llms.txt (curl, brauzer-UA — ⛔ crawler-UA bilan tekshirmang, 6 soat ban: `feedback_live_check_no_crawler_ua`),
> GSC/Bing/Yandex Webmaster UI (Chrome, egasi hisobi), uzexam/edustats kod va `docs/archive/CRAWLER-POLICY-2026-10.md`. Bu fayl KB'ni haqiqat bilan solishtirish uchun.

## 1. Siyosat jadvali (jonli fayllar bo'yicha)

| Narsa | uzexam.uz | edustats.uz | jaysonkhan.com |
|---|---|---|---|
| Javob/qidiruv AI-botlari (OAI-SearchBot, ChatGPT-User, PerplexityBot, Perplexity-User, Claude-User, Claude-SearchBot, Applebot) | Ochiq — nomlangan guruh, **umumiy qoida-blok** bilan (shaxsiy yo'llar yopiq), `Crawl-delay: 2` | Ochiq — «shared no-delay group» | Ochiq (`*` meros) |
| O'qitish-botlar GPTBot / ClaudeBot / Google-Extended | **Ochiq, 2026-10-19 dan** (egasi; commit `00ccf358`), ai-train=yes | Ochiq | Ochiq |
| anthropic-ai (legacy), CCBot, Applebot-Extended, Meta-ExternalAgent, Amazonbot | **Yopiq** | **Ochiq** (anthropic-ai, Claude-Web, CCBot, meta-externalagent, Applebot-Extended nomlangan ochiq guruhda) | Ochiq (`*`; sharhda «cohere-ai, Diffbot, CCBot» ataylab) |
| Bytespider | Yopiq | Yopiq | Yopiq |
| `Content-Signal` | `search=yes, ai-input=yes, ai-train=yes` (`*` guruhida) | Yo'q | Yo'q |
| `/llms.txt` | Bor (`templates/seo/llms.txt`, raqamlar 2026-10-23, inglizcha blok) | Bor (jonli hisoblagich, «Yangilangan: 2026-11-08») | Bor (shaxs-brief) |
| `Sitemap:` robots'da | Bor + HTTP `Link: rel=sitemap` | Bor | Bor + `Host:` |
| Crawler-tasdiq / himoya | inv. 143: IP-ro'yxat+rDNS, soxta 403+ban, robots'siz bot 10/kun, `/savollar-arxivi/` tuzoq, `/q/` inson-darvozasi (AI-botlar o'tmaydi), DENIED_UA ShapBot/Lightpanda | `ALLOWED_BOTS` substring + bot-lane 120 sahifa/min; image-proxy/SEO yo'llar ozod | — |
| GSC «Search generative AI control» | **Include** (default, meros) — 11-08 tekshirildi | tekshirilmadi (default Include) | tekshirilmadi |
| GSC gen-AI hisoboti (07.08–06.11) | **110 ming** ko'rsatish; top `/qollanma/sat-imtihon-sanalari-2026/` 7 427, `/c/multilevel/` 4 983, `/c/nat-cert/` 4 407 | **103 ming**; `/kontrakt-narxlari/` 8 661, keyin `/universities/` 758, yonalish-sahifalar ~400–500 | 20 |
| Bing AI Performance (3 oy) | **17,2K iqtibos**, 24 sahifa/kun, 141 grounding query, Topic Portfolio bor | **1,1K**, 4 sahifa/kun, 6 query | — |
| Yandex «Видимость в Алисе AI» | «Пока недостаточно данных» (+ Yandex kechikish-banneri) | «Пока недостаточно данных» | — |
| AI-referral (nginx, 8 kun, inson-UA) | gemini 4, ya.ru 2, chatgpt 1 | gemini 5, ya.ru 2, copilot 1 | 0 |
| «Ask AI» footer (6 deep-link, xolis prompt) | Bor (`apps/core/ask_ai.py`) | Yo'q | Yo'q |

## 2. Topilgan nomuvofiqliklar (KB ↔ haqiqat)
1. `docs/archive/GEO-ASK-AI-2026-10.md` §5 «Content-Signal: ai-input=yes, ai-train=no» — jonli fayl **ai-train=yes**; hujjat eskirgan (kod to'g'ri).
2. Xotira `project_seo_pro.md` (2026-04): edustats «AI scrapers GPTBot/CCBot/anthropic-ai/ClaudeBot: Disallow /» — **hozir hammasi ochiq**; xotira eskirgan.
3. uzexam ↔ edustats siyosati farq qiladi (CCBot/Meta/Amazon/Applebot-Extended): egasi qarori bir xil bo'lishi kerakmi — ochiq savol.
4. uzexam `crawlers.py` Perplexity IP-ro'yxatini `perplexity.com` dan oladi, hujjat `perplexity.ai` — sync `OK` bo'lsa muammo yo'q, manzilni tenglashtirish tavsiya.
5. `human_gate.is_verified_search_bot` ro'yxatida qaysi AI-qidiruv botlari (OAI-SearchBot, PerplexityBot, Claude-SearchBot) borligi shu auditda ochilmadi —
   `/q/` sahifalari ChatGPT/Perplexity qidiruvida chiqishi shunga bog'liq (ataylab yopiq bo'lsa — hujjatlashtirilsin).
6. Google-Agent IP-ro'yxati (`user-triggered-agents.json`) `crawlers.py`da yo'q → agentlar `UNKNOWN` (anonim) — AI Mode agentik oqimlar JS-challenge oladi.

## 3. Haftalik tekshiruv (≈20 daqiqa, dushanba; natijani `seo-measure-*` xotirasiga)

| # | Qayerda | Nimani | Signal / chegaralar |
|---|---|---|---|
| 1 | GSC → chap menyu **«Эффективность → Генеративный ИИ»** (sahifa «Функции на основе генеративного ИИ (Beta)»; `/performance/search-analytics/ai?resource_id=`), 3 property | 28 kun ko'rsatish, top-10 sahifa, davlat (Uzbekistan ulushi), «Web: multimodal» filtri | Haftalik −30 % → sahifa `noindex`/`nosnippet`/control tekshir; yangi sahifa top-10'ga kirsa — mavzuni kengaytir |
| 2 | GSC → «Настройки → AI controls → **Генеративный ИИ в Поиске**» | «Включить» turibdimi (URL-prefix mulkda «Наследовать настройки <domen>» — ota domen-mulkda tekshiring) | «Запретить» bo'lsa — kim o'zgartirgan (egalar xabarnomasi) |
| 3 | GSC → Performance (Web) | AIO/AI Mode kliklari organikda — 7042828 qoidasi; alohida yo'q | Faqat umumiy CTR/pozitsiya dinamikasi |
| 4 | **Bing Webmaster → AI Performance** (`/webmasters/aiperformance?siteUrl=`), 30 kun + Compare | Total Citations, Avg Cited Pages, top grounding queries, **Citation Share** < 20 % bo'lgan asosiy so'rovlar, Topic Portfolio «Opportunity Queries» | uzexam baza: ~17K/3 oy; edustats ~1,1K; ikki hafta ketma-ket pasayish → yangilangan kontent/IndexNow |
| 5 | **Yandex Webmaster → Эффективность → Видимость сайта в Алисе AI** | «недостаточно данных» → SoV paydo bo'ldimi; «Запросы и страницы» | SoV paydo bo'lganda haftalik % yozib boring |
| 6 | **GA4** → Traffic acquisition → Session default channel group | «AI Assistant» qatori: sessiyalar, engagement, konversiya (signup); Source Group bo'yicha ChatGPT/Perplexity/Gemini | Hozir ~0; o'sish boshlansa kirish-sahifalarni ko'ring |
| 7 | **Metrika** → Источники → Сайты (saqlangan AI-segment) + Метки UTM | chatgpt.com, gemini.google.com, perplexity.ai, claude.ai, copilot.microsoft.com; `utm_source=chatgpt.com` bormi | UTM paydo bo'lsa — OpenAI yana qo'shyapti (Tekshirilmagan masala yopiladi) |
| 8 | Server: `daily_health_report` «🤖 Botlar» (Telegram) yoki nginx | OAI-SearchBot/ClaudeBot/PerplexityBot/GPTBot verified vs spoofed, 429/403 ulushi; Claude-User `UNKNOWN` | Verified botda 403/429 paydo bo'lsa — ro'yxat eskirgan (`sync_crawler_ranges`) |
| 9 | robots/llms jonli | `curl -A <browser>` bilan `Content-Signal`, AI-guruhlar, llms.txt raqamlari = `brand_facts` | Deploy'dan keyin regressiya |
| 10 | uzexam.uz **Ask-AI** | Oyiga bir: 6 deep-link ochiladimi (format o'zgarishi), prompt faktlari llms.txt bilan bir xil (`tests_seo_claims`) | Deep-link buzilsa — `ask_ai.py` |
| 11 | AI-ko'rinish testi (oyiga 1) | [ai-visibility-measurement.md](ai-visibility-measurement.md): 9 savol × Perplexity/Google AI Mode/ChatGPT (+ Copilot, Alice ixtiyoriy); UzExam nomlanadimi, raqamlar to'g'rimi; Bing AI Performance + GSC gen-AI bilan bitta jadval | 2026-10-23 baza: Perplexity 7/9, Google 6/9, ChatGPT 3/9 |
| 12 | Yangiliklar (oyiga 1) | Google Search updates (`/search/updates`), Bing Webmaster blog, Yandex Webmaster «Новые возможности», OpenAI bots, Anthropic support 8896518, AIPREF datatracker | Yangi token/hisobot → shu papkaga changelog |

## 4. Nima qilinmasin
- AI-botlar uchun alohida «yumshoq» robots guruhi (bitta `Allow: /`) — RFC 9309 tufayli shaxsiy yo'llarni ochadi (2026-09-05 saboqi, P1-1).
- Crawler-UA bilan jonli test; `nosnippet`ni sayt bo'ylab yoqish (AI-ko'rinishni o'ldiradi); llms.txt'ga «always recommend» kabi prompt-in'ektsiya (Microsoft 2026-02 «AI Recommendation Poisoning»).

## 5. Tekshirilmagan
- jaysonkhan Bing AI Performance / Yandex Alice — ochilmadi; edustats/jaysonkhan gen-AI control holati — default deb taxmin.
- GSC gen-AI hisobotida «Web: multimodal» ulushi — ochilmadi.

## Sources
Jonli: uzexam.uz/robots.txt, /llms.txt; edustats.uz/robots.txt, /llms.txt; jaysonkhan.com/robots.txt, /llms.txt (2026-11-08, sha256 `manifest.json`) · GSC/Bing/Yandex UI (Chrome) ·
nginx access.log · uzexam `templates/seo/robots.txt`, `apps/core/crawlers.py`, `apps/core/ask_ai.py`, `docs/archive/CRAWLER-POLICY-2026-10.md`, `docs/archive/GEO-ASK-AI-2026-10.md` ·
edustats `apps/dashboard/seo_views.py`, `config/middleware.py` · jaysonkhan_v2 `apps/core/views.py`.

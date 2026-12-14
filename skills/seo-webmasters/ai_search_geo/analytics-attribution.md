# AI-yordamchilardan kelgan trafik: referer, UTM va GA4 / Metrika / Clarity qanday tasniflaydi

> Holat: **2026-11-08**. Rasmiy manbalar: GA4 default channel group (https://support.google.com/analytics/answer/9756891), GA4 «What's new»
> (https://support.google.com/analytics/answer/9164320), Metrika «Источники» (https://yandex.ru/support/metrica/ru/general/sources-tracking.md),
> Clarity AI-channel (https://learn.microsoft.com/en-us/clarity/insights/ai-channel-group), GSC counting (…/answer/7042828). Referer qiymatlari —
> rasmiy hujjatlarda deyarli yo'q; «kuzatilgan» ustuni bizning nginx-loglar (8 kun, 01–08.11.2026) + ikkilamchi manbalar.

## 1. Asosiy jadval

| Yordamchi | Referer (kuzatilgan / kutilgan) | UTM qo'shadimi | GA4 (2026-05-13 dan) | Metrika (rasmiy tur) | Clarity | Qanday ajratish |
|---|---|---|---|---|---|---|
| **ChatGPT** | `chatgpt.com` (legacy `chat.openai.com`); bizda 8 kunda 1 | Rasmiy FAQ (hozir 403/redirect) «ha, `utm_source=chatgpt.com`» deb keltiriladi; o'qiladigan rasmiy hujjat **yo'q**; bizda 0 marta — **Tekshirilmagan** ([openai-chatgpt.md](openai-chatgpt.md) §3) | UTM'siz referer → **AI Assistant** (medium `ai-assistant`, campaign `(ai-assistant)`). **UTM'li (`utm_source=chatgpt.com`, medium yo'q) holat: rasmiy sahifa aytmaydi — AI Assistant yoki Unassigned bo'lishi mumkin, Tekshirilmagan** (`../google_analytics_4/channel-grouping-and-ai-traffic.md` §3 bilan bir xil); o'z Traffic acquisition hisobotida tekshiring (§7) | «Переходы по ссылкам на сайтах» (referer bo'lsa); UTM'li, `utm_medium`siz → qoida bo'yicha referer (`referral`), «Метки UTM»da qator (Tekshirilmagan — `../yandex_metrika/ai-assistant-traffic.md` §6); referer'siz → Прямые | AIPlatform | Segment: referer host ∈ {chatgpt.com, chat.openai.com} ∪ utm_source=chatgpt.com |
| **Google AI Overviews / AI Mode** | `www.google.com` — organikdan **ajratib bo'lmaydi** | Yo'q | **Organic Search** (GA4 rasmiy: AIO/AI Mode AI Assistant kanaliga kirmaydi) | «Переходы из поисковых систем» | kirmaydi (qidiruvga o'rnatilgan) | Faqat GSC gen-AI hisoboti (ko'rsatish) + 7042828 qoidalari; klik alohida yo'q |
| **Gemini** (gemini.google.com) | `gemini.google.com` — bizda 8 kunda **9** (uzexam 4, edustats 5) — eng faol AI-referer | Yo'q (kuzatuv) | AI Assistant (Gemini nomlangan) | Переходы по ссылкам | AIPlatform | referer = gemini.google.com |
| **Copilot** | `copilot.microsoft.com` (bizda 1); Bing ichidagi Copilot Search → `bing.com` (organik bilan aralash) | Yo'q (kuzatuv) | AI Assistant (Copilot nomlangan) | Переходы по ссылкам / bing.com → поисковые | AIPlatform (faqat standalone) | referer copilot.microsoft.com; Bing AI Performance — iqtibos, klik emas |
| **Perplexity** | `www.perplexity.ai` (bizda 0) | Yo'q (rasmiy bayonot yo'q) | AI Assistant? — rasmiy misollarda **yo'q**, Source Group (2026-06-11) ChatGPT + Perplexity'ni guruhlaydi | Переходы по ссылкам | AIPlatform | referer perplexity.ai |
| **Claude** | `claude.ai` (bizda 0) | Yo'q | AI Assistant (What's new misolida Claude bor; channel-sahifa misolida yo'q) | Переходы по ссылкам | AIPlatform | referer claude.ai |
| **Grok / DeepSeek** | `grok.com`, `x.com`; `chat.deepseek.com` | Yo'q | AI Assistant (Grok, Deepseek nomlangan) | Переходы по ссылкам (x.com → соцсети) | yo'q | referer |
| **Yandex Алиса AI** | qidiruv ichida → `yandex.ru/search` (organik bilan bir xil); chat → ko'pincha referer'siz (Direct); `ya.ru` — bizda 4 (noaniq) | Yo'q | Organic Search / Direct | Поисковые системы / Прямые | yo'q | Faqat Webmaster «Видимость сайта в Алисе AI» (SoV) |
| **Meta AI** (WhatsApp/Instagram) | `meta.ai` yoki in-app (referer'siz) | ? | AI Assistant? (nomlanmagan) | Прямые/мессенджеры | yo'q | Tekshirilmagan |

Qoidalar: (1) referer yo'q = **Direct** — AI-ilovalardan (mobil app, in-app browser) kelganlar yo'qoladi; (2) GA4 AI Assistant kanali faqat **referer ro'yxati**ga tayanadi
(Google ro'yxatni e'lon qilmaydi); (3) Clarity faqat standalone AI-saytlarni sanaydi; (4) GSC va Bing AI Performance klik emas, ko'rsatish/iqtibos.

## 2. GA4 — nima o'zgardi (rasmiy)
- **2026-05-13:** Default Channel Group'ga «AI Assistant» qo'shildi (ChatGPT, Gemini, Claude misol — What's new). Channel-sahifasida: ChatGPT, Gemini, Deepseek, Copilot, Grok;
  qoida: `medium = "ai-assistant"` yoki referer AI-ro'yxatda → medium `ai-assistant`, campaign `(ai-assistant)`; **AI Overviews/AI Mode → Organic Search**.
  Default guruhni tahrirlab bo'lmaydi; custom channel group mumkin (qoida tartibi: AI qoidasi Referral'dan YUQORIDA bo'lsin).
- **2026-06-11:** «Source Group» o'lchovi — manba variantlarini birlashtiradi (Instagram/Facebook) va **AI-manbalarni (ChatGPT, Perplexity…) guruhlaydi**, tarixga ham qo'llanadi.
- Bizda GA4: uzexam `G-5YW06GGM6B`, edustats `G-4ZE8XPYEFT`, jaysonkhan `G-9F7G0KQ0ZH` (reference_analytics_counters) → Reports → Acquisition → Traffic acquisition →
  «Session default channel group» = AI Assistant qatori avtomatik. 13 yoshgacha userlarga GA4 yuklanmaydi (uzexam) — AI-trafikning bir qismi ko'rinmaydi.

## 3. Yandex Metrika — AI turi YO'Q (2026-11-08)
- `sources-tracking.md`: 14 tur (Прямые, по ссылкам, поисковые, соцсети, Директ, другие рекламные, другая реклама по меткам, мессенджеры, рекомендательные, сохранённые,
  внутренние, рассылки, QR, не определено); birinchi ko'rishdagi **metka ustun**, aks holda referer. AI-saytlar hech qaysi turda nomlanmagan → `chatgpt.com` = oddiy
  «Переходы по ссылкам на сайтах» (sayt = chatgpt.com). Metrika b2b-yangiliklari (2025-11 … 2026-09) AI-manba haqida hech narsa demaydi.
- **Qanday ajratish:** Отчёты → Источники → Сайты (yoki «Источники, сводка» + segment «Визиты, в которых: Источник → Сайт перехода ∈ **kanonik ro'yxat v1, §6**») —
  segmentni saqlab, haftalik solishtirish; UTM uchun «Метки UTM» hisobotida `utm_source` = chatgpt.com. Alice — o'lchab bo'lmaydi (yuqorida).
  Retsept — `../yandex_metrika/ai-assistant-traffic.md` §3.
- Bizda: uzexam `110054001` (Vebvizor o'chiq, 13 yoshgacha yuklanmaydi), edustats `110060210`, jaysonkhan `108550200`.

## 4. Bizning dalil: nginx 8 kun (01.11–08.11.2026, uzexam+edustats+jaysonkhan+tenant loglari)
- Inson-UA bilan AI-referer tashriflar: **gemini.google.com 9**, `ya.ru` 4, `copilot.microsoft.com` 1 (favicon so'rovi), `chatgpt.com` 1; `perplexity.ai`/`claude.ai`/`grok` **0**;
  `utm_source=chatgpt.com` **0** — ⚠️ **metodologik xato**: nginx `uzexam_safe` formati query string'ni KESADI, UTM nginx'da hech qachon
  ko'rinmaydi; ChatGPT referer ham bermaydi. Shuning uchun nginx AI-trafikni keskin kam ko'rsatadi. Haqiqiy raqam — §7 (GA4/Metrika).
- Gemini kirish-sahifalari: uzexam `/qollanma/pedagog-attestatsiya-tayyorgarlik/`, `/c/multilevel/`, `/q/26887/`, `/`; edustats `/maktablar/jizzax/jizzax-shahri/`,
  `/maktab/8956/`, `/maktab/9618/`, `/universities/` — ya'ni Gemini bizni **maktab-katalog va qo'llanma** sahifalari uchun keltiradi.
- Bot-UA so'rovlari (OAI-SearchBot, ClaudeBot, PerplexityBot…) kuniga yuzlab — ko'rinish bor, klik hali yo'q. GSC gen-AI: uzexam 110K, edustats 103K ko'rsatish/3 oy —
  AI-klik asosan Google ichida qoladi (Organic Search'ga yoziladi).
- Buyruq (o'qish, serverda, `deploy` user `sudo -n`): `zcat /var/log/nginx/access.log.*.gz | grep -iE 'chatgpt\.com|perplexity\.ai|claude\.ai|gemini\.google|copilot\.microsoft|utm_source=chatgpt'`
  — bot-UA'ni ajrating (`ChatGPT-User`, `PerplexityBot`… referer'siz keladi; `uzexam.uz` referer'li bot-so'rovlar AI-referral emas).

## 5. Professional atributsiya — bizning UTM/referer standartimiz (tekshiruv ro'yxati)
- **Saytlararo havolalar** (uzexam ↔ edustats ↔ jaysonkhan) UTM bilan: `utm_source=edustats.uz&utm_medium=referral&utm_campaign=<joy>` — aks holda GA4 Referral/Metrika «по ссылкам»
  bo'lsa ham qaysi blok ishlagani ko'rinmaydi. **Yagona kross-vosita matritsa (source × medium → GA4 kanal / Metrika tur): `../cross_tool/utm-standard.md`**;
  bu yerda faqat AI-manbalar bilan to'qnashmaslik qoidasi: `utm_source` sifatida AI-domen nomlarini o'zimiz ishlatmaymiz, `utm_medium=ai-assistant` qo'ymaymiz.
- Footer «Ask AI» havolalari **tashqariga** olib boradi (chatgpt.com/?q=…), tashrif emas; qaytib kelgan klik AI-referer bilan keladi — alohida UTM qo'yilmagan (ataylab, `ask_ai.py`).
- Bot-trafikni odam-trafikdan ajrating: edustats `ALLOWED_BOTS` traffic-stats'dan chiqaradi (`middleware.py:573`), Metrika/GA4 JS'ni botlar bajarmaydi — demak AI-crawler hajmi
  faqat nginx/`daily_health_report` «🤖 Botlar»da.

## 6. KANONIK AI-referer host ro'yxati — v1 (2026-11-08) — hamma vositalar shundan generatsiya qilinadi

Nega bitta joyda: 11-08 gacha GA4 regex (16 host), Metrika segment (17), Bing §4 (7) va bu fayl (10) har xil edi → «ChatGPT'dan kelyaptimi»
raqami vositaga qarab farq qilardi. Endi: **shu jadval = manba**; GA4 custom-kanal regex (`../google_analytics_4/channel-grouping-and-ai-traffic.md` §5),
Metrika segment-shartlari (`../yandex_metrika/ai-assistant-traffic.md` §3), nginx-grep (§4) va Bing §4 (`../bing_webmaster_tools/search-performance-and-ai-attribution.md`)
shundan ko'chiriladi. **Chorakda bir qayta ko'rish** (GA4 Traffic acquisition «contains ai|gpt|…», nginx referer top-100) → versiya oshiriladi, 4 joy bir vaqtda yangilanadi.

| # | Yordamchi | Host(lar) — referer bo'yicha | Izoh / UZ bozori |
|---|---|---|---|
| 1 | ChatGPT | `chatgpt.com`, `chat.openai.com` (legacy) | + `utm_source=chatgpt.com` (Tekshirilmagan) |
| 2 | Gemini | `gemini.google.com` | bizda eng faol (8 kunda 9) |
| 3 | Claude | `claude.ai` | |
| 4 | Copilot (standalone) | `copilot.microsoft.com` | Bing-ichidagi Copilot = `bing.com` → qidiruv, KIRMAYDI |
| 5 | Perplexity | `perplexity.ai` (`www.` bilan) | |
| 6 | DeepSeek | `chat.deepseek.com`, `deepseek.com` | |
| 7 | Grok / x.ai | `grok.com`, `x.ai` | `x.com` → соцсети, KIRMAYDI |
| 8 | Kimi (Moonshot) | `kimi.com` | |
| 9 | Qwen (Alibaba) | `chat.qwen.ai`, `qwen.ai` | |
| 10 | Mistral Le Chat | `chat.mistral.ai` | |
| 11 | Meta AI | `meta.ai` | WhatsApp/IG ichidan referer'siz → Direct |
| 12 | GigaChat (Sber) | `giga.chat` | RU/UZ auditoriya |
| 13 | You.com / Poe | `you.com`, `poe.com` | kam |
| 14 | Yandex Alice (chat) | `alice.yandex.ru` | `ya.ru`, `yandex.ru/search` **KIRMAYDI** — qidiruv bilan aralash (SoV faqat Вебмастер) |
| — | DuckAssist | `duckduckgo.com` | ajratib bo'lmaydi (qidiruv referer) — **ro'yxatga kirmaydi**, izoh uchun |
| — | Google AI Overviews / AI Mode | `www.google.com` | **kirmaydi** — Organic Search; GSC gen-AI hisoboti |

Hosil qilingan artefaktlar (v1):
- **GA4 regex:** `^(www\.)?(chatgpt\.com|chat\.openai\.com|gemini\.google\.com|claude\.ai|copilot\.microsoft\.com|perplexity\.ai|chat\.deepseek\.com|deepseek\.com|grok\.com|x\.ai|kimi\.com|chat\.qwen\.ai|qwen\.ai|chat\.mistral\.ai|meta\.ai|giga\.chat|you\.com|poe\.com|alice\.yandex\.ru)$`
- **Metrika segment («Внешний реферер содержит», ИЛИ):** `chatgpt.com`, `chat.openai.com`, `gemini.google.com`, `claude.ai`, `copilot.microsoft.com`, `perplexity.ai`, `chat.deepseek.com`, `deepseek.com`, `grok.com`, `x.ai`, `kimi.com`, `qwen.ai`, `chat.mistral.ai`, `meta.ai`, `giga.chat`, `you.com`, `poe.com`, `alice.yandex.ru` (+ UTM Source содержит `chatgpt`).
- **nginx grep:** `grep -iE 'chatgpt\.com|chat\.openai\.com|gemini\.google\.com|claude\.ai|copilot\.microsoft\.com|perplexity\.ai|deepseek\.com|grok\.com|x\.ai|kimi\.com|qwen\.ai|mistral\.ai|meta\.ai|giga\.chat|you\.com|poe\.com|alice\.yandex\.ru|utm_source=chatgpt'` (bot-UA'ni ajrating).
- Clarity AIPlatform o'z ro'yxati bilan ishlaydi (Claude, Copilot, Gemini, ChatGPT, Perplexity) — biz boshqara olmaymiz.

## 7. O'Z MA'LUMOTIMIZDAN tasdiqlash — bir martalik o'lchov protokoli va natija-jadvali

Maqsad: 4 papkadagi «Tekshirilmagan» ChatGPT-UTM savolini (UTM qo'shiladimi; UTM'li tashrif GA4'da qaysi kanal; Metrika'da qaysi tur)
rasmiy hujjat yo'qligida **o'z raqamimiz** bilan yopish. Natija shu jadvalga yoziladi va o'sha kuni GA4 §3, Metrika §6, GSC README 14 yangilanadi.

| Manba | Qadam (90 kun) | Natija (sana) |
|---|---|---|
| nginx (3 sayt + tenant) | `zcat access.log.*.gz \| grep -iE 'utm_source=chatgpt'` va referer `chatgpt.com` (inson-UA) | **YAROQSIZ manba:** `uzexam_safe` log query string'ni kesadi → UTM 0 ko'rinadi; ChatGPT referer bermaydi |
| GA4 uzexam/edustats/jaysonkhan | Reports → Acquisition → Traffic acquisition → qidiruv `chatgpt` → primary dimension **Session source / medium** → qatorlar: `chatgpt.com / ai-assistant`, `chatgpt.com / (not set)`, `chatgpt.com / referral`; har birining **Session default channel group** | **2026-11-08 (1–7 noy) uzexam:** `chatgpt.com / ai-assistant` **260** seans (4,2 %), `gemini.google.com / ai-assistant` 8; kanal **AI Assistant** jami 268 (4,4 %) |
| GA4 (UTM'li) | o'sha hisobot, filter Session manual source = `chatgpt.com` → medium va kanal | **Javob:** UTM'li (medium'siz) ChatGPT sessiya → medium `ai-assistant` → **AI Assistant** (Unassigned emas) |
| Metrika ×3 | Источники → «Метки UTM» → `utm_source` содержит `chatgpt` → guruhlash «Источник трафика» (tur) × «Сайт перехода» | **2026-11-08:** uzexam 217 (216 «Прямые заходы», 1 «Переходы по ссылкам»), edustats 259 (hammasi «Прямые заходы»); copilot.com 1, perplexity 1 |
| Metrika ×3 | Источники → «Сайты» → `chatgpt.com` qatori (tur = Переходы по ссылкам) — UTM'li va UTM'siz ulushi (segment UTM Source содержит chatgpt) | **2026-11-08:** «Сайты»da chatgpt.com atigi 1 (referer yo'q) — AI'ni Metrika'da faqat «Метки UTM» ko'rsatadi; gemini.google.com 7 (uzexam) / 7 (edustats) |

Metrika yangi UI'da hisobot URL'i: `https://metrika.yandex.ru/stat/new?id=<hisoblagich>&period=YYYY-MM-DD:YYYY-MM-DD&selectedDimensionKeys=[["ym:s:<attribution>UTMSource"],["ym:s:<attribution>TrafficSource"]]`
(URL-kodlangan; eski `/stat/sources_summary` 400 beradi). Natija jadvali «Итого и средние» qatoridan boshlanadi.

To'ldirish qoidasi: 90 kunda ≥ 30 ChatGPT-sessiya bo'lgandagina xulosa yoziladi (aks holda «hajm yetarli emas» va keyingi oy); natija
yozilgach **4 fayl bir vaqtda**: shu jadval, `../google_analytics_4/channel-grouping-and-ai-traffic.md` §3, `../yandex_metrika/ai-assistant-traffic.md` §6,
`../google_search_console/README.md` 14-qator.

## 8. Tekshirilmagan
- OpenAI UTM rasmiy matni (FAQ 403/redirect — o'qiladigan rasmiy hujjat yo'q); GA4 AI-referer ro'yxatining to'liq tarkibi (e'lon qilinmaydi); Metrika'da va GA4'da `utm_source=chatgpt.com` + medium'siz tashrif qaysi tur/kanalga tushadi (§7 bilan yopiladi).
- `ya.ru` referer = Alice chat yoki Yandex bosh sahifa — ajratilmadi.

## Sources
support.google.com/analytics/answer/9756891, 9164320 · support.google.com/webmasters/answer/7042828 · yandex.ru/support/metrica/ru/general/sources-tracking.md,
…/sources/sources-summary · b2b.yandex.ru/adv/news?tag=metrika · learn.microsoft.com/clarity/insights/ai-channel-group · nginx access.log (server, 2026-11-08). Ikkilamchi: ppc.land, habr 1058796.

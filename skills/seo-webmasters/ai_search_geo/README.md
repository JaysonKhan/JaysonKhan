# AI-qidiruv va GEO (generative engine optimization) — ichki bilim bazasi

> **Holat: 2026-11-08** (birinchi yig'ish). Qamrov: AI-yordamchilar (Google AI Overviews/AI Mode/Gemini, ChatGPT, Claude, Perplexity, Copilot/Bing, Yandex Алиса AI,
> Apple, Meta, Amazon, Common Crawl) saytimizni qanday o'qiydi, iqtibos qiladi va trafik yuboradi; qaysi robots/meta/konsol-nazorati bor; analitikada AI-trafik
> qanday tasniflanadi; bizning uch sayt (uzexam.uz, edustats.uz, jaysonkhan.com) siyosati haqiqat bilan solishtirilgan. 57 rasmiy sahifa HTTP orqali o'qilib
> xeshlangan + 4 sahifa Chrome orqali (JS/403) — ro'yxat va sha256: [`manifest.json`](manifest.json). O'z so'zimiz bilan konspekt; har faktda manba-URL.
> GSC/Bing/Yandex/Metrika'ning umumiy funksiyalari — qo'shni papkalar (`../google_search_console/`, `../bing_webmaster_tools/`, `../yandex_webmaster/`, `../google_analytics_4/` va `../yandex_metrika/`).

## Fayllar

| Fayl | Mavzu |
|---|---|
| [google-ai-features.md](google-ai-features.md) | AI Overviews / AI Mode (O'zbekiston, uz/ru ro'yxatda), 2025–2026 vaqt-chizig'i, GSC'da sanash qoidalari, **Generative AI performance report** (2026-08-31 dan hammaga; nega «bir bor, bir yo'q»), **Search generative AI control**, rasmiy «kerak/kerak emas» ro'yxati |
| [google-crawlers-controls.md](google-crawlers-controls.md) | Googlebot/GoogleOther/fetcher'lar, **Google-Extended** (token, AIO/AI Mode'ni boshqarmaydi), Google-Agent, Google-GeminiNotebook, AIPREF `__usage_ai-training` (2027), snippet-direktivalar jadvali |
| [openai-chatgpt.md](openai-chatgpt.md) | OAI-SearchBot / GPTBot / ChatGPT-User / OAI-AdsBot, qidiruvga kirish shartlari, Bing+Shopify hamkorlik, **`utm_source=chatgpt.com` — rasmiy FAQ yo'qolgan (Tekshirilmagan)** |
| [anthropic-claude.md](anthropic-claude.md) | ClaudeBot / Claude-User / Claude-SearchBot, bots.json, 2026-10-30 «no AI training» signali, Claude-User IP'lari ro'yxatda yo'qligi |
| [perplexity.md](perplexity.md) | PerplexityBot (o'qitish emas), Perplexity-User (robots'ni e'tiborsiz), IP-ro'yxat domen farqi |
| [microsoft-bing-copilot.md](microsoft-bing-copilot.md) | **AI Performance** (2026-02-10; Topics Portfolio 2026-10-13; Citation Share), `data-nosnippet` AI-javoblardan chiqaradi (2025-10-15), Copilot'dan olib tashlash, Bing crawler'lari, Clarity AI-kanali; bizning 17,2K/1,1K iqtibos |
| [yandex-alice-ai.md](yandex-alice-ai.md) | Alice AI manba-tanlovi, **YandexAdditional** (`*`ga bo'ysunmaydi), «Видимость сайта в Алисе AI» (2026-04-07, SoV, 3 oy), Alice referer muammosi |
| [other-ai-crawlers.md](other-ai-crawlers.md) | Applebot/Applebot-Extended, CCBot, Meta (WebIndexer/ExternalAgent/ExternalFetcher), Amazonbot (robots 30 kun kesh), Bytespider (rasmiy hujjat yo'q), ShapBot |
| [llms-txt.md](llms-txt.md) | Spetsifikatsiya v2 (2026-08-10), Google «ishlatmaymiz» (2026-05-15/06-15), Bing/OpenAI/Anthropic/Perplexity — bayonot yo'q; bizda «konsistentlik-fayli» |
| [content-signals-aipref.md](content-signals-aipref.md) | `Content-Signal: search/ai-input/ai-train` (Cloudflare 2025-09-24), IETF `Content-Usage`, `train-ai/ai-use/search`, `__usage_ai-training`; uzexam `ai-train=yes` |
| [structured-data-indexnow.md](structured-data-indexnow.md) | Google «maxsus schema yo'q» vs Microsoft «JSON-LD + javob-birinchi tuzilma»; IndexNow AI-dolzarblik; FAQ rich-result deprecation (2026-05) |
| [analytics-attribution.md](analytics-attribution.md) | **Jadval: yordamchi → referer → UTM → GA4 (AI Assistant kanali 2026-05-13) → Metrika (AI turi yo'q) → Clarity → qanday ajratish**; bizning nginx-dalil (8 kun); **§6 kanonik AI-host ro'yxati v1** (GA4 regex / Metrika segment / nginx / Bing shundan); **§7 ChatGPT-UTM'ni o'z ma'lumotimizdan tasdiqlash protokoli** |
| [our-sites-audit-weekly.md](our-sites-audit-weekly.md) | Uch sayt siyosat-jadvali (jonli), nomuvofiqliklar, **haftalik tekshiruv ro'yxati (12 band)**, «qilinmasin» |
| [ai-visibility-measurement.md](ai-visibility-measurement.md) | **Oylik AI-ko'rinish o'lchov metodikasi**: 9 savol × Perplexity / Google AI Mode / ChatGPT (+Copilot/Alice), baholash jadvali, 2026-10-23 bazasi (7/9, 6/9, 3/9), vositalar (Bing AI Performance, GSC gen-AI, Ahrefs Brand Radar — plan cheklovi) |
| [changelog.md](changelog.md) | Sanali yozuvlar (birinchisi 2026-11-08 — initial import) |
| `manifest.json` | Har o'qilgan sahifa: url, title, topic_file, fetched_at, sha256, read_depth |

## UzExam/EduStats uchun eng muhim (2026-11-08)

1. **Google'da AI-ko'rinish = oddiy SEO.** AI Overviews/AI Mode bir xil indeks va ranking; qo'shimcha fayl/markup kerak emas; **llms.txt, Markdown, chunking Google Search'da
   e'tiborsiz** (rasmiy qo'llanma 2026-05-15). Nazorat: Googlebot robots + `nosnippet`/`max-snippet`/`data-nosnippet` + yangi **Search generative AI control**
   (GSC Settings; bizda Include). Google-Extended faqat Gemini-o'qitish/grounding uchun.
2. **GSC generativ-AI hisoboti hammaga bor (2026-08-31 dan)**, lekin faqat ko'rsatish, so'rovsiz; kam ko'rsatishli saytda menyuda ko'rinmaydi — «bir bor, bir yo'q»ning sababi shu.
   Bizda: uzexam 110K, edustats 103K ko'rsatish / 3 oy (edustats'da `/kontrakt-narxlari/` yolg'iz 8,7K), jaysonkhan 20. AI-kliklar GSC'da Web/organik ichida, GA4'da **Organic Search**.
3. **Bing AI Performance — eng boy AI-ko'rinish manbai:** uzexam 17,2K iqtibos/3 oy (Copilot bizni IELTS reading-passage'lar va «ingliz tili test» uchun 12–73 % ulush bilan
   keltiradi), edustats 1,1K. Klik ko'rsatmaydi. Topics Portfolio «Opportunity Queries» — kontent-reja manbai. `data-nosnippet` Bing'da ham AI-javobdan chiqaradi.
4. **AI-trafik sezilarli (2026-11-08):** ChatGPT uzexam 217 / edustats 259 tashrif/hafta (`utm_source=chatgpt.com`), GA4 «AI Assistant» 4,4 %; nginx buni ko'rmaydi (query kesiladi). GA4 «AI Assistant» kanali
   (2026-05-13) va Source Group (2026-06-11) avtomatik ishlaydi — haftalik qarash yetarli; **Metrika'da AI-turi yo'q** → saqlangan segment (AI-domenlar ro'yxati) kerak.
5. **Robots-siyosati haqiqatda:** uzexam — javob-botlar + GPTBot/ClaudeBot/Google-Extended ochiq (10-19), dataset-botlar yopiq, `Content-Signal: … ai-train=yes`;
   **edustats va jaysonkhan CCBot/Meta/Amazon/Applebot-Extended'ni ham ochiq qoldirgan** (uzexam bilan farq — egasi qarori kerak); eski xotira/hujjatlar (GEO-ASK-AI §5,
   project_seo_pro) eskirgan.
6. **2027 ga tayyorgarlik:** IETF AIPREF — `__usage_ai-training` tokenini Anthropic 2026-10-30 dan, Google 2027 dan tan oladi; crawler-nomli qoida ustun. Siyosat ai-train=yes
   bo'lgani uchun hozir hech narsa qo'shilmaydi; o'zgarsa bitta guruh yetadi. `Content-Usage:` hali draft.
7. **Yandex:** Alice AI javoblari = Yandex TOP + sifat; «Видимость сайта в Алисе AI» ikkala saytda hali «недостаточно данных»; cheklash faqat `YandexAdditional` tokeni bilan
   (`*` ta'sir qilmaydi); Metrika'da Alice-trafikni ajratib bo'lmaydi.
8. **Crawler-haqiqat:** ClaudeBot/OAI-SearchBot/PerplexityBot kuniga yuzlab so'rov; inv. 143 ularni IP bilan tasdiqlaydi; Claude-User IP'lari bots.json'da yo'q (UNKNOWN);
   Google-Agent ro'yxati kodda yo'q; `/q/` darvozasidan AI-qidiruv botlari o'tmaydi — savol-sahifalar ChatGPT/Perplexity qidiruvida chiqmasligi ataylab, hujjatlashtirilsin.
9. **OpenAI UTM da'vosi tekshirilmagan — bugun o'qiladigan rasmiy hujjat YO'Q:** «Publishers FAQ» 2026-11-08 da 403 / Atlas-retirement sahifasiga
   yo'naltiriladi; «Searching the web» maqolasida va `developers.openai.com/api/docs/bots` da UTM yo'q. Egasining «ChatGPT'dan kelyaptimi» savoliga javob:
   **o'zingiz o'lchang (GA4/Metrika, analytics-attribution §7); rasmiy spetsifikatsiya hozir tasdiqlab bo'lmaydi.** Bu da'voning yagona egasi — shu papka
   (openai-chatgpt.md §3); GSC/GA4/Metrika papkalari shunga havola beradi. ChatGPT qidiruvi Microsoft(Bing)+Shopify hamkor → Bing sog'lig'i ChatGPT-ko'rinishga ta'sir qiladi.
10. **Haftalik 12 bandlik tekshiruv** — [our-sites-audit-weekly.md](our-sites-audit-weekly.md) §3 (GSC gen-AI + control, Bing AI Performance, Yandex SoV, GA4 AI Assistant,
    Metrika segment, bot-hisobot, robots/llms regressiya, Ask-AI deep-linklar, oylik AI-ko'rinish testi, yangiliklar).

## Egasining 4 savoliga javob — qaysi faylda
1. **2025–2026 da nima yangi** → [changelog.md](changelog.md) + har provayder faylining birinchi (vaqt-chizig'i) jadvali.
2. **«Goh bor, goh yo'q»** → [google-ai-features.md](google-ai-features.md) §4 (gen-AI hisoboti chegarasi), [microsoft-bing-copilot.md](microsoft-bing-copilot.md) §2
   (Topics Portfolio/grounding queries), [yandex-alice-ai.md](yandex-alice-ai.md) §3 («недостаточно данных»).
3. **AI-trafik va atributsiya** → [analytics-attribution.md](analytics-attribution.md) §1 (jadval), **§6 kanonik host-ro'yxat**, **§7 o'z ma'lumotimizdan
   o'lchov**; [openai-chatgpt.md](openai-chatgpt.md) §3 (UTM da'vosining yagona egasi).
4. **Haftalik** → [our-sites-audit-weekly.md](our-sites-audit-weekly.md) §3; oylik AI-ko'rinish testi — [ai-visibility-measurement.md](ai-visibility-measurement.md).

## Tekshirilmagan (xulosa)
OpenAI UTM matni · Bing/OpenAI/Anthropic/Perplexity llms.txt pozitsiyasi · Bytespider rasmiy hujjati · GA4 AI-referer ro'yxati · Metrika'da UTM'li AI-tashrif turi ·
Copilot/Alice referer qiymatlari · GSC gen-AI API · Canel SMX bayonoti · `draft-romm-aipref-contentsignals` holati. Har faylda «Tekshirilmagan» bo'limi bor.

## Yangilash tartibi
```bash
python3 -I /Users/mac/Documents/Skills/seo-webmasters/tools/sync_docs.py ai_search_geo   # o'zgargan sahifalar; --baseline; --links
```
O'zgarganlarini o'qing → mavzu fayli → `manifest.json` (`fetched_at`, `sha256`, `kind`) → `changelog.md` → README «eng muhim».
JS-sahifalar (OpenAI help, Bing help, contentsignals.org) Chrome orqali — manifestda `hash_of: "body.innerText (Chrome)"` (Bing papkasi konvensiyasi),
vosita ularni o'tkazib yuboradi. Jonli saytlarni **faqat brauzer-UA** bilan tekshiring. Kanonik AI-host ro'yxati (analytics-attribution §6) — chorakda bir.

## Sources
Hammasi `manifest.json`da (63 yozuv: 57 HTTP sha256 bilan + Meta (faqat WebFetch, oddiy fetch 400) + 4 Chrome + 1 redirect-qayd; 61 tasida sha256). Asosiylari: developers.google.com/search (ai-features, ai-optimization-guide,
crawlers, updates, blog), support.google.com (webmasters 7042828/16984139/16908024, websearch 14901683/16011537, analytics 9756891/9164320), developers.openai.com/api/docs/bots,
help.openai.com, support.claude.com/8896518, docs.perplexity.ai/guides/bots, blogs.bing.com, bing.com/webmasters/help, learn.microsoft.com/clarity, yandex.ru/support (webmaster, metrica),
support.apple.com/119829, commoncrawl.org, developers.facebook.com, developer.amazon.com/amazonbot, llmstxt.org, contentsignals.org, blog.cloudflare.com, datatracker.ietf.org/wg/aipref, indexnow.org.

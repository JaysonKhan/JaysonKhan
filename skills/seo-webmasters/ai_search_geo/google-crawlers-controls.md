# Google crawler-lari, Google-Extended, Google-Agent va AIPREF o'qitish-signali

> Holat: **2026-11-08**. Manbalar: developers.google.com crawler-hujjatlari (2025-11-20 dan `developers.google.com/crawling` ostida ham;
> eski `/search/docs/crawling-indexing/...` manzillar ishlaydi), Search Central blog. O'z so'zimiz bilan.

## 1. Uch toifa (robots.txt'ga munosabati farq qiladi)

| Toifa | Robots.txt | Misollar | Manba |
|---|---|---|---|
| Umumiy crawler'lar | Har doim rioya qiladi | Googlebot (Smartphone/Desktop), Googlebot-Image/Video/News, Storebot-Google, Google-InspectionTool, GoogleOther(-Image/-Video), Google-CloudVertexBot | https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers |
| Maxsus crawler'lar | Sayt bilan kelishuv bo'yicha (`*` guruhini e'tiborsiz qoldirishi mumkin) | AdsBot | https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers |
| Foydalanuvchi chaqirgan fetcher'lar | **Odatda robots.txt'ni e'tiborsiz qoldiradi** | FeedFetcher-Google, GoogleProducer, Google-Read-Aloud, Google-Site-Verification, Google-NotebookLM → Google-GeminiNotebook, **Google-Agent**, Google-CWS, GoogleMessages, Google-Pinpoint | https://developers.google.com/search/docs/crawling-indexing/google-user-triggered-fetchers |

Yangiliklar: Google-NotebookLM (2025-10-09 qo'shilgan) 2026-08 gacha qo'llab-quvvatlandi, o'rnini **Google-GeminiNotebook** egalladi;
**Google-Agent** — Google infratuzilmasidagi agentlar foydalanuvchi buyrug'i bilan saytda «ko'rish va harakat qilish» uchun (IP ro'yxati
`user-triggered-agents.json`, Web Bot Auth tajribasi `https://agent.bot.goog`). Crawler IP-fayllari 2026-03 da
`/static/crawling/ipranges/` ga ko'chgan (https://developers.google.com/search/blog/2026/03/crawler-ip-ranges) — uzexam `crawlers.py` yangi yo'lni ishlatadi.

## 2. Google-Extended — ko'p chalkashadigan token

Manba: https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers (2026-11-08).
- **Crawler EMAS**, alohida UA-satri yo'q; faqat robots.txt'dagi product-token. Googlebot crawl qilgan kontentni
  (a) Gemini modellarini o'qitishda (Gemini Apps + Vertex AI Gemini API) va (b) **grounding**da (Gemini Apps va Vertex «Grounding with Google Search»)
  ishlatish mumkinmi — shuni boshqaradi.
- Search'ga kirish va ranking-signal EMAS; AI Overviews / AI Mode'ga ta'sir qilmaydi (ai-features sahifasi ham shuni aytadi).
- 2026-10-30 blog: Google-Extended'ga **aniq ruxsat** bergan saytlar Gemini Apps'dagi grounding-javoblarda chiqishga va undan klik olishga yaroqli
  (https://developers.google.com/search/blog/2026/10/ai-training-control). Bizning uchala saytda ruxsat bor.
- Tarix: 2023-09-28 kiritilgan (Bard/Vertex), 2025-04-25 tavsifi «o'qitish + grounding» deb aniqlashtirilgan (https://developers.google.com/search/updates).

## 3. AIPREF «umumiy AI-o'qitish nazorati» (2026-10-30)

- Google IETF AIPREF ishiga tayangan umumiy policy-token'ni qo'llab-quvvatlaydi: token orqali opt-out = Google-Extended'ni
  `Disallow` qilgandek, **lekin faqat Google-Extended aniq yozilmagan bo'lsa** (aniq qoida ustun). Muddat: «2027 da, boshqa AI-provayderlar bilan
  birga»; common-crawlers sahifasida token `__usage_ai-training`, «early 2027» deyiladi. Kompaniyaga xos tokenlar saqlanib qoladi.
- EU GPAI Code of Practice robots.txt'ni mashina-o'qiydigan afzallik uchun asosiy usul deb tan oladi — Google shunga ishora qiladi.
- Draft va sintaksis: [content-signals-aipref.md](content-signals-aipref.md).

## 4. Snippet/AI nazorat-direktivalari (qisqa jadval)

Manba: https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag, https://developers.google.com/search/docs/appearance/snippet.

| Direktiva | Ta'siri | AI Overviews / AI Mode |
|---|---|---|
| `nosnippet` | Matn-snippet va video-preview yo'q (statik rasm qolishi mumkin) | Ishlatilmaydi, AI-input ham emas |
| `max-snippet:N` | N belgigacha (`0` = nosnippet, `-1` = cheksiz) | AI-input ham N bilan cheklanadi (in-page structured data/litsenziya ruxsati bundan mustasno) |
| `data-nosnippet` | `span`/`div`/`section` ichidagi matn snippet'dan chiqadi; yaxshi yopilgan HTML shart; JS bilan qo'shilmaydi | ai-features sahifasi uni «AI-ko'rinishni cheklash» usuli sifatida sanaydi; robots-meta sahifasi AI'ni alohida aytmaydi |
| `max-image-preview:large` | Katta rasm-preview (Discover uchun muhim) | — |
| `noarchive`, `nocache`, `nositelinkssearchbox` | Tarixiy/ishlatilmaydi | — |
| Ziddiyat | Eng qattiq qoida g'olib; crawler-xos teglar yig'iladi | |

`robots.txt`da yopilgan sahifaning meta-direktivalari Google'ga ko'rinmaydi — AI'dan chiqarish uchun sahifani yopmang, `nosnippet`/control ishlating.
Structured data rich-result uchun `max-snippet`ga bo'ysunmaydi (`article.description` bundan mustasno); `data-nosnippet` ichidagi JSON-LD ishlayveradi.

**2026-11-24 rasmiy yig'ma sahifa** (https://developers.google.com/search/docs/fundamentals/gen-ai-controls): o'qitish, Search-grounding va
Search'dan tashqari grounding mustaqil boshqariladi. Search generative AI control — faqat Search/Discover gen-AI (o'qitish va reytingga ta'sirsiz);
Google-Extended — o'qitish + Gemini kabi mahsulot groundingi (Search'ga ta'sirsiz); GoogleOther — boshqa crawl. `__usage_ai-training` hamon «early 2027».
Attribution sahifasi (`/gen-ai-attribution-factuality`): manbalar oddiy Search indeksi/reytingidan va query fan-out so'rovlaridan tanlanadi.
Bizda hammasi ochiq — amal yo'q.

## 5. Bizga ta'siri
- uzexam `apps/core/crawlers.py` Google'ning uch IP-ro'yxatini (`common-crawlers.json`, `special-crawlers.json`, `user-triggered-fetchers-google.json`)
  oladi; `user-triggered-agents.json` (Google-Agent) ro'yxati **kodda yo'q** — Google-Agent `UNKNOWN` = oddiy anonim bo'lib /q/ inson-darvozasida JS-challenge oladi.
  Agar AI Mode agentlari (Google-Agent) saytni «harakat qilish» uchun ochsa, bu kutilgan xatti-harakat; kerak bo'lsa ro'yxatni qo'shish — egasi qarori.
- `Google-Extended` ruxsati (10-19) Gemini grounding'da ko'rinish va klik beradi (rasmiy); referer `gemini.google.com` — 8 kunda uzexam 4 + edustats 5 tashrif
  ([analytics-attribution.md](analytics-attribution.md)).
- Sayt bo'ylab `max-image-preview:large` bor (10-23) — Discover uchun; `nosnippet` hech qayerda ishlatilmaydi (AI-ko'rinishni kamaytirardi).

## 6. Tekshirilmagan
- Google-Agent qaysi mahsulotlarda (AI Mode agentic, Gemini?) ishlatilishi — hujjat «Google infratuzilmasidagi agentlar» deydi, ro'yxat bermaydi.
- `__usage_ai-training` tokenini Google qachon aniq yoqadi — «2027»/«early 2027» dan aniq sana yo'q.

## Sources
overview-google-crawlers · google-common-crawlers · google-user-triggered-fetchers · robots-meta-tag · snippet · updates · blog 2026/10 ai-training-control ·
blog 2026/03 crawler-ip-ranges (faqat sarlavha; IP-yo'l o'zgarishi CRAWLER-POLICY hujjatida ham qayd etilgan).

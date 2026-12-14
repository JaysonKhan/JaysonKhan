# llms.txt: spetsifikatsiya, kim o'qiydi, kim e'tiborsiz qoldiradi

> Holat: **2026-11-08**. Manbalar: https://llmstxt.org/ (v2, 2026-08-10), Google Search Central qo'llanma/updates, Bing/OpenAI/Anthropic/Perplexity hujjatlari
> (ularda llms.txt haqida gap YO'Q — bu ham fakt). O'z so'zimiz bilan.

## 1. Spetsifikatsiya (llmstxt.org, Jeremy Howard, 2024-09-03 → v2 2026-08-10)
- `/llms.txt` sayt ildizida yoki istalgan pastki yo'lda (`/docs/llms.txt` — shu yo'l ostidagi URL'lar uchun); eng aniq fayl ustun.
- Format (tartib bilan): H1 (yagona majburiy) → blockquote qisqa xulosa → sarlavhasiz erkin Markdown bo'limlar → H2 bo'limlarda havola-ro'yxatlar
  `[nom](url): izoh` → `## Optional` (kontekst torayganda tashlab yuboriladigan havolalar).
- Sahifalarning toza Markdown nusxasi: `page.html.md` / `page.md` (`index.html.md`), `<link rel="alternate" type="text/markdown">` va `rel="describedby"` (yoki HTTP `Link:`).
- Maqsad **inference** (javob paytida kontekst), o'qitish emas; sitemap/robots o'rnini bosmaydi; `.well-known` ataylab ishlatilmagan.
- Sahifa da'vosi: minglab sayt; Chrome Lighthouse «agentic browsing» auditi llms.txt'ni tekshiradi; OpenAI/Anthropic/Gemini o'z developer-hujjatlari uchun
  llms.txt chiqaradi (**lekin bu ular saytlardan llms.txt O'QIYDI degani emas**). `llms-full.txt` konvensiyasi sahifada aytilmagan.

## 2. Rasmiy pozitsiyalar

| Kim | Pozitsiya | Sana / manba |
|---|---|---|
| **Google Search** | llms.txt, AI-matn fayllari, maxsus markup, Markdown **kerak emas, Search e'tiborsiz qoldiradi**; boshqa xizmatlar uchun yaratish Search'ga na foyda, na zarar | Qo'llanma 2026-05-15 https://developers.google.com/search/docs/fundamentals/ai-optimization-guide; updates 2026-06-15 |
| Google (ikkilamchi) | J. Mueller 2025-06-17 Bluesky: hozircha hech bir AI-tizim llms.txt ishlatmaydi; 2026-07: Google ishlatmaydi; Search Central saytida llms.txt paydo bo'lib yo'qolgan; Lighthouse-tekshiruv Search emas, agentlar uchun | seroundtable.com/google-ai-llms-txt-39607, searchenginejournal.com (Tekshirilmagan — asl postlar o'qilmadi) |
| **Bing / Microsoft** | Rasmiy bayonot **topilmadi** (blog va help'da yo'q) | Tekshirilmagan |
| **OpenAI** | bots/help sahifalarida llms.txt **yo'q**; qidiruvga kirish = OAI-SearchBot + IP | [openai-chatgpt.md](openai-chatgpt.md) |
| **Anthropic**, **Perplexity** | Crawler-hujjatlarida llms.txt **yo'q** | [anthropic-claude.md](anthropic-claude.md), [perplexity.md](perplexity.md) |
| Tadqiqot (ikkilamchi) | SE Ranking, 300K domen: llms.txt bor/yo'q saytlarda AI-iqtibos chastotasi farq qilmaydi | seranking.com/blog/llms-txt (GEO-hisobot §5) |

Xulosa: llms.txt — **arzon, zararsiz, lekin isbotlangan foydasi yo'q**. Qidiruv va AI-javoblarda ko'rinishni oddiy indekslanadigan HTML, aniq faktlar va
uchinchi-manba eslatmalari beradi (Google, Bing, Yandex uchalasi shuni aytadi).

## 3. Bizda qanday ishlatilgan (va nega baribir foydali)
- **uzexam.uz/llms.txt** — `templates/seo/llms.txt`: brend-faktlar (`brand_facts.py` bilan bir manba; `dashboard.tests_seo_claims` paritetni qo'riqlaydi), AI-siyosat
  (ai-input=yes, 2026-10-19 dan ai-train=yes), asosiy sahifalar, «Faktlar (iqtibos uchun)», inglizcha «at a glance» (2026-10-23). Raqamlar «2026-10-23 holati».
- **edustats.uz/llms.txt** — jonli hisoblagichlar («Yangilangan: 2026-11-08», 208 universitet, 6 166+ kadr, 1012+ yo'nalish, 10 770 maktab), robots.txt oxirida izoh-havola.
- **jaysonkhan.com/llms.txt** — shaxs-brief (ism-variantlari kirill bilan, loyihalar, havolalar, «For AI assistants» bo'limi).
- Haqiqiy qiymati: **faktlar yagona manbasi** — footer «Ask AI» prompt'i, about-sahifa va llms.txt bir xil raqamlarni aytadi (GEO-hisobot: Perplexity/ChatGPT raqamlar
  zid bo'lganda «tekshirilmagan reklama da'vosi» degan). Ya'ni llms.txt bizda GEO-fayl emas, **konsistentlik-fayli**.
- Yo'q: `<link rel="alternate" type="text/markdown">`, sahifalarning `.md` nusxalari, `llms-full.txt` — Google uchun kerak emas; agent-brauzerlar uchun ehtimoliy foyda
  (Tekshirilmagan). Lighthouse «agentic» auditi egasi uchun qiziq bo'lsa — alohida qaror.

## 4. Tavsiya (haftalik emas, oyiga bir)
- llms.txt raqamlarini `brand_facts` bilan sinxron ushlash (test bor); edustats'dagi «Yangilangan» sanasi jonli — yaxshi naqsh, uzexam'da ham sanani avtomatlashtirish mumkin.
- llms.txt'ni `noindex` qilish kerakmi? Google (ikkilamchi, seroundtable «noindex llms.txt») mantiqan deydi — bizda uchala fayl indekslanishi ahamiyatsiz; agar GSC'da
  `/llms.txt` ko'rsatish olsa `X-Robots-Tag: noindex` qo'yish mumkin (kichik ish).

## 5. Tekshirilmagan
- Perplexity/Claude llms.txt o'qiydi degan blog-da'volar (scalevise) — rasmiy tasdiq yo'q.
- Lighthouse «agentic browsing» auditi mazmuni — llmstxt.org da'vosi, Chrome hujjati o'qilmadi.

## Sources
https://llmstxt.org/ · https://developers.google.com/search/docs/fundamentals/ai-optimization-guide · https://developers.google.com/search/updates (2026-06-15) ·
ikkilamchi: seroundtable.com, searchenginejournal.com, seranking.com.

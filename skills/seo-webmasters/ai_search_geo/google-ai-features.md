# Google: AI Overviews, AI Mode, GSC generativ-AI hisoboti va «Search generative AI control»

> Holat: **2026-11-08**. Manbalar: Google Search Central hujjatlari/blogi, Search Console va Google Search yordam markazi
> (har bo'limda havola). O'z so'zimiz bilan konspekt.

## 1. Nima bu va qayerda bor

| Funksiya | Mohiyati | Bizga tegishli fakt |
|---|---|---|
| **AI Overviews** | Natijalar tepasidagi AI-xulosa + manbalarga havolalar; Google «foydali» deb topsa chiqadi, «ko'pincha chiqmaydi» | O'zbekiston, o'zbek va rus tili rasmiy ro'yxatda bor — https://support.google.com/websearch/answer/14901683 |
| **AI Mode** | Suhbat-qidiruv (matn/ovoz/rasm/fayl), «query fan-out» — bitta savol bir nechta ichki qidiruvga bo'linadi; kirmasdan ham ishlaydi | O'zbekiston davlatlar ro'yxatida, uzbek + russian tillarda — https://support.google.com/websearch/answer/16011537 |
| Ikkalasi | Bir xil Search indeksi va ranking-tizimlari (RAG/grounding), alohida indeks YO'Q | https://developers.google.com/search/docs/fundamentals/ai-optimization-guide |

Google rasmiy pozitsiyasi (https://developers.google.com/search/docs/appearance/ai-features): qo'shimcha talab va «maxsus
optimizatsiya» yo'q — sahifa indekslangan va snippet bilan chiqishga yaroqli bo'lsa, AI-funksiyalarga nomzod. Havolalar
«klassik qidiruvdan kengroq va xilma-xilroq» ko'rsatiladi; AI-dan kelgan kliklar «sifatliroq» (ko'proq vaqt o'tkazadi) deb
da'vo qilinadi (https://developers.google.com/search/blog/2025/05/succeeding-in-ai-search, 2025-05-21).

## 2. 2025–2026 da nima o'zgardi (sana bilan)

| Sana | O'zgarish | Manba |
|---|---|---|
| 2025-03-05 | Robots-meta hujjatiga AI Mode qo'shildi (`nosnippet`/`max-snippet` AI Mode'ga ham tegishli) | https://developers.google.com/search/updates |
| 2025-05-21 | «AI features and your website» sahifasi + generativ-AI kontent qo'llanmasi; blog «succeeding in AI search» | o'sha yerda |
| 2025-06-16 | AI Mode ma'lumotlari Search Console Performance yig'indisiga kiradi («Data from AI Mode is now counting towards the totals in the Search Console Performance report») | https://developers.google.com/search/updates (2025-06-16 yozuvi) |
| 2026-05-15 | **Rasmiy qo'llanma** «Optimizing your website for generative AI features on Google Search» + spam-siyosati AI-javoblarga ham | https://developers.google.com/search/blog/2026/05/a-new-resource-for-optimizing |
| 2026-05-27 | «Preferred sources» AI Overviews va AI Mode'ga chiqdi | https://developers.google.com/search/updates |
| 2026-06-03 | **Generative AI performance report** (Search + Discover) e'lon qilindi — avval tanlangan saytlarga | https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports |
| 2026-06-15 | llms.txt izohi: Search uchun kerak emas, reytingga ta'sir qilmaydi | https://developers.google.com/search/updates |
| **2026-08-31** | Gen-AI hisoboti VA «Search generative AI control» **butun dunyoda hamma saytlarga** | https://support.google.com/webmasters/answer/16984139 · https://support.google.com/webmasters/answer/16908024 |
| 2026-09-24 | «Web: multimodal» qidiruv-turi filtri (Lens, Circle to Search, rasm yuklash) Performance va gen-AI hisobotida | https://developers.google.com/search/blog/2026/09/web-multimodal-in-sc |
| 2026-10-21 | «Control what you share» sahifasiga robots-meta, `data-nosnippet`, `X-Robots-Tag` va **Search generative AI control** qo'shildi | https://developers.google.com/search/docs/crawling-indexing/control-what-you-share |
| 2026-10-30 | Umumiy AI-o'qitish nazorati (AIPREF `__usage_ai-training`) — Google 2027 da qo'llab-quvvatlaydi (→ [content-signals-aipref.md](content-signals-aipref.md)) | https://developers.google.com/search/blog/2026/10/ai-training-control |

## 3. GSC: AI-funksiyalar qanday sanaladi (rasmiy qoidalar)

Manba: https://support.google.com/webmasters/answer/7042828 (2026-11-08 da o'qildi).
- **AI Overview**: butun blok BITTA pozitsiya oladi, ichidagi barcha havolalar o'sha pozitsiyani oladi; tashqi havolaga bosish = klik.
- **AI Mode**: pozitsiya oddiy SERP kabi; **har follow-up savol = yangi so'rov** (ko'rsatish/klik o'sha so'rovga yoziladi).
- Ikkalasi «Web» qidiruv-turida, umumiy Performance hisobotida (manba: ai-features sahifasi — «reported on in the Performance report, within the "Web" search type»; 7042828 buni aytmaydi); **alohida filtr yo'q** — faqat yangi gen-AI hisobot ajratadi.
- Search Labs tajribalari hisobga kirmaydi.

## 4. «Generative AI performance report (Search)» — nega «bir bor, bir yo'q»

Manba: https://support.google.com/webmasters/answer/16984139.
- Faqat **ko'rsatishlar** (klik/CTR/pozitsiya YO'Q); kesimlar: sahifa, davlat, qurilma, sana (soat/kun/hafta/oy); **so'rov kesimi yo'q**.
- Qidiruv-turi: «Web: text-based» va «Web: multimodal». Discover gen-AI uchun alohida hisobot.
- Hisobot ko'rinmasa — odatda gen-AI ko'rsatishlar juda kam yoki sayt gen-AI'dan chiqarilgan (control). Interfeys (jonli, 2026-11-08,
  edustats mulki): **chap menyu punkti «Эффективность → Генеративный ИИ»**; sahifa yo'li/sarlavhasi «Эффективность › Функции на основе
  генеративного ИИ (Beta)», brauzer-sarlavhasi «Эффективность функций на основе генеративного ИИ в Поиске»; barqaror URL:
  `https://search.google.com/search-console/performance/search-analytics/ai?resource_id=<property>` (GSC README jadvali bilan bir xil matn).
- 1 000 qatorlik limit, Pacific vaqti, kanonik URL, eksport tugmasi; API haqida sahifa hech narsa demaydi (Tekshirilmagan: API'da yo'q deb taxmin qilmang).
- **Bizda 2026-11-08 (07.08–06.11):** uzexam 110 ming ko'rsatish (top: `/qollanma/sat-imtihon-sanalari-2026/` 7 427, `/c/multilevel/` 4 983,
  `/c/nat-cert/` 4 407), edustats 103 ming (`/kontrakt-narxlari/` 8 661 — yolg'iz yetakchi), jaysonkhan 20. Hisobot UCHALASIDA ham bor.

## 5. «Search generative AI control» (yangi, sayt-darajali)

Manba: https://support.google.com/webmasters/answer/16908024. GSC → Settings → «Генеративный ИИ в Поиске»
(`https://search.google.com/search-console/settings/search-gen-ai?resource_id=<property>`).
- Variantlar: Include (default) / Exclude / Inherit (ota-property'dan). Exclude = havola va kontent AI Overviews, AI Mode va
  Discover gen-AI'da chiqmaydi, kontent AI-javobga input bo'lmaydi; 1–2 kunda kuchga kiradi (kesh tufayli uzoqroq ham).
- Ranking-signal EMAS, saytni Search'dan olib tashlamaydi (buning uchun `noindex`), **AI-o'qitishga ta'sir qilmaydi** (buning uchun Google-Extended).
- Bizda: uzexam = «Включить» (default, meros) — 2026-11-08 brauzerda tekshirildi. Tasodifan Exclude bo'lib qolsa gen-AI ko'rsatishlar nolga tushadi — haftalik tekshiruvga kiradi.

## 6. Nimani qilish KERAK va KERAK EMAS (rasmiy qo'llanma, 2026-05-15)

Manba: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide.
- Kerak: «non-commodity» (boshqalarda yo'q, birinchi-qo'l) kontent; aniq sarlavha/bo'lim tuzilmasi; indeksga yaroqli, crawl-ochiq, 200,
  snippet bilan; sayt gen-AI control'da «Include»; sifatli rasm/video; Merchant Center/Business Profile; GSC'da verifikatsiya.
- **Kerak emas** (Google Search e'tiborsiz): `llms.txt`/AI-matn fayllari/Markdown nusxalar, «chunking», AI uchun qayta yozish,
  maxsus schema, soxta brend-eslatmalar. Uchinchi tomon «ichki metrika» va'dalariga ishonmang.
- Agentlar: brauzer-agentlar skrinshot/DOM/accessibility-tree o'qiydi — web.dev «agent-friendly» tavsiyalari; UCP protokoli paydo bo'lmoqda.

## 7. Ko'rinishni cheklash (AI-dan chiqib ketmasdan ham)

- `nosnippet` — snippet ham, AI Overviews/AI Mode ham ishlatmaydi; `max-snippet:N` — N belgigacha (AI-input ham cheklanadi, litsenziya/structured-data
  ruxsati bo'lmasa); `data-nosnippet` faqat `span/div/section`, JS bilan qo'shmang — https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag
- Google-Extended AI Overviews/AI Mode'ni **boshqarmaydi** (faqat Gemini-o'qitish/grounding) — [google-crawlers-controls.md](google-crawlers-controls.md).
- Pullik kontent: `isAccessibleForFree:false` + paywalled markup (uzexam IELTS'da bor) — Search'ga yaroqli qoladi.

## 8. Tekshirilmagan
- GSC gen-AI hisoboti Search Console API'da bormi — hujjatda yo'q; o'zimiz tekshirmadik.
- «Preferred sources» O'zbekistonda ishlaydimi — faqat updates-sahifasidagi bir qator; mamlakat ro'yxati topilmadi.

## Sources
ai-features · ai-optimization-guide · blog 2025/05, 2026/05, 2026/06, 2026/09, 2026/10 · updates · webmasters/answer/7042828, 16984139, 16908024 ·
websearch/answer/14901683, 16011537 · robots-meta-tag · control-what-you-share (hammasi `manifest.json`da sha256 bilan).

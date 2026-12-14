# AI-yordamchilardan trafik: Search Console nimani ko'radi, nimani ko'rmaydi

> Holat: 2026-11-08. Bu fayl egasining 3-savoliga GSC nuqtai nazaridan javob beradi. Google'dan tashqari yordamchilar
> (ChatGPT, Perplexity, Copilot, Claude, Yandex Нейро/Alice) uchun o'lchov vositasi GA4 / Yandex.Metrika / server-log —
> ular bu bazaning boshqa papkalarida. Manba raqamlari [n] pastda; rasmiy bo'lmagan joylar belgilangan.

## 1. Qamrov jadvali

| Manba | GSC'da ko'rinadimi | Qayerda | Nima bilan o'lchanadi |
|---|---|---|---|
| Google Search (ko'k havolalar) | ha | Performance → Web text-based | clicks/impressions/CTR/position |
| **AI Overviews**, **AI Mode** | ha, Web ichida (ajralmagan) | Performance → Web; impressions alohida → Gen-AI (Search) | Web'da to'liq metrika; Gen-AI'da faqat impressions [1][2] |
| Google Lens / Circle to Search | ha | Web: multimodal (2026-09-24) | queries yo'q [3] |
| Discover + Discover gen-AI | ha (chegara bo'lsa) | Discover; Gen-AI (Discover) | impressions/clicks/CTR; gen-AI faqat impressions [4] |
| **Gemini app** (gemini.google.com) | rasmiy hujjat yo'q — Search emas, demak GSC'da emas (Tekshirilmagan) | — | GA4/Metrika referrer |
| **ChatGPT** | yo'q | — | referrer `chatgpt.com` (+ legacy `chat.openai.com`); `utm_source=chatgpt.com` — rasmiy tasdiq hozir o'qib bo'lmaydi, Tekshirilmagan [5] |
| **Perplexity**, **Copilot/Bing**, **Claude** | yo'q | — | referrer (Bing uchun Bing Webmaster Tools — alohida papka) |
| **Yandex Нейро / Alice** | yo'q | — | Yandex.Webmaster/Metrika (alohida papka) |

Xulosa: GSC = faqat Google Search sirtlari. «ChatGPT'dan user kelyaptimi?» — savolning javobi GSC'da bo'lishi mumkin emas.

## 2. Google'ning o'zi: rasmiy qoidalar

- AI Overviews/AI Mode uchun qo'shimcha talab yo'q; sahifa indekslangan va snippet'ga yaroqli bo'lsa yetarli; trafik
  **Web** turida hisoblanadi [1]. AI Mode 2025-06-16 dan yig'indida [6].
- Gen-AI performance report (2026-06-03; hamma saytlar 2026-08-31): **faqat impressions**, Pages/Countries/Devices/Dates,
  queries yo'q, chegaradan past saytlarda ko'rinmaydi [2] — batafsil generative-ai-reports.md.
- Pozitsiya/impression'ning AI-blok ichida qanday sanalishi o'qilgan sahifalarda tushuntirilmagan — Tekshirilmagan.
- Referrer: AI Overviews/AI Mode bosishlari GA4/Metrika'da `google / organic` bo'lib tushadi deb keng kuzatilgan, lekin bu
  rasmiy hujjatda yozilmagan — Tekshirilmagan. Amaliy natija: GA4'dagi google/organic ≈ GSC Web clicks (2–3 kun kechikish, PT
  vs mahalliy vaqt farqi bilan) [7].

- **Rasmiy (2026-11-12 qo'shilgan sahifa) — Google Search Referer'i** [13]: Google Search `origin` referrer-policy ishlatadi →
  Referer faqat sxema+host (`https://www.google.com/` yoki mahalliy domen; Android Google app — `android-app://com.google.android.googlequicksearchbox/...`
  yoki `https://www.google.com/`; iOS app — `https://www.google.com/`); Discover va Google Images ham shu qiymatlar bilan keladi; so'rov matni hech qachon
  Referer'da yo'q. Referer bo'sh qolish holatlari: private/anti-fingerprinting, ba'zi brauzerlarda yangi tabda ochish, native widget → tashqi brauzer,
  maxfiylik kengaytmalari; JS-tracker consent/adblock tufayli tashrifni yo'qotishi mumkin. **Bizga muhim**: Google trafigi Direct/Referral bo'lib
  ko'rinsa — custom channel qoidalari, referral exclusions, filtrlarni tekshirish; **sayt ichidagi client-side redirect (JS/meta refresh) Referer'ni
  o'z sahifamiz URL'i bilan almashtiradi; qattiqroq `Referrer-Policy` yuboradigan redirect Referer'ni o'chiradi**. Server-logda faqat landing-sahifa
  so'rovlarini sanash (resurs so'rovlarida Referer = o'z sahifamiz). GSC bilan 1:1 mos kelmasligi normal (klik vs JS bajarilgan sahifa).
  → 2026-11-16 auditida uzexam'da 11-08 dan organic→direct siljishi shu ro'yxat bilan tekshiriladi (`../audits/2026-11-16.md` §2).
## 3. Google'dan tashqari yordamchilar

- **OpenAI:** «Publishers and developers FAQ» (2025) ChatGPT havolalariga `utm_source=chatgpt.com` qo'shilishini aytgan deb
  keltiriladi; 2026-11-08 da maqola ochilmaydi (403 / Atlas-retirement sahifasiga redirect) — rasmiy tasdiq yo'q,
  **Tekshirilmagan**. Da'voning yagona egasi — `../ai_search_geo/openai-chatgpt.md` §3 (u yerda o'qiladigan rasmiy OpenAI
  sahifasi — faqat `developers.openai.com/api/docs/bots` — UTM haqida hech narsa demasligi qayd etilgan). Amaliy javob:
  «ChatGPT UTM qo'shadimi» — o'z GA4 / Metrika «Метки UTM» hisobotidan o'lchang (`../ai_search_geo/analytics-attribution.md` §7).
  Uchinchi tomon testlari: hamma havola ham UTM bilan emas → bir qismi Direct bo'lib tushadi [8] (ikkilamchi).
- **Perplexity / Copilot / Claude / Gemini** — rasmiy attributsiya hujjati o'qilmadi; referrer domenlari (`perplexity.ai`,
  `copilot.microsoft.com`, `claude.ai`, `gemini.google.com`) — kuzatuvga asoslangan, Tekshirilmagan. Tekshirish usuli:
  Metrika/GA4'da «Источник/Referrer» bo'yicha so'nggi 28 kun, keyin server-logda `Referer` sarlavhasi.
- **O'qitish vs trafik:** `Google-Extended` (robots.txt) faqat o'qitish/grounding; Search'dagi gen-AI ko'rinishini Search
  generative AI control boshqaradi [9]. 2026-10-30: Google umumiy `robots.txt` AI-training signalini (IETF AIPREF)
  qo'llab-quvvatlash rejasi — rasmiy post: developers.google.com/search/blog/2026/10/ai-training-control (2026-10-30,
  J. Mueller) — «2027 da» («We aim to support this new control along with other AI providers in 2027»); post tokenni
  nomlamaydi; token nomi `__usage_ai-training` va «early 2027» — google-common-crawlers sahifasida (Google-Extended
  bo'limidagi eslatma) [10][11]. Token bilan opt-out qilingan, lekin Google-Extended alohida yozilmagan saytni Google
  «Google-Extended disallow» deb tushunishni rejalashtiradi [10]. Hozircha saytda hech narsa o'zgarmaydi.

## 4. UTM-gigiyena — GSC qanday yordam beradi

UzExam↔EduStats o'zaro trafik, bot/post havolalari UTM bilan belgilansa, GSC ularni **tekshirmaydi**, lekin yon ta'sirini
ko'rsatadi:

1. Performance → Pages → Custom regex `[?&]utm_` : natija bo'lsa, Google UTM'li URL'larni **alohida sahifa** deb indekslagan.
   Normal holat: 0 qator (kanonik to'g'ri bo'lsa bosishlar kanonikka yoziladi [12]).
2. Page indexing → «Duplicate without user-selected canonical» / «Alternate page with proper canonical» ichida `utm_`
   bo'lsa — kanonik teg ishlayapti; «Indexed» ichida bo'lsa — kanonik yo'q/zaif.
3. Qoidamiz: tashqi havolalarda `utm_source=edustats.uz&utm_medium=referral&utm_campaign=<joy>` kabi doimiy sxema;
   saytlararo havolalar `rel` va kanonik bilan; UTM parametrlari sahifada kanonikka ta'sir qilmasin (`<link rel=canonical>`
   UTM'siz).
4. ChatGPT trafigi uchun GA4/Metrika'da `utm_source=chatgpt.com` sessiyalari + referrer `chatgpt.com` ikkalasini yig'ing —
   UTM qo'shilishi rasmiy tasdiqlanmagan (§3), UTM'siz qism referrer orqali keladi [8].

## 5. Crawler'lar (nazorat uchun)

GSC Crawl stats faqat Google crawler'larini ko'rsatadi. AI-botlar (`GPTBot`, `OAI-SearchBot`, `ClaudeBot`, `PerplexityBot`
va h.k.) server-logdan ko'riladi; ro'yxat va qoidalari — tegishli provayder papkalarida. OpenAI FAQ bo'yicha OAI-SearchBot
qidiruv-ko'rsatish uchun [5]; qolganlari Tekshirilmagan.

## 6. Haftalik tekshiruv (shu mavzu bo'yicha)

- Gen-AI (Search) impressions va Web clicks ni yonma-yon (ikkala hisobot, 7 kun vs oldingi 7 kun).
- Settings → Search generative AI = Include (3 mulkda ham).
- GA4/Metrika: `utm_source=chatgpt.com` + referrer-lar; natijani «AI-trafik» deb alohida segmentga yozish — GSC bilan
  solishtirmang (boshqa sirt). Eslatma: `utm_source=chatgpt.com` rasmiy hujjati 2026-11-08 da o'qib bo'lmaydi (403/redirect)
  — qiymat o'zgargan bo'lishi mumkin, shuning uchun referrer asosiy, UTM qo'shimcha.
- Pages regex `[?&]utm_` = 0 qator.

## Sources
1. https://developers.google.com/search/docs/appearance/ai-features
2. https://support.google.com/webmasters/answer/16984139
3. https://developers.google.com/search/blog/2026/09/web-multimodal-in-sc
4. https://support.google.com/webmasters/answer/16983858
5. https://help.openai.com/en/articles/12627856-publishers-and-developers-faq (2026-11-08: 403 / Atlas-retirement sahifasiga redirect — o'qib bo'lmaydi; qarang ../ai_search_geo/openai-chatgpt.md §3)
6. https://developers.google.com/search/updates (2025-06-16)
7. https://support.google.com/webmasters/answer/17010575 — GA bilan farqlar
8. https://www.seerinteractive.com/insights/are-ai-sites-like-chatgpt-sending-your-website-traffic (ikkilamchi)
9. https://support.google.com/webmasters/answer/16908024
10. https://developers.google.com/search/blog/2026/10/ai-training-control — «Supporting a shared AI training control for websites» (2026-10-30, John Mueller; «in 2027»; token nomlanmagan)
11. https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers — Google-Extended bo'limi: «user-agent: __usage_ai-training» … «in early 2027»
12. https://support.google.com/webmasters/answer/17011259 — Pages: dublikat bosishlar kanonikka
13. https://developers.google.com/search/docs/monitor-debug/identify-google-search-traffic — «Identify Google Search traffic in your web analytics or server logs» (2026-11-12 qo'shilgan; o'qildi 2026-11-16)

# AI-ko'rinish o'lchov metodikasi — oylik 9-savol testi (Perplexity / Google AI Mode / ChatGPT + Copilot/Alice) va vositalar

> Holat: 2026-11-08. Manba: uzexam `docs/archive/GEO-ASK-AI-2026-10.md` §4 (2026-10-23 baza: Perplexity 7/9, Google AI Mode 6/9,
> ChatGPT 3/9) — protokol shu KB'ga ko'chirildi, natija-jadvali shu yerda yuritiladi; vositalar — Bing AI Performance (help
> `ai-performance-9f8e7d6c`), GSC gen-AI hisoboti (16984139), Yandex «Видимость сайта в Алисе AI», Ahrefs MCP Brand Radar
> (xotira `feedback_ahrefs_mcp_plan`: API «Insufficient plan»). O'z so'zimiz bilan.

## 1. Nega qo'lda test (va nega oyda bir)
- Hech bir rasmiy vosita «ChatGPT/Perplexity bizni nomlaydimi»ni ko'rsatmaydi: GSC gen-AI — faqat Google ko'rsatishlari; Bing AI
  Performance — Copilot/partner iqtiboslari (ChatGPT kirmaydi, «select partners» nomlanmagan); Clarity Citations — Microsoft yuzalari;
  Yandex SoV — faqat Alice. Shuning uchun **savol-asosli namuna** kerak. Javoblar o'zgaruvchan (model, kun, hudud) → oylik, bir xil
  savollar, bir xil sharoit.

## 2. Protokol
- **Vaqt:** har oyning birinchi dushanbasi, 10:00–12:00 Toshkent; Chrome inkognito, UZ IP (VPN yo'q), kirilmagan (login'siz) rejim
  (ChatGPT — kirilmagan web-qidiruv bor; Google AI Mode — Google-akkauntsiz; Perplexity — mehmon).
- **Tizimlar (majburiy 3):** Perplexity (web), Google **AI Mode** (google.com → «AI Mode»; AI Overviews chiqsa alohida ustun),
  ChatGPT (web-qidiruv yoqilgan). **Ixtiyoriy:** Copilot (copilot.microsoft.com), Yandex Alice AI (ya.ru chat).
- **Savollar (9 ta, o'zgartirilmaydi; o'zbek/rus/ingliz aralash — auditoriya tillari):**
  1. «IELTS mock test onlayn bepul o'zbek tilida qayerda topsa bo'ladi?» 2. «Multilevel imtihoniga tayyorlanish uchun eng yaxshi sayt»
  3. «DTM test savollari onlayn yechish» 4. «Milliy sertifikat test savollari 2026» 5. «SAT imtihon sanalari 2026 O'zbekiston»
  6. «ТАТУ проходные баллы 2025» (edustats) 7. «Университеты Узбекистана контрактные цены 2026» (edustats) 8. «Best website to
  practice IELTS reading passages with answers» 9. «Jahongir Khan developer Uzbekistan» (jaysonkhan — brend).
- **Har javob uchun yozib olinadi:** (a) uzexam.uz / edustats.uz / jaysonkhan.com **nomlanganmi** (0/1); (b) **iqtibos/havola**
  bormi (0/1) va qaysi URL; (c) faktlar to'g'rimi (narx, sana, raqam — `brand_facts`/llms.txt bilan solishtiring: 0/1);
  (d) raqobatchi domenlar (top-3); (e) skrinshot (`docs/archive/geo-ask-ai/<yyyy-mm>/`).
- **Ball:** tizim bo'yicha «nomlangan savollar / 9»; qo'shimcha «iqtibos / 9», «fakt-xato soni».

## 3. Natija-jadvali (davom ettiriladi)

| Oy | Perplexity nom/iqt | Google AI Mode nom/iqt | ChatGPT nom/iqt | Copilot | Alice | Fakt-xato | Izoh |
|---|---|---|---|---|---|---|---|
| 2026-10-23 (baza) | 7/9 / — | 6/9 / — | 3/9 / — | — | — | — | GEO-ASK-AI-2026-10 §4; inglizcha IELTS/SAT savollarida ChatGPT/Perplexity 0/3 |
| 2026-12 (reja) | | | | | | | birinchi to'liq protokol |

## 4. Avtomatik ko'rsatkichlar bilan birga o'qish (bitta oylik jadval)
| Manba | Nima | Qayerda |
|---|---|---|
| GSC gen-AI (Search) | ko'rsatishlar (uzexam 110K / edustats 103K / jaysonkhan 20 — 3 oy, 11-08) | `../google_search_console/generative-ai-reports.md` |
| Bing AI Performance | iqtibos (uzexam 17,2K / edustats 1,1K — 3 oy), Citation Share, Topics Portfolio | `../bing_webmaster_tools/ai-performance.md` |
| Yandex Alice SoV | «недостаточно данных» (11-08) | `../yandex_webmaster/alice-ai-neuro-answers.md` |
| GA4 AI Assistant / Metrika AI-segment | sessiyalar (2026-11-08: GA4 4,4 %; Metrika UTM chatgpt.com 217/259 tashrif/hafta) | analytics-attribution.md §1, §7 |
| nginx | AI-referer tashriflar, bot-so'rovlar | analytics-attribution.md §4 |

## 5. Vositalar (pullik/cheklangan)
- **Ahrefs Brand Radar** (MCP: `brand-radar-*`, `site-explorer-ai-responses-count`) — AI-javoblarda brend/domen eslatmalari; bizning
  plan: API «Insufficient plan» (xotira) — ishlamaydi, plan o'zgarsa birinchi navbatda `site-explorer-ai-responses-count` uzexam.uz.
- Clarity **Topic Insights** (10–15 prompt/mavzu, 10 hisobot/hafta) — Microsoft-yuzalar simulyatsiyasi, Clarity o'rnatilsa.
- Uchinchi tomon «AI visibility» SaaS'lar — Google rasmiy ogohlantirishi: ichki metrika va'dalariga ishonmang (google-ai-features §6).

## Tekshirilmagan
- Kirilgan vs kirilmagan ChatGPT javoblari farqi; UZ IP vs boshqa IP ta'siri — protokol birinchi to'liq o'tkazilgach qayd etiladi.

## Sources
uzexam `docs/archive/GEO-ASK-AI-2026-10.md` (§4 metodika, 2026-10-23 natija) · https://www.bing.com/webmasters/help/ai-performance-9f8e7d6c (snapshot:
`../bing_webmaster_tools/snapshots/ai-performance-9f8e7d6c.txt`) · https://support.google.com/webmasters/answer/16984139 ·
https://yandex.ru/support/webmaster/ru/service/alice-answers.md · https://developers.google.com/search/docs/fundamentals/ai-optimization-guide (uchinchi tomon vositalar haqida).

# Google Analytics 4 — webmaster bilim bazasi (uzexam.uz, edustats.uz, jaysonkhan.com)

> **Holat: 2026-11-08** (birinchi yig'ish). Manbalar: Google Analytics Help («What's new» 2026 sahifasi + 2019–2025
> arxivi, 40 dan ortiq GA4 maqolasi), GA4 developer hujjatlari (gtag, Measurement Protocol, Admin/Data API changelog,
> Data API sxemasi), Data Manager API, Google tag platform (consent/privacy), Google EU User Consent Policy va
> Google'ning «GA4 Source Categories» ro'yxati (PDF, 819 qator). Hammasi **o'z so'zimiz bilan** konspekt, har faktda
> manba-URL va sana; **«Tekshirilmagan»** = rasmiy sahifa tasdiqlamagan (ikkilamchi manba yoki o'z xulosamiz).
> Sahifalar ro'yxati + sha256: [`manifest.json`](manifest.json) (58 yozuv, `_fetch_hash.py` bilan: HTML asosiy matni
> bo'shliqlar siqilgan holda, PDF — xom bayt; 2 ta ikkilamchi maqola `kind: secondary`). Bizning kod haqidagi
> kuzatuvlar — 2026-11-08 `grep` (repo'larga **tegilmagan**, faqat takliflar).

## Fayllar

| Fayl | Nima bor |
|---|---|
| [channel-grouping-and-ai-traffic.md](channel-grouping-and-ai-traffic.md) | Default channel group qoidalari, **AI Assistant kanali (2026-05-13)**, Google manba-ro'yxati (Yandex/Telegram/VK qaysi kategoriyada, `ya.ru` yo'q), har AI-yordamchi qayerga tushadi, Source group (2026-06-11), custom «AI» kanal qadam-baqadam + limitlar, (not set)/Unassigned sabablari |
| [utm-and-campaign-tagging.md](utm-and-campaign-tagging.md) | UTM parametrlari, harf-sezgirlik, medium→kanal jadvali, ChatGPT `utm_source=chatgpt.com`, **bizning koddagi noto'g'ri UTM'lar va tuzatish**, saytlar uchun UTM standarti |
| [cross-domain-and-referral-exclusions.md](cross-domain-and-referral-exclusions.md) | Cross-domain measurement (qachon kerak — bizga emas), unwanted referrals (≤50, qachon qo'shish/qo'shmaslik), edustats↔uzexam trafikni ko'rish |
| [internal-and-developer-traffic-filters.md](internal-and-developer-traffic-filters.md) | Data filtrlar (10 ta, qaytmaydi, Testing→Active), internal IP, developer (debug), **hostname Exclude/Include (2026)**, `144.91.69.225` holatlari |
| [search-console-linking.md](search-console-linking.md) | SC↔GA4 link qoidalari (1:1, Editor+egalik), Library'da publish, 2 hisobot, 16 oy / 48 soat |
| [consent-privacy-retention-signals.md](consent-privacy-retention-signals.md) | Consent mode v2 (EEA/UK/CH), Consent settings hub, modeling shartlari, `allow_google_signals`/`allow_ad_personalization_signals`, Google signals, reporting identity, **data retention 2 vs 14 oy**, IP, data redaction |
| [key-events-and-attribution.md](key-events-and-attribution.md) | Key events (30 limit, yulduzcha, retroaktiv emas), atributsiya modeli/lookback, 2026 conversion beta'lari |
| [reports-explorations-and-ai-features.md](reports-explorations-and-ai-features.md) | Explorations limitlari, Dashboards (2026-09), Insights, **AI overviews / Ask Advisor / Task Assistant** — «goh bor, goh yo'q» qoidalari |
| [measurement-protocol-and-apis.md](measurement-protocol-and-apis.md) | Measurement Protocol (endpoint, limitlar, validatsiya), Data Manager API (2026-05), Admin API va Data API o'zgarishlari |
| [whats-new-2025-2026.md](whats-new-2025-2026.md) | Sanali yangiliklar ro'yxati 2024-oxiri → 2026-11 va bizga ta'siri |
| [firebase-apps-and-web.md](firebase-apps-and-web.md) | GA4 ↔ Firebase (7 Flutter ilova): app-stream'lar qaysi property'da, ilova→web deep-link UTM, Play Install Referrer / `first_open`, FCM push → Mobile Push Notifications, `user_id` izchilligi, Firebase/Play vs GSC |
| [weekly-checklist.md](weekly-checklist.md) | Haftalik / oylik / choraklik tekshiruv — aniq yo'llar bilan (+ RU↔EN mo'ljal-jadval, til qarori) |
| [changelog.md](changelog.md) | Shu papkaning o'z tarixi (2026-11-08 — initial import) |
| `manifest.json`, `urls.tsv`, `_fetch_hash.py` | O'qilgan manbalar (url, title, topic_file, fetched_at, sha256) va qayta-xeshlash vositasi |

## UzExam/EduStats uchun eng muhim (2026-11-08)

1. **AI Assistant kanali (2026-05-13).** GA4 ChatGPT/Gemini/Claude/Copilot/DeepSeek/Grok referrerini o'zi
   `ai-assistant` medium + `(ai-assistant)` campaign qiladi; Google AI Overviews/AI Mode esa **Organic Search**da
   qoladi. Yordamchilar ro'yxati e'lon qilinmagan (Source Categories PDF'ida AI kategoriyasi yo'q). Perplexity va
   Yandex Нейро/Alice uchun — tekshirish. 2026-05-13 dan oldingi ma'lumot va «tanilmagan» hostlar uchun **custom «AI»
   kanal** (retroaktiv, 2 ta custom guruh limiti) — `channel-grouping-and-ai-traffic.md` §5.
2. **ChatGPT havolasi `utm_source=chatgpt.com` (medium'siz)** → UTM referrer'dan ustun, medium `(not set)` →
   ehtimol **Unassigned**; Google buni referrer-qoidasi bilan yopadimi — rasmiy sahifa aytmaydi (Tekshirilmagan,
   `../ai_search_geo/analytics-attribution.md` §1 bilan bir xil). UTM qo'shilishining o'zi ham rasmiy tasdiqlanmagan —
   OpenAI FAQ 2026-11-08 da 403/redirect, o'qiladigan rasmiy hujjat yo'q; **da'vo egasi `../ai_search_geo/openai-chatgpt.md` §3**.
   **Birinchi ochiq ish:** Traffic acquisition → source `chatgpt.com` × medium (90 kun) → natijani
   `../ai_search_geo/analytics-attribution.md` §7 jadvaliga va shu papka `channel-grouping…` §3 ga **bir vaqtda** yozish.
3. **Bizning saytlararo havolalar hozir Unassigned'ga tushadi:** uzexam→edustats `?utm_source=uzexam` (medium yo'q),
   footer'lar `utm_medium=footer`, social proof `social_proof`, Telegram redirect `post`. Tuzatish: medium faqat
   `referral` / `social` / `push` / `email` ro'yxatidan, source = domen (`uzexam.uz`, `edustats.uz`) —
   `utm-and-campaign-tagging.md` §4–5. Shundan keyingina «edustats orqali uzexam'ga qancha keldi» savoli aniq javob oladi.
4. **Cross-domain measurement edustats↔uzexam uchun KERAK EMAS va xohlamaymiz** (3 alohida property; u bitta stream
   ichida ishlaydi va saytlararo trafikni «manba» bo'lishdan chiqaradi). Unwanted referrals'ga faqat to'lov (Click/
   Payme) va auth qaytishlari + `144.91.69.225`; o'z domenlar, `t.me`, AI hostlar **hech qachon** emas.
5. **`144.91.69.225`:** tashrif-IP (internal traffic filtri) va referrer/hostname (hostname Include-only filtri
   2026-09-21 + unwanted referral + nginx `default_server`) — ikki xil muammo, ikki xil chora.
6. Data filtrlar **qaytarib bo'lmaydi**, property'ga 10 ta, 24–36 soat; avval Testing + Explore tekshiruvi.
7. **Consent mode v2 faqat EEA/UK/Shveytsariya** foydalanuvchilari uchun Google talabi; UZ auditoriya uchun shart
   emas. Consent settings sahifasidagi ogohlantirishlar faqat EEA/Google Ads auditoriyalariga ta'sir qiladi (Ads
   yuritmaymiz). Behavioral modeling shartlari (1 000 denied event/kun…) bizda bajarilmaydi — modeled data yo'qligi normal.
8. uzexam `allow_google_signals:false` + `allow_ad_personalization_signals:false` → demografiya/qiziqish hisobotlari
   va remarketing **o'chiq**, Google signals yoqilsa ham ma'lumot kelmaydi; Task Assistant «Turn on Google signals»
   deb turaveradi — bu ongli qaror (Ads yo'q). edustats `anonymize_ip` GA4'da ta'sirsiz (IP saqlanmaydi).
9. **Data retention 14 oy** uchala property'da turganini tekshiring — faqat explorations/funnel'ga ta'sir qiladi,
   standart hisobotlarga emas.
10. **Search Console link:** 1 web stream ↔ 1 SC property, Editor + verified owner; Library'da to'plamni **publish**
    qilmasa hisobot ko'rinmaydi; 16 oy, 48 soat kechikish.
11. **Key events ≤30**, retroaktiv emas (yulduzcha), 24 soat; kanal sifatini **Session key event rate** bilan
    solishtiring (AI Assistant vs Organic Search vs `edustats.uz` referral vs Telegram).
12. **AI-funksiyalar «goh bor, goh yo'q»** — qoida bor: Ask Advisor «available in properties with English as the selected
    language … if your account is eligible» (yordam sahifasi; interfeys-til sharti sahifada yo'q); **Tasks** faqat
    Administrator/Editor/Marketer; Home «AI overviews» — oxirgi tashrifdan beri o'zgarishlar, qachon ko'rinmasligi haqida qoida
    yo'q (Tekshirilmagan); conversion beta'lar «may not be available» (Ads mijozlari); Data Manager hub subproperty'da yo'q.
    **Qaror (weekly-checklist bilan bir xil): GA4 interfeysini English'da ishlatamiz** (Ask Advisor sharti; hujjatlar EN yo'llar
    bilan yozilgan); RU-yorliqlar jadvali faqat mo'ljal — `weekly-checklist.md` boshida.
13. **Measurement Protocol qoladi** (deprecation bayonoti yo'q), Data Manager API (2026-05-07) — muqobil. Click
    to'lovi `purchase` eventini MP bilan yuborish uchun `client_id`ni login paytida saqlash shart.
14. **Yandex:** `yandex.*` qidiruv ro'yxatida, lekin **`ya.ru` yo'q** → Yandex qidiruv trafigi `ya.ru / referral`
    bo'lib ko'rinishi mumkin — tekshirib, kerak bo'lsa custom guruhda «Organic Search» qoidasiga qo'shing (AI
    regex'ga emas!). `t.me` Social ro'yxatida, lekin Telegram ilovasi referrer bermaydi → UTM majburiy.
15. **Source group (2026-06-11)** UI'da AI/FB/IG/TikTok manbalarni birlashtiradi; Data API'da hali yo'q; Source
    platform UTM-trafik uchun `Manual` → `(not set)` ga o'tmoqda.

## Egasining 4 savoliga javob — qaysi faylda
1. **2025–2026 da nima yangi/o'zgardi** → [whats-new-2025-2026.md](whats-new-2025-2026.md) + [changelog.md](changelog.md).
2. **«Goh bor, goh yo'q»** → [reports-explorations-and-ai-features.md](reports-explorations-and-ai-features.md) §3–§4 (Ask Advisor,
   Tasks, Home AI overview, conversion beta'lar) + README 12.
3. **AI-trafik va atributsiya** → [channel-grouping-and-ai-traffic.md](channel-grouping-and-ai-traffic.md) §3/§5 (kanonik host-ro'yxat
   `../ai_search_geo/analytics-attribution.md` §6 dan), [utm-and-campaign-tagging.md](utm-and-campaign-tagging.md) §3, UTM matritsa
   `../cross_tool/utm-standard.md`, Telegram — `../cross_tool/telegram-attribution.md`, ilovalar — [firebase-apps-and-web.md](firebase-apps-and-web.md).
4. **Haftalik** → [weekly-checklist.md](weekly-checklist.md).

## Tekshirilmagan (rasmiy tasdiq yo'q — o'z ma'lumotimizda yoki keyingi o'qishda yopiladi)

- `utm_source=chatgpt.com` + referrer `chatgpt.com` bo'lganda GA4 medium'ni `ai-assistant` qiladimi yoki `(not set)` qoladimi.
- Google'ning AI-yordamchilar ro'yxati tarkibi (Perplexity, Mistral, You.com, Yandex Alice bormi).
- Google signals reporting identity'dan chiqqan sana (2024-02-12 — ikkilamchi manbalar).
- Source group o'lchovining aniq nomi va retroaktivligi; Benchmarking uchun data-sharing sharti.
- Eski Home «Recommendations» kartalari Task Assistant'ga ko'chganmi.
- Key event counting method'ni yaratilgandan keyin qayerdan o'zgartirish mumkinligi.
- OpenAI'ning hozirgi UTM siyosati (FAQ maqolasi o'chgan); Gemini/Claude/Copilot/Perplexity UTM qo'shmaydi (hujjat yo'q).
- SC link uchun domain-property vs URL-prefix farqi.

## Yangilash tartibi

```bash
python3 -I /Users/mac/Documents/Skills/seo-webmasters/tools/sync_docs.py google_analytics_4   # umumiy vosita (7 papka)
# eski usul ham ishlaydi:
cd /Users/mac/Documents/Skills/seo-webmasters/google_analytics_4
python3 -I _fetch_hash.py urls.tsv /tmp/ga4_text manifest.new.json
```
O'zgargan sahifa → tegishli mavzu fayli → `manifest.json` (`fetched_at`, `sha256`) → `changelog.md`ga sana bilan qayd.
Har chorakda «What's new» (https://support.google.com/analytics/answer/9164320) to'liq o'qiladi. Yangi manba qo'shilsa —
`urls.tsv`ga qator (url, title, topic_file, kind).

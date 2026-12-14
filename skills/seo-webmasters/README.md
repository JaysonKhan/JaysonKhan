# Webmaster / qidiruv-analitika hujjatlari — umumiy indeks (uzexam.uz · edustats.uz · jaysonkhan.com)

> **Holat: 2026-11-08** (birinchi yig'ish 6 papkada + o'sha kuni kechki tekshiruv-tuzatishlar va `cross_tool/` qo'shilishi; skill-tuzilma —
> `SKILL.md`, `~/.claude/skills/seo-webmasters` → symlink). Yangilash: `python3 tools/sync_docs.py` (7 papka manifest'i + rasmiy indeks-sahifalar;
> `--links`, `--baseline`) → o'zgarganlarni qayta o'qish → mavzu-fayl + `manifest.json` + `changelog.md`. Rasmiy manbalar WebFetch/Chrome bilan
> o'qilgan; ikkilamchi — faqat sana; isbotlanmagan fakt — «Tekshirilmagan». Haftalik dushanba-marshruti — `SKILL.md` «Haftalik SEO-tekshiruv».

| Papka | Manbalar (manifest) | Asosiy fayllar |
|---|---|---|
| [google_search_console](google_search_console/README.md) | 82 (68 rasmiy, 14 ikkilamchi) | performance-report, generative-ai-reports, data-freshness-and-anomalies, crawl-stats-and-robots-report, weekly-checklist |
| [google_analytics_4](google_analytics_4/README.md) | 59 (57 rasmiy) | channel-grouping-and-ai-traffic, utm-and-campaign-tagging, internal-and-developer-traffic-filters, firebase-apps-and-web |
| [bing_webmaster_tools](bing_webmaster_tools/README.md) | 105 (25 JS-sahifa Chrome; `snapshots/`) | ai-performance, indexnow, crawlers-and-ai-controls, search-performance-and-ai-attribution |
| [yandex_webmaster](yandex_webmaster/README.md) | 82 (+ jonli UI tekshiruvi) | outage-2026-10, security-violations-and-excluded-pages, query-analytics, serp-presentation, signs-reviews-reputation |
| [yandex_metrika](yandex_metrika/README.md) | 169 (2 `llms.txt` indeks, 138 rasmiy hujjat, 19 yangilik) | ai-assistant-traffic, traffic-sources-reports, logs-api, monitoring-reports, whats-new-2025-2026 |
| [ai_search_geo](ai_search_geo/README.md) | 63 (4 Chrome) | analytics-attribution (**§6 kanonik AI-host ro'yxati**, **§7 o'z o'lchovimiz**), openai-chatgpt, google-ai-features, our-sites-audit-weekly, ai-visibility-measurement |
| [cross_tool](cross_tool/README.md) | 17 | **utm-standard**, **bunzy-blog-roi**, telegram-attribution, ownership-and-notifications |

## Auditlar

- [2026-11-30](audits/2026-11-30.md) — hafta o'lchovi: November core update 10–24 noy (dekabrdagisi e'lon qilingan), uzexam indeks 88,8K → 81,2K va navbat 60K, «Просканирована…» 2-o'sish, **56 493 arxivlangan savol qayta e'londa**, AI-trafik −19…−28 %, `/ielts/*` −25 %; Bing o'lchanmadi.
- [2026-11-23](audits/2026-11-23.md) — hafta o'lchovi: ⚠️ uzexam `/q/*` CTR 2,0 → 0,9 % (11-14 deploy bilan bir kun), organic→direct qisman qaytdi, GA4 `sign_up` server bilan tenglashdi + birinchi `purchase`, Gen-AI +29 %; Bing o'lchanmadi.
- [2026-11-16](audits/2026-11-16.md) — hafta o'lchovi: uzexam organic→direct siljishi (11-08 dan, GSC tekis), edustats bot-trafik (11-11 dan), Bing AI uzexam −44 %, Google Referer sahifasi (11-12).
- [2026-11-08](audits/2026-11-08.md) — hafta o'lchovi (GSC/Metrika/GA4/Bing/Yandex), ChatGPT ~4 %, UTM tuzatildi, Bunzy verdikti, sarhisob.

## Eng muhim xulosalar (2026-11-08, 7 papkadan)

- **2026-08-31** — GSC «Эффективность → Генеративный ИИ» hisoboti hamma saytlarda, lekin faqat impressions (queries yo'q); uzexam 110K / edustats 103K /
  jaysonkhan 20 ko'rsatish (3 oy, 11-08); AI-kliklar Web/organik ichida (GA4'da Organic Search) → haftalik naqsh: AI-impressions ↑ & Web clicks ↓.
  Hisobot kam ko'rsatishli mulkda menyuda ko'rinmaydi — «bir bor, bir yo'q»ning sababi. → [google_search_console/generative-ai-reports.md](google_search_console/generative-ai-reports.md)
- **2026-04-03 (Google e'loni)** — GSC impressions 2025-05-13…2026-04-27 kam ko'rsatilgan → CTR **va o'rtacha pozitsiya** ham noto'g'ri (clicks to'g'ri);
  2025-09 `&num=100` o'chirilishi — desktop impressions ↓ / pozitsiya ↑ artefakti (2). Bizning 2026-06/08 baseline'lar va striking-distance tahlili shu
  davrda — ishonchsiz; 11-02 o'lchovi tashqarida. → [google_search_console/data-freshness-and-anomalies.md](google_search_console/data-freshness-and-anomalies.md) §2
- **2025-12-04 → 2026-11-08** — GSC «Настройте отчет … с помощью ИИ» (AI-powered configuration): eksperimental, 20 so'rov/kun; rasmiy ikki manba zid
  («small percentage of users» vs «limited set of websites»); 11-08 edustats mulkida bor, uzexam'da yo'q — rollout, sozlama emas. Recommendations
  kartasi faqat tavsiya bo'lganda; «AI tavsiya» degan alohida funksiya yo'q. → [google_search_console/performance-report.md](google_search_console/performance-report.md) §7,
  [recommendations-insights-achievements.md](google_search_console/recommendations-insights-achievements.md) §1, §4
- **2026-05-13** — GA4 «AI Assistant» kanali avtomatik (ChatGPT/Gemini/Claude/Copilot/DeepSeek/Grok referer → `ai-assistant` medium); Google AI
  Overviews/AI Mode Organic Search'da qoladi; Source group (06-11); Ask Advisor faqat English property; Tasks rolga bog'liq. **Metrika'da AI-manba turi YO'Q**
  → saqlangan segment (referer ∪ utm_source) 3 hisoblagichda. → [google_analytics_4/channel-grouping-and-ai-traffic.md](google_analytics_4/channel-grouping-and-ai-traffic.md),
  [yandex_metrika/ai-assistant-traffic.md](yandex_metrika/ai-assistant-traffic.md)
- **2026-11-08 — ChatGPT allaqachon sezilarli manba** — **2026-11-08 o'lchov (1–7 noy, GA4 + Metrika):** ChatGPT havolalari `utm_source=chatgpt.com` bilan keladi (medium yo'q). Metrika «Метки UTM»: uzexam **217**, edustats **259** tashrif/hafta (~3,6 % / ~6,6 %). Metrika ularning **98 %ini «Прямые заходы»**ga yozadi (ChatGPT referer yubormaydi) — edustats «to'g'ridan-to'g'ri» trafikining ~16 %i aslida ChatGPT. GA4 uzexam: `chatgpt.com / ai-assistant` **260** seans, «AI Assistant» kanali jami **268 (4,4 %)** — UTM'li ChatGPT sessiya Unassigned'ga emas, AI Assistant'ga tushadi. Gemini referer bilan: 7–8/hafta har saytda.
  → [ai_search_geo/analytics-attribution.md](ai_search_geo/analytics-attribution.md) §4 (nginx nega yaroqsiz), §7 (natija jadvali)
- **2026-11-08 (kod-grep)** — Saytlararo/bot havolalarimiz GA4'da **Unassigned**: `?utm_source=uzexam` medium'siz, footer `utm_medium=footer`, social proof
  `social_proof`, Telegram redirect `post` → «edustats orqali uzexam'ga qancha keldi» savoli hozir javobsiz. Yagona matritsa: source = domen
  (`edustats.uz`/`uzexam.uz`), medium ∈ `referral`/`social`/`push`/`email`/`cpc`; kodga hali tegilmagan. → [cross_tool/utm-standard.md](cross_tool/utm-standard.md),
  [google_analytics_4/utm-and-campaign-tagging.md](google_analytics_4/utm-and-campaign-tagging.md) §4–5
- **2026-11-08** — Telegram bot/kanal/Mini App in-app webview referer bermaydi → UTM'siz hammasi **Direct**; `?start=` / `tgWebAppStartParam` → to'liq UTM
  (kanal `telegram`+`social`, bot `telegram`+`push`); Direct > 40 % = UTM yo'q; cross-domain measurement edustats↔uzexam uchun KERAK EMAS.
  → [cross_tool/telegram-attribution.md](cross_tool/telegram-attribution.md), [google_analytics_4/cross-domain-and-referral-exclusions.md](google_analytics_4/cross-domain-and-referral-exclusions.md)
- **2026-02-10 → 2026-10-13** — Bing **AI Performance** (Citations → Intents/Topics/Citation Share/Compare 06-16 → Topics Portfolio Beta 10-13): uzexam
  **17,2K iqtibos**/90 kun (IELTS reading-passage'lar, «ingliz tilidan testlar» 11,8 % ulush), edustats 1,1K, jaysonkhan 0 — eng boy AI-ko'rinish manbai;
  klik emas; Topics Portfolio tabi faqat yetarli ma'lumotda (jaysonkhan'da yo'q). Copilot kliklari WMT'da «Web and Chat» ichida ajralmaydi.
  → [bing_webmaster_tools/ai-performance.md](bing_webmaster_tools/ai-performance.md), [search-performance-and-ai-attribution.md](bing_webmaster_tools/search-performance-and-ai-attribution.md)
- **2026-10-25 / 11-06** — IndexNow: uzexam soatlik change-only'ga o'tdi → «batch mode» qoidasi yo'qoldi; edustats hali kunlik 1,2K paket (faqat qo'lda
  buyruq) → Moderate yonib turibdi; jaysonkhan kalit yo'q (High). Bing Site Scan Bing IP'dan emas → uzexam crawler-tasdiq (inv. 143) ban qilishi mumkin.
  → [bing_webmaster_tools/indexnow.md](bing_webmaster_tools/indexnow.md) §6, [recommendations-site-scan-inspection.md](bing_webmaster_tools/recommendations-site-scan-inspection.md) §2
- **2026-10-30** — AI-o'qitish signali umumlashmoqda: Bing «AI Preferences» (`__usage_ai-training` robots.txt + `ai-training`/`ai-grounding` meta; kuchga
  2027-02-01, NOARCHIVE/NOCACHE 2027-03-01 dan o'qilmaydi), Google «early 2027», Anthropic 10-30 dan. Bizda NOARCHIVE/NOCACHE yo'q, siyosat
  `Content-Signal: ai-train=yes` → hozir amal yo'q; o'zgarsa bitta guruh yetadi. → [bing_webmaster_tools/crawlers-and-ai-controls.md](bing_webmaster_tools/crawlers-and-ai-controls.md) §3,
  [ai_search_geo/content-signals-aipref.md](ai_search_geo/content-signals-aipref.md)
- **2026-05-15 / 06-15** — Google: gen-AI'da ko'rinish = oddiy SEO; llms.txt / Markdown / maxsus schema **kerak emas** (indekslangan + snippet + Include
  yetadi); Bing/OpenAI/Anthropic/Perplexity llms.txt bo'yicha bayonot yo'q → fayl zararsiz «konsistentlik-fayli», tayanch emas; FAQ rich result 2026-05 dan
  yo'q, Practice problem 2026-01 — markup qoldiqlari tozalansin. → [ai_search_geo/llms-txt.md](ai_search_geo/llms-txt.md),
  [google_search_console/search-central-policies-2025-2026.md](google_search_console/search-central-policies-2025-2026.md) §5, [experience-and-enhancements.md](google_search_console/experience-and-enhancements.md) §4
- **2026-10-07 → 10-29** — Yandex DC-avariya: Вебмастер «данные временно не обновляются» (Сводка, Региональность, Показатели качества), eksport yo'q,
  «Нейровебмастер» o'chiq; Metrika 10-16 dan cheklangan rejim (ma'lumot yig'ilgan, 10-11 dan kechikib ko'rsatiladi, Logs API kechikkan); «Узбекистан»
  hudud so'rovi (10-25) 14 kun navbatda → oktabr–noyabr Yandex raqamlariga asoslanib qaror yo'q, grafiklarga izoh. → [yandex_webmaster/outage-2026-10.md](yandex_webmaster/outage-2026-10.md),
  [yandex_metrika/whats-new-2025-2026.md](yandex_metrika/whats-new-2025-2026.md) §1, [yandex_webmaster/regionality.md](yandex_webmaster/regionality.md)
- **2026-05-20** — Metrika 4 atributsiya modeli o'chdi («Первый», «Последний значимый», «из Директа»…), qoldi `last` / `cross_device_first` /
  `cross_device_last_significant` / `automatic`; API 06-25 dan eski nomlarni jim map qiladi; Reporting API kvota 200 so'rov/5 min (2025-12-17); просмотр-hisoblash
  2025-04-30 dan o'zgargan → YoY faqat «(устар.)» metrikalar bilan. → [yandex_metrika/traffic-sources-reports.md](yandex_metrika/traffic-sources-reports.md) §5,
  [reporting-api.md](yandex_metrika/reporting-api.md) §3, [filters-robots-and-data-gaps.md](yandex_metrika/filters-robots-and-data-gaps.md) §4
- **2026-11-08 (jonli UI)** — Yandex: uzexam dubl title/description **1 347 / 4 110** (`/u/<id>/` profillar, `/sat/learn/*` robotga «Premium talab qilinadi»);
  «Обход по счётчикам Метрики» 3 saytda ham yoqilmagan; «Видимость в Алисе AI» 3 saytda «Пока недостаточно данных»; ИКС 10 / — / 10 (ranjirlashga ta'sir yo'q);
  «Баллы за отзывы» RF-rezident + .ru/.su/.рф sharti → **bizga mavjud emas**; Turbo yopiq (2025-04-01). → [yandex_webmaster/titles-descriptions-duplicates.md](yandex_webmaster/titles-descriptions-duplicates.md),
  [metrika-link-and-counter-crawl.md](yandex_webmaster/metrika-link-and-counter-crawl.md), [signs-reviews-reputation.md](yandex_webmaster/signs-reviews-reputation.md) §4
- **2026-11-08 — Bunzy (AI blog) verdikti** — 20 post, 2-haftada Google 7 klik/189 ko'rsatish; bitta qo'llanma 316 klik/hafta → past ROI,
  obuna 11-19 da tugaydi (uzaytirilmaydi), postlar qoladi va qo'llanmalarga bog'lanadi. Bizda CDN yo'q. → [cross_tool/bunzy-blog-roi.md](cross_tool/bunzy-blog-roi.md)

## Vosita → bizda yoqilganmi / tekshirilgan sana

«—» = tekshirilmagan yoki ma'lumot yo'q. Sana — kabinetda ko'rilgan/sozlangan kun; sozlama kabinetdan o'zgartirilmagan.

| Vosita | Funksiya | uzexam.uz | edustats.uz | jaysonkhan.com | Izoh |
|---|---|---|---|---|---|
| GSC | URL-prefix mulk tasdiqlangan | ✅ (11-08) | ✅ (11-08) | ✅ (11-08) | `sc-domain:uzexam.uz` bu akkauntda tasdiqlanmagan — ochiq savol; Crawl stats faqat domen/ildiz mulkda |
| GSC | Discover («Рекомендации» ★) ma'lumot | ✅ `/c/multilevel/en/` 25 klik (2026-10) | yo'q (menyuda 11-08) | yo'q | chegara — [discover.md](google_search_console/discover.md) |
| GSC | «Генеративный ИИ» hisoboti (3 oy impressions) | 110K (11-08) | 103K (11-08; `/kontrakt-narxlari/` 8,7K) | 20 (11-08) | faqat impressions |
| GSC | Search generative AI control | Include (11-08) | Include (meros, 11-08) | — | o'zgartirmaymiz |
| GSC | AI-konfiguratsiya tugmasi | yo'q (11-08) | bor (11-08) | — | rollout; 20 so'rov/kun |
| GSC | GA4 bilan bog'lanish (Связи) | — | — | — | 1 stream ↔ 1 mulk, Library'da publish |
| GA4 | Property / stream | `G-5YW06GGM6B` (2026-10-25 dan; Google signals off, ad-personalization off) | `G-4ZE8XPYEFT` | `G-9F7G0KQ0ZH` | uzexam demografiya hisobotlari ongli o'chiq (Ads yo'q) |
| GA4 | «AI Assistant» kanali | avto (2026-05-13 dan) | avto | avto | custom «AI» guruh — faqat 05-13 dan oldingi ma'lumot/tanilmagan hostlar uchun |
| GA4 | Hostname Include / internal IP filtri / retention 14 oy | — | — | — | [internal-and-developer-traffic-filters.md](google_analytics_4/internal-and-developer-traffic-filters.md) |
| Bing WMT | Sayt tasdiqlangan | ✅ (11-06) | ✅ (11-06) | ✅ (11-06) | + talabaovozi.uz tasdiqlangan |
| Bing WMT | IndexNow kaliti | ✅ soatlik change-only (2026-10-25 dan) | ✅ faqat qo'lda buyruq (kunlik paket → «batch mode» Moderate) | yo'q (High) | Yandex ham shu kalitni qabul qiladi |
| Bing WMT | AI Performance | ✅ 17,2K iqtibos / 90 kun, Topics Portfolio bor (11-06) | ✅ 1,1K, Topics bor (11-06) | 0 iqtibos, Topics yo'q (11-06) | klik emas; [ai-performance.md](bing_webmaster_tools/ai-performance.md) |
| Bing WMT | Clarity ulangan | — | — | — | Bot Activity CDN-integratsiya talab qiladi — bizda CDN yo'q → mavjud emas |
| Yandex Вебмастер | Sayt tasdiqlangan | ✅ | ✅ | ✅ | |
| Yandex Вебмастер | Metrika hisoblagichi bog'langan («Привязка») | ✅ (2026-10-25) | ✅ (2026-10-25) | ✅ (2026-10-25) | |
| Yandex Вебмастер | «Обход по счётчикам» | yo'q (11-08) | yo'q (11-08) | yo'q (11-08) | edustats — yoqish; uzexam — yopiq zonalar tekshirilgach |
| Yandex Вебмастер | Региональность «Узбекистан» | so'ralgan 2026-10-25 (navbatda 11-08) | so'ralgan 2026-10-25 (navbatda 11-08) | — | avariya sababli kechikish; qayta yubormaymiz |
| Yandex Вебмастер | ИКС | 10 (11-08) | — (11-08) | 10 (11-08) | ranjirlashga ta'sir yo'q |
| Yandex Вебмастер | «Видимость сайта в Алисе AI» | недостаточно данных (11-08) | недостаточно данных (11-08) | недостаточно данных (11-08) | |
| Yandex Metrika | Hisoblagich | `110054001` (Вебвизор/карта кликов off, IP anonim, 13 yoshgacha yo'q) | `110060210` | `108550200` | IP-maskalash geo-aniqlikni pasaytiradi — [privacy-retention-and-data.md](yandex_metrika/privacy-retention-and-data.md) |
| Yandex Metrika | Segment «AI assistants» | — | — | — | yaratilmagan; retsept — [ai-assistant-traffic.md](yandex_metrika/ai-assistant-traffic.md) |
| Robots / AI | `Content-Signal` (ai-train) | `ai-train=yes` (2026-10-19) | — | — | [content-signals-aipref.md](ai_search_geo/content-signals-aipref.md) |
| Robots / AI | `llms.txt` | ✅ | ✅ | — | Google ishlatmaydi; konsistentlik-fayli |
| Robots / AI | Dataset-botlar (CCBot/Meta/Amazon/Applebot-Extended) | yopiq (10-19) | ochiq (11-08) | ochiq (11-08) | egasi qarori kerak — [our-sites-audit-weekly.md](ai_search_geo/our-sites-audit-weekly.md) |

## Egasining 4 savoli → qayerda javob

| Savol | Qisqa javob (2026-11-08) | Qayerda batafsil |
|---|---|---|
| **1. 2025–2026 da nima yangi/o'zgardi?** | GSC: gen-AI hisoboti + Search generative AI control (08-31), Web: multimodal (09-24), branded filtri, annotations, AI-konfiguratsiya (eksperimental), impressions/pozitsiya xatosi 2025-05…2026-04; GA4: AI Assistant kanali (05-13), Source group (06-11), hostname Include-only (09-21), Task Assistant, Ask Advisor; Bing: AI Performance (02-10 → Topics Portfolio 10-13), AI Preferences (10-30), guidelines qayta yozildi, SOAP/POX o'chdi; Yandex: 2026-10 avariya, «Видимость в Алисе AI», ИКС algoritmi, GET-parametrlar; Metrika: 4 atributsiya modeli o'chdi, Retention/benchmark hisobotlari, API kvota; AI: Google «llms.txt kerak emas», AIPREF `__usage_ai-training` | har papka `changelog.md` / `whats-new-*.md` |
| **2. «Bir ishlab, bir ishlamayapti» — rasmiy shartlar** | GSC Recommendations — faqat tavsiya bo'lganda; AI-konfiguratsiya — rollout (ikki manba zid); gen-AI hisoboti — yetarli impressions; Discover — chegara. GA4: Ask Advisor — English + eligibility; Tasks — rol. Bing: Topics Portfolio/grounding queries — ma'lumot yetarliligi. Yandex: «—»/«Пока недостаточно данных», avariya rejimi; Metrika: Инсайты ≥100 tashrif, «Новые отчёты» opt-in | `SKILL.md` «Qachon nima qilish» №2 dagi fayllar |
| **3. AI-trafik va atributsiya (ChatGPT'dan kelyaptimi? edustats→uzexam qancha?)** | **Ha, ~4 %**: GA4 «AI Assistant» 268 seans/hafta (uzexam); Metrika «Метки UTM» chatgpt.com 217 (uzexam) / 259 (edustats) — Metrika ularni «Прямые заходы» deb hisoblaydi. GSC — faqat Google AI (impressions). Saytlararo: 2026-11-08 dan hamma havola UTM'li (`utm_source=uzexam|edustats|jaysonkhan`, medium `referral|footer|tile`) + uzexam'da birinchi-tashrif muhri `User.acq_*` (`acquisition_report`) | `ai_search_geo/analytics-attribution.md` §4/§6/§7; `cross_tool/utm-standard.md`; `uzexam/docs/UTM-ATTRIBUTION.md` |
| **4. Haftalik nimani tekshirish** | bitta dushanba-marshruti (22 qadam, A–E bloklar, ≈70 daqiqa / 3 sayt) + oylik/choraklik qo'shimcha | `SKILL.md` «Haftalik SEO-tekshiruv» |
| **+ Bunzy (AI blog) foydasi tegyaptimi?** | yo'q darajada: 7 klik/hafta vs qo'llanma 316; obuna uzaytirilmaydi, postlar qo'llanmalarga bog'lanadi; oylik qayta o'lchov | `cross_tool/bunzy-blog-roi.md` |

## Dushanba-marshruti

To'liq jadval (22 qadam, RU yorliqlar bilan, har qator → papka-fayl) — `SKILL.md` «Haftalik SEO-tekshiruv»; papka-darajadagi ro'yxatlar —
har papkaning `weekly-checklist.md`i. Natijalar `seo-measure-*` xotirasiga sana bilan.

## Ochiq savollar (egasiga / keyingi dushanbaga)

- Bunzy postlari: 3 oyda 0 klik olgan, qo'llanma bilan bir xil intent'li postlarni 301 qilish (2027-02 da qaror) — `cross_tool/bunzy-blog-roi.md` §2.
- `sc-domain:uzexam.uz` bu akkauntda tasdiqlanmagan — domain property bormi/boshqa akkauntdami; egalik inventari «?» kataklari (`cross_tool/ownership-and-notifications.md`).
- GA4/Metrika'da ChatGPT UTM/kanal o'lchovi (`ai_search_geo/analytics-attribution.md` §7) — hajm ≥ 30 sessiya bo'lgach.
- Saytlararo/bot UTM'larni matritsaga keltirish — kod-ish (uzexam/edustats shablonlari), hali qilinmagan.
- AI-konfiguratsiya rollout birligi (user vs website) — rasmiy ikki manba zid.
- edustats/jaysonkhan'da CCBot/Meta/Amazon/Applebot-Extended ochiq qolsinmi; `/q/` darvozasidan AI-qidiruv botlari o'tsinmi.
- GA4 property-tuzilma: 7 ilova app-stream'lari qaysi property'da (`google_analytics_4/firebase-apps-and-web.md` §1).
- edustats IndexNow'ni uzexam naqshiga (soatlik change-only) o'tkazish; jaysonkhan'ga kalit.

Fayllar — o'z so'zimiz bilan konspekt + manba-havola; rasmiy sahifalar so'zma-so'z ko'chirilmagan.

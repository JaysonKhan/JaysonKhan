# Hisobotlar, Explorations, Dashboards va GA4'dagi AI-imkoniyatlar («goh bor, goh yo'q» qoidalari)

> Holat: 2026-11-08. Manbalar: https://support.google.com/analytics/answer/7579450 (explorations),
> https://support.google.com/analytics/answer/17217303 (dashboards), https://support.google.com/analytics/answer/9443595 (insights),
> https://support.google.com/analytics/answer/15598263 («AI overviews» = generated insights),
> https://support.google.com/analytics/answer/16675569 (Ask Advisor), https://support.google.com/analytics/answer/16888318 (Task Assistant),
> https://support.google.com/analytics/answer/18107176 (Data Manager), What's new 2026 + arxiv 2025. O'z so'zimiz bilan.

## 1. Explorations — limitlar

| | Qiymat |
|---|---|
| Texnikalar | free form, funnel, path, segment overlap, user explorer, cohort, user lifetime |
| Limitlar | 200 exploration/foydalanuvchi/property; 500 ulashilgan/property; 10 segment, 10 filtr/tab, 10 tab, 20 dimension + 20 metrika |
| Sampling | so'rov >10M event bo'lsa namunali (yashil/sariq ikonka); thresholding — demografiya/signals bo'lsa |
| Retention | faqat data retention ichidagi ma'lumot (2 vs 14 oy — `consent-privacy-retention-signals.md` §4) |
| Ulashish | Analyst+ ulashadi, ko'ruvchi nusxa oladi; eksport Sheets/TSV/CSV/PDF |
| 2025 | 01-21 property'lararo nusxalash; 04-07 va 08-25 yangi match-type'lar (item-scope, Audience) |

## 2. Dashboards (2026-09-09) va boshqa hisobot yangiliklari

- Reports → **+ Create → Dashboard**: grid, scorecard/table/line/bar/donut/funnel; standard'da **15 karta**
  (premium 30); Save → Publish → chap menyu; Editor/Admin yaratadi, hamma ko'radi; API/segment/karta-taqqoslash yo'q.
- 2025-04-24 Report snapshot shablonlari; 2025-03-12 jadvalda foizlar; 2025-03-20 **annotatsiyalar** (grafikda,
  Admin API bilan ham; 2025-07-01 dan Analyst+); 2024-10-28 Benchmarking (2025-10-02 absolyut metrikalar ham;
  benchmarking uchun data-sharing sozlamasi kerakligi — **Tekshirilmagan**); 2024-10-09 Realtime pages.

## 3. AI-imkoniyatlar — nima, qachon, kimga

| Imkoniyat | Sana | Qayerda | Ko'rinish sharti (rasmiy) |
|---|---|---|---|
| Analytics Insights (anomaliya, 2024-02-13 trend o'zgarishi), **custom insights** 50/property, email | eski | Home «Insights» kartasi, Advertising snapshot, «View all insights» (1 yil saqlanadi) | custom uchun Editor/Admin; soatlik — faqat web |
| **Generated insights / «AI overviews»** | 2025-04-02 detail hisobotlarda; **2026-02-10 Home** | hisobot tepasidagi banner («View key drivers»); Home'dagi AI overview **oxirgi tashrifdan beri** bo'lgan o'zgarishlarni (integratsiya tugashi — Google Ads/Search Console, anomaliya, mavsumiylik) umumlashtiradi («…most critical changes to your data since your last visit») | sahifa kartaning qachon **KO'RINMASLIGI** haqida qoida bermaydi — «yo'qligi normal» bizning taxmin (**Tekshirilmagan**); sahifada faqat thumbs up/down va yig'ish (collapse) boshqaruvi; til/hudud cheklovi aytilmagan |
| **Ask Advisor (Beta)** — Gemini chat («Analytics Advisor» — What's new 2025-12-12 nomi; yordam sahifasi nomi «Ask Advisor in Google Analytics (Beta)») | 2025-12-12 (GML e'lon 2025-11) | o'ng yuqori ikonka, qidiruv qutisi, karta ustida hover | rasmiy: «Ask Advisor is currently available in properties with English as the selected language» + ikonka «if your account is eligible» (mezon e'lon qilinmagan). **Interfeys tili sharti sahifada yo'q** — «interfeysni English qilish» sinalmagan workaround (Tekshirilmagan); hisobotni customize qilayotganda ikonka yo'q; javob faqat shu property ma'lumotidan; xato qilishi mumkin |
| **Task Assistant** | 2026-04-29 | chap menyu pastida **Tasks** | faqat **Administrator / Editor / Marketer**; Analyst/Viewer ko'rmaydi; kategoriyalar: Get started, Connect accounts, Enhance reporting, Optimize advertising, Add first-party data, Fix data issues; «Show» → bajarildi, yig'ish = skip |
| Recommendations (eski Home kartalari: SC link 2023-06, deep links 2024, Merchant Center) | 2023–24 | Home | Task Assistant bilan birlashganmi — rasmiy yozilmagan (**Tekshirilmagan**) |
| Data API `properties.chat` | 2026-09-14 | API (alpha), scope `analytics.chatbot.read` | alpha |
| **Data Manager** hub (beta) | 2026-11-06 | Admin → Data Manager | subproperty/roll-up'da yo'q; ulanish xaritasi, «Fix», data strength |
| Conversion beta'lari (per-conversion atributsiya, attribution analysis, cross-channel budgeting) | 2026-01-16/02-10 | Advertising | «may not be available to your property» — Google Ads mijozlari |

## 4. «Bir ishlab, bir ishlamayapti» — sabablar jadvali

| Belgi | Sabab | Nima qilish |
|---|---|---|
| Ask Advisor ikonkasi bir akkauntda bor, boshqasida yo'q | «properties with English as the selected language» sharti; eligibility; customize rejimi | Qaror (README 12 bilan bir xil): GA4'ni **English** tilda ishlatamiz — My preferences → Language = English (property-til bilan bir xil narsami — Tekshirilmagan); beta eligibility'ni kutish |
| Tasks menyusi yo'q | rol Analyst/Viewer | Editor/Marketer rol |
| Home'da AI overview goh chiqadi | Home'dagi AI overview oxirgi tashrifdan beri bo'lgan o'zgarishlarni (integratsiya tugashi, anomaliya, mavsumiylik) umumlashtiradi; sahifa kartaning qachon KO'RINMASLIGI haqida qoida bermaydi — «yo'qligi normal» bizning taxmin (Tekshirilmagan); yig'ib (collapse) qo'yilgan bo'lishi ham mumkin | «View all insights»; karta yig'ilgan bo'lsa ochish |
| Hisobotda «may not be available» | property Ads bilan bog'lanmagan/beta rollout | — |
| Insight/anomaliya kam | ma'lumot hajmi kichik; custom insight yo'q | 3–5 ta custom insight (pastga qarang) |
| Modeled data yo'q | consent-model shartlari bajarilmagan | UZ uchun normal |

## 5. Bizga tegishli sozlamalar

- Har property'da custom insights: (1) kunlik sessiyalar −30 % (anomaliya), (2) Unassigned ulushi > 5 %,
  (3) key events = 0 kun bo'yicha, (4) AI Assistant kanali haftalik +50 % — email bilan.
- Dashboard «SEO + AI» (15 karta): sessiyalar kanal bo'yicha, AI Assistant, `edustats.uz`/`uzexam.uz` referral,
  SC landing page, key event rate, Unassigned %, top (not set) manbalar.
- Ask Advisor: rasmiy shart «properties with English as the selected language» + eligibility; sinash uchun GA4 tilini English qiling
  (My preferences) — ishlasa shu fayl va README 12 ga «tasdiqlandi» deb yozing (hozir Tekshirilmagan).

## Sources
- https://support.google.com/analytics/answer/7579450
- https://support.google.com/analytics/answer/17217303
- https://support.google.com/analytics/answer/9443595
- https://support.google.com/analytics/answer/15598263
- https://support.google.com/analytics/answer/16675569
- https://support.google.com/analytics/answer/16888318
- https://support.google.com/analytics/answer/18107176

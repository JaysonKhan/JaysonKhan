# Google Analytics 4 — bilim bazasi o'zgarishlar jurnali

> Bu fayl **bizning** papka tarixi (ai-apis'dagi provayder changelog'idan farqli). GA4 mahsulot yangiliklari —
> `whats-new-2025-2026.md`.

## 2026-11-30 — haftalik sync
- «What's new» (answer/9164320) o'qilmadi: Google CAPTCHA/429. «added» 230 ta — asosan oldin yuklanmagan sahifalar. Keyingi hafta Chrome'da birinchi bo'lib.

## 2026-11-08 — initial import

- Papka yaratildi: README + 10 mavzu fayli + manifest.json (56 manba: 44 rasmiy Google sahifasi, Google'ning
  «GA4 Source Categories» PDF'i, OpenAI FAQ (403/yo'naltirish — qayd etildi), 2 ta ikkilamchi maqola «ikkilamchi» belgisi bilan).
- Asosiy topilmalar (README «UzExam/EduStats uchun eng muhim»): 2026-05-13 AI Assistant kanali; 2026-06-11 Source
  group + hostname Exclude; 2026-09-21 hostname Include-only; 2026-04-29 Task Assistant (rolga bog'liq);
  2025-12-12 Analytics/Ask Advisor (faqat English); 2026-02-10 Home AI overviews; 2026-05-07 Data Manager API;
  2026-11-06 Data Manager hub.
- Kod-auditi (grep 2026-11-08): saytlararo havolalarimiz `utm_medium`siz yoki `footer/post/social_proof` medium bilan →
  GA4'da **Unassigned**; uzexam `allow_google_signals/allow_ad_personalization_signals=false`; edustats `anonymize_ip`
  GA4'da ta'sirsiz. Tuzatish takliflari `utm-and-campaign-tagging.md` §4–5 da — **kodga tegilmadi**.
- Ochiq («Tekshirilmagan») savollar README §«Tekshirilmagan»da; birinchi navbatda o'z GA4 ma'lumotimizda
  `chatgpt.com` sessiyalarining medium taqsimotini ko'rish.

## Keyingi yangilash tartibi

1. `python3 -I _fetch_hash.py urls.tsv /tmp/ga4_text manifest.new.json` → `sha256` o'zgargan sahifalarni
   `manifest.json` bilan solishtiring (yoki `ai-apis/tools/sync_docs.py` ga `google_analytics_4` indeksini qo'shing).
2. O'zgargan sahifani o'qib, mavzu faylini + `manifest.json` (`fetched_at`, `sha256`) + shu jurnalga sana bilan qayd.
3. Har chorakda `https://support.google.com/analytics/answer/9164320` ni to'liq o'qib `whats-new-2025-2026.md`ga qo'shish.

## 2026-11-08 (kech) — tekshiruv-tuzatishlar
- reports-explorations §3/§4, README 12, whats-new 02-10: Home AI overview «faqat sezilarli o'zgarishda» da'vosi → sahifa
  qoida bermaydi (Tekshirilmagan). Ask Advisor: aniq iqtibos («properties with English as the selected language … if your
  account is eligible»), «interfeys» sharti olib tashlandi; ikki nom (Analytics Advisor / Ask Advisor) manbasi bilan.
- measurement-protocol §2: OAuth va `validateOnly` upgrade-sahifasiga emas, boshqa Data Manager hujjatiga tegishli deb belgilandi.
- utm §5 va Metrika utm §3 ikki xil Telegram standarti → yagona matritsa `../cross_tool/utm-standard.md` (kanal `social`, bot `push`).
- channel-grouping §5 regex kanonik AI-host ro'yxati v1 (`../ai_search_geo/analytics-attribution.md` §6) dan; §3 ChatGPT-UTM
  qatori GEO bilan bir xil + tekshiruv qadami.
- README: 4-savol xaritasi; til qarori (English) + weekly RU↔EN mo'ljal-jadval; yangi `firebase-apps-and-web.md`;
  barcha mavzu-fayllarga «Sources» bo'limi; Yangilash → ildiz `tools/sync_docs.py`.

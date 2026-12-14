# ai_search_geo — changelog

> Yangisi tepada. Har yozuv: sana — nima o'zgardi (manba) — bizga ta'siri.

## 2026-11-30 — haftalik sync
- Google gen-AI controls / attribution sahifalari (11-24) → `google-crawlers-controls.md` §4. OpenAI bots sahifasi: OAI-SearchBot/1.4, robots.txt
  so'rovida UA'ga `robots.txt` belgisi qo'shilishi mumkin. Anthropic, Perplexity — sanali yangilik yo'q.
- uzexam `robots.txt`: `meta-webindexer` taqiqlandi (11-26, uzexam `f8bdf32d1`).
- AI-trafik: ikkala saytda −19…−28 % (audits/2026-11-30.md §4).

## 2026-11-08 — initial import
- Papka yaratildi: 13 mavzu-fayli + README + manifest (63 manba-yozuv, 61 tasi sha256 bilan: 57 HTTP + 4 Chrome orqali o'qilgan JS/403 sahifalar; Meta sahifasi faqat WebFetch; OpenAI FAQ redirect-qayd).
- Qayd etilgan 2025–2026 o'zgarishlar (sanalar bilan):
  - Google: AI Mode robots-meta hujjatida (2025-03-05); «AI features and your website» (2025-05-21); AI Mode GSC umumiy hisobida (2025-06-16); rasmiy GEO-qo'llanma + spam-siyosati
    AI-javoblarga (2026-05-15); Preferred sources AIO/AI Mode'da (2026-05-27); **Generative AI performance report** (2026-06-03 → hammaga 2026-08-31); llms.txt izohi (2026-06-15);
    **Search generative AI control** (hammaga 2026-08-31); Web: multimodal filtri (2026-09-24); control-what-you-share yangilandi (2026-10-21); **AIPREF `__usage_ai-training` 2027** (2026-10-30);
    Google-NotebookLM → Google-GeminiNotebook, Google-Agent fetcher; crawler IP-fayllari yangi yo'lda (2026-03).
  - OpenAI: bots sahifasi `developers.openai.com/api/docs/bots` (OAI-AdsBot qo'shilgan); «Publishers and developers FAQ» (utm_source=chatgpt.com) 2026-11-08 da redirect; Atlas brauzeri tugatilgan (2026-10).
  - Anthropic: 2026-10-30 dan AIPREF «no AI training» signali; Claude-Agent alohida.
  - Bing: data-nosnippet (2025-10-15), AI Performance public preview (2026-02-10), query↔page mapping (2026-03, ikkilamchi), Intents/Topics/Citation Share/Compare (2026-06), Topics Portfolio beta (2026-10-13).
  - GA4: AI Assistant kanali (2026-05-13), Source Group (2026-06-11). Clarity AIPlatform/PaidAIPlatform (2025-09/12).
  - Yandex: «Видимость сайта в Алисе AI» (2026-04-07); YandexAdditional tavsifi (YandexGPT/Alice tez-javoblar).
  - Apple hujjati 2026-09-04 versiyasi (Applebot AI-javob konteksti, `nosnippet`, `isAccessibleForFree`); Amazonbot 2026-10-26 (robots 30 kun kesh, Amzn-SearchBot/Amzn-User);
    CCBot IP'lari 2026-08-11; llmstxt.org v2 (2026-08-10); Content Signals (2025-09-24); IETF aipref vocab-08 (2026-09-14), attach-05 (2026-08-19), Kelley draft (2026-10-30).
- Bizning haqiqat (jonli): uzexam `Content-Signal … ai-train=yes` (10-19); edustats/jaysonkhan dataset-botlarni ham ochiq; GSC gen-AI: uzexam 110K / edustats 103K / jaysonkhan 20 ko'rsatish (07.08–06.11);
  GSC gen-AI control uzexam = Include; Bing AI Performance uzexam 17,2K / edustats 1,1K iqtibos (3 oy); Yandex Alice SoV — ma'lumot yetarli emas; nginx 8 kun: AI-referral 15 tashrif, utm_source=chatgpt.com 0.
- Ochiq savollar egasiga: edustats/jaysonkhan'da CCBot/Meta/Amazon/Applebot-Extended ochiq qolsinmi; `/q/` darvozasidan AI-qidiruv botlari o'tsinmi; Google-Agent IP-ro'yxatini qo'shishmi;
  Perplexity IP-ro'yxat domenini `perplexity.ai` ga tenglashtirish; GEO-ASK-AI hujjati §5 va `project_seo_pro` xotirasini yangilash.

## 2026-11-08 (kech) — tekshiruv-tuzatishlar
- analytics-attribution §1: UTM'li ChatGPT tashrifi GA4'da «AI Assistant» deb qat'iy yozilgani → Tekshirilmagan (GA4 papkasi bilan bir xil); **§6 kanonik
  AI-host ro'yxati v1** (GA4 regex/Metrika segment/nginx/Bing shundan); **§7 o'z ma'lumotimizdan o'lchov protokoli** (nginx qatori to'ldirilgan, GA4/Metrika — dushanba).
- google-ai-features §2: 2025-06-16 qatori manbasi → `search/updates`; §3 «Web turi» manbasi → ai-features sahifasi; §4 va weekly 1-qator: GSC yorlig'i jonli
  ko'rilgan matnga keltirildi («Эффективность → Генеративный ИИ», sahifa «Функции на основе генеративного ИИ»).
- structured-data-indexnow §2: eskirgan cron raqamlari olib tashlandi → `../bing_webmaster_tools/indexnow.md` §5 yagona manba; `reference_indexnow_setup` eskirgan deb qayd.
- 6 ta noto'g'ri papka-havola (`../bing/`, `../analytics/`) tuzatildi; README 4-savol xaritasi; Yangilash → ildiz `tools/sync_docs.py`; manifestga `kind`.
- Yangi: `ai-visibility-measurement.md` (oylik 9-savol metodikasi uzexam `docs/archive/GEO-ASK-AI-2026-10.md` dan ko'chirildi).

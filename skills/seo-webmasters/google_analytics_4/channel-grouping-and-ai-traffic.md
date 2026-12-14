# Default channel group, AI Assistant kanali va «AI» custom kanal

> Holat: 2026-11-08. Manbalar: https://support.google.com/analytics/answer/9756891 (default channel group),
> https://support.google.com/analytics/answer/13051316 (custom channel groups),
> What's new 2026-05-13 / 2026-06-11: https://support.google.com/analytics/answer/9164320,
> https://support.google.com/analytics/answer/13504892 ((not set)), https://support.google.com/analytics/answer/15258820
> ((direct)/(none)), https://support.google.com/analytics/answer/15612152, Google'ning «GA4 Source Categories» ro'yxati
> (PDF, 819 qator): https://storage.googleapis.com/support-kms-prod/qn1xhBu8MVcZPIZ2WZMNdI40FtZXFPGYxj2K. O'z so'zimiz bilan.

## 1. Default channel group qanday hisoblanadi

Source / medium / campaign (+ Google Ads/DV360/CM360/SA360 uchun source platform va kampaniya turi) bo'yicha qoidalar;
**katta-kichik harf farqlanmaydi**. Manual (UTM/referrer) trafik uchun asosiy qoidalar:

| Kanal | Qoida (qisqartirilgan) |
|---|---|
| Direct | source = `(direct)` va medium `(none)`/`(not set)` |
| Organic Search | source Google'ning **search** ro'yxatida YOKI medium = `organic` |
| Organic Social | source **social** ro'yxatida/regex YOKI medium ∈ `social, social-network, social-media, sm, social network, social media` |
| Organic Video | source **video** ro'yxatida YOKI medium `.*video.*` |
| Organic Shopping | source **shopping** ro'yxatida YOKI campaign `shop|shopping` |
| **AI Assistant** (2026-05-13) | medium = `ai-assistant`; YOKI referrer Google'ning AI-yordamchilar ro'yxatida → GA4 o'zi medium=`ai-assistant`, campaign=`(ai-assistant)` qiladi. Google **AI Overviews / AI Mode bunga kirmaydi** → Organic Search |
| Referral | medium ∈ `referral, app, link` |
| Email | source yoki medium ∈ `email, e-mail, e_mail, e mail` |
| Affiliates | medium = `affiliate` |
| Paid Search/Social/Video/Shopping | source tegishli ro'yxatda **va** medium `^(.*cp.*|ppc|retargeting|paid.*)$` |
| Paid Other | medium paid-regex'ga mos, source ro'yxatlarda yo'q |
| Display | medium ∈ `display, banner, expandable, interstitial, cpm` |
| Audio / SMS | medium `audio` / source yoki medium `sms` |
| Mobile Push Notifications | medium `*push` yoki `*mobile*`/`*notification*`, yoki source `firebase` |
| Cross-network | campaign nomida `cross-network` |
| **Unassigned** | hech bir qoida mos kelmasa (`post`, `footer`, `social_proof`, `(not set)` kabi medium'lar) |

Sahifa kanallarni **baholash tartibini ko'rsatmaydi**; custom guruhda tartib siz qo'ygan ketma-ketlik (birinchi mos
kelgan kanal yutadi). «(other)» = kardinallik chegarasi, kanal emas.

## 2. Google'ning manba ro'yxati (PDF, 2026-11-08 o'qildi) — bizning bozor

| Kategoriya | Qator | Bizga muhimi |
|---|---|---|
| SEARCH | 129 | `google`, `bing`, `duckduckgo`, `yandex`, `yandex.ru/.uz/.kz/.com/.by/.ua`, `zen.yandex.ru`, `mail.yandex.ru`, `go.mail.ru`, `rambler.ru`, `google-play` |
| SOCIAL | 592 | **`t.me`**, `vk.com`, `away.vk.com`, `odnoklassniki.ru`, `instagram.com`, `l.instagram.com`, `facebook.com` (+m./l./lm.), `whatsapp(.com)`, `tiktok.com`, `linkedin.com` |
| VIDEO | 46 | `youtube.com`, `m.youtube.com`, `music.youtube.com` |
| SHOPPING | 52 | — |
| **AI** | **yo'q** | AI-yordamchilar ro'yxati bu faylda yo'q — Google uni e'lon qilmagan (ichki) |

Diqqat: **`ya.ru` ro'yxatda yo'q** (Yandex qidiruvi hozir `ya.ru` ostida ham ishlaydi) va `web.telegram.org` yo'q —
bizning GA4'da `ya.ru / referral` ko'rinsa, bu Yandex qidiruvi Referral'ga tushgani (`weekly-checklist.md` tekshiruvi).

## 3. AI-yordamchilar GA4'da qayerga tushadi (holat 2026-11-08)

| Manba | Kutilgan natija | Dalil |
|---|---|---|
| ChatGPT web, referrer `chatgpt.com`, UTM'siz | `chatgpt.com / ai-assistant` → AI Assistant | rasmiy misol (What's new 05-13, 9756891) |
| ChatGPT havolasi `?utm_source=chatgpt.com` (medium yo'q) | **TASDIQLANDI 2026-11-08 (o'z ma'lumotimiz):** `chatgpt.com / ai-assistant` → **AI Assistant** (uzexam 1–7 noy: 260 seans); Unassigned emas | `../ai_search_geo/analytics-attribution.md` §7 |
| ChatGPT ilova / in-app brauzer (referrer yo'q) | `(direct) / (none)` | 15258820 (referrer yo'qligi umumiy sabab; AI-ilova haqida ikkilamchi) |
| Gemini (`gemini.google.com`), Claude (`claude.ai`), Copilot (`copilot.microsoft.com`), DeepSeek, Grok | AI Assistant | rasmiy misollar (What's new: ChatGPT/Gemini/Claude; 9756891: ChatGPT/Gemini/DeepSeek/Copilot/Grok) |
| Perplexity (`perplexity.ai`) | Source group'da AI sifatida guruhlanadi (06-11); AI Assistant ro'yxatida bormi — **Tekshirilmagan** (custom-guruh misolida regex bilan beriladi) | 9164320 06-11, 13051316 |
| Google AI Overviews / AI Mode | **Organic Search** (`google / organic`) | 9756891 |
| Bing (Copilot javobi ichidagi havola `bing.com` referrer bilan) | Organic Search | search ro'yxati |
| Yandex Нейро / Alice | referrer `yandex.*` bo'lsa Organic Search; `ya.ru`/`alice.yandex.ru` ro'yxatda yo'q → Referral bo'lishi mumkin — **Tekshirilmagan** | PDF |
| Telegram | `t.me` referrer → Organic Social; ilovadan referrer kelmaydi → Direct (shuning uchun UTM shart) | PDF, 15258820 |

Medium `ai-assistant` bo'lsa **har qanday** source AI Assistant'ga tushadi — bu bizning o'zimiz AI'ga mo'ljallangan
havolalarni belgilash yo'li emas, faqat GA4'ning ichki belgisi; o'zimiz `utm_medium=ai-assistant` qo'ymaymiz.

## 4. «Source group» (2026-06-11)

Yangi maydon: `facebook`, `m.facebook.com`, `l.facebook.com`… → bitta «Facebook»; Instagram, TikTok; AI manbalar
(ChatGPT/OpenAI, Perplexity) guruhlanadi; Source platform qiymatlari ham yangilandi. Faqat UI (Data API sxemasida
`sourceGroup` yo'q — 2026-11-08). Aniq o'lchov nomi/retroaktivligi rasmiy sahifada yo'q — **Tekshirilmagan**.

## 5. Custom channel group «AI» — qadam-baqadam

Default guruhda AI Assistant 2026-05-13 dan bor, lekin custom guruh **retroaktiv** (eski ma'lumotga ham qo'llanadi),
Google tanimagan yordamchilarni (Perplexity, Yandex) qamraydi va `chatgpt.com / (not set)` holatini ham yig'adi.

1. Admin → Data display → **Channel groups** → **Create new channel group** (default nusxasi) → nom: `Marketing + AI`.
2. **Add new channel** → nom `AI assistants` → shart-guruh: **Source** matches regex — **kanonik ro'yxat v1 (2026-11-08)**
   `../ai_search_geo/analytics-attribution.md` §6 dan generatsiya qilingan (o'sha yerda o'zgarsa bu yerda ham yangilang):
   `^(www\.)?(chatgpt\.com|chat\.openai\.com|gemini\.google\.com|claude\.ai|copilot\.microsoft\.com|perplexity\.ai|chat\.deepseek\.com|deepseek\.com|grok\.com|x\.ai|kimi\.com|chat\.qwen\.ai|qwen\.ai|chat\.mistral\.ai|meta\.ai|giga\.chat|you\.com|poe\.com|alice\.yandex\.ru)$`
   **OR** Medium exactly matches `ai-assistant`. (`ya.ru`, `yandex.ru`, `bing.com`, `duckduckgo.com`ni qo'shmang — qidiruvni
   «o'g'irlaydi»; DuckAssist/Bing Copilot/Alice-in-search ajratib bo'lmaydi.)
3. Kanalni **Referral'dan yuqoriga** (kerak bo'lsa Organic Search'dan ham yuqoriga) suring → Apply → **Save group**.
4. Ishlatish: Traffic acquisition'da primary dimension sifatida «Session Marketing + AI», explorations, segmentlar,
   auditoriya shartlari. Xohlasa **Primary channel group** qilib qo'yish mumkin (faqat shu paytdan).
- Limitlar: property'da **2** custom guruh (360: 5), guruhda **50** kanal; Editor+; o'lchovlar: Source, Medium,
  Campaign name/ID, Source platform, Default channel group, Manual ad content. Key events paths hisobotida va
  BigQuery eksportida ishlamaydi; tahrir explorations/segmentlarga darhol ta'sir qiladi; o'chirish qaytmaydi.
- Regex kanonik ro'yxat bilan birga yangilanadi — **chorakda bir** Traffic acquisition → Session source «contains ai|gpt|
  claude|gemini|perplexity|copilot|deepseek|grok|kimi|qwen|mistral|giga» bo'yicha yangi source'larni qidiring va
  `../ai_search_geo/analytics-attribution.md` §6 versiyasini oshiring (GA4 regex, Metrika segment, nginx grep, Bing §4 — hammasi undan).

## 6. (not set) / Unassigned — sabablar va tuzatish

- Session source/medium `(not set)`: `session_start` yo'q (GTM'da Google tag «Initialization» trigger'ida emas;
  consent `default` noto'g'ri ishlatilgan), **to'liqsiz UTM** (faqat `utm_source`), `srsltid` referrer google bo'lmasa.
- 2025-03-12 dan hisobotda «yuqori (not set) ulushi» va «session_start yetishmayapti» ogohlantirish-ikonkasi;
  2025-03-31 dan `(data not available)` qiymati (Direct'dan Cross-network'ka siljish mumkin).
- Tuzatish: UTM'larni URL builder bilan to'liq (source+medium+campaign); consent'ni `update` bilan o'zgartirish;
  bizning holatda — `utm-and-campaign-tagging.md` §4 dagi noto'g'ri medium'lar.

## 7. Bizga tegishli tekshiruv

- Reports → Acquisition → Traffic acquisition → qidiruv `chatgpt` → medium ustuni: `ai-assistant` / `referral` /
  `(not set)` ulushi — §3 dagi «Tekshirilmagan» qatorlarni o'z ma'lumotimiz bilan yoping va natijani shu faylga yozing.
- Unassigned ulushi > 2–3 % bo'lsa — Session source/medium bo'yicha oching: odatda bizning `footer`/`post` medium'lar.

## Sources
- https://support.google.com/analytics/answer/9756891
- https://support.google.com/analytics/answer/13051316
- https://support.google.com/analytics/answer/9164320
- https://support.google.com/analytics/answer/13504892
- https://support.google.com/analytics/answer/15258820
- https://support.google.com/analytics/answer/15612152
- https://storage.googleapis.com/support-kms-prod/qn1xhBu8MVcZPIZ2WZMNdI40FtZXFPGYxj2K

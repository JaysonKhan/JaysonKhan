# AI-assistentlardan (ChatGPT, Perplexity, Gemini, Copilot, Claude, Алиса AI) keladigan trafik Metrika'da

> Holat: 2026-11-08. Rasmiy manba: yandex.ru/support/metrica (sources-tracking, websites, source-tags, tags-utm), yandex.ru/dev/metrika (table-source, stat/attributes/visits/source, logs/fields/visits, stat/segmentation). AI tomonidagi xatti-harakat (UTM qo'shish, referer) — faqat ikkilamchi manbalar, pastda alohida belgilangan.

## 1. Rasmiy holat: Metrika'da AI-manba toifasi YO'Q

- `TrafficSource` ro'yxati (`direct, referral, organic, ad, saved, undefined, email, social, messenger, qrcode, recommend, internal`) va yordam markazidagi manba-jadvalda
  AI-assistentlar uchun alohida tur yo'q; `нейросет|chatgpt|perplexity|copilot` so'zlari 2026-11-08 holatida yuklab olingan 130+ rasmiy sahifaning birortasida uchramaydi
  (https://yandex.ru/dev/metrika/ru/management/table-source.md · https://yandex.ru/support/metrica/ru/general/sources-tracking.md · https://yandex.ru/support/metrica/ru/changelog.md).
- Demak AI-trafik **umumiy qoidalar** bilan tasniflanadi ([traffic-sources-reports.md](traffic-sources-reports.md) §1):

| Holat | Metrika qayerga yozadi | Qayerda ko'rinadi |
|---|---|---|
| Referer bor (`chatgpt.com`, `perplexity.ai`, `gemini.google.com`, `copilot.microsoft.com`, `claude.ai`, `chat.deepseek.com`, `you.com`, …), metka yo'q | **Переходы по ссылкам на сайтах** (`referral`) | Источники → **Сайты** (Внешний реферер ур. 1 = domen) |
| Referer bor + `utm_source=chatgpt.com` (medium yo'q) | Tashrif manbasi — referer bo'yicha `referral` (utm_source noma'lum va `utm_medium` yo'q bo'lgani uchun reklama/soc qoidalari ishlamaydi — rasmiy sahifa bu holatni so'zma-so'z yozmaydi, qoidalardan kelib chiqadi) | Сайты + **Метки UTM** (`utm_source=chatgpt.com` qatori) |
| Referer yo'q (mobil ilova, in-app brauzer, HTTPS→HTTP) | **Прямые заходы** | Источники, сводка (ajratib bo'lmaydi) |
| Yandex Алиса AI / Нейро javobidagi ssilka | Ikkilamchi kuzatuv: referer `yandex.ru/search` → **Переходы из поисковых систем → Яндекс** (organic bilan aralashadi) — **Tekshirilmagan** | Поисковые системы → Яндекс |

- Referer saqlanishi AI-mahsulot tomonidagi `Referrer-Policy`ga bog'liq; Metrika bu yerda hech narsa qila olmaydi (https://yandex.ru/support/metrica/ru/general/sources-qanda.md#site-https).

## 2. Ikkilamchi (rasmiy bo'lmagan) kuzatuvlar — sanalari bilan

- **ChatGPT UTM:** ppc.land (2025-06-16): 2025-06-13 dan «More»-bo'limidagi ssilkalarga ham `utm_source=chatgpt` qo'shila boshlagan; sitatalarda avvaldan bor edi
  (https://ppc.land/chatgpt-adds-utm-parameters-to-more-links-for-better-analytics-tracking/). Boshqa manbalar (Kokoc, Seer, LLM Pulse) `utm_source=chatgpt.com` deb yozadi va qidiruv-natijalarida har doim ham bo'lmasligini aytadi.
  OpenAI rasmiy sahifasi (help.openai.com/…/12627856) 2026-11-08 da 403 / Atlas-retirement sahifasiga redirect — **rasmiy tasdiq olinmadi**;
  o'qiladigan yagona rasmiy OpenAI sahifa (`developers.openai.com/api/docs/bots`) UTM haqida hech narsa demaydi. Da'voning yagona egasi —
  [`../ai_search_geo/openai-chatgpt.md`](../ai_search_geo/openai-chatgpt.md) §3; o'lchov protokoli va natija-jadvali —
  [`../ai_search_geo/analytics-attribution.md`](../ai_search_geo/analytics-attribution.md) §7. Haqiqiy qiymatni o'z hisoblagichimizdagi
  **Метки UTM** hisobotidan oling (katta-kichik harf farqlanadi!).
- **UIS/ppc.world tadqiqoti (2026-09-30):** 2025-10 → 2026-07, 2 443 mijoz (RU, 5 soha): AI-o'tishlar +119 %; ulush ChatGPT 43,8 %, Алиса AI 40,2 % (×4,5 o'sgan), qolgani Perplexity/Gemini/Qwen; konversiya kontaktga: neyro 3,9 % vs SEO 2,8 % vs kontekst 2,3 %
  (https://ppc.world/news/trafik-iz-neyrovydachi-vyros-bolee-chem-vdvoe-issledovanie/). Metodika (referer ro'yxati) ochilmagan — raqamlarni faqat yo'nalish sifatida oling.
- **Алиса AI referer = `yandex.ru/search`** (Habr, 2026: 13 domenli segmentdan faqat `yandex.ru` va `ya.ru` ishlagan; AI-javob va oddiy выдача bir xil referer) — https://habr.com/ru/articles/1058796/. Rasmiy: Yandex Вебмастерда «Видимость сайта в Алисе AI» hisoboti **trafikni emas, manba sifatida tilga olinishni** ko'rsatadi — bu `webmaster` papkasi mavzusi.
- Umumiy ogohlantirish (bir nechta manba): AI-ilovalardan o'tishlarning katta qismi referer'siz → «Прямые заходы»; Metrika raqami — **pastki baho**.

## 3. Bizning sozlama: «AI assistants» segmenti (interfeys)

> **YARATILDI 2026-11-08 (egasi tasdig'i bilan), 3 hisoblagichda 2 tadan.** Yangi konstruktor (`/stat/new`) yuqori darajadagi shartlarni
> FAQAT «и» bilan bog'laydi (bog'lovchi bosilmaydi; «или» faqat bitta shart ichidagi qiymatlar orasida) — shuning uchun referer va UTM
> alohida segment: «AI-yordamchilar: referer (Gemini, Claude, Perplexity...)» = Источники › Переходы с сайтов (§6 kanonik ro'yxat, `@host`)
> va «AI-yordamchilar: UTM (ChatGPT, Copilot, Perplexity...)» = Источники › Метки › UTM: source (`@chatgpt @openai @copilot @perplexity
> @gemini @claude @deepseek @grok`). Jami AI ≈ ikkalasi yig'indisi. segmentId: uzexam 1008145257 / 1008145259, edustats 1008145260 /
> 1008145262, jaysonkhan 1008145263 / 1008145265. uzexam 09.10–07.11: referer 17, UTM 503 (502 «Прямые заходы»).
> URL'dagi `filter=` parametri yangi UI'da e'tiborsiz qoladi — segment faqat konstruktor orqali.
> **2026-11-16:** saqlangan segment URL bilan ochiladi: `…/stat/sources?id=<counter>&period=YYYY-MM-DD:YYYY-MM-DD&segmentId=<id>` (masalan uzexam UTM — 1008145259).

Manba: https://yandex.ru/support/metrica/ru/general/segmentation-report.md · https://yandex.ru/support/metrica/ru/sources/websites.md

1. Отчёты → Источники → **Сайты**, davr 90 kun. Сегмент → «Визиты, в которых» → Источники → **Последний источник** (yoki `cross_device_first` — birinchi teginish uchun) → **Внешний реферер** → «содержит»:
   kanonik ro'yxat v1 (2026-11-08, `../ai_search_geo/analytics-attribution.md` §6): `chatgpt.com`, `chat.openai.com`, `gemini.google.com`, `claude.ai`, `copilot.microsoft.com`, `perplexity.ai`, `chat.deepseek.com`, `deepseek.com`, `grok.com`, `x.ai`, `kimi.com`, `qwen.ai`, `chat.qwen.ai`, `chat.mistral.ai`, `meta.ai`, `giga.chat`, `duckduckgo.com/?q=…&ia=chat` (DuckAssist — faqat `duckduckgo.com` referer, qidiruv bilan aralash; alohida ajratib bo'lmaydi), `you.com`, `poe.com`, `alice.yandex.ru` (Alice chat; `ya.ru`/`yandex.ru/search` QO'SHILMAYDI — qidiruvni «o'g'irlaydi») (shartlar **ИЛИ** bilan; bitta shartda ≤ 100 qiymat).
2. Yana bitta shart-guruh: Источники → Метки → **UTM Source** «содержит» `chatgpt` (UTM bilan kelganlar referer'siz ham tushsin).
3. «Сохранить как» → `AI assistants` (hisoblagichda ≤ 500 segment). Keyin shu segment bilan: Конверсии (maqsadlar), Страницы входа (qaysi sahifalar sitata bo'lyapti), География.
4. Haftalik dashboardga vidjet: segment `AI assistants`, metrika Визиты + Конверсия (sevimli maqsad).

## 4. Reporting API bilan (cron uchun)

Manba: https://yandex.ru/dev/metrika/ru/stat/segmentation.md · https://yandex.ru/dev/metrika/ru/stat/attributes/visits/source/source.md

`ym:s:<attribution>ReferalSource` `=@` (подстрока) va `=~` (regexp) operatorlarini qo'llaydi; `ym:s:<attribution>UTMSource` ham.

```
GET https://api-metrika.yandex.net/stat/v1/data
  ?ids=<counter>&date1=2026-10-01&date2=2026-11-07
  &dimensions=ym:s:lastReferalSource,ym:s:startURL
  &metrics=ym:s:visits,ym:s:users,ym:s:bounceRate,ym:s:goal<GOAL_ID>conversionRate
  &filters=ym:s:lastReferalSource=~'(chatgpt|openai|perplexity|gemini|copilot|claude|deepseek|you\.com|alice)'
          OR ym:s:lastUTMSource=@'chatgpt'
  &attribution=last&accuracy=full&limit=1000
Authorization: OAuth <token>
```
Birinchi teginish uchun `attribution=cross_device_first` va `ym:s:cross_device_firstReferalSource` ([reporting-api.md](reporting-api.md) §3 — nomlash qoidasi).
Logs API'da: `ym:s:referer`, `ym:s:<attribution>ReferalSource`, `ym:s:<attribution>UTMSource`, `ym:s:startURL` ([logs-api.md](logs-api.md)).

## 5. Nimani kutish / nimani qilmaslik

- AI-trafikni **GSC/GA4/server-log** bilan solishtiring: Metrika referer-asosli, Google-tarafdagi «AI Mode» kliklari esa GSC'da oddiy Web filtrida ([google_search_console] papkasi). Bir manbaga ishonmang.
- `utm_source=chatgpt.com` qiymati OpenAI tomonidan istalgan payt o'zgarishi mumkin (2026-10 da bir hafta yo'qolgani haqida bitta ikkilamchi xabar bor — tasdiqlanmagan): segmentda **referer + UTM ikkalasi** bo'lsin.
- Saytimizga AI-botlarning o'zi (GPTBot, PerplexityBot, ClaudeBot) kirishi — bu **crawler**, Metrika JS'ni bajarmaydi, «Роботы» hisobotida ham ko'pincha ko'rinmaydi; server-loglardan ko'ring.
- Yandex Алиса AI'dan trafikni Metrika'da alohida ko'rib bo'lmaydi (yuqoridagi kuzatuv to'g'ri bo'lsa). Ko'rsatkich: Вебмастер → «Видимость сайта в Алисе AI» + Metrika'da Яндекс organic'dagi «Не определено»/ibora-siz tashriflar dinamikasi.

## 6. Tekshirilmagan (ochiq savollar)

- ~~`utm_source=chatgpt.com` + medium yo'q — qaysi tur~~ **YOPILDI 2026-11-08:** Metrika ularni **«Прямые заходы»**ga yozadi (uzexam 216/217, edustats 259/259) — referer yo'q. AI-trafikni faqat «Метки UTM» ko'rsatadi; «Прямые заходы» shishgan. Natija: `../ai_search_geo/analytics-attribution.md` §7.
- AI-referer hostlarning **kanonik ro'yxati** (segment-shartlari shundan generatsiya qilinadi) — `../ai_search_geo/analytics-attribution.md` §6; bu fayldagi §3 ro'yxati o'sha versiyaga mos (v1, 2026-11-08).
- Alice AI/Нейро referer'i; Copilot (`copilot.microsoft.com` vs `bing.com`) qanday ko'rinishi; Gemini mobil ilovasi referer beradimi.
- Yandex 2026 da AI-manba turini qo'shadimi — yordam-changelog va b2b-yangiliklarni oyiga bir kuzatish ([whats-new-2025-2026.md](whats-new-2025-2026.md) §7).

## Sources
- https://yandex.ru/dev/metrika/ru/management/table-source.md
- https://yandex.ru/support/metrica/ru/general/sources-tracking.md
- https://yandex.ru/support/metrica/ru/changelog.md
- https://yandex.ru/support/metrica/ru/general/sources-qanda.md#site-https
- https://ppc.land/chatgpt-adds-utm-parameters-to-more-links-for-better-analytics-tracking/
- https://ppc.world/news/trafik-iz-neyrovydachi-vyros-bolee-chem-vdvoe-issledovanie/
- https://habr.com/ru/articles/1058796/
- https://yandex.ru/support/metrica/ru/general/segmentation-report.md
- https://yandex.ru/support/metrica/ru/sources/websites.md
- https://yandex.ru/dev/metrika/ru/stat/segmentation.md
- https://yandex.ru/dev/metrika/ru/stat/attributes/visits/source/source.md
- https://api-metrika.yandex.net/stat/v1/data
- (sarlavha-izohdagi qisqa yo'llar — `yandex.ru/support/metrica/ru/` yoki `yandex.ru/dev/metrika/ru/` ostida)

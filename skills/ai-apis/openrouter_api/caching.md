# OpenRouter — Prompt caching va response caching

> Holat: 2026-10-29 (10-22 dagi o'qishga prompt-caching sahifasining 10-29 qayta o'qilishi, changelog va jonli JSON qo'shildi).

OpenRouter'da ikki xil kesh bor — ularni aralashtirmang:

| | Prompt caching (provayder) | Response caching (OpenRouter) |
|---|---|---|
| Nima keshlanadi | So'rov **prefiksi** (system, tool'lar, uzun matn) provayder KV-keshida | **Butun javob** — aynan bir xil so'rov uchun |
| Qayerda | Provayder infratuzilmasida | OpenRouter qatlamida (edge), provayderga yetmaydi |
| Foyda | Keshdan o'qilgan kirish-tokenlari arzon (odatda 0.1×–0.5×) | Hit **bepul** (usage = 0), provayder rate-limitiga kirmaydi |
| Yoqish | Ko'p provayderda avtomatik; Anthropic/Alibaba (va Gemini explicit) — `cache_control` | `X-OpenRouter-Cache: true` sarlavhasi yoki preset |

Manba: [prompt caching](https://openrouter.ai/docs/guides/best-practices/prompt-caching), [response caching](https://openrouter.ai/docs/guides/features/response-caching)

## Prompt caching — provayderlar bo'yicha

| Provayder | Yoqish | Yozish (write) | O'qish (read) | TTL | Min. prompt |
|---|---|---|---|---|---|
| OpenAI (avtomatik) | O'zi | GPT-5.6 dan oldin bepul; **GPT-5.6+ da 1.25×** (opt-in'siz) | 0.25× yoki 0.5× (modelga qarab) | — | 1 024 |
| OpenAI explicit (faqat GPT-5.6+) | `prompt_cache_breakpoint` (text-blokda) + `prompt_cache_options: {mode: "explicit", ttl}` | 30 min: 1.25×; 12 soat: 2.5× | odatdagi read | `30m` (default) / `12h` | 1 024 |
| Grok, Moonshot AI | O'zi | bepul | 0.25× | — | — |
| Groq (Kimi K2) | O'zi | bepul | 0.5× | — | — |
| Alibaba Qwen | `cache_control: {type: "ephemeral"}` (Anthropic sintaksisi) | 1.25× | 0.1× | 5 min | — |
| **Anthropic Claude** | Top-level `cache_control` (avtomatik) yoki blok-darajada (≤4 breakpoint) | 5 min: **1.25×**; 1 soat: **2×** | **0.1×** | 5 min (default) / `"ttl": "1h"` | modelga qarab (pastda) |
| **DeepSeek** | O'zi | kirish narxida (1×) | 0.1× | — | — |
| Z.AI | O'zi (+ OpenRouter session-affinity kaliti) | hozircha bepul | ≈0.2× | — | — |
| **Gemini implicit** (2.5+) | O'zi | yozish/saqlash yo'q | 0.25× (hujjat) | o'rtacha 3–5 min | 2.5 Flash 1 024, 2.5 Pro 4 096 |
| Gemini explicit | `cache_control` (faqat **oxirgi** breakpoint ishlatiladi) | kirish narxi + 5 daqiqalik saqlash | 0.25× (hujjat) | 5 min, yangilanmaydi | odatda 4 096 (Flash 1 024) |

Manba: https://openrouter.ai/docs/guides/best-practices/prompt-caching

- Ko'paytuvchilar umumiy qoida; **haqiqiy narx endpointda**. 2026-10-22 jonli `/endpoints` JSON: haiku-5.5 read $0.01/M = 0.1×, write $0.125/M = 1.25×, `input_cache_write_1h` $0.20/M = 2× (hujjat bilan mos); gemini-2.5-flash(-lite) read **0.1×** (hujjatdagi 0.25× dan arzon), `input_cache_write` $0.0833/M = $1/M·soat saqlashning 5/60 qismi (ya'ni faqat saqlash komponenti — talqin ⚠️); deepseek-v4.1-flash read ≈0.01×–0.2× — provayderga qarab (CoreWeave $0.002 vs prompt $0.15; Decart $0.018 vs $0.09).
- **Anthropic minimal prefiks**: 512 token — Claude Fable 5.1, Opus 5.5, Opus 5, Sonnet 5.5, Fable 5, **Haiku 5.5**; 1 024 — Opus 4.8, Sonnet 5, Sonnet 4.6/4.5, Opus 4.1/4, Sonnet 4; 2 048 — Opus 4.7, Haiku 3.5; 4 096 — Opus 4.6/4.5, Haiku 4.5. Qisqasi keshlanmaydi.
- **Anthropic top-level `cache_control`** (avtomatik): breakpoint oxirgi keshlanadigan blokka qo'yiladi va suhbat o'sishi bilan suriladi — ko'p-turli chat uchun. Anthropic, Google Vertex, Azure, Amazon Bedrock (OpenRouter uni oxirgi breakpoint'ga aylantiradi) va Claude Platform on AWS'da ishlaydi. Blok-darajadagi `cache_control` barcha Claude-provayderlarda ishlaydi; 1h TTL ham (Anthropic, Bedrock, Vertex).
- Responses API'da Anthropic blok-`cache_control` yo'q — o'rniga `prompt_cache_breakpoint` (Anthropic/Google'ga 5 daqiqalik `cache_control` bo'lib o'tadi, TTL ko'chmaydi). Markerlar o'zaro tarjima qilinadi, lekin `ttl` tarjima qilinmaydi.
- GPT-5.6+ da bir martalik ≥1 024-tokenli prompt kesh bilan **qimmatroq** (1.25× yozish). O'chirish: `prompt_cache_options: {mode: "explicit"}` va hech qaysi blokka breakpoint qo'ymaslik → `cache_write_tokens: 0`.
- Gemini: bitta `systemInstruction` keshda o'zgarmas — birinchi system-xabar ichida keshlangan blokdan keyin dinamik «dum» qoldirib bo'lmaydi; dinamik qismni keyingi `user` xabarga o'tkazing. Kesh nomi/TTL'ni OpenRouter o'zi boshqaradi.

### 2026-10-29 o'zgarishlari
- **Breakpoint-darajasidagi `ttl`** (changelog 10-21: `PromptCacheBreakpoint` ga `ttl` qo'shildi). OpenAI GPT-5.6+ explicit keshida har
  `prompt_cache_breakpoint` so'rov-darajasidagi `prompt_cache_options.ttl` ni o'zi uchun almashtira oladi: masalan system-prompt 12 soat, suhbatning
  qolgani 30 daqiqa. Yozuv har breakpoint o'z TTL tarifida olinadi (12 soat — 2.5×, 30 daqiqa — 1.25×), ikkalasi ham `cache_write_tokens` ga
  kiradi. TTL Anthropic/Google'ga o'tmaydi — ularga default 5 daqiqalik `cache_control` bo'lib boradi.
- **Responses API:** 10-29 sahifasida top-level `cache_control` (Anthropic avtomatik keshi) Responses'da ham ishlashi aniq yozilgan (10-22 faylida
  qayd etilmagan edi). Blok-darajadagi Anthropic `cache_control` Responses'da hamon yo'q — `prompt_cache_breakpoint` ishlatiladi.
- **Router-modellar** (Auto, Pareto): sticky routing provayder bilan birga tanlangan **modelni** ham qayta ishlatadi — u joriy nomzodlar ro'yxatida
  qolgan bo'lsa (best effort).
- **Yangi default routing (10-28) kesh-sezgir:** suhbatning birinchi so'rovidan keyin provayder kesh iliq turguncha o'zgarmaydi. Provayderni tanlashda
  endi uning **haqiqiy kesh-hit ulushi** bilan hisoblangan «effektiv narx» ishlatiladi — kesh yaxshi ishlaydigan provayder ko'proq trafik oladi
  ([blog](https://openrouter.ai/blog/announcements/how-we-rebuilt-provider-routing/), [traffic routing](https://openrouter.ai/docs/guides/providers/traffic-routing)).
- **Narxlar (10-29 jonli):** haiku-5.5 read 0.01 / write 0.125 / 1h 0.20 — o'zgarmagan. `deepseek-v4.1-flash-1017` da DeepSeek'ning o'z endpointi
  read 0.003 (off-peak) / 0.006 (peak), uchinchi tomonlarda ≈ 0.002–0.033; v4.1-flash top-narxida read 0.006.

## Provider sticky routing

- Keshli so'rovdan keyin OpenRouter shu **model** uchun keyingi so'rovlarni **o'sha provayderga** yuboradi (implicit va explicit keshda ham).
- Faqat provayderning cache-read narxi oddiy prompt narxidan arzon bo'lsa yoqiladi; provayder ishlamasa — keyingi eng yaxshisiga fallback; xato bersa sticky yangilanmaydi.
- `provider.order` berilsa sticky **ishlamaydi** (sizning tartibingiz ustun).
- **10 daqiqa** faolsizlikdan keyin tugaydi; har muvaffaqiyatli so'rov taymerni yangilaydi.
- Granulyarlik: hisob × model × **suhbat**. Suhbat kaliti default — birinchi system/developer xabar + birinchi system bo'lmagan xabar xeshi. Ya'ni boshqa user-xabarli so'rovlar boshqa «suhbat» hisoblanadi.
- `session_id` (body) yoki `x-session-id` sarlavhasi (≤256 belgi; ikkalasi bo'lsa body ustun) — sticky-kalit to'g'ridan-to'g'ri shu bo'ladi va **birinchi muvaffaqiyatli so'rovdanoq** yoqiladi (session_id'siz — faqat kesh-hit ko'ringandan keyin). Ikkalasi yo'q bo'lsa — OpenAI uslubidagi `prompt_cache_key` ishlatiladi.
- `session_id` Logs → Sessions ko'rinishida guruhlash uchun ham (embeddings/rasm/TTS/STT'da faqat sarlavha, sticky'siz). Batch API session_id bo'yicha guruhlamaydi.

Manba: https://openrouter.ai/docs/guides/best-practices/prompt-caching#provider-sticky-routing

## Keshni qanday ko'rish

| Joy | Maydon |
|---|---|
| Javob `usage` | `prompt_tokens_details.cached_tokens` — o'qilgan; `prompt_tokens_details.cache_write_tokens` — yozilgan (faqat explicit-keshli, yozish-narxi bor modellarda); Responses'da `usage.input_tokens_details` |
| Anthropic `usage.cache_creation` | `ephemeral_5m_input_tokens`, `ephemeral_1h_input_tokens` ([batch OpenAPI sxemasi](https://openrouter.ai/docs/api/api-reference/batch/create-a-batch), qisman) |
| `GET /api/v1/generation` | `cache_discount` — tejalgan summa; Anthropic yozishida **manfiy**, o'qishida musbat; `native_tokens_cached` |
| Activity | Overview'da **cache hit rate**, prompt caching chart |
| Activity CSV | `tokens_cached`, `cost_cache` (**manfiy = tejash**, `cost_total` ichida) |

Tekshirilgan formula (UzExam eksporti): `cost_cache = −cached × (prompt_narx − cache_read_narx)`. Baidu: 1 024 × ($0.30 − $0.006)/M = $0.000301 ✓; InferenceNet: 640 × ($0.103 − $0.008)/M = $0.0000608 ✓.

## Response caching (OpenRouter qatlami)

- **Yoqish**: `X-OpenRouter-Cache: true` sarlavhasi yoki presetda `cache_enabled: true` (+ `cache_ttl_seconds`). Ikkalasi bo'lmasa — **o'chiq**.
- **TTL**: default 300 s, diapazon 1–86 400 s (`X-OpenRouter-Cache-TTL`; noto'g'ri qiymat → preset/default; diapazondan tashqarisi qisiladi). Xotira bosimida TTL'dan oldin ham chiqarib yuborilishi mumkin.
- **Kalit**: API-kalit + model + endpoint turi + stream rejimi + normallashgan body'ning SHA-256 xeshi. JSON **xossa tartibi muhim**; default qiymatni yuborish va tashlab ketish — har xil kalit; `HTTP-Referer`/`X-Title` va provayder-sarlavhalari kalitga kirmaydi; base64 media kiradi. Kesh **API-kalitga bog'liq** (bir hisobdagi boshqa kalit ko'rmaydi; kalit almashsa kesh bo'sh).
- **Ustunlik**: preset `cache_enabled: false` > `X-OpenRouter-Cache: false` > `X-OpenRouter-Cache: true` (preset sozlamagan bo'lsa); TTL sarlavhasi preset TTL'idan ustun. `X-OpenRouter-Cache-Clear: true` — shu kalitdagi yozuvni yangilaydi (kesh yoqilgan bo'lsa).
- **Billing**: hit — bepul, `usage` tokenlari 0 (Messages'da `input_tokens`/`output_tokens` 0); faqat MISS to'lanadi; hit provayder rate-limitiga kirmaydi. Bir vaqtda kelgan ikki bir xil so'rov — ikkalasi MISS va ikkalasi to'lanadi (coalescing yo'q).
- **Javob sarlavhalari**: `X-OpenRouter-Cache-Status: HIT|MISS`, `X-OpenRouter-Cache-Age`, `X-OpenRouter-Cache-TTL`, `X-OpenRouter-Cache-Source-Id` (asl generatsiya). Har hit yangi `gen-…` ID oladi; `/generation`da `response_cache_source_id`.
- Faqat 200 OK keshlanadi (xato/429/qisman — yo'q); tool-call'li javob keshlanadi; stream hit xuddi shu chunk'lar bilan qayta o'ynaladi. `temperature` hisobga olinmaydi — javob so'zma-so'z qaytadi.
- **Endpointlar**: `/api/v1/chat/completions`, `/api/v1/responses`, `/api/v1/messages`, `/api/v1/embeddings` (rasm-generatsiya ro'yxatda **yo'q**).
- **Cheklov**: hisob-darajasidagi **ZDR** yoqilgan bo'lsa ishlamaydi (so'rov-darajasidagi `provider.zdr` ta'sir qilmaydi). Ma'lumot edge'da faqat TTL davomida, o'qitishga ishlatilmaydi.
- Qo'llanish: agent-oqimni xatodan keyin qayta yurgizish, unit-testlar (birinchi yurish `temperature: 0`/`seed` bilan), takroriy bir xil so'rovlar.

Manba: https://openrouter.ai/docs/guides/features/response-caching

## Reja cheklovi

Pricing-jadvalida «Prompt Caching»: Free — **No**, Standard/Business/Enterprise — Yes ([pricing](https://openrouter.ai/pricing)). Free hisobda bu amalda qanday ishlashi (avtomatik provayder-keshi ham o'chadimi) hujjatda yozilmagan ⚠️ tekshirilmagan. UzExam kredit sotib olgan hisob — bu cheklov unga tegmaydi.

## UzExam eslatmasi

AI Slides: har chaqiruvda system-prompt + qat'iy JSON-sxema (`response_format.json_schema`) bir xil, user-matn (mavzu/manba) har xil. Klient system'ni oddiy satr sifatida yuboradi, `cache_control`/`session_id` yo'q.

1. **Haiku'da 22/22 so'rov `cached=0` — kutilgan holat.** Jonli JSON: haiku-5.5 endpointlarida `supports_implicit_caching: false`; Anthropic oilasi faqat `cache_control` bilan keshlaydi. Yoqish uchun:
   - **Explicit breakpoint** — system'ni blok-massivga aylantirib, barqaror qism oxiriga `"cache_control": {"type": "ephemeral"}` qo'yish. Shundagina **turli dekalar** umumiy prefiksni bo'lishadi.
   - Top-level `cache_control` (avtomatik) oxirgi blokkacha — ya'ni har xil user-matngacha keshlaydi → faqat bir xil deka qayta yuborilganda (retry/regen) foyda beradi.
   - Min. 512 token (Haiku 5.5) — o'rtacha prompt 41 205 / 22 ≈ 1 873 token, demak sharti bajariladi; lekin keshlanadigan *umumiy* qism hajmi ma'lum emas ⚠️.
   - `response_format` sxemasi Anthropic'da kesh-prefiksiga kiradimi — ⚠️ tekshirilmagan.
2. **Provayder bo'linishi**: haiku 19 marta Azure, 3 marta Anthropic'ga ketgan; kesh har provayderda alohida. Sticky routing default suhbat-xeshi (system + birinchi user) har dekada boshqacha → dekalar orasida sticky yo'q. Variantlar: doimiy `session_id` (masalan `slides-<prompt_versiyasi>`) — birinchi so'rovdanoq bitta provayderga yopishtiradi, lekin yuk taqsimotini kamaytiradi ⚠️ sinalmagan; yoki `provider.order` (sticky o'chadi, lekin provayder baribir qat'iy).
3. **Iqtisod — kichik**: haiku kirishi $0.10/M, read 0.1×, write 1.25× (5 min) / 2× (1 soat). ~1 500 tokenli umumiy prefiks faraz qilinsa: hit ≈ $0.000135 tejaydi, har yozish ≈ $0.0000375 (5 min) yoki $0.00015 (1 soat) qo'shadi → zararsizlik nuqtasi ≈ 22 % (5 min) / ≈ 53 % (1 soat) hit-ulush. Haiku'ning o'rtacha so'rov narxi $0.0018, ~90 %i chiqish — caching ustuvor emas; chiqish/reasoning hajmi kattaroq dastak. Past trafikda 5 daqiqalik TTL ko'p hollarda sovib qoladi.
4. **DeepSeek**: avtomatik kesh 13 so'rovning ikkitasida ishladi (Baidu 1 024 + InferenceNet 640 = 1 664 token, −$0.000361), garchi so'rovlar 7 provayderga tarqalgan bo'lsa ham. DeepSeek'da yozish ustamasi yo'q (1×) — zararsiz.
5. **Response caching** prod-slaydlarga mos emas (har so'rov noyob; `temperature: 0.4` bo'lsa ham kesh bir xil javob qaytaradi). Lab/test uchun foydali, lekin lab'da kechikish/narx o'lchanayotgan bo'lsa **yoqmang** (hit 0 s/$0 bo'lib natijani buzadi). Hit'da `usage.cost = 0` — bu haqiqiy nol, `meter_call` uchun «noma'lum» emas. UzExam'ning `provider.data_collection: deny` sozlamasi hisob-darajasidagi ZDR emas — response caching ruxsat etiladi.
6. Rasm (seedream, sarfning 73 %) — prompt caching ham, response caching ham (endpoint ro'yxatda yo'q) yordam bermaydi.
7. **10-29:** yangi routing deepseek uchun avtomatik kesh yaxshi ishlaydigan provayderlarga ko'proq trafik berishi mumkin (effektiv narx kesh-hit
   bilan hisoblanadi). Keyingi activity-eksportda `tokens_cached` ulushini 10-21/22 dagi 1 664 / 10 728 bilan solishtiring ⚠️ o'lchanmagan.
   Haiku uchun hech narsa o'zgarmadi — `cache_control` yuborilmaguncha kesh 0.

## Sources

- https://openrouter.ai/docs/guides/best-practices/prompt-caching (10-22, 10-29 qayta o'qildi)
- https://openrouter.ai/docs/guides/features/response-caching
- https://openrouter.ai/docs/changelog (10-21: `PromptCacheBreakpoint.ttl`)
- https://openrouter.ai/blog/announcements/how-we-rebuilt-provider-routing/
- https://openrouter.ai/docs/guides/providers/traffic-routing
- https://openrouter.ai/docs/api/api-reference/generations/get-request-&-usage-metadata-for-a-generation
- https://openrouter.ai/docs/cookbook/administration/usage-accounting
- https://openrouter.ai/docs/guides/features/activity
- https://openrouter.ai/docs/api/api-reference/batch/create-a-batch (Usage sxemasi, qisman)
- https://openrouter.ai/pricing
- https://openrouter.ai/api/v1/models/anthropic/claude-haiku-5.5/endpoints (jonli, 2026-10-22)
- https://openrouter.ai/api/v1/models/deepseek/deepseek-v4.1-flash/endpoints (jonli, 2026-10-22)
- https://openrouter.ai/api/v1/models/google/gemini-2.5-flash-lite/endpoints (jonli, 2026-10-22)
- https://openrouter.ai/api/v1/models/deepseek/deepseek-v4.1-flash-1017/endpoints (jonli, 2026-10-29)

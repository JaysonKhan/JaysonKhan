# Gemini — context caching (implicit va explicit)

## Implicit caching (avtomatik)
- Gemini **2.5 va undan yangi** barcha modellarda default yoqilgan; hech narsa sozlanmaydi, kafolat yo'q.
- Cache hit bo'lsa chegirma avtomatik: 3.x Flash/Flash-Lite'da cache o'qish narxi input narxining **10%** i
  (3.8 Flash: $0.075 vs $0.75; 3.5 Flash-Lite: $0.03 vs $0.30) → **90% chegirma**. Gemini 4 (Carbon/Argon/Hydrogen)da 95% (Hydrogen: $0.075 vs $1.50).
- **Minimal input token chegarasi** (bundan qisqa so'rov umuman cache'lanmaydi):

| Model | Min token |
|---|---|
| Gemini 4 Carbon | 4,096 |
| Gemini 4 Argon | 4,096 |
| Gemini 4 Hydrogen | 4,096 |
| Gemini 3.8 Flash | 4,096 |
| Gemini 3.6 Flash | 4,096 |
| Gemini 3.1 Pro Preview | 4,096 |
| Gemini 2.5 Flash / Pro | 2,048 |

  3.5 Flash-Lite va 3.1 Flash-Lite jadvalda **ko'rsatilmagan** (hujjat bo'shlig'i — o'lchab ko'ring).
- Hit ehtimolini oshirish: katta va umumiy qismni promptning **boshiga** qo'ying, bir xil prefiksli
  so'rovlarni **qisqa vaqt oralig'ida** yuboring. Prefiks bayt-ma-bayt bir xil bo'lishi kerak deb hisoblang
  (vaqt, user-ID, balans kabi o'zgaruvchilarni oxiriga ko'chiring).
- Natija: generateContent javobida `usageMetadata.cachedContentTokenCount` (+ `cacheTokensDetails[]`);
  Interactions API'da `usage.total_cached_tokens`.
- Interactions API stateful rejimi (`previous_interaction_id`) multi-turn'da hit-rate'ni oshiradi deb e'lon qilingan
  (implicit caching stateful va stateless rejimlarning ikkalasida ishlaydi).
- **Gemini 4 (Argon va keyingilari) multi-turn / agent sikli** (hujjat, 2026-10-29): oldingi so'rov to'liq cache'lanishi uchun
  yangi so'rov kamida **2,050 token** qo'shishi kerak (model javobi, thought va function natijalari ham sanaladi); kamroq qo'shilsa,
  oldingi so'rovning oxirgi 2,050 tokeni standart input narxida qayta ishlanadi. Ko'p agent-turnlar bu chegaradan oshadi.

## Explicit caching (qo'lda, kafolatli chegirma)
- **Faqat generateContent API**, `v1beta` (Beta). Interactions API'da va **barcha Gemini 4 modellarida (Carbon, Argon, Hydrogen) qo'llanmaydi** (xato; 2026-11-17).
- Oqim: `POST /v1beta/cachedContents` (`model`, `contents`, `systemInstruction`, `tools`, `ttl` yoki `expireTime`,
  `displayName`) → javobdagi `name` (`cachedContents/...`) ni so'rovda `cachedContent` maydoniga berasiz.
  SDK: `client.caches.create(model=..., config=CreateCachedContentConfig(system_instruction=..., contents=[...], ttl="300s"))`,
  so'ng `GenerateContentConfig(cached_content=cache.name)`.
- **TTL** default **1 soat**; min/max chegarasi yo'q. Faqat `ttl`/`expire_time` ni yangilash mumkin (`caches.update`),
  boshqa maydonlar o'zgarmaydi. `list/get/delete` mavjud.
- Narx = (cache'langan tokenlar × cache narxi har ishlatilganda) + (**saqlash**: token × soat; 3.8 Flash
  $0.50/1M/soat, 2027 dan $1.00; 3.5 Flash-Lite $1.00) + oddiy input/output.
- Minimal token soni modelga bog'liq (yuqoridagi jadval); maksimum — model konteksti.
- Cache — promptning **prefiksi**; model cache'langan va oddiy tokenni farqlamaydi.
- Maxsus rate limit yo'q; cache tokenlari TPM'ga kiradi.
- Batch so'rovlarida ham `cached_content` berish mumkin; hit bo'lsa standart cache narxi.
- OpenAI-compat orqali: `extra_body={"extra_body":{"google":{"cached_content": "cachedContents/..."}}}`.

### Explicit cache qachon foydali
Katta (bir necha 10k+) statik kontekst ko'p qisqa so'rovlar bilan qayta-qayta ishlatilganda: uzun
system instruction'li chatbot, bitta video/PDF ustida ko'p savol, kod-bazani takror tahlil.
Break-even (3.8 Flash): har soatda saqlash $0.50/1M; har o'qish $0.675/1M tejaydi → soatiga ~1 dan ortiq
qayta ishlatish bo'lsa foydali (TTL'ni qisqa ushlang).

## Gotchas
- Prompt 4,096 tokendan qisqa bo'lsa (3.8/3.6 Flash) implicit hit **hech qachon** bo'lmaydi.
- Implicit cache'ning aniq TTL'i va prefiks mosligi qoidalari hujjatlanmagan.
- Explicit cache Gemini 4 Argon'ga ko'chishda olib tashlanishi kerak (migration checklist).
- Free tier: pricing sahifasida 3.8 Flash uchun cache "Free of charge", lekin "Paid" kartada caching
  paid-tier xususiyati deb yozilgan — amalda paid tierga tayaning.

## Sources
- https://ai.google.dev/gemini-api/docs/caching
- https://ai.google.dev/gemini-api/docs/generate-content/caching
- https://ai.google.dev/api/caching
- https://ai.google.dev/gemini-api/docs/pricing
- https://ai.google.dev/gemini-api/docs/optimization
- https://ai.google.dev/gemini-api/docs/interactions-overview
- https://ai.google.dev/gemini-api/docs/generate-content/latest-model

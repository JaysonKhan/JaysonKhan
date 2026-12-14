# OpenRouter — Xatolar, qayta urinish va debugging

> Holat: 2026-10-29 (10-22 dagi o'qishga changelog 10-10 → 10-27 va 10-29 qayta o'qilgan sahifalar qo'shildi). Limit/402/429 tafsiloti — limits
> fayli; routing — routing fayli.

## Xato tanasi

```json
{ "error": { "code": 400, "message": "...", "metadata": { } } }
```
- `code` = HTTP status (raqam), `metadata` ixtiyoriy (provayder nomi, xom xato, `error_type`, `provider_code` …). OpenAPI'da tanada ixtiyoriy `user_id` va `openrouter_metadata` ham bor ([errors](https://openrouter.ai/docs/api_reference/errors-and-debugging), [chat OpenAPI](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion)).
- **HTTP status = `error.code` faqat so'rov-xatolarida**: so'rov noto'g'ri yoki kalit/hisobda kredit yo'q (va OpenRouter o'zi rad etgan holatlar). Model ishlay boshlagandan keyingi har qanday xato **HTTP 200** bilan tanada yoki SSE event sifatida keladi ([errors](https://openrouter.ai/docs/api_reference/errors-and-debugging)).
- Oqim boshlanmasdan bo'lgan xato stream so'rovida ham oddiy JSON (SSE emas) ([streaming](https://openrouter.ai/docs/api_reference/streaming)).

## HTTP kodlari

| Kod | Kanonik `error_type` | Ma'nosi | Harakat |
|---|---|---|---|
| 400 | `invalid_request`, `invalid_prompt`, `context_length_exceeded`, `max_tokens_exceeded`, `token_limit_exceeded`, `string_too_long`, rasm-xatolari (`invalid_image`, `image_too_large`, `image_too_small`, `unsupported_image_format`, `image_download_failed`) | parametr noto'g'ri/yo'q, CORS; Responses'da `store: true` yoki `previous_response_id` | so'rovni tuzating, qayta urinmang |
| 401 | `authentication` | kalit noto'g'ri/o'chirilgan, OAuth sessiyasi tugagan | kalitni tekshiring |
| 402 | `payment_required` | hisob yoki kalitda kredit yetmaydi | `metadata.limit_source` ga qarang (pastda) |
| 403 | `permission_denied`, `content_policy_violation`, `refusal` | ruxsat yo'q, guardrail bloki, moderatsiya, budjet tugagan, IP allowlist | qayta urinish foydasiz; sababni `metadata` dan o'qing |
| 404 | `not_found`, `image_not_found` | model/fayl yo'q; routing cheklovlariga mos provayder qolmadi | modelni/`provider` cheklovlarini tekshiring |
| 408 | — | so'rov vaqti tugadi | qayta urinish mumkin |
| 412 / 413 / 422 | `precondition_failed` / `payload_too_large` / `unprocessable` | sarlavha sharti, tana hajmi, semantik xato | tuzating |
| 429 | `rate_limit_exceeded` | OpenRouter platforma limiti yoki upstream provayder limiti | `Retry-After` bilan backoff |
| 500 | `server`, `unmapped` | ichki xato; `server` da xabar **maskalanadi** | qisqa kutib qayta urinish |
| 502 | `provider_unavailable` | tanlangan model yiqilgan yoki provayderdan yaroqsiz javob | qayta urinish / fallback model |
| 503 | `provider_overloaded` | routing talablariga mos provayder yo'q yoki provayder band | `Retry-After` bilan qayta urinish; cheklovlarni yumshatish |
| 504 | `timeout` | provayder vaqtida javob bermadi | qayta urinish |
| 524 | — | edge-tarmoqda provayder timeout'i | qayta urinish |
| 529 | — | provayder vaqtincha band | qayta urinish |

Manba: [errors](https://openrouter.ai/docs/api_reference/errors-and-debugging) (kodlar va `error_type` jadvallari), 412/413/422/524/529 — [chat OpenAPI](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion) (qisman).

### 402 — `limit_source` bo'yicha ajrating
- `openrouter_in_flight_budget` (`reason: in_flight_budget_exhausted`) — bir vaqtda ishlayotgan/yaqinda tugagan pullik so'rovlar taxminiy narxi «in-flight budjet»ni to'ldirgan; **vaqtinchalik**, javobda `Retry-After` bor → kuting va qayta yuboring. Budjet balansi chegaradan past hisoblarga va (rollout davomida) tarixi yo'q yangi hisoblarga qo'llanadi.
- `openrouter_credits` — balans yetmaydi yoki bitta so'rov (`weight_exceeds_budget`) butun budjetdan katta → kredit qo'shing yoki `max_tokens`/promptni kamaytiring; qayta urinish foydasiz.
- `openrouter_key_limit` — kalit krediti tugagan → limitni oshiring yoki reset'ni kuting.
- Har `limit_source` li xatoda `remedy_hint` (odam uchun matn) bor — dasturda `limit_source` bo'yicha tarmoqlang, matn bo'yicha emas.
- Manba: [limits](https://openrouter.ai/docs/api_reference/limits). ⚠️ Ziddiyat: errors sahifasi «kalitning o'z limiti tugasa **403**» deydi (budjet-xatolari bo'limi), limits sahifasi `openrouter_key_limit` ni 402 bo'limida sanaydi — ikkala statusni ham kuting.

### 403 — uch xil sabab
- **Moderatsiya:** `metadata = {reasons[], flagged_input (≤100 belgi, o'rtasi «...» bilan kesiladi), provider_name, model_slug}`.
- **Guardrail bloki** (`/chat/completions`, `/responses`; `/messages` da Anthropic `permission_error`): masalan `"Request blocked: prompt injection patterns detected"`, `metadata.patterns`. `X-OpenRouter-Metadata: enabled` bo'lsa `openrouter_metadata.pipeline` da qaysi guardrail ishlagani.
- **Budjet:** guardrail-, workspace- yoki kalit-budjeti tugasa provayderga yetmasdan 403; xabar oxirida `$X of $Y used; resets <ISO>`; `metadata`: `limit_source` (`openrouter_guardrail_budget` / `openrouter_workspace_budget` / `openrouter_key_limit`), `scope`, `limit_usd`, `spend_usd`, `resets_at` (yoki `null` — umrbod), `remedy_hint`. `Retry-After` **yo'q** — kutish soatlab/kunlab; `GET /api/v1/key` budjetlarni oldindan ko'rsatadi.
- **IP allowlist** (Enterprise): ro'yxatda yo'q IP → 403 ([security-settings](https://openrouter.ai/docs/guides/overview/auth/security-settings)).
- Model rad etishi: provayder uni xato sifatida bersa → 403 `refusal`; model **o'z javobi sifatida** rad etsa bu xato emas: Chat'da `message.refusal` + `finish_reason: "content_filter"`, Responses'da `status: "completed"` + `refusal` qismi.
- Manba: [errors](https://openrouter.ai/docs/api_reference/errors-and-debugging).

### 404 — «endpoint topilmadi»
- Kanonik ma'nosi: resurs (model, fayl) yo'q. Routing: hisob-darajasidagi ruxsat etilgan provayderlar va so'rovdagi `only` kesishmasi bo'sh bo'lsa ham **404** ([provider-selection](https://openrouter.ai/docs/guides/routing/provider-selection)).
- `require_parameters: true` da so'rovdagi barcha parametrni qo'llaydigan endpoint bo'lmasa so'rov hech qaysi provayderga yuborilmaydi; UzExam lab'ida bu `404 «No endpoints found that can handle the requested parameters»` bo'lib keldi. ⚠️ Shu aniq matn hujjatda yo'q; errors sahifasi esa «routing talablariga mos provayder yo'q»ni **503** deb ta'riflaydi — ikkalasini ham kuting.

### 429
- Manbai: (1) OpenRouter platformasi — `:free` modellar 20 RPM va 50/1000 kun, DDoS-himoya; (2) upstream provayder — `metadata.provider_code`, bunda OpenRouter boshqa provayderlarga **o'zi** fallback qiladi. Platforma 429 ida `X-RateLimit-Limit/-Remaining/-Reset`; barcha urinilgan provayderlar retry-hint bersa — `Retry-After`. Muvaffaqiyatli javobda `X-RateLimit-*` yo'q ([limits](https://openrouter.ai/docs/api_reference/limits)).

## HTTP 200 ichidagi xatolar

Provayder sarlavhalarni qaytargan zahoti OpenRouter `200 OK` ni yuboradi (bitta token chiqmasidan oldin ham) — undan keyingi har qanday nosozlik **tanada** keladi ([errors](https://openrouter.ai/docs/api_reference/errors-and-debugging), [streaming](https://openrouter.ai/docs/api_reference/streaming)).

- **Non-streaming:** provayder sarlavhadan keyin yiqilsa — 200 va tanada **faqat** `error` obyekti (`choices` yo'q; `id` generatsiyani aniqlaydi). Boshqa shakl: qisman kontent bilan `choices[0].finish_reason: "error"` va `choices[0].error {code, message, metadata.error_type}`. **Statusga emas, tanadagi `error` ga va `finish_reason` ga qarang.**
- **Streaming:** `chat.completion.chunk` ning yuqori darajasida `error {code, message, metadata{error_type, provider_code}}` + `choices[0].delta.content: ""` + `finish_reason: "error"`; shundan keyin oqim yopiladi. Bu event **birinchi va yagona** bo'lishi mumkin — kontentsiz 200 + `error` = muvaffaqiyatsizlik.
- `error.code` turi: errors sahifasida raqam (`429`), streaming sahifasi misolida satr (`"server_error"`) — ⚠️ parserni ikkalasiga chidamli qiling.
- **Fallback:** urinish sizga token yetmasdan yiqilsa OpenRouter zaxira provayderni sinaydi; hammasi yiqilsa ham status 200 qoladi, oxirgi xato tanada. Qisman javob yetib kelgach failover to'xtaydi.
- Mid-stream sabablari: provayder uzilishi, provayder timeout'i, generatsiya paytida `max_tokens`/kontekst to'lishi, chiqish kontent-filtri, provayder band bo'lishi.
- 500-sinfda `message` umumiy matnga almashadi va `provider_code` olib tashlanadi (sizib chiqmasligi uchun), `error_type` qoladi.

### Kontent kelmasa
- Sovuq start / scale-up (soniyalardan daqiqalargacha) → oddiy qayta urinish yoki boshqa provayder/model.
- Reasoning-model butun `max_tokens` ni reasoning'ga sarflasa: **200**, `finish_reason: "length"`, bo'sh `content`, `reasoning_tokens ≈ completion_tokens`. **Qayta urinish yordam bermaydi** — `max_tokens` ni oshiring yoki reasoning'ni cheklang.
- Kontent chiqmasa ham provayder prompt-ishlovi uchun haq olishi mumkin.

Manba: [errors](https://openrouter.ai/docs/api_reference/errors-and-debugging), [parameters](https://openrouter.ai/docs/api_reference/parameters).

## Kanonik `error_type` — qayerda turadi

27 qiymat (`context_length_exceeded` … `unmapped`, to'liq ro'yxat yuqoridagi jadvalda). Status emas, shu maydon bo'yicha tarmoqlang — u uchala «skin»da barqaror ([errors](https://openrouter.ai/docs/api_reference/errors-and-debugging), [messages OpenAPI](https://openrouter.ai/docs/api/api-reference/anthropic-messages/create-a-message) `ApiErrorType`).

| Skin | Joyi |
|---|---|
| Chat Completions | `error.metadata.error_type` (non-stream tana va mid-stream chunk) |
| Anthropic Messages | `error.error_type` (`error.type` yonida) |
| Responses | yuqori darajadagi `error_type` (`response.failed` event va non-stream JSON) |

Anthropic xaritasi: `authentication`→`authentication_error`, `permission_denied`→`permission_error`, `payment_required`→`billing_error`, `not_found`→`not_found_error`, `rate_limit_exceeded`→`rate_limit_error`, `provider_overloaded`/`timeout`→`overloaded_error`, kontekst/kontent/refusal/invalid→`invalid_request_error`, qolgani→`api_error`. Konvert: `{"type":"error","error":{type,message,error_type},"request_id": null | "gen-..."}` (router'dan oldingi xatoda `null`).

## Retry-After va qayta urinish strategiyasi

- `Retry-After` (soniya) **429** va **503** da, hamda faqat `limit_source = openrouter_in_flight_budget` li **402** da kelishi mumkin. `Retry-After` siz 402 — «kut va qayta ur» holati emas ([errors](https://openrouter.ai/docs/api_reference/errors-and-debugging)).
- OpenAI, Anthropic, Vercel AI va OpenRouter SDK'lari o'zlari retry qiladigan statuslarda `Retry-After` ni hurmat qiladi; **hech biri 402 ni o'zi qayta urmaydi** — in-flight holatini qo'lda ushlang.

| Holat | Qayta urish? |
|---|---|
| 400, 401, 404, 412, 413, 422 | yo'q |
| 402 `openrouter_in_flight_budget` | ha, `Retry-After` dan keyin |
| 402 boshqa `limit_source` | yo'q (kredit/limit) |
| 403 (har qanday) | yo'q; budjet — `resets_at` gacha kutish |
| 408, 429, 500, 502, 503, 504, 524, 529 | ha, backoff (`Retry-After` bo'lsa shunga) |
| 200 + `error` / `finish_reason: "error"` | ha, `error_type` ga qarab (`rate_limit_exceeded`, `provider_*`, `server`, `timeout`) |
| 200 + `finish_reason: "length"`, bo'sh kontent | yo'q — `max_tokens`/reasoning'ni o'zgartiring |

- Non-streaming so'rovni klient tomonda uzish provayderni to'xtatmaydi — to'liq javob uchun to'lanadi; shuning uchun timeout'dan keyingi retry = ikki marta to'lash xavfi ([streaming](https://openrouter.ai/docs/api_reference/streaming)).

## Debugging

- **`debug: {echo_upstream_body: true}`** — provayderga ketgan, o'zgartirilgan so'rov tanasini qaytaradi. Faqat **stream** (`stream: true`) da; non-stream'da e'tiborsiz. Chat'da birinchi chunk (`choices: []`, `debug.echo_upstream_body`), Responses'da `response.debug` SSE event. Fallback bo'lsa har urinilgan provayder uchun alohida debug-chunk. **Productionda ishlatmang** (maxfiy ma'lumot qaytishi mumkin; redaksiya «best effort»). Misolda haiku-5.5 uchun default `max_tokens: 65536` ko'rinadi ([errors](https://openrouter.ai/docs/api_reference/errors-and-debugging)).
- **`X-OpenRouter-Metadata: enabled`** — javobga (va 403 ga) `openrouter_metadata`: so'ralgan model, strategiya, region, endpointlar ro'yxati, urinish raqami, `pipeline` (guardrail bosqichlari).
- **Generatsiya ID:** javobdagi `id` (`gen-...`) va `X-Generation-Id` sarlavhasi → `GET /api/v1/generation?id=` (token/narx), Logs sahifasi va «Report Feedback» ([streaming](https://openrouter.ai/docs/api_reference/streaming), [report-feedback](https://openrouter.ai/docs/guides/overview/report-feedback)).

## Responses API xatolari

- Shakl: `{"error": {"code": "invalid_prompt", "message": "..."}, "metadata": null}`; `code` — satr, qisqartirilgan to'plam ([responses error-handling](https://openrouter.ai/docs/api_reference/responses/error-handling)):

| `code` | HTTP ekvivalenti | Nimalar tushadi |
|---|---|---|
| `invalid_prompt` | 400 | kontekst oshdi, noto'g'ri maydon, `refusal` |
| `rate_limit_exceeded` | 429 | |
| `image_content_policy_violation` | 403 | kontent-filtri |
| `permission_denied` | 403 | siyosat darvozasi (Alignment plugin, HIPAA rad) |
| `server_error` | 500+ | ichki xato, **autentifikatsiya**, provayder band/yo'q, timeout |

- `code` lossy bo'lgani uchun `status: "failed"` javobda yuqori darajada aniq `error_type` (masalan `server_error` + `error_type: "authentication"`).
- Stream: `response.failed` (terminal, ichida `response.error_type`), `response.error`, oddiy `error` event.
- `context_length_exceeded`, `max_tokens_exceeded`, `token_limit_exceeded`, `string_too_long` → xato emas, **`finish_reason: "length"` li muvaffaqiyat**ga aylantiriladi ([errors](https://openrouter.ai/docs/api_reference/errors-and-debugging), [streaming](https://openrouter.ai/docs/api_reference/streaming)).
- Stateless: `store: true` / `previous_response_id` → 400.

## Auth-oqimlari xatolari (qisqa)

- OAuth PKCE: `400 Invalid code_challenge_method` (1- va 2-qadamda metod bir xil emas), `403 Invalid code or code_verifier`, `403 Authorization code expired` (10 daq), `405` (faqat `POST` + HTTPS) ([oauth](https://openrouter.ai/docs/guides/overview/auth/oauth)).
- WIF `POST /oauth/token` (RFC 6749 §5.2): 400 `invalid_request` / `unsupported_grant_type` / `invalid_scope` / `invalid_grant` (bitta umumiy xabar), 413 (>32 KB), 429 (`Retry-After`), 503 `temporarily_unavailable` (IdP JWKS olinmadi) ([WIF](https://openrouter.ai/docs/guides/overview/auth/workload-identity-federation)).

## 2026-10-29 o'zgarishlari

Yangi javob-kodlari va oqim o'zgarishlari ([changelog](https://openrouter.ai/docs/changelog)):

| Sana | Endpoint | O'zgarish |
|---|---|---|
| 10-27 | `GET /models`, `GET /models/user`, `GET /models/{author}/{slug}/endpoints`, `GET /endpoints/zdr`, presets GET'lari | **503** qaytarishi mumkin |
| 10-27 | `POST /generation/feedback` | 403 va 503 |
| 10-23 | `GET /generation` | **403** («the management key does not have permission for this request») |
| 10-22 | `POST /generation/feedback` | 409 — shu generatsiyaga feedback allaqachon yuborilgan |
| 10-21 | `POST /messages` (stream) | oqim `message_stop` bilan tugaydi, `data: [DONE]` **yuborilmaydi** (Action required: `[DONE]` kutgan klientlar `message_stop`, `error` yoki ulanish yopilishida to'xtasin) |
| 10-14 | `POST /embeddings`, `POST /files`, `POST /videos`, container-promote | **499** (`ClientClosedRequestResponse` — klient so'rovni uzdi); `POST /videos` 503 ham |
| 10-14 | Responses va batch natijalari | `error.code` enum'iga `permission_denied` |

- Chat Completions javob-kodlari ro'yxati o'zgarmagan: 200, 400, 401, 402, 403, 404, 408, 413, 422, 429, 500, 502, 503, 524, 529.
  `POST /images`: 200, 400, 401, 402, 403, 404, 413, 429, 500, 502, 524, 529 ([chat ref](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion),
  [images ref](https://openrouter.ai/docs/api/api-reference/images/generate-an-image)).
- Provayder-reytingi (10-28 yangi routing) xatolarni shunday sanaydi: 5xx, javobsiz uzilish, 401/402/404/405/408/410/421/423/424/426/498 va yarim
  yo'lda uzilish — provayderning «ishonchlilik xatosi»; 400/413/422, 403/451, 499 va 429 — yo'q (429 alohida jarima). Bu provayder tanlashga ta'sir
  qiladi, klientning retry-jadvaliga emas ([traffic routing](https://openrouter.ai/docs/guides/providers/traffic-routing)).
- `errors-and-debugging` sahifasi 10-29 da qayta o'qildi: kodlar va `error_type` jadvallari 10-22 bilan bir xil.

## UzExam eslatmasi

**10-29:** narx-keshi (`model_prices`) `GET /models` / `/models/{…}/endpoints` ni chaqiradi — ular endi hujjatda 503 qaytarishi mumkin. Buni vaqtinchalik
xato deb olib, oxirgi kesh yoki `STATIC_PRICES` bilan davom etish kerak (hozirgi kod xulqi bu yangilanishda tekshirilmadi ⚠️). Inference-xatolari
jadvali (pastda) o'zgarmagan.

Klient `uzexam/backend/apps/content_import/openrouter.py` (`_parse_response`, `chat_json`) va `ai_models._status_retryable` (408/409/429/≥500 → retryable) bilan solishtirma; slides 2 urinish, `backoff` 2 s.

| Holat | Hujjat | UzExam | Baho |
|---|---|---|---|
| HTTP ≥ 400 | status = `error.code` | `ModelCallError`, `retryable` statusdan | ✅ |
| 402 | in-flight budjetda `Retry-After` bilan vaqtinchalik | doim `retryable=False` | ⚠️ yangi, kichik balansli hisob in-flight budjetga tushadi; `metadata.limit_source == 'openrouter_in_flight_budget'` bo'lsa `Retry-After` (qisqa bo'lsa) dan keyin 1 marta qayta urish kerak |
| 403 / 404 | qayta urinish foydasiz | non-retryable | ✅ (404 = `require_parameters` holati ham) |
| 429 / 5xx / 524 / 529 | backoff, `Retry-After` | retryable, lekin `Retry-After` o'qilmaydi (2 s) | 🟡 qisqa ishlar uchun yetarli; sarlavhani hurmat qilish yaxshiroq |
| 200 + yuqori `error` | xato | ushlanadi; `code` raqam bo'lmasa 500 → retryable | ✅ satr-`code` ga ham chidamli |
| 200 + `choices[0].finish_reason == "error"` (+ `choices[0].error`, qisman kontent) | xato | alohida tekshirilmaydi → `_record` uni **muvaffaqiyat** deb hisobga yozadi, keyin JSON parse yiqilib retryable xato | ⚠️ hisob-qatori `success=True` bo'lib qoladi; `finish == 'error'` yoki `choice.get('error')` ni `length` kabi alohida ushlash kerak |
| `finish_reason == "length"` | retry foydasiz | non-retryable | ✅ hujjatga mos. deepseek-v4.1-flash reasoning default yoqiq: eksportda 84 206 completion-tokenning 48 331 tasi (57 %) reasoning — `max_tokens=12000` ga yetsa javob bo'sh kelishi mumkin |
| `content_filter` / `message.refusal` | rad — xato emas, qayta urish bir xil natija | kontent bo'sh → «yaroqli JSON qaytarmadi» (default `retryable=True`) | 🟡 bekorga 2-urinish; non-retryable qilish mumkin |
| Klient timeout (httpx 90 s / slides 120 s) | non-stream uzilsa ham to'liq to'lanadi | narx «noma'lum» yoziladi, keyin retry | ⚠️ ikki marta to'lash xavfi; eksportda eng sekin deepseek generatsiyasi 77 s |
| Log | `error_type`, `provider_code` — triaj uchun | faqat `message[:120]` | 🟡 `error.metadata.error_type` ni ham yozish foydali |

Lab'dagi 404 lar (haiku-5.5 + `require_parameters=true`) hujjat mantig'iga mos: haiku-5.5 ning 10 endpointining hech birida `temperature` yo'q (jonli `/endpoints`, 2026-10-22). Rasm-modeldagi `flux.2-klein-4b` 400 «No provider … supports» ham parametr-mosligi (`resolution`, `output_format`) bilan bog'liq ko'rinadi — ⚠️ aniq sabab tekshirilmagan.

## Sources

- https://openrouter.ai/docs/api_reference/errors-and-debugging (10-22, 10-29 qayta o'qildi)
- https://openrouter.ai/docs/changelog (10-14 → 10-27 javob-kodlari)
- https://openrouter.ai/docs/guides/providers/traffic-routing
- https://openrouter.ai/docs/api/api-reference/images/generate-an-image
- https://openrouter.ai/docs/api_reference/streaming
- https://openrouter.ai/docs/api_reference/limits
- https://openrouter.ai/docs/api_reference/parameters
- https://openrouter.ai/docs/api_reference/responses/error-handling
- https://openrouter.ai/docs/api_reference/responses/overview
- https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion
- https://openrouter.ai/docs/api/api-reference/anthropic-messages/create-a-message
- https://openrouter.ai/docs/api/api-reference/responses/create-a-response
- https://openrouter.ai/docs/guides/routing/provider-selection
- https://openrouter.ai/docs/guides/overview/auth/security-settings
- https://openrouter.ai/docs/guides/overview/auth/oauth
- https://openrouter.ai/docs/guides/overview/auth/workload-identity-federation
- https://openrouter.ai/docs/guides/overview/report-feedback
- https://openrouter.ai/api/v1/models/anthropic/claude-haiku-5.5/endpoints (jonli JSON, 2026-10-22)

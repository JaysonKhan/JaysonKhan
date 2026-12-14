# OpenRouter — Kalitlar, kredit, limitlar va xarajat-nazorati

> **2026-11-17:** pastdagi «2026-11-17 o'zgarishlari».
> Holat: 2026-10-29 (10-22 dagi o'qishga 10-29 deltalari qo'shildi — pastdagi «2026-10-29 o'zgarishlari»).

## Qisqacha
- Uch xil cheklov bor: **kredit** (balans, kalit-limiti, in-flight budjet → asosan **402**), **budjet** (guardrail / workspace / kalit-limiti → **403**), **rate limit** (faqat `:free` modellar va DDoS → **429**) ([manba](https://openrouter.ai/docs/api_reference/limits)).
- `GET /api/v1/key` — oddiy inference-kaliti bilan ishlaydi, lekin **hisob balansini bermaydi**: faqat shu kalitning sarfi va (agar qo'yilgan bo'lsa) kalit-limitining qoldig'i. Hisob balansi `GET /api/v1/credits` da — u **faqat Management-kalit** bilan ishlaydi (aks holda 403) ([manba](https://openrouter.ai/docs/api/api-reference/credits/get-remaining-credits)).
- Pullik modellarda OpenRouter darajasida so'rov-chegarasi yo'q; 429 odatda provayderdan keladi. Yangi kalit yoki yangi hisob ochish rate limitni oshirmaydi — sig'im global boshqariladi ([manba](https://openrouter.ai/docs/api_reference/limits)).
- Har kalitga `limit` + `limit_reset` qo'yish tavsiya etiladi (limitsiz kalit sizib chiqsa butun balansni, auto top-up bilan birga, sarflashi mumkin) ([manba](https://openrouter.ai/docs/api_reference/authentication)).
- Workspace budjetlari — **Enterprise**; kalit kredit-limiti — **barcha tariflarda** ([manba](https://openrouter.ai/docs/guides/best-practices/capping-shared-agent-keys)).

## 2026-10-29 o'zgarishlari

- **In-flight budjet** ([limits](https://openrouter.ai/docs/api_reference/limits), 10-29 qayta o'qildi; 10-22 faylida bo'lmagan tafsilot): so'rov tugagach
  yoki yiqilgach uning «ushlab turilgan» taxmini qisqa **settlement oynasi** davomida haqiqiy narx bilan almashtiriladi, keyin bo'shatiladi. Shuning uchun
  `in_flight_budget_exhausted` hech qanday so'rov ishlamayotganda ham chiqishi mumkin. Balans oshgani sari budjet shiftgacha o'sadi; balans chegaradan
  yuqori bo'lsa mexanizm umuman qo'llanmaydi. To'liq BYOK so'rovlari faqat pullik plagin ishlatilmasa ozod.
- **Komissiya:** [pricing.md](https://openrouter.ai/pricing.md) 5,5 % (Standard) va 8 % (Business) ni ochiq yozadi; FAQ va limits sahifasida esa hamon
  to'ldirilmagan shablonlar (`{getTotalFeeString(...)}`, `{FREE_MODEL_CREDITS_THRESHOLD - 1}`).
- **Changelog** ([manba](https://openrouter.ai/docs/changelog)):
  - 10-09: `PATCH /keys/{hash}` 403 va 409 qaytarishi mumkin.
  - 10-10: `GET /key` javobida `budgets` va `effective_budget` majburiy maydon (No action — bu faylda 10-22 dan bor).
  - 10-13: guardrail'ga `allow_safety_retention_google` / `allow_safety_retention_other` (`privacy-zdr.md`).
  - 10-15: `GET /keys` 404 qaytarishi mumkin; `POST /oauth/token` (WIF) `scope` ga `management` qo'shildi.
  - 10-21: guardrail a'zo-assign/unassign so'rovida `member_user_ids` ≤ 500 (oshsa 400 — **Action required**); guardrail, organization va workspace
    endpointlari 403 qaytarishi mumkin. `/end-users` → `/external-users` qayta nomlandi: eski yo'l forward qilinadi; Python SDK 1.3.70+ da
    `client.external_users` (eski namespace o'chirildi), TS SDK 1.5.0+ da `externalUsers` (`endUsers` — alias).
  - 10-22: BYOK, observability, SCIM, presets va external-users endpointlarining bir qismi 403 qaytarishi mumkin.
- UzExam uchun amaliy o'zgarish yo'q: `GET /api/v1/key` dan o'qiladigan `limit`, `limit_remaining`, `usage`, `is_free_tier` o'zgarmagan.

## 2026-11-17 o'zgarishlari

- **Limits sahifasi** (11-17): uch xil cheklov o'sha (kredit 402 / budjet 403 / rate 429). In-flight budjet tavsifi o'zgarmagan:
  `in_flight_budget_exhausted` (vaqtinchalik, `Retry-After`) va `weight_exceeds_budget` (`limit_source: openrouter_credits`, bitta so'rov butun budjetdan
  katta — qayta urinish foydasiz). Manfiy balans bepul modellarni ham bloklaydi. Bepul modellar: 20 so'rov/daq, 50/kun ($10+ kredit olgan hisobda 1 000/kun).
- **Guardrail Policies** (blog 10-30, API 11-06): tashkilot darajasidagi chegaralar va workspace default'lari alohida siyosatlarga ajratildi — budget,
  model-availability, moderation, account (workspace-wide). Kalit yoki a'zo bo'yicha tayinlanadi (`/guardrails/policies/assignments/...`). Eski guardrail'lar
  ishlayveradi. SDK: `guardrailpolicies` bo'limi (Python README 11-17 da o'qildi — faqat shu endpointlarning wrapper'lari).
- **Scoped management keys** (blog 11-16): management-kalitni read-only qilish va/yoki bitta workspace bilan cheklash mumkin.
- **`POST /credits/purchases`** (11-10): mashina-to'lovi orqali kredit sotib olish (agentlar uchun `SKILL.md` va `setup` endpointlari bilan). UzExam ishlatmaydi.
- `GET /keys` 403, `PATCH /keys/{hash}` tavsifi yangilandi (10-30, 11-11).

## `GET /api/v1/key` — joriy kalit holati

Javob `{"data": {...}}`; barcha summalar USD ([manba](https://openrouter.ai/docs/api/api-reference/api-keys/get-current-api-key), [limits](https://openrouter.ai/docs/api_reference/limits)).

| Maydon | Ma'nosi |
|---|---|
| `label` | Kalitning ko'rinadigan qismi (`sk-or-v1-au7...890`) |
| `limit` | Kalitning kredit-limiti (USD) yoki `null` = cheksiz |
| `limit_remaining` | Kalit-limitidan qolgan; limit yo'q bo'lsa `null` |
| `limit_reset` | `daily` / `weekly` / `monthly` yoki `null` (hech qachon) |
| `include_byok_in_limit` | BYOK sarfi ham limitga kiradimi |
| `usage`, `usage_daily`, `usage_weekly`, `usage_monthly` | OpenRouter-kredit sarfi: butun davr / joriy UTC kun / UTC hafta (dushanbadan) / UTC oy |
| `byok_usage*` | Xuddi shu, BYOK (o'z provayder-kalitingiz) uchun |
| `budgets[]` | Shu kalitga amal qiladigan barcha budjet-qatlamlari, tekshirilish tartibida |
| `effective_budget` | Birinchi bo'lib bloklaydigan budjet (allaqachon tugagani yoki eng kam `remaining_usd`); yo'q bo'lsa `null` |
| `is_free_tier` | Bepul-tier hisobmi; limits sahifasiga ko'ra kamida bir marta kredit sotib olgan hisob `false` qaytaradi |
| `free_model_daily_requests` | `{used, limit, remaining}` — `:free` modellar kunlik hisoblagichi (daqiqalik limit bu yerda yo'q) |
| `expires_at` | Kalit muddati (ISO 8601 UTC) yoki `null` |
| `is_management_key` | Management-kalitmi (`is_provisioning_key` — eskirgan sinonim) |
| `workspace_id`, `organization_id`, `creator_user_id` | Kalit qaysi workspace/tashkilot/a'zoga tegishli |
| `allowed_data_regions` | Guardrail + tarif ruxsat bergan hududlar: `global`, `europe`, `us` |
| `rate_limit` | **Eskirgan** — e'tibor bermang |

`budgets[]` elementi: `scope` (`workspace_default_member`, `workspace_default_key`, `member`, `api_key`, `workspace`, `key_limit`), `guardrail_id`, `budget_id`, `limit_usd`, `spend_usd`, `remaining_usd` (≤ 0 → 403), `reset_interval` (`daily`/`weekly`/`monthly`/`null`), `resets_at`, `include_byok`.

## Kredit (balans) xatti-harakati

Kredit cheklovi uch manbadan ([manba](https://openrouter.ai/docs/api_reference/limits)):
1. **Hisob balansi.** Balans manfiy bo'lsa **402** keladi — hatto bepul modellarda ham; balansni noldan yuqoriga chiqarish kerak.
2. **Kalit kredit-limiti** (`limit`, `limit_reset`, `limit_remaining`).
3. **In-flight budjet.** Narx so'rov tugaganda yechiladi, shuning uchun parallel so'rovlar balansdan oshib ketmasligi uchun har pullik so'rovning token-narxi oldindan taxmin qilinib «ushlab» turiladi: kirish tokenlari + `max_tokens` (berilmasa — ichki qopqoq) × endpoint narxi. Per-request to'lov, plagin va rasm-narxi taxminga kirmaydi. Budjet = balansning bir ulushi (qopqoq bilan). Faqat **balansi chegaradan past** va **sarf tarixi hali yo'q yangi** prepaid hisoblarga qo'llanadi; bepul modellar, to'liq BYOK, enterprise/obuna/invoys hisoblarga — yo'q.

402 ni `error.metadata.limit_source` bo'yicha ajrating (matnga emas; `remedy_hint` faqat log uchun):

| `limit_source` (+ `reason`) | Ma'nosi | Harakat |
|---|---|---|
| `openrouter_in_flight_budget` (`in_flight_budget_exhausted`) | Parallel/yaqinda tugagan so'rovlar budjetni to'ldirdi — **vaqtinchalik** | `Retry-After` kutib qayta urinish |
| `openrouter_credits` (`weight_exceeds_budget`) | Bitta so'rovning taxmini butun budjetdan katta | `max_tokens`/promptni kamaytiring yoki kredit qo'shing; qayta urinish foydasiz |
| `openrouter_credits` | Balans yetmaydi | Kredit qo'shing |
| `openrouter_key_limit` | Kalit-limiti tugagan | Limitni oshiring yoki `limit_reset` ni kuting |

- `Retry-After` faqat 429, 503 va in-flight 402 da bo'lishi mumkin; sarlavhasiz 402 — kutib-qayta-urinish holati emas. OpenAI/Anthropic/OpenRouter SDK'lari 402 ni o'zi qayta urinmaydi ([manba](https://openrouter.ai/docs/api_reference/errors-and-debugging)).
- Kredit — USD; qo'lda yoki **auto top-up** (balans chegaradan tushsa). Ishlatilmagan kreditni OpenRouter xariddan **1 yil** o'tgach muddatini tugatish huquqini saqlaydi. Qaytarish — faqat xariddan **24 soat** ichida, platforma to'lovi qaytmaydi, kripto hech qachon ([manba](https://openrouter.ai/docs/faq)).
- Xarid komissiyasi FAQ'da shablon-o'zgaruvchi (`{getTotalFeeString('stripe', null)}`) ko'rinishida — aniq foiz sahifada chiqmadi ⚠️ tekshirilmagan.

## Budjet limitlari (403)

Tartib (limits sahifasi bo'yicha): **guardrail budjetlari** (workspace default guardrail — a'zo yig'indisiga, keyin kalitga; a'zo guardrail; kalit guardrail) → **workspace budjetlari** → **kalitning o'z limiti**. Oyna UTC: kunlik 00:00, haftalik dushanba 00:00, oylik 1-sana 00:00; workspace `lifetime` budjeti hech qachon tiklanmaydi ([manba](https://openrouter.ai/docs/api_reference/limits)).

403 tanasi: `message` oxirida `$X of $Y used; resets <ISO>.`; `error.metadata`: `limit_source` (`openrouter_guardrail_budget` / `openrouter_workspace_budget` / `openrouter_key_limit`), `scope`, `limit_usd`, `spend_usd`, `resets_at`, `remedy_hint`. `Retry-After` **yo'q** (kutish soat/kunlar). Uzoq vazifadan oldin `effective_budget.remaining_usd` ni tekshiring.

403 boshqa sabablar bilan ham keladi: guardrail kontent-filtri, prompt-injection, data-region, ruxsat yo'q, provayder `refusal` / `content_policy_violation` ([manba](https://openrouter.ai/docs/api_reference/errors-and-debugging)).

## Rate limitlar (429)

| Holat | Limit |
|---|---|
| `:free` model, jami sotib olingan kredit < 10 | 20 RPM, **50 so'rov/kun** |
| `:free` model, ≥ 10 kredit sotib olingan | 20 RPM, **1000 so'rov/kun** |
| Pullik modellar | OpenRouter darajasida cheklov yo'q |
| Hammasi | Cloudflare DDoS himoyasi «haddan tashqari» trafikni bloklaydi |

- Kunlik tier `is_free_tier` ga emas, butun davr sotib olingan kreditga qarab; yaxlitlash/komissiya uchun bir kredit pastroqdan beriladi (hujjatda chegara shablon-o'zgaruvchi bilan yozilgan ⚠️) ([manba](https://openrouter.ai/docs/api_reference/limits)).
- Qo'shimcha kalit/hisob limitni oshirmaydi; har modelning limiti alohida — yukni modellar orasida bo'lish mumkin.
- 429 manbalari: (1) OpenRouter platforma-limiti — javobda `X-RateLimit-Limit/Remaining/Reset`; (2) provayder — `error.metadata.provider_code`, OpenRouter shu model uchun boshqa provayderlarga avtomatik o'tadi, keyin `models` zaxira-ro'yxati. Muvaffaqiyatli javobda `X-RateLimit-*` sarlavhalari yo'q.
- Stream boshlangandan keyingi 429 — SSE hodisasi, `finish_reason: "error"`.

## Kalitlarni boshqarish — Management API (`/api/v1/keys`)

**Management-kalit** ([manba](https://openrouter.ai/docs/guides/overview/auth/management-api-keys)): Settings → Management API Keys da yaratiladi; inference (completions) uchun **ishlamaydi**; hisob darajasida, barcha workspace'lar uchun; tashkilotda faqat Org Admin yaratadi. Muddati yaratishda belgilanadi va **o'zgartirilmaydi**; o'tgach `401 API key expired`.

| Metod | Yo'l | Izoh |
|---|---|---|
| `GET` | `/api/v1/keys` | `offset` (100 tadan), `include_disabled`, `include_expired`, `workspace_id` |
| `POST` | `/api/v1/keys` | Yangi kalit; xom `key` faqat shu javobda (201) |
| `GET` | `/api/v1/keys/{hash}` | Bitta kalit (`last_used_at` bilan) |
| `PATCH` | `/api/v1/keys/{hash}` | `name`, `disabled`, `limit`, `limit_reset`, `include_byok_in_limit`, `workspace_id` |
| `DELETE` | `/api/v1/keys/{hash}` | `{"deleted": true}` |
| `GET` | `/api/v1/credits` | `total_credits`, `total_usage` (balans = farq) |

`POST` maydonlari: `name` (majburiy), `limit` (USD), `limit_reset` (`daily`/`weekly`/`monthly`/`null`, UTC yarim tunda; hafta dushanba–yakshanba), `include_byok_in_limit`, `expires_at` (ISO 8601, **soniyalar bilan**; daqiqa aniqligi rad etiladi), `workspace_id` (default — Default workspace), `creator_user_id` (org kalitlari uchun; tushirib qoldirilsa — workspace-egaligidagi «system» kalit), `external: {user, api_key}` (hamkor identifikatori) ([manba](https://openrouter.ai/docs/api/api-reference/api-keys/create-a-new-api-key)). `PATCH` da `expires_at` yo'q — muddatni o'zgartirish uchun yangi kalit yarating ([manba](https://openrouter.ai/docs/api/api-reference/api-keys/update-an-api-key)); `workspace_id` o'zgarsa guardrail tanlovlari ko'chadi, preset/BYOK/broadcast/routing ko'chmaydi.

Kalit-limiti tugasa: «`403 Forbidden` + `Key limit exceeded`» ([manba](https://openrouter.ai/docs/guides/best-practices/capping-shared-agent-keys)). Lekin limits/errors sahifalari `openrouter_key_limit` ni 402 bo'limida ham sanaydi — ikkalasini ham ushlang (pastda «Ziddiyatlar»).

Xavfsizlik-sozlamalari ([manba](https://openrouter.ai/docs/guides/overview/auth/security-settings)): «No spend limit», «Never expires», «90+ kun ishlatilmagan» kalitlar ro'yxati; limiti ≥ $1 000 yoki muddati > 365 kun kalit ham «xavfli» belgilanadi; Privacy'da **maksimal kalit-umri** qo'yilsa muddatsiz yoki undan uzoq kalitlar rad etiladi (mavjudlari ham); IP allowlist — faqat Enterprise. Onboarding'da yaratilgan kalit: $100 limit, 180 kun. OpenRouter — GitHub secret-scanning hamkori, sizib chiqqan kalit haqida email yuboradi ([manba](https://openrouter.ai/docs/api_reference/authentication)).

## Workspaces

Har hisob avtomatik **Default workspace** da ([manba](https://openrouter.ai/docs/guides/features/workspaces)).

| Workspace darajasida | Hisob darajasida (barcha workspace) |
|---|---|
| API kalitlar, guardrail, BYOK, routing, preset, plugin, observability, a'zolar, budjetlar | Activity/Logs, kredit va billing (yagona), tashkilot a'zolari, Management-kalitlar, Privacy (data-policy — «ship»), Preferences |

- Workspace faqat hisob privacy-siyosatidan **qattiqroq** bo'lishi mumkin.
- Default workspace o'chirilsa: workspace'ga bog'lanmagan barcha inference-kalitlar **darhol va qaytarib bo'lmas** o'chadi; keyin `workspace_id` siz Management-chaqiruvlar 400 qaytaradi; API'da `confirm_default_workspace_deletion=true` kerak. Faol kalitli workspace o'chirilmaydi ([manba](https://openrouter.ai/docs/api/api-reference/workspaces/delete-a-workspace)).
- API: `GET/POST /api/v1/workspaces`, `GET/PATCH/DELETE /api/v1/workspaces/{id}` (id yoki slug), `.../members`, `.../members/add`, `.../members/remove` (faol kalitli yoki SCIM a'zo olib tashlanmaydi). Yaratishda `default_text_model`, `default_image_model`, `default_provider_sort`, `is_observability_io_logging_enabled`, `io_logging_sampling_rate`, `is_data_discount_logging_enabled` va b. ([manba](https://openrouter.ai/docs/api/api-reference/workspaces/create-a-workspace)).
- **Switching** — faqat Chat/Fusion UI uchun «faol workspace» tanlovi; stream paytida almashtirish javobni bekor qiladi ([manba](https://openrouter.ai/docs/guides/features/workspaces/switching)).

## Workspace budjetlari (Enterprise)

([manba](https://openrouter.ai/docs/guides/features/workspaces/workspace-budgets))
- Har workspace'da 4 tagacha: `daily`, `weekly`, `monthly`, `lifetime`; qat'iy kamayish sharti `lifetime > monthly > weekly > daily` (buzilsa 400).
- `PUT /api/v1/workspaces/{workspace_ref}/budgets/{interval}` `{"limit_usd": 1000, "include_byok_in_budgets": true}` (upsert); `GET .../budgets`, `GET/DELETE .../budgets/{interval}` (DELETE idempotent).
- `include_byok_in_budgets` butun workspace uchun; berilmasa o'zgarmaydi.
- Oshib ketsa 403 («Workspace monthly budget of $500.00 exceeded…»). Allaqachon jo'natilgan so'rovlar tugaydi — sarf limitdan biroz oshishi mumkin.

## Guardrails (qisqa)

([manba](https://openrouter.ai/docs/guides/features/guardrails))
- Sozlamalar: budjet (`limit_usd` + `reset_interval` — **ikkalasi birga**, aks holda 400), model allowlist, provayder allowlist (`ignored_providers`/`ignored_models` ham bor), ZDR (model-guruh bo'yicha), `allowed_data_regions` (Business/Enterprise), Security (prompt-injection), Sensitive Info, custom regex filtrlar ([API](https://openrouter.ai/docs/api/api-reference/guardrails/create-a-guardrail)).
- **Tayinlanmaguncha hech narsa qilmaydi.** Butun workspace'ga — «workspace default guardrail» (nomi `Workspace <id> Default`, `PATCH /api/v1/guardrails/{id}`).
- Tayinlash: a'zoga yoki kalitga (har biriga bittadan); birlashish: allowlist — kesishma, ZDR — OR, region — kesishma, sensitive-info — birlashma (block > redact), budjetlar — mustaqil. Kalit-budjeti bilan birga «pastrog'i yutadi».
- Budjet **har a'zo/kalitga alohida** hisoblanadi (umumiy hovuz emas); sarf kalit **yaratuvchisiga** yoziladi, chaqiruvchiga emas.
- Kontent-filtr amallari: `redact`, `block`, `flag` (flag — faqat qayd). Regex: JS, lookahead/lookbehind/backreference va ReDoS-xavfli naqsh yo'q; naqsh ≤ 100 000 belgi.
- Sensitive Info preset slug'lari: `email`, `phone`, `ssn`, `credit-card`, `ip-address`, `secrets`, `person-name` (beta, NLP/Presidio), `address` (beta); faqat **kirish** tomonda; NLP vaqt tugasa so'rov o'tadi ([manba](https://openrouter.ai/docs/guides/features/guardrails/sensitive-info)). `secrets` ~35 format, jumladan `sk-or-v1-` + 64 hex → `[SECRET:openrouter-api-key]` ([manba](https://openrouter.ai/docs/guides/features/guardrails/secret-formats)).
- Prompt-injection: bepul, OWASP asosidagi regex; `redact` → `[PROMPT_INJECTION]`; qamrov `user_only` / `all_messages`; allowlist — Settings → Privacy, ≤ 200 faol naqsh × 1 000 belgi, aniq substring ([manba](https://openrouter.ai/docs/guides/features/guardrails/prompt-injection), [allowlist](https://openrouter.ai/docs/guides/features/guardrails/prompt-injection/allowlist)).
- API: `/api/v1/guardrails` (CRUD), `.../{id}/assignments/keys|members` (+ `/remove`), `/api/v1/guardrails/assignments/keys|members` — hammasi Management-kalit bilan.

## Xarajat-nazorati: tavsiyalar

([spend-controls](https://openrouter.ai/docs/guides/best-practices/spend-controls), [shared keys](https://openrouter.ai/docs/guides/best-practices/capping-shared-agent-keys))
- Workspace budjeti = «hammasi yonmoqda» umumiy to'xtatgich; default guardrail = bitta a'zo/kalit uchun maksimal limit + model/provayder/ZDR/region siyosati; qo'shimcha guardrail'lar — pastroq tier'lar.
- Yaratuvchisiz «workspace-owned» (agent/CI) kalitga a'zo-guardrail **tegmaydi** → kalitning o'z `limit` + `limit_reset` (+ BYOK bo'lsa `include_byok_in_limit: true`) va workspace budjeti bilan cheklang.
- Guardrail limitini oshirish hisoblagichni nolga tushirmaydi; qo'lda reset yo'q — faqat oyna almashuvi.

## External Users API

Management-kalit bilan; tashkilot ostida hamkor bergan **tracking-ID** ni ro'yxatga oladi — login, siyosat yoki kalit **yaratmaydi**; holat (`is_active`) inference'ni **bloklamaydi** ([manba](https://openrouter.ai/docs/api/api-reference/external-users/register-an-external-user)).

| Metod | Yo'l | Izoh |
|---|---|---|
| `POST` | `/api/v1/external-users` | `{"user": "..."}`, 1–512 belgi, o'zgarmas; dublikat → 409 |
| `GET` | `/api/v1/external-users` | `offset`, `limit` (≤ 100), nofaollar default chiqmaydi |
| `GET` | `/api/v1/external-users/{user}` | URL-encode |
| `PATCH` | `/api/v1/external-users/{user}` | faqat `is_active` |
| `DELETE` | `/api/v1/external-users/{user}` | soft-deactivate, ID saqlanadi |

Shu ID inference so'rovidagi `user` yoki kalitdagi `external.user` sifatida beriladi.

## Tashkilot sozlamalari

`GET/PATCH /api/v1/organization/settings` (faqat tashkilotdagi Management-kalit; shaxsiy hisobda 404) — hozircha bitta maydon: `is_filtered_model_catalog_enabled` (yoqilsa `GET /api/v1/models` kalit bilan chaqirilganda faqat shu kalit ishlata oladigan modellar, ya'ni `/api/v1/models/user` katalogi). `GET /api/v1/organization/members` — a'zolar ro'yxati ([manba](https://openrouter.ai/docs/guides/overview/auth/management-api-keys)). `/api/v1/models/user` — provayder-afzalliklari, privacy va guardrail bo'yicha filtrlangan katalog; hududiy domen orqali chaqirilsa shu hududga mos modellar ([manba](https://openrouter.ai/docs/api/api-reference/models/list-models-filtered-by-user-provider-preferences-privacy-settings-and-guardrails)).

## Bildirishnomalar

([manba](https://openrouter.ai/docs/guides/features/notifications))

| Alert | Tarif | Trigger | Yetkazish |
|---|---|---|---|
| Low balance | Hammasi | balans < summa (default **$100**) | faqat email, bitta manzil |
| Model deprecation / price drop | Hammasi | avtomatik (oxirgi ishlatilgan modellar) | email (+ Slack/webhook Business+) |
| Workspace budget limit | Business/Enterprise | budjetning % (default 80 % va 100 %) | email, Slack, webhook |
| API key spend limit | Business/Enterprise | kalit-limitining % (kalit sahifasida sozlanadi) | faqat email |
| New model available | Business/Enterprise | avtomatik | email, Slack, webhook |

## UzExam eslatmasi

Bizda: `openrouter.py` `key_status()` → `GET /api/v1/key` dan faqat `limit`, `limit_remaining`, `usage`, `is_free_tier`; jk-panel «OpenRouter balans» (`apps/slides/admin.py`) `limit_remaining` ni «$X qoldi» deb, `null` bo'lsa «∞» ko'rsatadi.

- ⚠️ **Xato tushuncha xavfi:** `limit_remaining` — hisob balansi EMAS, kalit-limitining qoldig'i. Kalitga limit qo'yilmagan bo'lsa panel «∞» ko'rsatadi, holbuki hisob balansi tugashi mumkin (402). Haqiqiy balans faqat `GET /api/v1/credits` (Management-kalit) da — Management-kalitni prod serverga qo'ymaslik ma'qul (u kalit yaratish/o'chirish huquqiga ega).
- **Tavsiya — «UzExam Slide Studio» kalitiga** (OpenRouter dashboard → Keys yoki `PATCH /api/v1/keys/{hash}`): `limit` (masalan oylik kutilgan sarf × 2) va `limit_reset: "monthly"` (yoki `weekly`). Shunda `limit_remaining` mazmunli bo'ladi va sizib chiqqan kalit zarari chegaralanadi. BYOK yo'q — `include_byok_in_limit` ahamiyatsiz. Muddat qo'shish uchun yangi kalit kerak (`expires_at` PATCH qilinmaydi); muddatli kalitga o'tilsa rotatsiya eslatmasi kerak (`401 API key expired`).
- **Monitoring (`/key`):** `limit_remaining`, `usage_daily`/`usage_monthly` (AIUsageLog yig'indisi bilan solishtirish — bizda `usage.cost` × 1.055 yoziladi, `/key` esa komissiyasiz kredit), `effective_budget`, `expires_at`, `is_free_tier`. Hozirgi faollik: 63 generatsiya, $0.393 (2026-10-21 19:59 → 10-22 08:07).
- **402 ishlovi:** klient har 402 ni «balans yetarli emas», `retryable=False` deb oladi. Lekin `limit_source = openrouter_in_flight_budget` — vaqtinchalik (`Retry-After` bilan), va u aynan **yangi, kam balansli** hisoblarga qo'llanadi (bizning hisob 10-21 da ish boshlagan). Tavsiya: `error.metadata.limit_source` ni o'qib, in-flight holatda `Retry-After` dan keyin bir marta qayta urinish; `openrouter_key_limit` / `openrouter_credits` — qayta urinmaslik (hozirgidek), jk-panel'ga aniq sabab. `max_tokens=12000` in-flight taxminga kiradi — kam balansda parallel so'rovlar shu bilan bloklanishi mumkin.
- **403:** `_status_retryable(403)` = False — to'g'ri; lekin xabar «OpenRouter HTTP 403» bo'lib qoladi. Kalit-limiti/budjet (`limit_source`) va kontent-filtr/`refusal` farqlansa, egasi tezroq tushunadi.
- **Low balance alert** default $100 — bizning sarf darajasida (kuniga < $1) foydasiz yoki doim yonadi; ~$5–10 ga tushiring. «API key spend limit» alerti — Business tarifida; bizda bo'lmasa `/key` ni cron bilan tekshirish kerak.
- **Rate limit:** pullik modellarda OpenRouter-cheklov yo'q; lab'dagi `gemini-2.5-flash-lite` 429'lari provayderniki (u faqat Google AI Studio'da — boshqa provayderga failover yo'q), shuning uchun `models=[...]` zaxira-modeli to'g'ri yechim.
- Komissiya: bizda `openrouter_fee_x100=550` (5,5 %); 10-29 da [pricing.md](https://openrouter.ai/pricing.md) 5,5 % ni ochiq tasdiqlaydi. Karta-xaridda qat'iy minimal summa bormi — hamon Credits sahifasidagi chekdan tekshirish kerak ⚠️.

## Ziddiyatlar / tekshirilmagan
- Budjet tartibi: limits sahifasi «guardrail → workspace → kalit», spend-controls esa «avval workspace, keyin guardrail» deydi. Amalda farqi faqat qaysi 403 xabari kelishida.
- Kalit-limiti tugaganda status: capping-shared-agent-keys/errors (403 budjet bo'limi) — **403** `Key limit exceeded`; limits «Handling 402» va errors «402: account or API key has insufficient credits» — **402** `openrouter_key_limit`. Ikkalasini ham non-retry deb ushlang.
- `is_free_tier`: limits sahifasida «avval kredit to'laganmi», OpenAPI'da «free tier API key» — ma'nosi bir xil emasdek ⚠️.
- Free-model kunlik chegarasi va xarid komissiyasi hujjatda to'ldirilmagan shablon (`{FREE_MODEL_CREDITS_THRESHOLD - 1}`, `{getTotalFeeString(...)}`) ⚠️.
- Hisobimiz tarifi (Free/Business), Low balance alert holati va kalitda limit bor-yo'qligi — ⚠️ tekshirilmagan (dashboard'da ko'rish kerak).

## Sources
- https://openrouter.ai/docs/api_reference/limits (10-22, 10-29 qayta o'qildi)
- https://openrouter.ai/docs/api_reference/errors-and-debugging
- https://openrouter.ai/docs/api_reference/authentication
- https://openrouter.ai/docs/changelog (10-09 → 10-22 yozuvlari)
- https://openrouter.ai/pricing.md (2026-10-29)
- https://openrouter.ai/docs/api/api-reference/api-keys/get-current-api-key
- https://openrouter.ai/docs/api/api-reference/api-keys/list-api-keys
- https://openrouter.ai/docs/api/api-reference/api-keys/create-a-new-api-key
- https://openrouter.ai/docs/api/api-reference/api-keys/get-a-single-api-key
- https://openrouter.ai/docs/api/api-reference/api-keys/update-an-api-key
- https://openrouter.ai/docs/api/api-reference/api-keys/delete-an-api-key
- https://openrouter.ai/docs/api/api-reference/credits/get-remaining-credits
- https://openrouter.ai/docs/guides/overview/auth/management-api-keys
- https://openrouter.ai/docs/guides/overview/auth/security-settings
- https://openrouter.ai/docs/guides/features/workspaces
- https://openrouter.ai/docs/guides/features/workspaces/workspace-budgets
- https://openrouter.ai/docs/guides/features/workspaces/switching
- https://openrouter.ai/docs/api/api-reference/workspaces/list-workspaces
- https://openrouter.ai/docs/api/api-reference/workspaces/create-a-workspace
- https://openrouter.ai/docs/api/api-reference/workspaces/get-a-workspace
- https://openrouter.ai/docs/api/api-reference/workspaces/update-a-workspace
- https://openrouter.ai/docs/api/api-reference/workspaces/delete-a-workspace
- https://openrouter.ai/docs/api/api-reference/workspaces/list-workspace-members
- https://openrouter.ai/docs/api/api-reference/workspaces/bulk-add-members-to-a-workspace
- https://openrouter.ai/docs/api/api-reference/workspaces/bulk-remove-members-from-a-workspace
- https://openrouter.ai/docs/api/api-reference/workspaces/list-workspace-budgets
- https://openrouter.ai/docs/api/api-reference/workspaces/get-a-workspace-budget
- https://openrouter.ai/docs/api/api-reference/workspaces/create-or-update-a-workspace-budget
- https://openrouter.ai/docs/api/api-reference/workspaces/delete-a-workspace-budget
- https://openrouter.ai/docs/guides/features/guardrails
- https://openrouter.ai/docs/guides/features/guardrails/sensitive-info
- https://openrouter.ai/docs/guides/features/guardrails/secret-formats
- https://openrouter.ai/docs/guides/features/guardrails/prompt-injection
- https://openrouter.ai/docs/guides/features/guardrails/prompt-injection/allowlist
- https://openrouter.ai/docs/api/api-reference/guardrails/list-guardrails
- https://openrouter.ai/docs/api/api-reference/guardrails/create-a-guardrail
- https://openrouter.ai/docs/api/api-reference/guardrails/get-a-guardrail
- https://openrouter.ai/docs/api/api-reference/guardrails/update-a-guardrail
- https://openrouter.ai/docs/api/api-reference/guardrails/delete-a-guardrail
- https://openrouter.ai/docs/api/api-reference/guardrails/list-key-assignments-for-a-guardrail
- https://openrouter.ai/docs/api/api-reference/guardrails/bulk-assign-keys-to-a-guardrail
- https://openrouter.ai/docs/api/api-reference/guardrails/bulk-unassign-keys-from-a-guardrail
- https://openrouter.ai/docs/api/api-reference/guardrails/list-member-assignments-for-a-guardrail
- https://openrouter.ai/docs/api/api-reference/guardrails/bulk-assign-members-to-a-guardrail
- https://openrouter.ai/docs/api/api-reference/guardrails/bulk-unassign-members-from-a-guardrail
- https://openrouter.ai/docs/api/api-reference/guardrails/list-all-key-assignments
- https://openrouter.ai/docs/api/api-reference/guardrails/list-all-member-assignments
- https://openrouter.ai/docs/guides/best-practices/spend-controls
- https://openrouter.ai/docs/guides/best-practices/capping-shared-agent-keys
- https://openrouter.ai/docs/api/api-reference/external-users/register-an-external-user
- https://openrouter.ai/docs/api/api-reference/external-users/list-registered-external-users
- https://openrouter.ai/docs/api/api-reference/external-users/get-a-registered-external-user
- https://openrouter.ai/docs/api/api-reference/external-users/update-a-registered-external-user
- https://openrouter.ai/docs/api/api-reference/external-users/deactivate-a-registered-external-user
- https://openrouter.ai/docs/api/api-reference/organization/list-organization-members
- https://openrouter.ai/docs/api/api-reference/organization/get-organization-settings
- https://openrouter.ai/docs/api/api-reference/organization/update-organization-settings
- https://openrouter.ai/docs/api/api-reference/models/list-models-filtered-by-user-provider-preferences-privacy-settings-and-guardrails
- https://openrouter.ai/docs/guides/features/notifications
- https://openrouter.ai/docs/faq
- https://openrouter.ai/docs/api_reference/limits.md (2026-11-17)
- https://openrouter.ai/blog/announcements/guardrail-policies/ (2026-10-30), https://openrouter.ai/blog/announcements/scoped-management-keys/ (2026-11-16)
- https://openrouter.ai/docs/client-sdks/python/sdks/guardrailpolicies/README.md (2026-11-17)

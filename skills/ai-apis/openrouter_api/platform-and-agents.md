# OpenRouter — platforma va agentlar (presets, classifiers, broadcast, Ori, Interns, Vault, Decisions)

> **2026-11-17:** pastdagi «2026-11-17: yangi API va router'lar» (Extractions API, Auto/Auto Code, HF, migratsiya cookbook'lari).
> Holat: 2026-10-22, 10-29 da uch qatorlik delta qo'shildi (Interns API olib tashlandi, Ori Cursor, Agent SDK). UzExam bularning **hech birini
> ishlatmaydi** — bu «uzun dum» uchun qisqa ma'lumotnoma. Katta OpenAPI-dump'lar (presets, observability) grep bilan qisman o'qilgan.

## Presets

Nomlangan konfiguratsiya (model yoki fallback-modellar, `provider` routing, system prompt, `temperature`/`top_p`…, `tools`
— server-tool'lar ham), dashboard yoki API orqali boshqariladi ([manba](https://openrouter.ai/docs/guides/features/presets)).

| Murojaat usuli | Misol |
|---|---|
| Model sifatida | `"model": "@preset/email-copywriter"` |
| `preset` maydoni | `"preset": "@preset/email-copywriter"` (prefikssiz slug **e'tiborsiz** qoldiriladi) |
| Birlashgan | `"model": "openai/gpt-4@preset/email-copywriter"` |

- So'rovdagi maydonlar preset'nikidan ustun (shallow merge). `tools` birlashtiriladi: advisor/subagent — `type`+`parameters.name`,
  function — nom, boshqa server-tool — `type` bo'yicha; so'rovdagisi ustun.
- API orqali har doim **oxirgi versiya** ishlatiladi; tarix UI'da (rollback uchun). Tashkilot preset'lari hamma a'zoga ochiq.
- API: `GET /presets`, `GET /presets/{slug}`, `GET /presets/{slug}/versions`, `GET /presets/{slug}/versions/{version}`;
  yaratish/yangi versiya — inference tanasini `POST /presets/{slug}/chat/completions` | `/messages` | `/responses` ga yuborish
  (faqat konfiguratsiya maydonlari saqlanadi; `messages`/`input`/`stream` jim tashlanadi; system prompt `system`/`instructions`/
  system-xabardan olinadi). ⚠️ O'chirish endpointi hujjatda yo'q.

## Custom classifiers

Workspace generatsiyalarini asinxron teglash (javobga kechikish qo'shmaydi) ([manba](https://openrouter.ai/docs/guides/features/classifiers)):
- Tayyor preset'lar: Department, Audience, Engineering work, Agent complexity, Capitalizable software expense; yoki o'zingiz —
  classifier'da **≤ 8 o'lcham**; sampling rate tanlanadi. Faqat workspace/org admin yaratadi; har workspace'da alohida.
- Prompt bitta transkriptga aylantiriladi (tool'lar faqat nomi, har navbat ≤ 5 000 belgi); yiqilsa teg yozilmaydi.
- Narx: classifier tokenlari oddiy generatsiya kabi, sozlagan **admin foydalanuvchiga** hisoblanadi (API-kalitga emas).
- O'qish: `POST /api/v1/analytics/query` (management key) — `classifier_dimensions` (`dimension_names` ≤ 2) va
  `classifier_filters` (`eq`/`neq`/`in`/`not_in`). Classifier ID URL'dagi `clf::<id>::<dim>` dan olinadi.

## Broadcast / observability

Settings > Observability: trace'larni tashqi platformaga **asinxron** yuboradi (kechikish yo'q) ([manba](https://openrouter.ai/docs/guides/features/broadcast)).
- Trace: kirish/chiqish (multimodal olib tashlanadi), tokenlar (kesh/reasoning bilan), narx, vaqt, model/provayder, tool'lar.
  Boyitish: `user` (≤ 128), `session_id` (≤ 256 yoki `x-session-id`).
- Har destination uchun: API-kalit include/exclude (exclude ustun), **sampling rate** (`session_id` bo'yicha deterministik),
  **Privacy Mode** (prompt/completion olib tashlanadi, metrikalar qoladi). OTel-asosli destination'larda bitta atribut
  ≤ 10 000 000 belgi, oshsa `openrouter_truncated` marker bilan qisqartiriladi.
- API (management key): `GET/POST /observability/destinations`, `GET/PATCH/DELETE /observability/destinations/{id}`
  (soft delete; har turdan ≤ 5 ta; `workspace_id`). Opt-in maydonlar: `broadcast_generation_cost`, `_identity`,
  `_request_context`, `_cost_allocation` (beta), `regions` (default `['global']`; `eu` → `europe`), `sampling_rate`, `privacy_mode`,
  `api_key_hashes` ([manba](https://openrouter.ai/docs/api/api-reference/observability/create-an-observability-destination)).

| Destination | Nima / qanday | Sozlama |
|---|---|---|
| Arize AX, Grafana Cloud, New Relic, Elastic, Sentry, OTel Collector | OTLP (HTTP/JSON) trace, GenAI atributlari | kalit + endpoint (Sentry: OTLP endpoint + DSN; NR: license key + region) |
| Langfuse, LangSmith, W&B Weave, Comet Opik, Braintrust | LLM-tracing platformalari | API kalit (+ project / public key) |
| Datadog | LLM Observability | API key, `ml_app`, URL (default US1) |
| PostHog, Raindrop (beta) | mahsulot/AI analitikasi | project/write key |
| Ramp | AI-xarajat (moliya) | API key |
| ClickHouse, Snowflake, Google BigQuery (beta) | jadvalga satr (BigQuery: 1 trace = 1 satr) | ulanish ma'lumotlari + jadval |
| S3 / S3-compatible, Hugging Face Buckets | har trace — JSON fayl | bucket, kalitlar, path-shablon |
| Webhook | istalgan HTTP endpointga OTLP JSON | URL, metod, sarlavhalar |

⚠️ API `type` enum'ida 17 ta barqaror tur bor; BigQuery, Elastic, Hugging Face, Raindrop unda yo'q (faqat dashboard).

## Ori (CLI oilasi)

`ori` — OpenRouter login (OAuth PKCE, kalit kerak emas) bilan ishlaydigan CLI ([manba](https://openrouter.ai/docs/guides/ori/overview)).
O'rnatish: `curl -fsSL https://openrouter.ai/labs/ori/install.sh | bash`, keyin `ori login`.

| Vosita | Nima | Holat |
|---|---|---|
| Harness | mavjud agent-CLI'ni OpenRouter'da ishga tushiradi: `ori claude`, `ori codex`, `ori opencode`, `ori hermes`, `ori dsh` (DeepSeek Harness'ni sozlaydi) … | Available |
| Code | o'z terminal coding-agenti | Available |
| Eval | `*.eval.ts` (`bun test` uslubi) — agentni o'z promptlaringizda modellar bo'yicha solishtiradi; CI'da `OPENROUTER_API_KEY` | Available |
| Intern / Desktop | Slack-agentlar / Mac menyu-bar | Waitlist |

Fayllar: loyihada `.ori/` (`.gitignore` ga qo'shing), global `~/.ori/` ([manba](https://openrouter.ai/docs/guides/ori/files)). Narx — oddiy billing'da.

**10-29:** yangi sahifa [Ori Cursor](https://openrouter.ai/docs/guides/ori/cursor) — `ori harness setup cursor` (Ori 0.16.0+) Cursor IDE'ning OpenAI-kalit
sozlamasini OpenRouter'ga yo'naltiradi, `ori harness reset cursor` qaytaradi. Faqat saqlangan API-kalit (OIDC emas); so'rovlar Cursor serverlari orqali
o'tadi; `ori logout` kalitni Cursor'dan o'chirmaydi. Agent SDK sahifalari (`agent-sdk/*`) ham o'zgargan — UzExam ishlatmagani uchun o'qilmadi.

## Interns API

> **2026-10-23: Interns API OpenAPI'dan olib tashlandi** (changelog: barcha `/interns*` endpointlari, `Intern*` sxemalari va `Interns` tegi —
> «Action required»). 10-29 da `api-reference/interns/*` (15 sahifa) va `guides/ori/intern-chat` → 404. Vault'dagi intern-sirlari endpointlari
> (`/vault/interns/…`) hamon hujjatda. Pastdagi jadval — 10-22 holati, tarix uchun.

Faqat «interns programme» a'zolari uchun: tashqarida `/api/v1/interns/*` → **404**, provisioning-kalit → 401; regional
hostlar (`eu.openrouter.ai`) rad etiladi ([manba](https://openrouter.ai/docs/guides/ori/intern-chat)).

| Endpoint | Vazifa |
|---|---|
| `GET/POST /interns` | ro'yxat (`starting_after`) / yaratish (`Idempotency-Key`, `provision`, `workspace_id`, `vault_id`) |
| `GET/PATCH/DELETE /interns/{id}` | holat / nom-tavsif-instructions-**model** (keyingi provision'da kuchga kiradi) / teardown (`acknowledge_workspace_loss`) |
| `POST /interns/{id}/provision`, `/suspend` | ishga tushirish / to'xtatish (body yo'q) |
| `POST /interns/{id}/chat/completions` | OpenAI-uslub SSE; **`stream: true` majburiy**; `model` e'tiborsiz; `approval_mode`: `self-drive` (default) / `manual` |
| `POST /interns/{id}/invoke` | 202 + `session_id`, natijani kutmaydi |
| `GET /interns/{id}/connections`, `/icon`, `/daemon`, `POST …/daemon/sign` | ulanishlar, ikonka, `ori tui --host` daemon-tokeni (eski `daemon-access` — deprecated alias) |

To'xtagan run javobni 5 daqiqa kutadi; xatoda `error.metadata.retryable` ga qarab qayta urining.

## Vault API

Intern'lar uchinchi tomon API'lariga yuboradigan sirlar; har sir **aniq hostname** ro'yxatiga bog'lanadi (1–100 host,
wildcard/port/sxema yo'q), javobda faqat metadata ([manba](https://openrouter.ai/docs/guides/ori/vault)).
- Workspace: `GET /vault/secrets`, `PUT/DELETE /vault/secrets/{name}`. Intern: `GET /vault/interns/{id}/secrets`,
  `PUT/DELETE …/secrets/{name}`, `POST …/secrets/copy`, `GET …/effective-secrets`, `GET …/connections`.
- Scope API-kalitning faol workspace'i bilan tanlanadi; faqat global hostname (regional → 403); programme'dan tashqarida 404;
  yozuvlar akkaunt bo'yicha yoqiladi, aks holda **503 «Vault writes are not enabled»**.

## SystemOne / Jev / Decisions API

- **Jev** (TypeSafe) — «System One» qaror-modeli: matn emas, **tiplangan javob + ehtimollar**. Primitivlar: Choice (variant),
  Noul (ha-ehtimoli), Score (tartibli shkala), Box (rasmda joy, faqat jev-1.14). Model `typesafe/jev-1.14`
  (`~typesafe/jev-latest`; 1.13 ham bor), kontekst 262 144; **chiqish tokenlari bepul**, faqat kirish to'lanadi; javobda
  `usage.cost` ([manba](https://openrouter.ai/docs/guides/community/jev)).
- Ikki yuza: `POST https://openrouter.ai/api/alpha/decisions` (tana: `model`, `state`, `questions`; ixtiyoriy `provider`,
  `session_id`, `trace`, `user`) va `POST /api/v1/systemone` (TypeSafe SDK'ga base URL almashtirib; `jev-latest` kabi yalang
  ID'lar `typesafe/` ga moslanadi) ([manba](https://openrouter.ai/docs/guides/community/typesafe-sdk)).
- 2026-10-16 holatiga 13 ishlab chiqaruvchidan 22 ta decision-model (OpenAI, Microsoft, Perplexity, Cloudflare, Liquid…),
  hammasi shu Decisions API'da; filtr `/api/v1/models?output_modalities=decisions` (+ `input_modalities=image|audio|video`)
  ([manba](https://openrouter.ai/docs/guides/community/multimodal-decisions)). Ehtimollar modellar orasida farq qiladi —
  chegarani har model uchun qayta tanlang.

SCIM, workspaces, guardrails — boshqa fayllarda.

## 2026-11-17: yangi API va router'lar

**Extractions API (alpha, 10-30 API / 11-10 blog)** — `POST /api/alpha/extractions`. Hujjatdan (matn `state`, rasm/PDF `assets`) nomlangan tipli maydonlarni
ajratadi. 9 tur: text, number, date, time, datetime, list, duration, estimate, forecast. Javobda qiymat, ishonch (`confidence`), ba'zi modellarda
`span` va `p_null`. Modellar (narx 11-06 katalogidan, chiqish bepul):

| Model | O'qiydi | Maydon turlari | Kirish $/M |
|---|---|---|---|
| `cloudflare/clairic` | matn + ≤4 PNG/JPEG rasm | hammasi | 0.10 |
| `scaledown/extract` | matn yoki bitta PDF/rasm | text, list | 0.04 |
| `inception/mercury-decide` | faqat matn | text, list | 0.02 |

Alpha — shakl o'zgarishi mumkin; noma'lum kalit 400 (10-30). SDK'larda `extractions` bo'limi — shu endpointning wrapper'i. **UzExam:** DTM varaqasi
(OMR doiralar) yoki slayd-OCR uchun to'g'ridan-to'g'ri mos emas — bu maydon-ajratish, to'liq matn transkripsiyasi emas. Sinab ko'rish mumkin bo'lgan joy —
tuzilgan maydonli hujjatlar (kvitansiya, ariza). Sinalmagan ⚠️.

**Yangi Auto / Auto Code router'lar (11-06)** — `openrouter/auto`, `openrouter/auto-code`. 11 omil + jonli narx, provayder-sog'ligi, kesh-holati;
guardrail/ZDR/BYOK cheklovlariga bo'ysunadi. Auto narxi oldingi avlodga nisbatan yuqoriroq — eski arzonlik kerak bo'lsa `cost_tier: "low"`. UzExam ishlatmaydi.

**Hugging Face (11-16)** — HF Inference Providers chat-modellari OpenRouter routing'i orqali ishlaydi; OpenRouter trace'larni HF Storage Bucket'ga yubora oladi.

**Cookbook:** `model-migrations/fable-5-1` (Messages API: forced tool use 400, `clear_at` efemer system-xabarlar, turn bo'yicha effort, prefix-locked thinking),
`model-migrations/gpt-6` (astra/sol/luna + `-pro`; async tool calling faqat Responses'da, `configuration_update` bilan effort o'zgartirish, breaking yo'q),
`claude-5-5` (Haiku 5.5: effort'li birinchi Haiku, thinking default `medium`, `budget_tokens` → 400, o'chirsa bo'ladi; >100K prompt qimmat) — 11-17 da qayta o'qildi.

## UzExam eslatmasi

- Presets: UzExam model/provayderni jk-panel registridan boshqaradi — preset ikkinchi «haqiqat manbai» bo'lib qoladi; tavsiya
  etilmaydi.
- Broadcast: `AIUsageLog` + `meter_call` allaqachon bor; tashqi trace kerak bo'lsa Privacy Mode bilan (prompt'da foydalanuvchi
  matni bor).
- Jev/Decisions: shikoyat-triaji yoki klassifikatsiya uchun arzon nomzod (chiqish bepul), lekin **alpha** yo'l va ⚠️ sinalmagan;
  har chaqiruv baribir `meter_call` orqali.

## Sources
- https://openrouter.ai/docs/guides/features/presets
- https://openrouter.ai/docs/api/api-reference/presets/list-presets
- https://openrouter.ai/docs/api/api-reference/presets/create-a-preset-from-a-chat-completions-request-body
- https://openrouter.ai/docs/guides/features/classifiers
- https://openrouter.ai/docs/guides/features/broadcast
- https://openrouter.ai/docs/guides/features/broadcast/webhook
- https://openrouter.ai/docs/guides/features/broadcast/bigquery
- https://openrouter.ai/docs/guides/features/broadcast/datadog
- https://openrouter.ai/docs/guides/features/broadcast/otel-collector
- https://openrouter.ai/docs/api/api-reference/observability/create-an-observability-destination
- https://openrouter.ai/docs/api/api-reference/observability/list-observability-destinations
- https://openrouter.ai/docs/guides/ori/overview
- https://openrouter.ai/docs/guides/ori/harness
- https://openrouter.ai/docs/guides/ori/eval
- https://openrouter.ai/docs/guides/ori/files
- https://openrouter.ai/docs/guides/ori/intern-chat (10-29: 404)
- https://openrouter.ai/docs/guides/ori/vault
- https://openrouter.ai/docs/guides/ori/cursor (2026-10-29)
- https://openrouter.ai/docs/api/api-reference/interns/create-an-intern (10-29: 404)
- https://openrouter.ai/docs/api/api-reference/interns/stream-a-chat-completion-with-an-intern (10-29: 404)
- https://openrouter.ai/docs/changelog (10-23: Interns olib tashlandi)
- https://openrouter.ai/docs/api/api-reference/vault/store-a-workspace-secret
- https://openrouter.ai/docs/guides/community/jev
- https://openrouter.ai/docs/guides/community/jev-tutorial
- https://openrouter.ai/docs/guides/community/multimodal-decisions
- https://openrouter.ai/docs/guides/community/typesafe-sdk
- https://openrouter.ai/docs/api/api-reference/alphadecisions/submit-a-decisions-request
- https://openrouter.ai/docs/api/api-reference/systemone/submit-a-system-one-request
- https://openrouter.ai/blog/announcements/extractions-api/ (2026-11-10), https://openrouter.ai/docs/client-sdks/python/sdks/extractions/README.md
- https://openrouter.ai/blog/announcements/auto-and-auto-code-routers/ (2026-11-06)
- https://openrouter.ai/blog/announcements/hugging-face-inference-providers/ (2026-11-16)
- https://openrouter.ai/docs/cookbook/evaluate-and-optimize/model-migrations/fable-5-1.md, …/gpt-6.md, …/claude-5-5.md (2026-11-17)

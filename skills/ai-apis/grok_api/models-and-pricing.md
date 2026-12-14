# Grok — modellar, narxlar, eskirish (holat: 2026-11-17)

> **11-17 tekshiruvi:** matn modellari, narxlar, long-context, Batch −20 % ro'yxati, Priority 2×, US endpoint 1.1×, Grok 4.7 Fast — 10-29 dagidek (pricing va models sahifalarida bitta farq: `grok-imagine-image-quality` qatori olib tashlangan). `models/grok-4.7`, `grok-4-7`, `batch-api` sahifalarining `.md` matni 10-29 bilan bayt-aniq bir xil. Yangi matn modeli (grok-4.8 / grok-5) **yo'q**; grok-4.7 uchun deprecation/retire sanasi yo'q.

Provayder hujjatlarda **SpaceXSI (xAI)** deb ataladi; API `https://api.x.ai/v1`, konsol `console.x.ai`.

## Matn modellari (global endpoint, USD / 1M token)

| Model | Kontekst | Input | Cached input | Output | ≥200k prompt: input / cached / output | Reasoning effort (default) | Batch (−20%) | RPS/TPM (Tier 0) |
|---|---|---|---|---|---|---|---|---|
| `grok-4.7` | 500k | 2.00 | 0.50 | 6.00 | 4.00 / 1.00 / 12.00 | low/medium/**high**/xhigh — o'chirib bo'lmaydi | **ha** (10-29 hujjatda; ⚠️ pastda «Batch holati») | 150 / 50M |
| `grok-4.6` | 500k | 2.00 | 0.50 | 6.00 | 4.00 / 1.00 / 12.00 | low/medium/**high**/xhigh | ha (10-29) | 150 / 50M |
| `grok-4.5` (alias `grok-4.5-latest`, `grok-build-latest`) | 500k | 2.00 | 0.30 | 6.00 | 4.00 / 0.60 / 12.00 | low/medium/**high** (xhigh — ziddiyat, `reasoning.md`) | ha (10-29) | 150 / 50M |
| `grok-4.3` (`grok-4.3-latest`) | 1M | 1.25 | 0.20 | 2.50 | 2.50 / 0.40 / 5.00 | **none**/**low**(default)/medium/high/xhigh | ha | 37 / 10M |
| `grok-4.20-0309-reasoning` (alias `grok-4.20`, `grok-4.20-reasoning`, …) | 1M | 1.25 | 0.20 | 2.50 | 2.50 / 0.40 / 5.00 | reasoning | ha | 37 / 10M |
| `grok-4.20-0309-non-reasoning` | 1M | 1.25 | 0.20 | 2.50 | 2.50 / 0.40 / 5.00 | yo'q (reasoning-siz) | ha | 37 / 10M |
| `grok-4.20-multi-agent-0309` | 1M | 1.25 | 0.20 | 2.50 | 2.50 / 0.40 / 5.00 | effort = agentlar soni (4 yoki 16) | ha | 9 / 2.5M |
| `grok-build-0.1` (alias `grok-code-fast-1`, `grok-code-fast`, `grok-code-fast-1-0825`) | 256k | 1.00 | 0.20 | 2.00 | 2.00 / 0.40 / 4.00 | — | **yo'q** (qabul qilmaydi) | 37 / 10M |

- **Long-context qoidasi:** prompt **≥ 200k token** bo'lsa, so'rovdagi **BARCHA** tokenlar (input, cached, output) yuqori ustundagi narxda (2×): grok-4.7 → $4 / $1 / $12. Chegara cached tokenlarni ham hisoblaydi.
- **10-29 tuzatish:** bu qoida faqat grok-4.7/4.6 da emas — narx jadvalida **har bir matn modeli** ikki qatorli. Masalan 1M kontekstli `grok-4.3` ham ≥200k da $2.50 / $0.40 / $5.00. `grok-4.3` model sahifasi 10-18 dan beri o'zgarmagan, ya'ni qoida avval ham shunday bo'lgan — 10-18 KB'da faqat tushib qolgan edi.
- Reasoning tokenlari **output narxida** to'lanadi.
- `grok-4.7` knowledge cutoff: **May 2026**; kirish: matn + rasm, chiqish: faqat matn; "no text output limit" (lekin `max_output_tokens` default 128 000).
- `grok-4.7` model sahifasida alias ko'rsatilmagan (`-latest` yo'q). Umumiy alias qoidasi: `<name>` = oxirgi stable, `<name>-latest` = oxirgi, `<name>-<date>` = muzlatilgan.
- Regionlar (model sahifasi): grok-4.7/4.6 — us-east-1, us-west-2, us-central-1; grok-4.3 — us-east-1, eu-west-1, us-west-2; qolganlari us-east-1, us-west-2.
- `logprobs` / `top_logprobs` — grok-4.20 va yangilarida jim e'tiborsiz qoldiriladi.
- **Grok 4.7 Fast** — xuddi shu model tezroq infra'da, 2× (long-context 1.5×) narx: <200k $4 / $1 / $12, >200k $6 / $1.50 / $18; **faqat Cursor va Grok Build** (Grok Build bepul tarifiga kirmaydi), ommaviy API'da YO'Q.

## Narx ko'paytiruvchilari / qo'shimchalar

| Omil | Ta'sir |
|---|---|
| Priority Processing (`service_tier: "priority"`) | 2× barcha token turlari; javobda `service_tier: "priority"` bo'lsagina undiriladi; kesh chegirmasi oldin qo'llanadi |
| US regional endpoint `https://us.api.x.ai/v1` | 1.1× (grok-4.7: $2.20 / $0.55 / $6.60); faqat grok-4.7 va grok-4.6 |
| Batch API | **−20%** (input, output, cached, reasoning): grok-4.7, grok-4.6, grok-4.5, grok-4.3, grok-4.20-0309-reasoning/-non-reasoning, grok-4.20-multi-agent-0309 (pricing, 2026-10-29). Ro'yxatda yo'q model chegirmasiz; `grok-build-0.1` batch'ni qabul qilmaydi. Rasm/video batch'da standart narxda. ⚠️ grok-4.7 bo'yicha hujjat ziddiyati — pastda |
| Usage-guideline buzilishi | Generatsiyadan keyin aniqlansa — generatsiya to'liq undiriladi; Responses API'da generatsiyadan **oldin** ushlansa — so'rov boshiga **$0.05** jarima |

## Imagine (rasm/video) va ovoz

| Model / rejim | Narx |
|---|---|
| `grok-imagine-image-2.0` | $0.04 / rasm (`quality` low/medium/auto; "serve qilingan sifat bo'yicha undiriladi") |
| `grok-imagine-image` (1.0) | $0.02 / rasm |
| ~~`grok-imagine-image-quality`~~ | **2026-11-02 da retire qilindi** (release notes, Noyabr): slug va `grok-imagine-image-pro` endi `grok-imagine-image-2.0-low` (= 2.0, `quality:"low"`) da xizmat qiladi; migration guide bo'yicha 2.0-low: $0.04 / 1K rasm, $0.06 / 2K rasm, tahrirda + $0.01 / har kirish-rasm; gRPC javobida `model` = `grok-imagine-image-2.0-low` |
| `grok-imagine-video-1.5` / `-video` / `-video-1.5-lite` | $0.080 / $0.050 / $0.020 sekundiga |
| Speech-to-Speech `grok-voice-3.0` (2.0 eskirgan) | $0.08/daq ($4.80/soat) + $0.004 / matn-input |
| Speech-to-Text | $0.10/soat (REST), $0.20/soat (streaming) |
| Text-to-Speech | $15 / 1M belgi |

Rasm tahriri (edits) **kirish rasmi uchun ham** undiriladi. Rasm/video tokenlari batch chegirmasiga kirmaydi.

## Batch holati (2026-10-29) — dalillar
| Manba | Nima deydi |
|---|---|
| Pricing → «Batch API Pricing» | «20% off standard rates»: grok-4.7, grok-4.6, grok-4.5, grok-4.3, grok-4.20-0309-reasoning, grok-4.20-0309-non-reasoning, grok-4.20-multi-agent-0309; «ro'yxatda yo'q modelga chegirma yo'q»; batch'ni chegirmasiz qabul qiladigan model detail sahifasida N/A |
| `models/grok-4.7` (va 4.6, 4.5) sahifasi | «Batch API: Supported» + «Batch API requests are billed at a 20% discount». 10-18 da shu sahifalar «Not supported» edi — 10-18 KB o'sha kungi holatni to'g'ri yozgan, keyin o'zgargan |
| `advanced-api-usage/batch-api` (sitemap lastmod 2026-10-20) | aniq model ro'yxati yo'q: «har bir model sahifasiga qarang; qo'llanmaydigan model rad etiladi» (`not supported for batch processing`) |
| Cookbook «Reasoning Effort Evals» va «Reviews to Themes» (sitemap lastmod 2026-10-05) | ⚠️ ZID: «Batch API grok-4.7 ni hali qabul qilmaydi» → batch rejimi `grok-4.3` da; grok-4.7 li batch `Model grok-4.7 is not supported for batch processing` bilan bekor qilinadi; chegirma faqat grok-4.3 / grok-4.20-* uchun |

**Xulosa:** normativ sahifalar (pricing + model sahifasi, 10-18 dan keyin yangilangan) bo'yicha 10-29 holatida grok-4.7 batch'ni qabul qiladi, −20%: $1.60 / $0.40 / $4.80, ≥200k da $3.20 / $0.80 / $9.60 (20% dan hisoblangan; detail sahifadagi «Show batch API pricing» ko'rilmagan). Cookbook matnlari undan oldin yozilgan va eskirgan ko'rinadi — lekin sitemap lastmod generatsiya qilinadigan sahifalarda ishonchsiz (`models/grok-4.7` hali 2026-08-17 ni ko'rsatadi), shuning uchun vaqt tartibi taxmin. **API'da amalda sinalmagan** — production'dan oldin 1 so'rovli sinov batch'i bilan tekshiring (`state.num_error` va natijada `not supported for batch processing` yo'qligi).

## Server-side tool narxlari (token narxidan tashqari)

| Tool | Narx |
|---|---|
| `web_search` (image search ham shu ichida) | $5 / 1k chaqiruv |
| `x_search` | $5 / 1k **post**, $10 / 1k **profil** (2026-09-21 dan element bo'yicha) |
| `code_execution` / `code_interpreter` | $5 / 1k |
| `attachment_search` (fayl biriktirilsa avtomatik) | $5 / 1k |
| `collections_search` / `file_search` | $2.50 / 1k |
| `view_image`, `view_x_video`, remote MCP | faqat tokenlar |
| `image_generation` tool | Imagine narxi |

Faqat **muvaffaqiyatli** tool chaqiruvlari undiriladi (`server_side_tool_usage`).

## Fayl saqlash
File storage $0.025/GiB/kun, Collection $0.10/GiB/kun, yuklab olish $0.20/GiB.

## Xarajatni o'qish (`cost_in_usd_ticks`)
- Har javobning `usage` obyektida `cost_in_usd_ticks` (int): **1 USD = 10^10 tick** → `usd = ticks / 1e10`. Bu chegirmalar (kesh) va tool chaqiruvlaridan keyingi **haqiqiy undirilgan summa**; agentik so'rovda barcha ichki qadamlar bitta qiymatda.
- Responses API'da qo'shimcha `cost_in_nano_usd` maydoni ham bor (reference).
- Streaming: OpenAI SDK/REST'da `stream_options: {"include_usage": true}` shart — narx faqat oxirgi (bo'sh `choices`li) chunk'da.
- Har so'rov alohida; ko'p turli suhbatda o'zingiz yig'asiz. Batch natijalarida ham har so'rov narxi bor.
- Vercel AI SDK bu maydonni ko'rsatmaydi.
- `GET /v1/models/{id}` narxlarni **USD cent / 100M token** birligida qaytaradi (`prompt_text_token_price`, `cached_prompt_text_token_price`, `completion_text_token_price`, `*_long_context`, `long_context_threshold`, rasm uchun `pricing[]` (quality × resolution)).

## Eskirish va retire jadvali

| Sana | Nima | Oqibat |
|---|---|---|
| 2026-05-15 12:00 PT | `grok-4-1-fast-*`, `grok-4-fast-*`, `grok-4-0709`, `grok-3`, `grok-code-fast-1`, `grok-imagine-image-pro` retire | slug ishlayveradi: reasoning → `grok-4.3` low, non-reasoning → `grok-4.3` none, code → `grok-build-0.1`, pro → image-quality; **grok-4.3 narxida undiriladi** |
| 2026-10-02 | `grok-voice-transcribe-1.0` EOL | `-2.0` ga yo'naltiriladi, narx o'sha |
| 2026-10 | `grok-voice-2.0` deprecated (retire sanasi e'lon qilinmagan, 10-29) | `grok-voice-3.0` / `grok-voice-latest` (narx o'sha) |
| 2026-11-02 ✅ bajarildi | `grok-imagine-image-quality` retire (60 kunlik ogohlantirish 09-02 dan); `grok-imagine-image-pro` ham shu zanjir bilan | `grok-imagine-image-2.0-low`, $0.01 arzonroq; `cost_in_usd_ticks` yangi narxni ko'rsatadi |
| doimiy | Chat Completions API — "legacy/deprecated" | ishlaydi, yangi imkoniyatlar faqat Responses'da |
| doimiy | `/v1/messages`, `/v1/complete` (Anthropic-mos) — **to'liq deprecated** | Responses yoki gRPC'ga o'ting |
| doimiy | `max_tokens` (chat) deprecated | `max_completion_tokens` |

**`grok-4.7` uchun:** 2026-11-17 holatiga ham hech qanday deprecation/retire sanasi e'lon qilinmagan (grok-4.6 uchun ham); u eng yangi flagman (2026-09 da chiqqan), 10-18 → 11-17 oralig'ida yangi matn modeli chiqmagan. Yangi retire e'loni ham yo'q (release notes'da Noyabr bo'limida faqat image-quality retire'ining bajarilgani).

## Sources
- https://docs.x.ai/developers/models
- https://docs.x.ai/developers/pricing
- https://docs.x.ai/developers/grok-4-7
- https://docs.x.ai/developers/models/grok-4.7 (va grok-4.6, grok-4.5, grok-4.3, grok-4.20-*, grok-build-0.1, grok-imagine-image-2.0 detail sahifalari)
- https://docs.x.ai/developers/cost-tracking
- https://docs.x.ai/developers/migration/may-15-retirement
- https://docs.x.ai/developers/migration/imagine-image-quality-nov-2
- https://docs.x.ai/developers/release-notes (Noyabr 2026)
- https://docs.x.ai/developers/rest-api-reference/inference/models
- https://docs.x.ai/developers/rest-api-reference/inference/legacy
- https://docs.x.ai/developers/advanced-api-usage/batch-api
- https://docs.x.ai/cookbook/examples/reasoning-effort-evals, https://docs.x.ai/cookbook/examples/reviews-to-themes
- https://docs.x.ai/sitemap.xml (lastmod sanalari)

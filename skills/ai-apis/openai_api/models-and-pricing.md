# Modellar va narxlar (OpenAI API)

> Holat: **2026-11-17** (11-17: `gpt-6.2-astra`, `gpt-6.2-sol` + background 2h/8h chegirma; 11-04: `gpt-image-2.6-*`; 5.6-sol promo 11-30 gacha uzaytirildi; 10-26: `gpt-6.1-terra`). Narxlar — 1M token uchun USD, Standard tier, «short context» (≤272K input).
> Manba: rasmiy pricing va model sahifalari (pastda). Narx o'zgarsa — shu fayl + `uzexam/backend/apps/content_import/ai_bench.py` narx-jadvali birga.

## Oilalar va «tier» nomlari nimani anglatadi

OpenAI 2026-iyuldan boshlab bitta avlod ichidagi o'lchamni astronomik qo'shimcha bilan belgilaydi:

| Avlod | Qo'shimcha | Ma'nosi (hujjat bo'yicha) | Eski ekvivalent |
|---|---|---|---|
| GPT-5.6 | `-sol` | oilaning flagmani; `gpt-5.6` alias shu yerga | eski «suffiksiz» (`gpt-5`) |
| GPT-5.6 | `-terra` | intellekt/narx balansi | eski `-mini` |
| GPT-5.6 | `-luna` | arzon, yuqori hajm | eski `-nano` |
| GPT-5.6 | `-cyber` | faqat Daybreak (ruxsatli xavfsizlik) dasturi | — |
| GPT-6.2 | `-astra` | 2026-11-17 dan OpenAI'ning eng kuchli modeli (models sahifasida «start here») | `gpt-6-astra` vorisi |
| GPT-6.2 | `-sol` | «kundalik ish» modeli: kod, agentlar; intellekt/narx balansi | `gpt-6.1-sol` bilan bir narx |
| GPT-6 | `-astra` | oldingi eng kuchli, eng qimmat | eski Pro/flagman ustida |
| GPT-6 / 6.1 | `-sol` | murakkab ish, «Astra'ga yaqin» lekin arzon | flagman |
| GPT-6.1 | `-terra` | tez va tejamkor: vizual tahlil, aniq computer use, tabiiy yozuv | `gpt-5.6-terra` vorisi |
| GPT-6 | `-luna` | eng tez va arzon, fokuslangan yuqori hajm | nano/mini |

`gpt-6.1` oilasida: `gpt-6.1-sol` (2026-09-29) va `gpt-6.1-terra` (2026-10-26). `gpt-6.2` oilasida (2026-11-17): `gpt-6.2-astra`, `gpt-6.2-sol` — Terra/Luna yo'q.
`gpt-6-terra` yo'q. 2026-11-17 models sahifasining «Featured» to'rtligi: 6.2 Astra, 6.2 Sol, 6.1 Terra, 6 Luna. Daybreak Blue/Red — kiberxavfsizlik alias'lari; `gpt-6-cyber` (11-05) — faqat Daybreak.

## Asosiy matn modellari (Standard)

| Model | Input | Cached input | Write 30m | Write 12h† | Output | Kontekst / max out | Knowledge cutoff | Reasoning effort |
|---|---:|---:|---:|---:|---:|---|---|---|
| **`gpt-6.2-astra`** (11-17) | 8.00 | **0.40** (5 %) | 10.00 | 20.00 | 40.00 | 1.05M / 128K (max input 922K) | 2026-05-18 | **`none` rad etiladi** (minimal → low tavsiya), default medium |
| **`gpt-6.2-sol`** (11-17) | 2.00 | **0.10** (5 %) | 2.50 | 5.00 | 10.00 | 1.05M / 128K (max input 922K) | 2026-06-01 | **`none` rad etiladi**, default medium |
| `gpt-6-astra` | 10.00 | 1.00 | 12.50 | 25.00 | 50.00 | 1.05M / 128K (max input 922K) | 2026-04-30 | low…max (**none yo'q**) |
| `gpt-6.1-sol` | 2.00 | **0.10** (5 %) | 2.50 | 5.00 | 10.00 | 1.05M / 128K | 2026-04-30 | low…max (**none/minimal yo'q**), default medium |
| `gpt-6.1-terra` | 1.00 | **0.05** (5 %) | 1.25 | 2.50 | 5.00 | 1.05M / 128K (max input 922K) | 2026-06-01 | none…max, default medium |
| `gpt-6-sol` | 2.00 | 0.20 | 2.50 | 5.00 | 10.00 | 1.05M / 128K | 2026-04-20 | none…max, default medium |
| `gpt-6-luna` | 0.10 | 0.01 | 0.125 | 0.25 | 0.50 | 1.05M / 128K | 2026-05-18 | none…max, default medium |
| `gpt-5.6-sol` | 4.00* | 0.40 | 5.00 | 10.00 | 20.00* | 1.05M / 128K | 2026-02-16 | none…max |
| `gpt-5.6-terra` | 2.00 | 0.20 | 2.50 | 5.00 | 12.00 | 1.05M / 128K | 2026-02-16 | none…max |
| `gpt-5.6-luna` | 0.20 | 0.02 | 0.25 | 0.50 | 1.20 | 1.05M / 128K | 2026-02-16 | none…max |
| `gpt-5.5` | 5.00 | 0.50 | — | — | 30.00 | 1.05M / 128K | 2025-12-01 | none…xhigh |
| `gpt-5.4` | 2.50 | 0.25 | — | — | 15.00 | | | |
| `gpt-5.4-mini` / `-nano` | 0.75 / 0.20 | 0.075 / 0.02 | — | — | 4.50 / 1.25 | | | |
| `gpt-4.1` / `-mini` | 2.00 / 0.40 | 0.50 / 0.10 | — | — | 8.00 / 1.60 | | | (deprecated, qarang) |
| `gpt-4o-mini` | 0.15 | 0.075 | — | — | 0.60 | | | (deprecated) |

† **12 soatlik cache write** (2026-10-20) = 2.5× input va faqat **Responses API**da (`prompt_cache_options.ttl` yoki `prompt_cache_breakpoint.ttl` = `"12h"`);
Chat Completions'da faqat 30m (1.25×). Read narxi ikkala muddatda bir xil. Batafsil: `prompt-caching.md`.

\* **`gpt-5.6-sol` promo-narxi** ($4/$20; 20 % input va 33 % output arzonlashuvi 2026-08-21 dan) — 2026-11-17 holatida model va pricing sahifalari
«**2026-11-30 gacha**» deydi (10-29 da «kamida 2026-11-21 gacha» edi — muddat uzaytirilgan). Promo'dan keyingi narx hujjatda yozilmagan; foizlardan kelib chiqadigan
asl narx $5 / $30 (bu bizning hisob, hujjat raqami emas). Model sahifasining «Quick comparison»ida GPT-5.5 $5/$0.50/$30.

### Ko'paytiruvchilar (barcha GPT-5.6+ va GPT-6 uchun)
- **Long context** (>272K input): butun so'rov uchun input + kesh narxlari (read, 30m va 12h write) **2×**, output **1.5×**
  (masalan `gpt-6.1-terra`: input $2, cached $0.10, write $2.50 / $5, output $7.50).
- **Cache write** (GPT-5.6 va undan keyin; 5.5 va eskida cache-write haqi yo'q) = 1.25× oddiy input 30 daqiqalik muddatga, **2.5× — 12 soatlikka** (faqat Responses).
- **Cache read** = 0.1× input; **istisno: `gpt-6.2-astra`, `gpt-6.2-sol`, `gpt-6.1-sol` va `gpt-6.1-terra` = 0.05×** (tanlangan muddatdan qat'i nazar).
- **Batch va Flex** = Standard'ning 50 % (input, cached, ikkala cache write, output — hammasi). ⚠️ **`gpt-6.2-*` Flex jadvalida YO'Q** (11-17: faqat Standard, Batch, Fast, Ultrafast).
- **Background completion window** (11-17, Responses, public beta; faqat `gpt-6.2-astra`, `gpt-6.2-sol`, `gpt-6.1-terra`, `gpt-6-luna`): `2h` = Standard'dan **−30 %**, `8h` = **−40 %**;
  `background: true` + `background_options.completion_window`, `service_tier: "default"`, stream'siz. Batch/Background rate limit pool'ida. Batafsil: `batch-and-flex.md`.
- **Fast** (sobiq Priority) = 2×; **Ultrafast** = 6× (`gpt-6-astra`, `gpt-6.1-sol`); `gpt-6.2-astra`/`-sol` uchun **3× — 2027-02-28 gacha** (promo), 2027-03-01 dan 6× (Pacific vaqti).
  `gpt-6.1-terra`, `gpt-6-luna` — Ultrafast yo'q.
- **Regional processing / data residency** = +10 % (2026-03-05 dan keyin chiqqan modellar), FedRAMP ham +10 %.
- Pro rejim (`reasoning.mode: "pro"`) — alohida narx yo'q, lekin ko'proq token yeydi.

### Batch/Flex narxlari (biz ishlatadiganlar)
| Model | Input | Cached | Write 30m | Write 12h | Output |
|---|---:|---:|---:|---:|---:|
| `gpt-6.1-sol` | 1.00 | 0.05 | 1.25 | 2.50 | 5.00 |
| `gpt-6.1-terra` | 0.50 | 0.025 | 0.625 | 1.25 | 2.50 |
| `gpt-5.6-sol` | 2.00 | 0.20 | 2.50 | 5.00 | 10.00 |
| `gpt-6-luna` | 0.05 | 0.005 | 0.0625 | 0.125 | 0.25 |
| `gpt-6-astra` | 5.00 | 0.50 | 6.25 | 12.50 | 25.00 |
| `gpt-6.2-sol` (faqat Batch) | 1.00 | 0.05 | 1.25 | 2.50 | 5.00 |
| `gpt-6.2-astra` (faqat Batch) | 4.00 | 0.20 | 5.00 | 10.00 | 20.00 |

Background 2h / 8h (−30 % / −40 %, Standard'dan; bizning hisob): `gpt-6-luna` in $0.07 / $0.06, out $0.35 / $0.30; `gpt-6.1-terra` in $0.70 / $0.60, out $3.50 / $3.00;
`gpt-6.2-sol` in $1.40 / $1.20, out $7.00 / $6.00. Kesh read/write ham chegirmaga kiradimi — hujjat «model token rates» deydi, alohida aytilmagan.

Fast (2×) da `gpt-6.1-terra`: input $2, cached $0.10, write $2.50 / $5, output $10.

## Endpoint/qo'llab-quvvatlash nuanslari (gotcha)
- **Tool calling faqat Responses API'da** `gpt-6.2-astra`, `gpt-6.2-sol`, `gpt-6-astra`, `gpt-6.1-sol` va `gpt-6.1-terra` uchun; Chat Completions ular bilan faqat toolsiz ishlaydi
  (JSON-rejim va Structured Outputs Chat Completions'da ham bor).
- `gpt-6-sol`, `gpt-6-luna`, GPT-5.6: Chat Completions'da function calling **faqat `reasoning_effort: "none"`** bilan; reasoning+tools → Responses.
- Reasoning effort `none` bo'lmasa `temperature`, `top_p`, `top_logprobs`, `logprobs` yuborilmaydi (400).
- `gpt-6.1-sol`: predicted outputs va fine-tuning yo'q; Batch bor; Ultrafast bor; US/EU data residency bor.
- `gpt-6.1-terra` (2026-10-26): kirish matn + rasm, chiqish matn (audio/video yo'q); fine-tuning va predicted outputs yo'q; Batch/Flex/Fast bor, Ultrafast yo'q;
  data residency faqat US va EU (Fast + EU ham mumkin). Responses'dagi toollar: web/file search, image generation, code interpreter, hosted shell,
  apply_patch, skills, computer use, MCP, tool search. OpenAI tavsiyasi: mahsulot rasmini katalogga moslash, texnik chizmalar, ekranda harakat,
  berilgan material asosida yozish; 6.1 Sol bilan bir xil kirish va effort'da solishtirib tanlash. OpenRouter'da ham bor (`openai/gpt-6.1-terra`, `-pro`).
- **`gpt-6.2-astra` / `gpt-6.2-sol`** (11-17): kirish matn + rasm, chiqish matn; Chat Completions va Responses (toollar faqat Responses), Batch bor, Flex yo'q;
  fine-tuning va predicted outputs yo'q; Responses'da Multi-agent beta (subagentlar). Chat Completions'da `temperature`, `top_p`, `logprobs`, `top_logprobs` yuborilmaydi.
  ZDR (tasdiqlangan tashkilotlar); US va EU residency — Standard, Fast, Batch; Ultrafast — faqat US. Rate limit: Build 5K/1M, Launch 10K/4M, Grow 15K/40M.
  **Yangi xatti-harakat:** 6.2 dan boshlab suhbat tarixi o'rtada o'zgartirilsa (prefiks tahriri), model pasaytirilsa, end-user yoki tashkilot almashsa,
  API reasoning itemlarini tashlab yuboradi → sifat pasayishi va qo'shimcha token (`prompt-caching.md` «Prefiksni o'zgartirmaslik»).
- Fast + EU data residency: `gpt-6.2-*` (US+EU), `gpt-6.1-sol`, `gpt-6.1-terra`, `gpt-6-luna` — bor; `gpt-6-astra`, `gpt-6-sol` — yo'q.
- Rate limitlar (Standard, default): Astra/Sol/Terra (jumladan `gpt-6.1-terra`) — Build 5K RPM / 1M TPM, Launch 10K / 4M, Grow 15K / 40M;
  Luna — Build 5K / 2M, Launch 10K / 10M, Grow 30K / 180M. Batch queue: Sol va 6.1 Terra 3M / 200M / 15B token; Luna 20M / 1B / 15B.

## Boshqa modallik narxlari (qisqa)
- **Embeddings**: `text-embedding-3-small` $0.02, `-3-large` $0.13, `ada-002` $0.10 (1M token). Moderation (`omni-moderation-latest`) — **bepul**.
- **Rasm**: `gpt-image-2.6-sunburst`/`-flare` (11-04), `gpt-image-2.5-*`, `gpt-image-2` — hammasi image input $8, cached $2, image output $30, text input $5 (cached $1.25; kesh narxi faqat Responses orqali). Batch 50 % (pricing jadvalida).
  ⚠️ **`gpt-image-2` deprecated (e'lon 11-10) → shutdown 2027-02-10**, almashtirish 2.6. `gpt-image-1` 2026-10-23 da o'chdi. Batafsil: `images.md`.
- **Ovoz**: `gpt-live-1` $0.05/daqiqa (soniyalab; 11-02 dan chiquvchi SIP qo'ng'iroqlar); `gpt-realtime-2.1` audio $32 in / $64 out (cached $0.40), text $4 / $24 (cached $0.40), rasm $5; `-2.1-mini` audio $10/$20 (cached $0.30), text $0.60/$2.40 (cached $0.06).
- **Transkripsiya**: `gpt-transcribe` $0.0045/daq, `gpt-live-transcribe` / `gpt-realtime-whisper` $0.017/daq, `gpt-realtime-translate` $0.034/daq, `whisper-1` $0.006/daq (deprecated → 2027-02-26).
- **TTS**: `gpt-4o-mini-tts` text $0.60 + audio out $12; `tts-1` $15 / 1M belgi, `tts-1-hd` $30 (deprecated → 2027-01-06).
- **Decisions API** (`/v1/decisions`, **GA 2026-10-22**, faqat `gpt-6-luna`): keshsiz input $0.10/1M; kesh read/write oddiy `gpt-6-luna` stavkalarida
  ($0.01 / $0.125); output undirilmaydi; regional +10 % va long-context ko'paytiruvchilari amal qiladi. Batafsil: `embeddings-moderation.md`.

## Maxsus (trusted access) modellar — 2026-11-17 pricing
- `gpt-6-cyber` (11-05, Daybreak): $20 / cached $2 / write $25 (12h $50) / out $100. `gpt-5.5-cyber-preview` deprecated → 2027-02-01.
- `gpt-6-rosalind` (10-30, life sciences, Rosalind dasturi): $10 / $1 / $12.50 / $50; `gpt-rosalind-research`/`-discovery` $5 / $0.50 / $25.
- Huquq: `gpt-6.2-astra-law` (6.2 Astra narxida), `gpt-6-astra-law` ($10/$1/$50). Law va Rosalind promo-narxi «kamida 2026-12-31 gacha».
- `omni-moderation-csam-latest` (11-16) — tasdiqlangan tashkilotlar uchun bepul CSAM rasm-klassifikatori.

## Asboblar narxi
| Asbob | Narx |
|---|---|
| Web search (`web_search`) | $10 / 1K chaqiriq + qidiruv-kontent tokenlari model narxida |
| Web search preview (non-reasoning) | $25 / 1K, kontent tokenlari bepul |
| File search | $2.50 / 1K chaqiriq; saqlash $0.10/GB/kun (1 GB bepul) |
| Konteyner (Code Interpreter, Hosted Shell) | 1 GB $0.03, 4 GB $0.12, 16 GB $0.48, 64 GB $1.92 / 20 daq; daqiqalab, min 5 daq (2026-06-02 dan) |

## Sources
- https://developers.openai.com/api/docs/pricing
- https://developers.openai.com/api/docs/models
- https://developers.openai.com/api/docs/models/gpt-6.2-astra
- https://developers.openai.com/api/docs/models/gpt-6.2-sol
- https://developers.openai.com/api/docs/models/gpt-6-astra
- https://developers.openai.com/api/docs/models/gpt-6.1-sol
- https://developers.openai.com/api/docs/models/gpt-6.1-terra
- https://developers.openai.com/api/docs/models/gpt-6-sol
- https://developers.openai.com/api/docs/models/gpt-6-luna
- https://developers.openai.com/api/docs/models/gpt-5.6-sol
- https://developers.openai.com/api/docs/models/gpt-5.6-terra
- https://developers.openai.com/api/docs/models/gpt-5.6-luna
- https://developers.openai.com/api/docs/models/gpt-5.5
- https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra
- https://developers.openai.com/api/docs/guides/latest-model/gpt-5.6
- https://developers.openai.com/api/docs/guides/model-selection
- https://developers.openai.com/api/docs/guides/rate-limits
- https://developers.openai.com/api/docs/guides/latest-model (11-17 dan «Using GPT-6.2»; `latest-model/gpt-6.2-astra` bilan bir xil)
- https://developers.openai.com/api/docs/guides/background (discounted completion windows)
- https://developers.openai.com/api/docs/models/gpt-image-2.6-flare · https://developers.openai.com/api/docs/models/gpt-image-2.6-sunburst · https://developers.openai.com/api/docs/models/gpt-6-cyber
- https://developers.openai.com/api/docs/guides/your-data (data residency jadvali)
- https://developers.openai.com/api/docs/guides/decisions (Decisions narxi)

# Gemini — modellar va narxlar (holat: 2026-11-17)

Barcha narxlar: Gemini Developer API (AI Studio kaliti), paid tier, USD / 1M token.
"Thinking" tokenlari **output narxida** hisoblanadi. Free tierda ma'lumot Google mahsulotlarini
yaxshilash uchun ishlatiladi; paid tierda — yo'q.
2026-10-18 → 10-29: yangi matn modeli yo'q (4 Argon'dan keyin), narxlar va deprecation jadvali o'zgarmagan.
**2026-10-29 → 11-17:** yangi `gemini-4-carbon` (11-10), `gemini-decision-1` (11-11), `gemini-4-hydrogen` (11-12); `gemini-2.5-flash` va
`gemini-2.5-pro` deprecated — **2026-12-01 dan** mos ravishda `gemini-3.5-flash-lite` va `gemini-3.8-flash`ga auto-route (11-02);
preview TTS shutdown 11-17 → **12-18**; mavjud modellar narxi va promo muddatlari (Argon 11-30, 3.6/3.8 Flash 12-31) **o'zgarmagan**.

## 1. Joriy matn modellari (generateContent / Interactions)

| Model ID | Holat | Kontekst (in / out) | Default thinking | Izoh |
|---|---|---|---|---|
| `gemini-4-carbon` | GA 2026-11-10, shutdown e'lon qilinmagan | 1M **umumiy**; sync 64K, long decode 1M gacha | `medium` (`low`/`medium`/`high`) | Eng kuchli reasoning. Free tierda yo'q. Argon bilan bir xil narx, lekin bir turnda ko'proq thinking. Explicit cache yo'q. |
| `gemini-4-argon` | GA 2026-10-13 | 1M **umumiy** (in+thinking+out) | `medium` | «Samarali» Gemini 4 frontier (Carbon'dan kam token/turn). Free tierda yo'q. Explicit cache YO'Q (faqat implicit). Sampling paramlari olib tashlanadi. |
| `gemini-4-hydrogen` | GA 2026-11-12, shutdown e'lon qilinmagan | 1M **umumiy**; sync 64K (non-stream hop ham 65,536), long decode 1M | **`high`** (`low`/`medium`/`high`/**`xhigh`**; `minimal` → xato) | Hujjatdagi «default general-purpose» model; **free tierda bor**; flat narx (promo yo'q). Explicit cache yo'q; implicit ≥ 4,096. `temperature/top_p/top_k` e'tiborsiz (diapazondan tashqari → 400). 3.8 Flash'dan ko'chish qo'llanmasi bor. |
| `gemini-decision-1` | GA 2026-11-11 | umumiy kirish ≤ 262,144; ≤ 1,000 savol/so'rov | — | Decisions API (`decisions.create`), 0 output token, kalibrlangan ehtimol; Batch/caching yo'q (agents-and-other.md). |
| `gemini-3.8-flash` | GA 2026-09-02, shutdown e'lon qilinmagan | 1,048,576 / 65,536 | `medium` | Eng kuchli Flash. `minimal` thinking → **xato**. |
| `gemini-3.7-flash` | **DEPRECATED 2026-10-08** | — | — | So'rovlar avtomatik `gemini-3.8-flash`ga yo'naltiriladi; endpoint o'chmaydi. |
| `gemini-3.6-flash` | GA 2026-07-21 | 1M / 64K | `medium` | Oldingi avlod Flash. |
| `gemini-3.5-flash` | **DEPRECATED** | — | — | Avtomatik `gemini-3.6-flash`ga yo'naltiriladi. |
| `gemini-3.5-flash-lite` | GA 2026-07-21, shutdown e'lon qilinmagan | 1M / 64K | `minimal` | Eng arzon 3.5; ekstraksiya, JSON parsing, subagent. |
| `gemini-3.1-flash-lite` | GA 2026-05-07, **shutdown 2027-05-07** | 1M / 64K | `minimal` | O'rnini bosuvchi: `gemini-3.5-flash-lite`. |
| `gemini-3.1-pro-preview` | Preview | 1M | — | Free tierda yo'q; >200k prompt qimmatroq. |
| `gemini-3-flash-preview` | Preview | 1M | `high` | O'rnini bosuvchi: `gemini-3.6-flash`. |
| `gemini-2.5-flash` | **DEPRECATED (2026-11-02)**, shutdown 2026-12-01 | 1M | budget | **2026-12-01 dan** so'rovlar `gemini-3.5-flash-lite`ga auto-route va 3.5 Flash-Lite narxida ($0.30/$2.50 — 2.5 Flash bilan bir xil). AI Studio'da tanlab bo'lmaydi. Breaking: function calling/`thought_signature`, `thinking_level` (budget o'rniga), sampling paramlari va prefill olib tashlangan. |
| `gemini-2.5-pro` | **DEPRECATED (2026-11-02)**, shutdown 2026-12-01 | 1M | budget | 2026-12-01 dan `gemini-3.8-flash`ga auto-route (3.8 Flash narxida). |
| `gemini-2.5-flash-lite` | Deprecated EMAS, shutdown e'lon qilinmagan | 1M | budget | «until further notice»; faqat ilgari ishlatgan loyihalarga. Yangi loyihaga hujjat 4 Hydrogen yoki 3.5 Flash-Lite tavsiya qiladi. |

Barcha 3.x Flash/Flash-Lite: input = matn, rasm, video, audio, PDF; output = matn; Batch, Flex, Priority,
caching, function calling, structured output, Search/Maps grounding, URL context, code execution,
computer use (preview), file search qo'llanadi. Live API va rasm generatsiyasi — alohida modellar.

## 2. Narxlar (USD / 1M token)

### Gemini 3.8 Flash (`gemini-3.8-flash`) — kirish narxi 2026-12-31 gacha, **2027-01-01 dan 2×**
| | Standard | Batch | Flex | Priority |
|---|---|---|---|---|
| Input | **$0.75** → $1.50 | $0.375 → $0.75 | $0.375 → $0.75 | $1.35 → $2.70 |
| Output (thinking bilan) | **$3.75** → $7.50 | $1.875 → $3.75 | $1.875 → $3.75 | $6.75 → $13.50 |
| Cache o'qish | $0.075 → $0.15 | $0.0375 → $0.075 | $0.0375 → $0.075 | $0.135 → $0.27 |
| Cache saqlash (/1M token/soat) | $0.50 → $1.00 | bir xil | bir xil | bir xil |

### Gemini 3.6 Flash — 3.8 Flash bilan aynan bir xil jadval (intro $0.75/$3.75, 2027-01-01 dan $1.50/$7.50).
"What's new 3.6" sahifasi "list" narx sifatida $1.50/$7.50 ni ko'rsatadi — bu 2027 dagi narx.

### Gemini 3.5 Flash-Lite — sana bo'yicha o'zgarish e'lon qilinmagan
| | Standard | Batch | Flex | Priority |
|---|---|---|---|---|
| Input (matn/rasm/video/audio) | $0.30 | $0.15 | $0.15 | $0.54 |
| Output | $2.50 | $1.25 | $1.25 | $4.50 |
| Cache o'qish | $0.03 | $0.015 | $0.02 | $0.05 |
| Cache saqlash | $1.00/1M/soat | | | |

### Gemini 3.1 Flash-Lite
Standard: input $0.25 (audio $0.50), output $1.50, cache $0.025; Batch/Flex: $0.125 / $0.75; Priority: $0.45 / $2.70.

### Gemini 4 Argon — intro 2026-11-30 gacha, 2026-12-01 dan 2×
Standard $2.00 → $4.00 in, $10 → $20 out; implicit cache $0.10 → $0.20 (95% chegirma; saqlash narxi yo'q — explicit cache yo'q);
Batch/Flex 50% ($1/$5, cache $0.05); Priority $3.60/$18 → $7.20/$36 (cache $0.18 → $0.36). Free tierda mavjud emas.
Grounding yoqilganda modelga qo'shiladigan ichki tool system instruction va function declaration tokenlari ham to'lanadi.

### Gemini 4 Carbon — Argon bilan aynan bir xil jadval (intro 2026-11-30 gacha, 2026-12-01 dan 2×)
Standard $2 → $4 in, $10 → $20 out, implicit cache $0.10 → $0.20; Batch/Flex $1/$5 (cache $0.05) → $2/$10; Priority $3.60/$18 → $7.20/$36.
Free tier va Contributor tier yo'q.

### Gemini 4 Hydrogen — flat narx (promo/sana yo'q)
| | Standard | Batch | Flex | Priority | Contributor |
|---|---|---|---|---|---|
| Input | **$1.50** | $0.75 | $0.75 | $2.70 | $0.75 |
| Output (thinking bilan) | **$7.50** | $3.75 | $3.75 | $13.50 | $3.75 |
| Cache o'qish (implicit) | $0.075 | $0.0375 | $0.0375 | $0.135 | $0.0375 |
Free tier: bepul (rate-limited; ma'lumot o'qitishga ketadi). Search: 5,000/oy bepul (Gemini 3+ umumiy), keyin $14/1,000.
Eslatma: 3.8 Flash'ning **2027 narxi bilan bir xil** ($1.50/$7.50) — 2027-01-01 dan Hydrogen va 3.8 Flash teng narxda bo'ladi.

### Gemini Decision 1
Kirish (matn/rasm/video/audio/PDF) **$0.10/1M**; output yo'q (0 token); caching va Batch yo'q.

### Boshqalar (qisqa)
- `gemini-3.1-pro-preview`: $2/$12 (≤200k), $4/$18 (>200k); cache $0.20/$0.40 + $4.50/1M/soat.
- `gemini-3-flash-preview`: $0.50/$3.00 (audio in $1.00); cache $0.05.
- `gemini-2.5-flash`: $0.30/$2.50 (audio $1.00); `gemini-2.5-flash-lite`: $0.10/$0.40; `gemini-2.5-pro`: $1.25/$10 (≤200k).
- Contributor tier (faqat taklif bilan, private preview; ma'lumot o'qitishga beriladi; tezlik Standard bilan bir xil): **2026-11-17 holatida
  pricing sahifasida faqat 4 Argon ($1/$5, cache $0.05) va 4 Hydrogen ($0.75/$3.75)** uchun tab bor; 10-29 da ro'yxatda bo'lgan 3.8 Flash,
  3.5 Flash-Lite, 3.1 Pro Preview contributor narxlari endi ko'rsatilmaydi.
- Live/embedding narxlari — tegishli fayllarda.

### Media modellari (qisqa; batafsil — image-generation.md, audio-live.md)
| Model ID | Standard narx | Izoh |
|---|---|---|
| `gemini-nano-banana-2.1` | in $1.50; out matn/thinking $7.50, rasm $30/1M ≈ **$0.0336 (1K)**, $0.0504 (2K), $0.113 (4K) | Batch 50% (1K $0.0168); Flex/Priority yo'q; `gemini-3.1-flash-image` o'rnini bosuvchi |
| `gemini-3.1-flash-image` | in $0.50; out matn/thinking $3, rasm $60/1M ≈ $0.067 (1K) | deprecated (shutdown sanasi yo'q) |
| `gemini-3.1-flash-lite-image` | in $0.25; out matn/thinking $1.50, rasm $30/1M ≈ $0.0336 (faqat 1K) | Batch $0.0168; default thinking `minimal`; Search yo'q |
| `gemini-3.8-flash-tts` | in $0.50 (matn), out $9 (audio) ≈ $0.00225 / 10 s | 2027-01-01 dan 2× ($1 / $18); Batch/Flex 50% |
| `gemini-3.8-flash-lite-tts` | in $0.50, out $6 ≈ $0.0015 / 10 s | 2027-01-01 dan 2× ($1 / $12); 3.1 Flash TTS preview o'rinbosari |
| `gemini-3.1-flash-tts-preview`, `gemini-2.5-*-preview-tts` | 3.1: $1/$20; 2.5 Flash $0.50/$10, Pro $1/$20 | eng erta shutdown **2026-12-18** (10-29 da 11-17 edi) |
| `gemini-3.5-transcribe` | in $2.00/1M audio (≈ $0.003/min), out $12/1M matn (≈ $0.002/min) → **≈ $0.005/min** | Batch/Flex/Priority yo'q; `gemini-3.5-transcribe-live` ≈ $0.009/min |

### Tool narxlari
- Google Search grounding (Gemini 3+): oyiga **5,000 so'rov bepul** (barcha Gemini 3+ modellar uchun umumiy),
  keyin **$14 / 1,000 search query**. Bitta prompt bir nechta query chaqirishi mumkin — har biri hisoblanadi.
  Gemini 2.5: kuniga 1,500 RPD bepul, keyin $35 / 1,000 grounded prompt.
  **Kunlik limit (Gemini 3+):** Developer API paid tier'da standart **1,500 so'rov/kun loyiha bo'yicha** (Pacific yarim tunida
  yangilanadi); oshirish — AI Studio Rate limit sahifasida `generate_content_search_request_paid` uchun so'rov. Vertex AI'da standart 1,000,000/kun.
  Search'dan olingan kontekst (matn/rasm) input token sifatida hisoblanmaydi.
- Google Maps grounding: Gemini 3+ — 5,000/oy bepul, keyin $14 / 1,000.
- Code execution, URL context, computer use: alohida to'lov yo'q — oddiy input/output token narxida.
- File search: indekslashda embedding narxi ($0.15/1M), saqlash va query-embedding bepul.

### Narx bo'yicha eslatmalar
- PDF (`DOCUMENT` modality) tokenlari rasm-token narxida.
- AI Studio UI'dan foydalanish bepul.
- Priority = standarddan 75–100% qimmat; Flex va Batch = 50% arzon.

## 3. Versiya nomlari
- **Stable** (`gemini-3.6-flash`) — o'zgarmaydi, prod uchun.
- **Preview** (`...-preview`) — prod'da ishlatsa bo'ladi, cheklovliroq limitlar, kamida **2 hafta** oldin ogohlantirib deprecate qilinadi.
- **Latest** alias (`gemini-flash-latest`) — har relizda almashadi; breaking o'zgarishdan 2 hafta oldin email.
- **Experimental** — prod uchun emas.
- "Deprecated + auto-routed" (3.5-flash, 3.7-flash) yangi naqsh: endpoint ishlaydi, lekin boshqa model javob beradi.

## Gotchas
- 3.7 Flash ID bilan yuborilgan so'rov aslida 3.8 Flash'da ishlaydi (narx bir xil, xulq-atvor farq qilishi mumkin).
- 3.8 Flash va 4 Argon'da `thinkingLevel: "minimal"` xato beradi; 3.5/3.1 Flash-Lite'da esa u default.
- 2027-01-01 dan 3.6/3.8 Flash narxi ikki baravar — byudjet rejasida hisobga oling (11-17 da sana o'zgarmagan).
- 4 Argon va 4 Carbon intro narxi **2026-11-30** da tugaydi (12-01 dan 2×); 11-17 da sana o'zgarmagan.
- 4 Hydrogen default thinking `high` — 3.8 Flash'dan (`medium`) ko'chganda token sarfi oshishi mumkin; `medium`ni aniq bering va o'lchang.
- "What's new in Gemini 3.8 Flash" HTML sahifasi bor (`/whats-new-gemini-3.8`, oxirgi yangilanish 2026-10-13); faqat `.md.txt` varianti 404
  (10-18 dagi "404" qaydi, ehtimol, shu variant uchun edi). Mazmuni: 1M kontekst, 64k output, `low`/`medium` (default)/`high`; migratsiya ro'yxati
  3.6 dagidek. U yerda generateContent `FunctionResponse` uchun `call_id` deyilgan — API reference'da maydon nomi `id` (+ `name`).
- generateContent javobida `modelVersion` va `modelStatus` (`modelStage`: `STABLE`/`PREVIEW`/`LEGACY`/`RETIRED`…, `retirementTime`, `message`)
  bor — deprecated/auto-routed ID'larni kuzatish uchun loglang (3.7 → 3.8 routing'da `modelVersion` nima qaytarishi hujjatlanmagan).

## Sources
- https://aistudio.google.com/docs/pricing (2026-11-17)
- https://aistudio.google.com/docs/models (2026-11-17)
- https://aistudio.google.com/docs/deprecations (2026-11-17)
- https://aistudio.google.com/docs/latest-model (2026-11-17)
- https://aistudio.google.com/docs/whats-new-gemini-4-hydrogen
- https://aistudio.google.com/docs/whats-new-gemini-4-carbon
- https://aistudio.google.com/docs/whats-new-gemini-4-argon
- https://aistudio.google.com/docs/models/gemini-4-carbon
- https://aistudio.google.com/docs/models/gemini-4-hydrogen
- https://aistudio.google.com/docs/models/gemini-decision-1
- https://ai.google.dev/gemini-api/docs/models
- https://ai.google.dev/gemini-api/docs/pricing
- https://ai.google.dev/gemini-api/docs/models/gemini-3.8-flash
- https://ai.google.dev/gemini-api/docs/models/gemini-3.7-flash
- https://ai.google.dev/gemini-api/docs/models/gemini-3.6-flash
- https://ai.google.dev/gemini-api/docs/models/gemini-3.5-flash-lite
- https://ai.google.dev/gemini-api/docs/models/gemini-3.5-flash
- https://ai.google.dev/gemini-api/docs/models/gemini-3.1-flash-lite
- https://ai.google.dev/gemini-api/docs/models/gemini-4-argon
- https://ai.google.dev/gemini-api/docs/latest-model
- https://ai.google.dev/gemini-api/docs/generate-content/latest-model
- https://ai.google.dev/gemini-api/docs/whats-new-gemini-3.6
- https://ai.google.dev/gemini-api/docs/whats-new-gemini-3.7
- https://ai.google.dev/gemini-api/docs/whats-new-gemini-3.5
- https://ai.google.dev/gemini-api/docs/whats-new-gemini-3.8
- https://ai.google.dev/gemini-api/docs/deprecations
- https://ai.google.dev/gemini-api/docs/google-search
- https://ai.google.dev/gemini-api/docs/logs-policy
- https://ai.google.dev/api/generate-content

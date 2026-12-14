# Gemini API — ichki bilim bazasi (UzExam)

**Holat: 2026-11-17** (to'liq o'qish 2026-10-18, delta 2026-10-29, delta 2026-11-17). Manba: **https://aistudio.google.com/docs** (2026-11 dan;
eski https://ai.google.dev/gemini-api/docs 301 bilan shu yerga yo'naltiradi)
(+ `/api` reference), sahifalar ro'yxati `https://ai.google.dev/gemini-api/docs/llms.txt` va `https://ai.google.dev/api/llms.txt` dan
olingan; har sahifaning `.md.txt` varianti to'liq yuklab o'qilgan (2026-10-18: 247 sahifa, `manifest.json`). 2026-10-29 da manifestdagi
hamma sahifa qayta yuklanib xeshlandi: 137 tasi o'zgarmagan, 112 tasi matnan o'zgargan (ustuvorlari qo'lda o'qildi, qolganlari KB
faktlari — narx, model ID, sana, raqam — bo'yicha solishtirildi); yangi: `cli` va `whats-new-gemini-3.8` (HTML; `.md.txt` 404).
2026-11-17: sayt `aistudio.google.com/docs` ga ko'chdi — har sahifa `<url>.md` (generateContent varianti `.md?generate-content=true`),
API reference `aistudio.google.com/api-reference/*.md`, indeks `https://aistudio.google.com/llms.txt`. Manifestdagi 252 yozuv yangi
URL'ga o'tkazilib qayta yuklandi va xeshlandi (dublikatlar birlashtirildi), yangi sahifalar (4 Carbon/Hydrogen, Decision 1, Decisions API,
voice remixing, 4 Argon what's-new) qo'shildi; per-metod API-reference sahifalari (~130) manifestga kiritilmadi. Sync hisobotidagi
added 238 / removed 228 ning deyarli hammasi shu URL-shakl almashuvi. Matnlar o'z so'zimiz bilan qisqartirilgan;
narx/limitlar o'zgarishi mumkin — muhim qarordan oldin manbani qayta tekshiring.

## Fayllar
| Fayl | Mavzu |
|---|---|
| [models-and-pricing.md](models-and-pricing.md) | Modellar, stable/preview, narxlar (Standard/Batch/Flex/Priority), tool narxlari |
| [caching.md](caching.md) | Implicit vs explicit caching, min token, chegirma, TTL, saqlash narxi |
| [batch.md](batch.md) | Batch API, Flex, Priority service tier'lar, limitlar, webhooks |
| [structured-output.md](structured-output.md) | `responseFormat` / JSON Schema |
| [tools-grounding.md](tools-grounding.md) | Google Search/Maps, URL context, code execution, function calling, file search |
| [thinking.md](thinking.md) | `thinkingLevel`, budget, thought signatures, long context/long decode |
| [multimodal.md](multimodal.md) | Files API, rasm/PDF/audio/video, media resolution, token hisoblash, transcribe |
| [image-generation.md](image-generation.md) | Nano Banana, Imagen (o'chgan), Omni/Veo, Lyria |
| [audio-live.md](audio-live.md) | TTS (+ 3.8 ga ko'chish), Live API, 3.5 Transcribe, live transcribe/translate |
| [embeddings.md](embeddings.md) | gemini-embedding-2 / 001 |
| [rate-limits-errors.md](rate-limits-errors.md) | Tier, RPM/TPM/RPD, spend limit, billing, xato kodlari, 429, retry |
| [openai-compat.md](openai-compat.md) | `/v1beta/openai/` endpoint, `reasoning_effort`, `extra_body` |
| [sdks-api-versions.md](sdks-api-versions.md) | Interactions vs generateContent, v1/v1beta, SDK'lar, kalit turlari, `gemini-api` CLI |
| [safety-and-data.md](safety-and-data.md) | Safety settings, ma'lumot saqlash, AI Studio Logs va `store` (2026-10-26 default), ZDR |
| [agents-and-other.md](agents-and-other.md) | Managed agents, Deep Research, robotics, AI Studio |
| [changelog.md](changelog.md) | 2026 release notes va bizga ta'siri |
| `manifest.json` | O'qilgan har sahifa: url, title, topic_file, fetched_at, sha256 |

## UzExam uchun eng muhim

### 2026-11-17 yangilanish (10-29 dan beri)
- **Promo muddatlari o'zgarmagan:** `gemini-4-argon` $2/$10 → **2026-12-01 dan $4/$20** (Batch/Flex $1/$5 → $2/$10); `gemini-3.8-flash`
  (va 3.6) $0.75/$3.75 → **2027-01-01 dan $1.50/$7.50** (Flex $0.375/$1.875 → $0.75/$3.75). Bizning sarf bilan: Argon ~$75 → **~$150/oy**
  (12-01 dan), 3.8 Flash ~$289 → **~$578/oy** (2027-01-01 dan), hajm o'zgarmasa.
- **Yangi modellar:** `gemini-4-hydrogen` (11-12, $1.50/$7.50 flat, Batch/Flex $0.75/$3.75, cache $0.075, default thinking `high`, `xhigh`
  bor, `minimal` → xato, explicit cache yo'q, free tierda ham) — narxi 3.8 Flash'ning 2027 narxi bilan TENG, ya'ni 2027 da arzonlik bermaydi,
  faqat sifat/agent xulqi uchun nomzod. `gemini-4-carbon` (11-10) — Argon narxida, ko'proq thinking; bizga kerak emas.
  `gemini-decision-1` (11-11) — Decisions API, kirish $0.10/1M, 0 output: yopiq tasniflar (moderatsiya-triaj, ha/yo'q tekshiruvlar) uchun
  arzon nomzod.
- **Gemini 2.5 deprecation (11-02):** `gemini-2.5-flash` **2026-12-01 dan `gemini-3.5-flash-lite`ga auto-route** (3.5 FL narxida, $0.30/$2.50 —
  2.5 Flash bilan bir xil); `gemini-2.5-pro` → `gemini-3.8-flash`. `gemini-2.5-flash-lite` deprecated EMAS. UzExam: OpenRouter
  `google/gemini-2.5-flash` (DTM varaqa AI-zaxira o'qish) — Google tomonida 12-01 dan boshqa model (3.5 Flash-Lite, `thinking_level`
  semantikasi) javob beradi; OpenRouter bu ID'ni qanday xizmat qilishi bu hujjatlardan ko'rinmaydi → 12-01 gacha zaxirani boshqa ID'ga
  o'tkazish/sinash tavsiya. `google/gemini-2.5-flash-lite` (Slides OCR) ta'sirlanmaydi.
- **TTS preview'lar** (`gemini-3.1-flash-tts-preview`, `gemini-2.5-*-preview-tts`): 11-17 dagi o'chish deprecations jadvalida
  **2026-12-18** ga surilgan (e'lonsiz). Lab-katalog 3.8 TTS'ga allaqachon ko'chgan (umumiy README #22).
- **Kichik:** Tier 2 spend-limit $200/10 daq; 3.5 Flash-Lite Batch cache $0.015 (Flex $0.02); Contributor tier endi faqat 4 Argon/Hydrogen;
  `gemini-embedding-2-preview` → `gemini-embedding-2` (11-06); Computer Use GA (10-30); Office/ODF kirishlari (11-05).
- **Rasm (badge/savol-rasmlari):** `gemini-nano-banana-2.1` narxi o'zgarmagan (1K $0.0336). `gemini-3.1-flash-lite-image` 1K narxi
  bir xil, lekin kirish $0.25 (vs $1.50) va thinking $1.50 (vs $7.50), default `minimal`, Search yo'q, faqat 1K — sifat A/B'dan keyin arzonroq.


### 2026-10-29 yangilanish (10-18 dan beri)
- **Model/narx:** yangi matn modeli, narx o'zgarishi va yangi deprecation yo'q. Prod'da mentor base/plus default'i hamon
  `gemini-3.7-flash` — so'rovlar avtomatik `gemini-3.8-flash`ga ketadi (narx bir xil $0.75/$3.75); ID'ni `gemini-3.8-flash`ga
  almashtirish (+ policy/ai_bench yorliqlari) hali kutilmoqda. Javobdagi `modelVersion`/`modelStatus` ni loglash routing'ni ko'rsatadi.
- **`store` default (2026-10-26):** 10-26 dan keyin yaratilgan paid loyihalarda generateContent/stream/batch so'rovlari AI Studio
  Logs'da default saqlanadi (55 kun; o'qitishga ketmaydi). `uzexam-bc26e` undan oldin yaratilgan → o'chiq (Logs → Settings'da bir
  marta tasdiqlang). Yangi loyiha ochsak — REST tanasiga top-level `"store": false` (`generationConfig` ichiga emas) yoki loyiha
  tugmasi. Vertex yo'liga taalluqli emas; Interactions API va `gemini-api` CLI hamma loyihada default saqlaydi (safety-and-data.md).
- **TTS preview'lar 2026-11-17 da o'chadi** (11-17: eng erta sana 2026-12-18 ga surilgan) (`gemini-3.1-flash-tts-preview`, `gemini-2.5-flash/pro-preview-tts`) — AI lab katalogida
  `gemini-3.8-flash-lite-tts` ($0.50/$6) yoki `gemini-3.8-flash-tts` ($0.50/$9; ikkalasi 2027-01-01 dan 2×) ga almashtiring.
  3.8 TTS unary javobi WAV (RIFF) — PCM'ni o'zimiz WAV'ga o'rasak, ikki sarlavha bo'ladi (audio-live.md).
- **Badge rasmlari:** `gemini-nano-banana-2.1` 1K ≈ $0.0336 vs `gemini-3.1-flash-image` (deprecated) $0.067 — 2× arzon. 2.1 default
  thinking `medium`, thinking/matn tokeni $7.50/1M (3.1 da $3) → `thinkingLevel: "minimal"`ni aniq bering (image-generation.md).
- **Boshqa:** Search grounding (Gemini 3+) standart 1,500 RPD/loyiha; 403 "outstanding balance" / "Payment needed" = billing qarzi
  (to'langach avtomatik tiklanadi), `models.list` 200 ≠ inference ishlaydi; REST `responseFormat.text.mimeType` — enum
  `APPLICATION_JSON` (`responseSchema` deprecated, lekin ishlaydi).

Bizning holat (metering bo'yicha): content_import — `gemini-3.8-flash`, ~5k chaqiruv/oy, 15M input token,
**0 cache read**, ~$52/oy. Mentor — `gemini-3.7-flash` / `gemini-3.5-flash-lite` / `gemini-3.8-flash`.
Biz **generateContent REST v1beta** ishlatamiz (`apps/assistant/providers.py`, `apps/mentor/llm.py`, `apps/content_import/*`).

### Hisob-kitob (3.8 Flash, Standard, 2026 intro narx $0.75 in / $3.75 out)
- O'rtacha prompt = 15M / 5k ≈ **3,000 token**. Input xarajati 15M × $0.75 = **$11.25**; qolgan ~$40.75 → taxminan
  **10.9M output+thinking token** (~2,170 / chaqiruv). Ya'ni hisobning **~78% i output/thinking**.
- **2027-01-01 dan 3.8 Flash narxi 2×** ($1.50 / $7.50) → xuddi shu hajm ≈ **$104/oy**.

### Top richaglar (raqamlar bilan)
1. **Batch API yoki Flex = −50%** barcha tokenlarga: hozir $52 → **~$26**; 2027 da $104 → ~$52. (batch.md)
2. **`thinkingLevel: "low"`** (3.8 Flash default `medium`; `minimal` → 400). Thinking output narxida va hisobning ~78% i —
   eng katta richag; ta'sirini `thoughtsTokenCount` bilan o'lchang. Kichik `maxOutputTokens` bilan emas, level bilan kamaytiring.
3. **Model**: `gemini-3.5-flash-lite` $0.30 / $2.50 (default `minimal` thinking, sana bo'yicha qimmatlash e'lon qilinmagan).
   Xuddi shu token hajmida ~$31.7/oy (Batch ~$15.9); thinking kamroq bo'lgani uchun amalda undan ham kam. Sifatni `ai_bench` bilan tekshiring.
4. **Media resolution** (OCR/rasmli importda): Gemini 3 da rasm default **1120 token**; `MEDIUM` 560 (−50%), `LOW` 280 (−75%).
   PDF native matn qatlami tokenlari bepul. Mayda matnli skan uchun HIGH qoldiring.
5. **Caching**: cache o'qish = input narxining 10% (−90%), lekin content_import'da input atigi ~$11 — maksimal tejash ~$10/oy.
   Mentor (uzun system prompt + tarix) uchun muhimroq.
6. **Priority** faqat Tier 2/3 va +75–100% — UzExam uchun kerak emas. Search grounding: 5,000 query/oy bepul, keyin $14/1,000.

### (a) Implicit caching bizga avtomatik qo'llanadimi? Nega 0 cache read?
- Ha, implicit caching 2.5+ barcha modellarda **default yoqilgan**, sozlash shart emas — lekin kafolatsiz va shartlari bor.
- **Asosiy sabab:** 3.8 Flash uchun implicit cache **minimal 4,096 input token** talab qiladi; bizning o'rtacha prompt
  ~3,000 token — chegaradan past, shuning uchun hit bo'lishi mumkin emas. Qo'shimcha sabablar: o'zgaruvchan ma'lumot
  prompt boshida bo'lsa prefiks mos kelmaydi; bir xil prefiksli so'rovlar "qisqa vaqt ichida" kelishi kerak.
- Nima qilish kerak:
  1. Statik qismni (system instruction, qoidalar, sxema tavsifi, few-shot misollar) **bayt-ma-bayt bir xil** qilib promptning
     **boshiga**, o'zgaruvchan kontentni (savol matni, rasm) **oxiriga** qo'ying; boshida vaqt/ID/hisoblagich bo'lmasin.
  2. Statik prefiks ≥ 4,096 tokenga yetmasa, cache'ga urinmang — buning o'rniga **bir so'rovda bir nechta item** (masalan
     5–10 savol) yuborib instruksiyani amortizatsiya qiling yoki Batch/Flex ishlating.
  3. Explicit cache (`cachedContents`, faqat generateContent v1beta) — faqat katta statik kontekst (bir necha 10k token) ko'p
     marta ishlatilsa; saqlash $0.50/1M/soat (2027 dan $1.00).
  4. Tekshirish: `usageMetadata.cachedContentTokenCount` (metering allaqachon o'qiydi — `apps/content_import/metering.py`).
  5. 3.5 Flash-Lite uchun min token hujjatda ko'rsatilmagan — o'lchab ko'ring. Mentor'da system prompt boshidagi dinamik
     maydonlar (balans, kvota, sana) ni oxiriga ko'chirish hit-rate'ni oshiradi.

### (b) Batch API content_import uchun mosmi? Tejash
- **Ha, oflayn import/regeneratsiya/tarjima uchun mos** (interaktiv emas): 50% arzon, SLO 24 soat (ko'pincha tezroq),
  48 soatda tugamasa `EXPIRED`. Kirish: inline (< 20 MB) yoki JSONL (≤ 2 GB, Files API orqali), har qator `key` bilan.
  Natijalar 6 hafta saqlanadi; `batch.succeeded` webhook; yaratish idempotent emas (qayta yubormang).
- Tejash: hozir ~$26/oy, 2027 dan ~$52/oy (Standard'ga nisbatan). Batch ichida ham `cached_content` mumkin.
- **Cheklov:** Tier 1 da 3.8 Flash uchun **3M enqueued token** (barcha faol job'lar) ≈ ~1,000 ta 3k-tokenli so'rov bir vaqtda →
  oylik 15M ni ≥ 5 bo'lakka bo'ling (Tier 2 da 400M). Bir vaqtda ≤ 100 batch.
- Alternativa — **Flex** (`"service_tier": "flex"`, v1beta): o'sha −50%, kod deyarli o'zgarmaydi, sinxron; lekin 503/429 bo'lishi mumkin,
  server standartga o'tkazmaydi, timeout ≥ 600 s, umumiy rate limitga kiradi. Ketma-ket CLI quvurlari uchun eng oson yo'l.
- UzExam qoidasi: `meter_call` har pullik urinishdan **oldin** — batch/flex narxi (50%) bilan yozilishi uchun metering'ga
  service tier qo'shilishi kerak (noma'lum narxni nol deb yozmang).

### (c) Bizning model ID'lariga ta'sir qiluvchi deprecation'lar
| Model | Holat | Ta'siri |
|---|---|---|
| `gemini-3.7-flash` | **2026-10-08 dan deprecated**; endpoint o'chmaydi, so'rovlar **avtomatik `gemini-3.8-flash`ga** yo'naltiriladi | Mentor base/plus "3.7 Flash" yorlig'i noto'g'ri — aslida 3.8 Flash javob beradi (narx bir xil $0.75/$3.75). ID'larni `gemini-3.8-flash`ga almashtiring, policy/ai_bench yorliqlarini yangilang |
| `gemini-3.8-flash` | GA 2026-09-02, shutdown e'lon qilinmagan (11-17) | **Narx 2027-01-01 dan 2×** (11-17 da o'zgarmagan). `minimal` thinking xato |
| `gemini-4-argon` | GA 2026-10-13, shutdown e'lon qilinmagan | **Intro 2026-11-30 da tugaydi → $4/$20** |
| `gemini-2.5-flash` (OpenRouter orqali) | **deprecated 11-02; 2026-12-01 dan → 3.5 Flash-Lite auto-route** | DTM varaqa AI-zaxira — sinash/almashtirish |
| `gemini-3.5-flash-lite` | GA 2026-07-21, shutdown e'lon qilinmagan, narx o'zgarishi e'lon qilinmagan | Xavfsiz; default `minimal` |
| Umumiy (3.6+ va kelajak) | `temperature`, `top_p`, `top_k` **deprecated va e'tiborsiz** (kelajakda 400); `candidateCount` yo'q; prefilled model turn → 400; `responseSchema/responseMimeType` → `responseFormat` (deprecated); 3.x da `thinkingBudget` o'rniga `thinkingLevel` | `apps/assistant/providers.py` `temperature` yuboradi — samarasiz, kelajakda xato beradi |

Koddagi boshqa havolalar (grep, tirik yo'l ekanini tekshiring): `imagen-4.0-*` — **2026-08-17 da o'chgan**;
`gemini-3.1-flash-tts-preview`, `gemini-2.5-*-preview-tts` — eng erta **2026-12-18** (10-29 da 11-17 edi; → `gemini-3.8-flash(-lite)-tts`);
`gemini-3.1-flash-image` — deprecated (→ `gemini-nano-banana-2.1`, 1K rasm $0.0336 vs $0.067); `gemini-2.5-flash-image` —
2027-03-15; `gemini-3.1-flash-lite` — 2027-05-07; `gemini-2.5-flash`/`-pro` — 2026-12-01 dan auto-route (3.5 FL / 3.8 Flash); `gemini-2.5-flash-lite` —
sanasiz, faqat ilgari ishlatgan loyihalarga ochiq.

### Boshqa muhim faktlar
- Interactions API endi tavsiya etiladi, generateContent "legacy", lekin to'liq qo'llanadi; **explicit cache va Batch faqat generateContent'da**.
- Rate limit **loyiha** bo'yicha; RPD Pacific yarim tunida (Toshkent 12:00/13:00) yangilanadi; Tier 1 spend limit $10 / 10 daqiqa,
  oylik cap $250. Prepay balans $0 → shu billing hisobidagi **barcha kalitlar 402**.
- generateContent'da kunlik va daqiqalik 429 bir xil `RESOURCE_EXHAUSTED` — farqni `error.details` dan o'qish kerak (hujjatlanmagan).
- Free tier ma'lumotlari o'qitishga ketadi — prod'da faqat paid kalit.
- Uzbek: TTS (Northern Uzbek), Transcribe (`uz-UZ`), Live API (`uz`) qo'llaydi; Uzbekistan mavjud hududlar ro'yxatida.

## Sources (asosiy)
- https://aistudio.google.com/llms.txt (2026-11-17)
- https://aistudio.google.com/docs/changelog
- https://aistudio.google.com/docs/deprecations
- https://aistudio.google.com/docs/pricing
- https://aistudio.google.com/docs/whats-new-gemini-4-hydrogen
- https://ai.google.dev/gemini-api/docs/llms.txt
- https://ai.google.dev/api/llms.txt
- https://aistudio.google.com/docs
- https://ai.google.dev/gemini-api/docs/pricing
- https://ai.google.dev/gemini-api/docs/models
- https://ai.google.dev/gemini-api/docs/caching
- https://ai.google.dev/gemini-api/docs/generate-content/caching
- https://ai.google.dev/gemini-api/docs/batch-api
- https://ai.google.dev/gemini-api/docs/flex-inference
- https://ai.google.dev/gemini-api/docs/deprecations
- https://ai.google.dev/gemini-api/docs/changelog
- https://ai.google.dev/gemini-api/docs/rate-limits
- https://ai.google.dev/gemini-api/docs/generate-content/thinking
- https://ai.google.dev/gemini-api/docs/generate-content/media-resolution
- https://ai.google.dev/gemini-api/docs/whats-new-gemini-3.6
- https://ai.google.dev/gemini-api/docs/whats-new-gemini-3.8
- https://ai.google.dev/gemini-api/docs/logs-datasets
- https://ai.google.dev/gemini-api/docs/logs-policy
- https://ai.google.dev/gemini-api/docs/cli
- https://ai.google.dev/api/generate-content

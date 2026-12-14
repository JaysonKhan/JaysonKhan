# xAI Grok API — ichki bilim bazasi (UzExam)

**Holat: 2026-11-17** (10-18 da to'liq yig'ilgan; 10-29 da qisman; 11-17 da manifest'dagi 119 sahifa `.md` sifatida qayta hash'landi — 35 o'zgargan, 84 bir xil; o'zgarganlar va yangi Watermarking sahifasi o'qildi; manifest 120 yozuv). Manba: https://docs.x.ai (provayder o'zini **SpaceXSI** deb ataydi; API `https://api.x.ai/v1`).
Faqat "API", "API Reference" bo'limlari va 3 ta Cookbook misoli o'qilgan (119 yozuv, `manifest.json`). Grok Build (CLI), Grok Bot, grok.com va X Subscription bo'limlari — iste'molchi mahsulotlari, backend integratsiyasiga aloqasi yo'q, o'qilmagan.
Matnlar o'z so'zlarimiz bilan qisqartirilgan; aniq raqam/parametr nomlari hujjatdagidek.
Video kichik sahifalari, SIP, S2S prompting guide va Management/Collections/Files reference sahifalari faqat ko'zdan kechirilgan (UzExam uchun ikkinchi darajali).

## Indeks
| Fayl | Mavzu |
|---|---|
| [models-and-pricing.md](models-and-pricing.md) | modellar, narxlar, long-context, tool/rasm/ovoz narxlari, `cost_in_usd_ticks`, retire jadvali |
| [caching.md](caching.md) | avtomatik prompt cache, `x-grok-conv-id` / `prompt_cache_key`, usage maydonlari, cookbook o'lchovlari (128-blok, vaqt-tuzog'i, compaction narxi) |
| [batch.md](batch.md) | Batch API (−20%, qaysi modellar, grok-4.7 hujjat-ziddiyati), JSONL, limitlar, cookbook kuzatuvlari, deferred/async |
| [structured-output.md](structured-output.md) | `response_format` / `text.format`, JSON Schema qo'llovi, regex |
| [function-calling.md](function-calling.md) | client tool'lar, `tool_choice`, sxema qoidalari, reasoning bilan loop |
| [tools-search.md](tools-search.md) | web_search, x_search, code execution, collections/files, MCP, citations, eski Live Search |
| [reasoning.md](reasoning.md) | `reasoning_effort`, encrypted reasoning, timeout, sampling cheklovi, effort-eval usuli |
| [multimodal.md](multimodal.md) | rasm tushunish, Imagine rasm/video, Files API |
| [voice.md](voice.md) | TTS, STT, Speech-to-Speech, custom voices (o'zbek yo'q!) |
| [rate-limits-errors.md](rate-limits-errors.md) | tierlar, RPS/TPM, status kodlar, retry |
| [compatibility.md](compatibility.md) | OpenAI/Anthropic mosligi, SDK'lar, Vertex/Foundry, endpointlar |
| [regions-and-data.md](regions-and-data.md) | US endpoint, saqlash, ZDR, maxfiylik, output watermarking (11-17) |
| [latency-and-advanced.md](latency-and-advanced.md) | streaming, priority, WebSocket, compaction, custom moderation (`guidelines`), deferred, multi-agent |
| [changelog.md](changelog.md) | release notes xulosasi |
| `manifest.json` / `_manifest.py` | o'qilgan sahifalar ro'yxati + sha256 (whitespace siqilgan `.md` matn) va uni hisoblovchi skript |

## UzExam uchun eng muhim

Bizda `grok-4.7` narx jadvalida ($2 / $0.50 kesh / $6) va kamdan-kam ishlatiladi: insho baholash va mentor uchun zaxira. Hozirgi sim (`apps/content_import/provider_protocols.py`): **Chat Completions**, `max_tokens`, `reasoning_effort` (`low`, quality rejimida `high`), keshlash header'i yo'q, `cost_in_usd_ticks` o'qilmaydi.

### 2026-11-17 yangilanish
- **grok-4.7 o'zgarmagan:** $2 / $0.50 / $6 (<200k), $4 / $1 / $12 (≥200k), Batch −20 % ($1.60 / $0.40 / $4.80; cookbook «grok-4.7 batch'ni qabul qilmaydi» ziddiyati ham o'zgarmagan — API'da sinalmagan), Tier 0 150 RPS / 50M TPM; `models/grok-4.7`, `batch-api`, prompt-caching, Chat Completions/Responses reference sahifalari 10-29 bilan bayt-aniq bir xil. Yangi matn modeli (grok-4.8 / grok-5) **yo'q**, grok-4.7/4.6 uchun retire sanasi yo'q. Chat Completions «legacy» va `max_tokens` deprecated holati o'zgarmagan, sunset sanasi yo'q.
- **11-02 retire bajarildi:** `grok-imagine-image-quality` (va `-pro`) → `grok-imagine-image-2.0-low`; pricing/limit jadvallaridan olib tashlandi. Bizga ta'sir yo'q (bu slug'lar ishlatilmaydi).
- **Yangi: Output Watermarking** — matn uchun default o'chiq (Console'da jamoa admini har model uchun yoqadi; `x-watermark` header), audio (TTS/S2S) uchun default yoqiq. Narx qo'shimchasi aytilmagan; bizning chaqiruvlarga ta'siri yo'q (`regions-and-data.md`).
- Grok Voice / STT: o'zbek tili hali yo'q.

### 2026-10-29 yangilanish
- **grok-4.7 o'zgarmagan:** $2 / $0.50 / $6 (<200k), $4 / $1 / $12 (≥200k), default effort `high`, Tier 0 150 RPS / 50M TPM; deprecation yoki retire sanasi yo'q (grok-4.6 uchun ham); 10-18 dan beri yangi matn modeli chiqmagan.
- **Batch tuzatish:** 10-18 KB «grok-4.7 batch'ni qabul qilmaydi» — o'sha kungi model sahifasiga mos edi. 10-29 da pricing va `models/grok-4.7` «Supported, −20%» deydi (4.6 / 4.5 ham) → $1.60 / $0.40 / $4.80. Biroq 10-05 sanali ikki cookbook misoli hali «qabul qilmaydi» deydi. API'da sinalmagan — offline grok-4.7 ishidan oldin 1 so'rovli sinov batch (dalillar: `models-and-pricing.md` «Batch holati»).
- **Bizning yo'l ishlayveradi:** Chat Completions (legacy; «yangi integratsiyalar Responses'ga») va `max_tokens` ([DEPRECATED] → `max_completion_tokens`, default 128 000) reference'da hamon bor, sunset sanasi yo'q; Chat'dagi `reasoning_effort` o'zgarmagan. Yangi: server `temperature` ni ≤ 1 ga, `top_p` ni ≤ 0.95 ga jim qisadi (`reasoning.md`).
- **`guidelines` — moderatsiya opsiyasi** (Chat va Responses): `nsfw` / `violence` / `profanity` → `decline`; qo'shimcha narx aytilmagan; multi-agent, deferred va (tool'siz so'rovda) `stop` / `n > 1` bilan 400. Hozir ishlatmaymiz (`latency-and-advanced.md`).
- Kesh (cookbook): 128-tokenlik bloklar; system prompt boshidagi vaqt narxni 2.2–2.9× oshiradi; `prompt_cache_key` hitni ehtimolroq qiladi, kafolat emas (kalitsiz ham 64–95%).
- Long-context 2× qoidasi `grok-4.3` ga ham tegishli (≥200k: $2.50 / $0.40 / $5) — 10-18 KB'da tushib qolgan edi.
- Voice: `grok-voice-3.0` (narx o'sha, 2.0 deprecated), `grok-voice-transcribe-1.0` 10-02 da EOL → 2.0; o'zbek tili hali hech bir ro'yxatda yo'q.

### 1. Narxni kamaytiradigan Grok imkoniyatlari (ta'sir bo'yicha tartiblangan)
| # | Imkoniyat | Raqam | Bizda qilinadigan ish |
|---|---|---|---|
| 1 | **Prompt cache** — avtomatik, yozish bepul, lekin **sticky routing kerak** | cached input $0.50 vs $2.00 (**−75%**); TTFT ham qisqaradi | Har chaqiruvga `x-grok-conv-id: <hash(user_id, conversation/essay id)>` header (yoki body `prompt_cache_key`). Hujjat: kalitsiz so'rov ko'pincha "cache-cold" serverga tushadi (cookbook o'lchovi yumshoqroq: kalitsiz ham 64–95% hit). Statik system prompt + rubrikani boshiga, o'zgaruvchilarni oxiriga. `prompt_tokens_details.cached_tokens` ni monitoring qiling. |
| 2 | **Reasoning effort** | grok-4.7 default **high**, o'chirib bo'lmaydi; reasoning $6/1M output narxida va `max_completion_tokens` uni **cheklamaydi** | `low` ni saqlang (zaxira yo'lida 40 s mentor byudjeti ham shuni talab qiladi). `high`/`xhigh` faqat ataylab. Effort'ni har so'rovda aniq yuborish — hozir shunday. |
| 3 | **Long-context chegarasi** | prompt **≥200k** bo'lsa BUTUN so'rov 2× (grok-4.7: $4/$1/$12; grok-4.3: $2.50/$0.40/$5) | Bizda allaqachon hisobga olingan (`ai_bench.py`); kontekstni <200k da ushlang. |
| 4 | **Arzonroq model**: `grok-4.3` | $1.25 / $0.20 / $2.50 — input 1.6×, output **2.4×**, kesh 2.5× arzon; `reasoning_effort: "none"` bor; 1M kontekst (≥200k da 2×); Batch −20% | ⚠️ Inv. 64 ("5.5/GPT-6 avlodidan past modelga yangi chaqiruv yo'q") bilan zid bo'lishi mumkin — faqat egasi qarori bilan va sifat-bench'dan keyin. |
| 5 | **Batch API** | 10-29 hujjat: grok-4.7 / 4.6 / 4.5 / 4.3 / 4.20 uchun −20% (grok-4.7: $1.60/$0.40/$4.80); ⚠️ cookbook hali «grok-4.7 yo'q» deydi | Offline grok-4.7 ishi bo'lsa — avval 1 so'rovli sinov batch; tasdiqlansa −20% va rate limitdan tashqari. Regen grok-4.3 da bo'lsa ham batch. |
| 6 | **Aniq xarajat** — `usage.cost_in_usd_ticks` | 1 USD = 10^10 tick, chegirma va tool'lardan keyingi haqiqiy summa | `meter_call` taxminini chaqiruvdan keyin shu bilan solishtirish (reconciliation). Streaming'da `stream_options.include_usage: true` (bizda bor). |
| 7 | **Nimani yoqmaslik kerak** | Priority 2×, US endpoint +10%, `web_search` $5/1k, `x_search` $5/1k post, fayl biriktirish → avtomatik `attachment_search` $5/1k, MCP tool ta'riflari kontekstni shishiradi | Hozir hech biri ishlatilmaydi — shunday qolsin. |
| 8 | **Compaction / WebSocket** | uzun suhbatda input kamayadi; WS ~20% past kechikish | Mentor zaxira yo'li qisqa — hozircha kerak emas. |

Qo'shimcha gotchalar bizning kod uchun:
- **Chat Completions deprecated** (legacy): shifrlangan reasoning maydoni yo'q → ko'p turli suhbatda oldingi fikrlash yo'qoladi va hujjatga ko'ra reasoning'ni qaytarmaslik keshni buzishning №1 sababi. Uzoq muddatda Responses API'ga o'tish (`messages`→`input`, `max_tokens`→`max_output_tokens`, `reasoning_effort`→`reasoning.effort`, header→`prompt_cache_key`). `store: false` qo'ying (default `true` — javob 30 kun saqlanadi).
- `max_tokens` Chat'da **deprecated** → `max_completion_tokens`. Ikkalasi ham faqat ko'rinadigan matnni cheklaydi.
- Reasoning modellarda `stop`, `presence_penalty`, `frequency_penalty` → **xato**. Tavsiya: `temperature 0.7`, `top_p 0.95`; 2026-10 reference'iga ko'ra server temperature'ni ko'pi bilan 1 ga, top_p'ni 0.95 ga qisadi.
- Rate limit muammo emas: grok-4.7 Tier 0 = 150 RPS / 50M TPM.
- Usage-guideline buzilishi undiriladi (Responses'da generatsiyadan oldin ushlansa $0.05). `safety_identifier` = foydalanuvchi ID xeshi yuborilsa, buzilish API kalitimizga emas, o'sha userga yoziladi.
- Rasm-kirish faqat jpg/png, ≤20 MiB. Ovoz: **o'zbek tili TTS/STT/S2S ro'yxatlarida yo'q** (bizning `bench_compatible.py` izohi to'g'ri).
- `grok-imagine-image-2.0` default `quality: auto` (generatsiyada low) — "serve qilingan sifat bo'yicha" undiriladi; `image_pricing.py` dagi flat $0.04 jadval narxiga mos, lekin `GET /v1/models/grok-imagine-image-2.0` `pricing[]` (sifat×resolution) bilan tekshirib turing.

### 2. `grok-4.7` uchun deprecation holati
- **2026-11-17 holatiga ham hech qanday deprecation yoki retire sanasi e'lon qilinmagan** (10-18 va 10-29 da ham yo'q edi). grok-4.7 — 2026-09 da chiqqan joriy flagman, `/developers/models` "hamma narsa uchun Grok 4.7" deydi. Alias (`-latest`) yo'q — slug barqaror.
- Retire siyosati namunasi (05-15 va 11-02 hodisalari): slug o'chirilmaydi, **yangi modelga redirect** qilinadi va **yangi model narxida** undiriladi; ogohlantirish ~60 kun oldin release notes'da. Shuning uchun `changelog.md` ni kuzatib boring (`tools/sync_docs.py grok_api`).
- Bizga tegadigan atrofdagi eskirishlar: Chat Completions endpoint (legacy, ishlaydi), `max_tokens` parametri, Anthropic-mos `/v1/messages` (to'liq deprecated — biz ishlatmaymiz), `grok-imagine-image-quality` 2026-11-02 da retire qilindi (biz ishlatmaymiz — `grok-imagine-image` va `-2.0` ta'sirlanmagan), `grok-voice-transcribe-1.0` (10-02 da EOL; biz 2.0 damiz), `grok-voice-2.0` (deprecated, retire sanasi yo'q).
- "Grok 4.7 Fast" ommaviy API'da YO'Q (faqat Cursor/Grok Build).

## Yangilash
`python3 docs/ai_apis/tools/sync_docs.py grok_api` — o'zgargan sahifalarni ko'rsatadi; o'sha sahifalarni qayta o'qib, mavzu fayli + `changelog.md` + `manifest.json` (`_manifest.py`) yangilanadi. Hujjat `.md` versiyalari: har sahifa URL'iga `.md` qo'shing; to'liq ro'yxat `https://docs.x.ai/llms.txt`.

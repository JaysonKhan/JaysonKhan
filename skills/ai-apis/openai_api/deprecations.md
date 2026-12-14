# Deprecation'lar (OpenAI API)

> Holat: **2026-11-17** (10-29 dan keyin: **`gpt-image-2` → 2027-02-10** (e'lon 11-10), `gpt-5.5-cyber-preview` → 2027-02-01 (e'lon 11-05); gpt-5/o3 to'plamining tavsiya etilgan almashtirishlari 6.1/6-oilaga o'zgardi; rasm-almashtirish 2.6). Dasturiy tekshiruv: `GET /v1/models` (yoki `GET /v1/models/{id}`) — ixtiyoriy `shutdown_date` maydoni (`YYYY-MM-DD` yoki `null`).
> Ogohlantirish muddatlari: GA modellar ≥6 oy; maxsus variantlar (chat-latest, codex, deep-research) **va rasm-generatsiya modellari** ≥3 oy; `preview` modellari ~2 hafta.
> «Legacy» = yangilanmaydi, kelajakda deprecate bo'lishi kutiladi.

## Bizning asosiy modellarimiz
| Model | Holat |
|---|---|
| `gpt-6.1-sol` | Faol, deprecation yo'q (11-17); `gpt-5`, `o3`, `gpt-5-pro`, `o3-pro` ning rasmiy almashtiruvchisi |
| `gpt-6.1-terra` | Faol (2026-10-26), «Featured»; `gpt-5-mini` almashtiruvchisi |
| `gpt-6.2-astra` / `gpt-6.2-sol` | Yangi (2026-11-17), faol |
| `gpt-5.6-sol` / `-terra` / `-luna` | Faol, deprecation yo'q (11-17). 5.6-sol **promo $4/$20 endi 2026-11-30 gacha** (10-29 da «kamida 11-21»); keyingi narx yozilmagan |
| `gpt-6-luna` | Faol, deprecation yo'q; «Featured»; GPT-4o/4.1, `gpt-5-nano`, `gpt-5.4-nano` almashtiruvchisi |
| `gpt-6-sol` | Faol; model sahifasi «yangi Sol — `gpt-6.1-sol`» deydi (kesh read 0.20 → 0.10) |
| `gpt-6-astra` | Faol, deprecation yo'q; vorisi `gpt-6.2-astra` ($8/$40, arzonroq) |
| `gpt-image-2` | **Deprecated (11-10) → 2027-02-10**, almashtirish `gpt-image-2.6-sunburst` / `-flare` |

## Kelgusi shutdown'lar (sana bo'yicha)
| Sana | Nima | Almashtirish |
|---|---|---|
| (hozir) → 2026-11-30 | Evals dashboard/API/graderlar — read-only, 11-30 da o'chadi | Promptfoo |
| 2026-11-30 | Agent Builder, `v1/prompts` (reusable prompts) | promptni kodga; Agents SDK yoki ChatGPT Workspace Agents (ChatKit qoladi) |
| 2026-12-01 | `gpt-image-1-mini`, `gpt-image-1.5`, `chatgpt-image-latest` | `gpt-image-2.6-sunburst` / `-flare` (10-29 da 2.5 edi) |
| **2026-12-11** | `gpt-5` / `gpt-5-2025-08-07` → `gpt-6.1-sol`; `gpt-5-mini(-2025-08-07)` → `gpt-6.1-terra`; `gpt-5-nano(-…)` → `gpt-6-luna`; `gpt-5-pro(-2025-10-06)`, `o3-pro(-2025-06-10)` → `gpt-6.1-sol` + `reasoning.mode: pro` (Responses); `o3(-2025-04-16)` → `gpt-6.1-sol` | 10-29 da almashtirish `gpt-5.6-*` edi; alias'lar ham (`gpt-5`, `o3`) o'chadi |
| 2027-01-06 | `tts-1`, `tts-1-hd`, `gpt-4o-mini-tts-2025-03-20`, `-2025-12-15` | `gpt-realtime-2.1-mini` |
| 2027-01-06 | Fine-tuning: faol mijozlar ham yangi job yarata olmaydi | (inference base model o'chguncha) |
| 2027-01-14 | `gpt-4o-2024-08-06`, `gpt-4o-2024-11-20`, `gpt-4o-mini-2024-07-18`, `gpt-4.1-2025-04-14`, `gpt-4.1-mini-2025-04-14` | `gpt-6-luna` |
| 2027-01-20 | `gpt-4o-mini-transcribe-2025-03-20` | `gpt-4o-mini-transcribe-2025-12-15` |
| 2027-01-20 | `gpt-realtime`, `gpt-audio`, `gpt-4o-audio`, `gpt-4o-realtime`, `gpt-realtime-mini`, `gpt-audio-mini`, `gpt-4o-mini-realtime`, `gpt-4o-mini-audio` | `gpt-realtime-2.1(-mini)`, `gpt-audio-1.5` |
| 2027-02-01 | `gpt-5.5-cyber-preview` (e'lon 11-05) | eng kuchli ruxsatli cyber model |
| **2027-02-10** | **`gpt-image-2`, `gpt-image-2-2026-04-21`** (e'lon 11-10) | `gpt-image-2.6-sunburst` / `-flare` |
| 2027-02-26 | `whisper-1`, `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, `gpt-4o-transcribe-diarize`, `/v1/audio/translations` | `gpt-transcribe` / `gpt-live-transcribe`; `v1/realtime/translations` |
| 2027-04-01 | `gpt-5.3-codex`, `gpt-5.1` (→ `gpt-6-sol`), `gpt-5.4-nano` (→ `gpt-6-luna`) | |

## Yaqinda o'chganlar
**2026-10-23:** `gpt-3.5-turbo(-0125)`, `gpt-4(-0613)`, `gpt-4-turbo`, `gpt-4-1106-preview`, `gpt-4o-2024-05-13`, `gpt-4.1-nano`, **`gpt-image-1`**, `o1`, `o1-pro`,
`o3-mini`, `o4-mini`, `ft-o4-mini` (shu bazali fine-tune'lar ham) → `gpt-5.6-terra` / `-sol` / `-luna`; rasm → `gpt-image-2.5-sunburst` / `-flare`.
Hujjatda bu to'plam va `gpt-5.4-cyber` endi «Past deprecations» bo'limida.
2026-07-23: `computer-use-preview`, `gpt-4o(-mini)-search-preview`, `gpt-5-chat-latest`, `gpt-5(.1)-codex*`, `gpt-5.1-chat-latest`, `o3/o4-mini-deep-research`, `gpt-5.2-codex`.
2026-08-10: `gpt-5.2/5.3-chat-latest`. 2026-08-26: **Assistants API**. 2026-09-24: Videos API / Sora 2. 2026-09-28: `gpt-3.5-turbo-instruct`, `babbage-002`, `davinci-002`, `gpt-3.5-turbo-1106`.
2026-10-01: `gpt-5.4-cyber`. 2026-05-12: DALL·E 2/3, Realtime Beta.

## UzExam kodida uchragan ID'lar (2026-10-18 grep, `uzexam/backend/apps`; 10-29 da qisman qayta ko'rildi)
- `apps/organizations/assistant.py` — `gpt-image-1` 10-18 da rasm zinasidan olingan (endi `gpt-image-2.5-flare` → `gpt-image-2`); model 2026-10-23 da o'chdi.
  ⚠️ `OPENAI_IMAGE_MODEL` sozlamasida `gpt-image-1` qolgan bo'lsa, har chaqiriq xato beradi. `image_pricing.py` dagi narx qatori — faqat tarix.
- `apps/organizations/migrations/0020…` — B2B assistant tanlovida `gpt-4o`, `gpt-4o-mini` (snapshot'lari 2027-01-14 da o'chadi; alias qaysi snapshotga yo'nalishini model sahifasida tekshiring).
- `apps/content_import/ai_bench.py`, `bench_prices.py` — `tts-1`, `tts-1-hd`, `gpt-4o-mini-tts` (2027-01-06), `whisper-1`, `gpt-4o(-mini)-transcribe` (2027-02-26; ai_bench'da allaqachon «DEPRECATED» belgisi bor),
  `gpt-4o-mini-2024-07-18` alias (2027-01-14).
- `gpt-6.1-sol`, `gpt-6.1-terra`, `gpt-5.6-*`, `gpt-6-luna`, `gpt-6-astra`, `gpt-6-sol`, `gpt-image-2.5-*`, `gpt-transcribe` — xavf yo'q (11-17).
  `gpt-5.6-sol` uchun xavf faqat narxda (promo 11-30 da tugaydi).
- ⚠️ **`gpt-image-2`** (badge-art, `organizations/assistant.py` zinasining ikkinchi pog'onasi) — **2027-02-10 da o'chadi**; zinaga `gpt-image-2.6-flare` qo'yish kerak (narx bir xil).

## Sources
- https://developers.openai.com/api/docs/deprecations
- https://developers.openai.com/api/docs/changelog
- https://developers.openai.com/api/docs/pricing
- https://developers.openai.com/api/docs/models
- https://developers.openai.com/api/docs/guides/image-generation (`gpt-image-1` 2026-10-23 da o'chgani)
- https://developers.openai.com/api/docs/models/gpt-image-2 (Status: Deprecated)

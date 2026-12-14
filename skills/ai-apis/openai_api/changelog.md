# OpenAI API changelog — qisqa xronologiya (2025-12 … 2026-11-17)

> Holat: **2026-11-17** (rasmiy changelog'ning oxirgi yozuvi — 2026-11-17). UzExam uchun muhimlari **qalin**.
> Ushbu bilim bazasining o'z o'zgarish tarixi pastda.

## 2026-11
- **11-17 — `gpt-6.2-astra` ($8 / cached $0.40 / out $40) va `gpt-6.2-sol` ($2 / $0.10 / $10)** — Responses va Chat Completions (toollar faqat Responses),
  effort `none` rad etiladi, kesh read 0.05×, Batch bor, **Flex yo'q**, Ultrafast 3× (2027-02-28 gacha, keyin 6×). Prefiks o'zgarsa reasoning itemlari tashlanadi.
  `guides/latest-model` endi «Using GPT-6.2».
- **11-17 — Background completion windows** (Responses, public beta; 6.2 Astra/Sol, 6.1 Terra, 6 Luna): `2h` −30 %, `8h` −40 % (Standard'dan).
- 11-16 — `omni-moderation-csam-latest` (tasdiqlangan tashkilotlar, bepul).
- **11-10 — (deprecations sahifasi) `gpt-image-2` deprecated → 2027-02-10**, almashtirish `gpt-image-2.6-*`.
- 11-05 — `gpt-6-cyber` (Daybreak); `gpt-5.5-cyber-preview` → 2027-02-01.
- **11-04 — `gpt-image-2.6-sunburst` / `-flare`**: `complexity`, SVG va animatsion GIF chiqishi; 2.5/2.6 da markup-guided edit. Narx 2.5 bilan bir xil.
- 11-02 — GPT-Live: chiquvchi SIP qo'ng'iroqlar hamma tashkilotlar uchun.
- (sana ko'rsatilmagan, 10-29 → 11-17 orasida) `gpt-5.6-sol` promo-narxi «2026-11-30 gacha» ga uzaytirildi; gpt-5/o3 (12-11) almashtirishlari `gpt-6.1-sol`/`-terra`/`gpt-6-luna` ga o'zgartirildi.

## 2026-10
- 10-30 — Agents API: sessiyada toollarni yangilash, fon compaction default (`compaction.async`), `experimental.time_awareness`, `review: "auto_review"`.
- 10-30 — `gpt-6-rosalind` (life sciences, trusted access).
- 10-28 — ChatGPT Pro/Business obunachilari oyiga $500 gacha bepul API-kredit oladi (o'zi egasi bo'lgan API tashkilotiga ulanadi; `rate-limits-errors.md`).
- **10-26 — `gpt-6.1-terra` chiqdi**: $1 / cached $0.05 / write $1.25 (12h: $2.50) / out $5; vizual tahlil, aniq computer use, tabiiy yozuv;
  Responses va Chat Completions (toollar faqat Responses), effort `none`…`max`, 1.05M kontekst.
- 10-23 — (deprecations sahifasi) 04-22 da e'lon qilingan eski modellar o'chdi: `gpt-image-1`, `o1`, `o1-pro`, `o3-mini`, `o4-mini`, `gpt-4-turbo`, `gpt-3.5-turbo` va b.
- **10-22 — Decisions API GA** (`gpt-6-luna`): umumiy input uchun prompt caching, savol ko'rsatmalarida rasm, `input_json`, so'rovga 400 savol (beta'da 200).
- 10-21 — Platform settings'da loyiha qaysi service tier'lardan foydalanishini tanlash; tashkilot darajasida barcha loyihalar uchun cheklash (`400 service_tier`).
- **10-20 — Responses API'da 12 soatlik prompt caching**; 12h cache write = input narxining 2.5× (`prompt-caching.md`).
- 10-16 — GPT-Live: prompt-to-voice (matndan ovoz yaratish, bepul), 9 yangi tabiiy ovoz (de/fr/hi/ja/ko).
- 10-16 — Agents API: hosted sandbox'larda Artifact SDK va jadval/taqdimot/Word skill'lari; Agents API'da Ultrafast (`agent.service_tier: "ultrafast"`).
- 10-15 — GPT-Live ichida Decisions integratsiyasi.
- **10-14 — GPT-4o / 4o-mini / 4.1 / 4.1-mini snapshot'lari deprecated → 2027-01-14, almashtirish `gpt-6-luna`.**
- 10-09 — Agents API: hosted sandbox'ni sessiyaga ulashdan oldin isitish (prewarm); sandbox compute endi faqat faol turnlarda undiriladi.
- **10-08 — `gpt-6.1-sol` uchun Ultrafast** (`service_tier: "ultrafast"`, 6× narx, US+EU residency).
- 10-07 — `chat-latest` yangilandi.
- **10-06 — Decisions API (beta, `gpt-6-luna`, ~10× tez, faqat input $0.10/1M). Usage tier'lar 5 → 3 (Build/Launch/Grow).**
- 10-05 — Org sozlamalarida HIPAA/BAA oqimi.
- **10-01 — deprecation: `gpt-5.3-codex`, `gpt-5.1`, `gpt-5.4-nano` → 2027-04-01; TTS (`tts-1`, `tts-1-hd`, `gpt-4o-mini-tts*`) → 2027-01-06.**

## 2026-09
- 09-29 — Agents API'da computer use. **`gpt-6.1-sol` chiqdi** ($2 / cached $0.10 / write $2.50 / out $10; multi-agent beta). `gpt-6-astra` uchun Ultrafast.
- 09-25 — `gpt-6-sol`/`gpt-6-luna` rasm-enkoder xatosi tuzatildi (rasm evallarini qayta yurgizish tavsiya).
- **09-22 — `gpt-6-sol` ($2/$0.20/$10) va `gpt-6-luna` ($0.10/$0.01/$0.50) chiqdi.**
- 09-15 / 09-10 — API kalit yaratishni cheklash siyosati; kalit muddati va maksimal umr.
- 09-10 — **Agents API public beta**; **GPT-Live 1 GA** ($0.05/daq).
- **09-08 — Prompt Cache Diagnostics GA** (Responses, GPT-5.6+). GPT Image 2.5 Sunburst/Flare (`xhigh`, `max` sifat). GPT-Rosalind.
- 09-03 — **`gpt-6-astra` chiqdi** (`none` effort yo'q; temperature/top_p/logprobs yo'q; tool calling faqat Responses). Async tool calling, mid-turn steering, `configuration_update`.
- **09-02 — xatolar ajratildi: 429 `slow_down` (tez o'sish) vs 503 `server_is_overloaded` (model band); `Retry-After`.**
- 09-01 — `api.openai.com` IPv6.

## 2026-08
- 08-29 — mTLS va X.509 workload identity GA.
- **08-26 — whisper/4o-transcribe oilasi deprecated → 2027-02-26. Assistants API o'chdi.**
- 08-21 — so'rov darajasida regional processing (prefiksli domen). **`gpt-5.6-sol` arzonlashdi: $4/$20 (promo, kamida 2026-11-21 gacha).**
- **08-20 — Prompt Caching dashboard.** `gpt-image-2` shaffof fon (preview).
- 08-13 — Ultrafast e'loni. 08-07 — Daybreak Blue/Red (kiber). 08-05 — Fast mode long-context (5.6). 08-04 — Usage/Costs'da API-kalit kesimi.

## 2026-07
- **07-30 — `gpt-5.6-luna` −80 %, `gpt-5.6-terra` −20 %; Priority → Fast mode** (5.6-sol'da ≤2.5× tez, 2× narx).
- 07-29 — Terraform provider. 07-28 — `gpt-transcribe`, `gpt-live-transcribe`. **07-22 — hard spend limitlar.**
- **07-09 — GPT-5.6 oilasi (Sol/Terra/Luna)**: Programmatic Tool Calling, **explicit prompt caching**, persisted reasoning, `max` effort, Pro mode, multi-agent beta, `original` image detail.
- 07-06 — `gpt-realtime-2.1` va `-2.1-mini`.

## 2026-06 … 2026-01 (asosiylari)
- 06-24 chat-latest; 06-23 Safety Usage Dashboard (`safety_identifier`); 06-09 web search rasm natijalari; **06-04 inline moderation** (Responses/Chat);
  06-03 reusable prompts, Evals, Agent Builder deprecated; **06-02 konteynerlar daqiqalab (min 5 daq)**; 06-01 Amazon Bedrock'da OpenAI modellari.
- **05-29 — `prompt_cache_retention` default `24h` (ZDR'siz)**; 05-26 workload identity federation, Admin API kengaydi; 05-19 Secure MCP Tunnel;
  05-12 DALL·E va Realtime Beta o'chdi; 05-11 web search `return_token_budget`; 05-07 `gpt-realtime-2`, `-translate`, `-whisper`; 05-06 Agents SDK TS.
- 04-24 **GPT-5.5** (1M kontekst, default `medium`, faqat extended kesh); 04-21 **GPT Image 2** (Batch −50 %); 04-15 Agents SDK sandboxes.
- 03-17 GPT-5.4 mini/nano; 03-12 Sora kengaytmalari (keyin 09-24 o'chdi); **03-05 GPT-5.4**; 03-03 `gpt-5.3-chat-latest`.
- 02-24 `input_file` kengaydi, `phase`, `gpt-5.3-codex`; **02-23 Responses WebSocket mode**, `gpt-realtime-1.5`; 02-10 server-side compaction, Skills, Hosted Shell, GPT Image Batch;
  02-03 GPT-5.2 ~40 % tezroq. 01-15 Open Responses spec; 01-13 audio slug yangilanishlari.
- 2025-12: GPT-5.2 (12-11), `/responses/compact` (12-11), gpt-image-1.5 (12-16).

## Ushbu bilim bazasi tarixi
- 2026-11-17 — yangilash (10-29 → 11-17): `gpt-6.2-*`, background 2h/8h chegirma, `gpt-image-2.6`, `gpt-image-2` deprecation (2027-02-10), 5.6-sol promo 11-30 gacha,
  gpt-5 to'plami almashtirishlari, Batch/Background rate limit, «Keep the prefix unchanged». `sync_docs.py` hisoboti (added 103 / changed 321 / removed 4) keyinroq boshqa provayder
  yurishi bilan qayta yozilgan — delta `api/docs/llms.txt` indeksi bilan manifest solishtirib va asosiy sahifalarni qayta o'qib topildi. «Removed» 4 sahifa
  (deep-research, reinforcement-fine-tuning, rft-use-cases, tools-local-shell; + agents-api `providers/runloop`) hamon 200 qaytaradi, lekin boshqa sahifalarga (Web search, Shell…) yo'naltirilgan — manifestdan olindi.
  O'zgargan fayllar: README, models-and-pricing, deprecations, prompt-caching, batch-and-flex, images, rate-limits-errors, reasoning, responses-api, tools, changelog, manifest.
- 2026-10-29 — yangilash (10-18 → 10-28 o'zgarishlari): `gpt-6.1-terra`, 12 soatlik kesh (faqat Responses), Decisions GA, service tier cheklovlari,
  ChatGPT API-kreditlari, `gpt-image-1` o'chgani, Fast+EU residency tuzatishi. 114 sahifa xom `.md` ko'rinishida qayta yuklanib xeshi solishtirildi
  (109 tasi manifestda bor edi, 5 tasi yangi: models/gpt-6.1-terra, guides/chatgpt-api-credits, guides/latest-model, asymmetric-keys, psp-decryption);
  Chat Completions `create` referensi (10-18 da 404) endi bor. 10-18 dagidan farq qilgan 50 sahifadan 44 tasi delta uchun ko'rib chiqildi; 6 tasi (agents ×3,
  custom-voices, responses-multi-agent, steering) doiradan tashqari — manifestda 10-18 holatida qoldi. O'zgargan fayllar: README, models-and-pricing, prompt-caching, batch-and-flex,
  responses-api, tools, reasoning, rate-limits-errors, deprecations, embeddings-moderation (Decisions), images, changelog, manifest, `_build_manifest.py` (TOPICS).
- 2026-10-18 — boshlang'ich versiya: 240 ta `/api/docs` sahifasi + 18 model sahifasi + 3 referens sahifa + 4 indeks (`manifest.json`). Yangilash: `python3 docs/ai_apis/tools/sync_docs.py openai_api`.

## Sources
- https://developers.openai.com/api/docs/changelog
- https://developers.openai.com/api/docs/deprecations
- https://developers.openai.com/api/docs/guides/background
- https://developers.openai.com/api/docs/models/gpt-6.2-astra · https://developers.openai.com/api/docs/models/gpt-6.2-sol

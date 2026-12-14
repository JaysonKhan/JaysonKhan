# AI provayder hujjatlari — umumiy indeks

Holat: **2026-11-17** (7 provayder: 6 tasi jonli hujjatlarga qayta solishtirildi, ElevenLabs birinchi marta yig'ildi; undan oldin 10-29 — 6 provayder ham jonli hujjatlarga qayta solishtirildi — `tools/sync_docs.py` + muhim sahifalar
to'g'ridan-to'g'ri; birinchi yig'ish 10-18, OpenRouter 10-22). Skill: shu papkadagi `SKILL.md` (`~/.claude/skills/ai-apis` → symlink).
Yangilash: `python3 tools/sync_docs.py` (o'zgargan sahifalarni ko'rsatadi) → qayta o'qish → mavzu fayli + `manifest.json` +
`changelog.md` → `--baseline`. UzExam tomonidagi audit-hisobot: `uzexam/docs/archive/AI-PROVIDER-AUDIT-2026-10-29.md`.

| Papka | Sahifalar | Asosiy fayl |
|---|---|---|
| [claude_api](claude_api/README.md) | 784 (322 o'qilgan, 462 API-referens faqat ro'yxat) | prompt-caching, batch |
| [gemini_api](gemini_api/README.md) | 250 | caching, batch, models-and-pricing |
| [openai_api](openai_api/README.md) | 266 | prompt-caching, batch-and-flex, deprecations |
| [grok_api](grok_api/README.md) | 113 | caching, models-and-pricing |
| [deepseek_api](deepseek_api/README.md) | 56 | caching, models-and-pricing (off-peak) |
| [openrouter_api](openrouter_api/README.md) | 526 (336 o'qilgan, 198 SDK/cookbook faqat ro'yxat) | provider-routing, usage-accounting-and-pricing, image-generation |
| [elevenlabs_api](elevenlabs_api/README.md) | 27 (birinchi yig'ish 2026-11-17) | models-and-pricing, text-to-speech (Eleven v4), speech-to-text (Scribe v3) |
| [USAGE-AUDIT.md](USAGE-AUDIT.md) | — | bizning kodda har AI-chaqiruv joyi va tejash rejasi |

## Eng muhim xulosalar (2026-10-18; 13–17 — OpenRouter, 2026-10-22; 18–28 — 2026-10-29; 29–40 — 2026-11-17 qayta tekshiruv)

| # | Nima | Qayerda | Tejash / xavf |
|---|---|---|---|
| 1 | Claude faqat `cache_control` bilan keshlaydi; regen `system` belgisiz — ✅ 10-18 `chat_json(cache_system=True)` | `uzexam ai_models._chat_anthropic` | regen input ≈ −54 % |
| 2 | Message Batches −50 % (kesh bilan birga ishlaydi) — regen offline — ✅ 10-18 `regen_questions --batch` | `regen_questions` | regen jami ~$199 → ~$55–80/oy |
| 3 | Sonnet 5.5 cache-read $0.10 (10-07 dan) — ✅ `AIModelPrice` 10-18, kod-zaxira 10-29 | `ai_bench.TTT_PRICES` | metering noto'g'ri bo'lardi |
| 4 | Batch/Flex narxini metering bilmaydi — ✅ 10-18 `model_prices.discount_pct` | `ai_ops.price_usage` | batch'dan OLDIN tuzatish shart |
| 5 | Gemini 3.8 Flash narxi 2027-01-01 dan 2× ($1.50/$7.50); Argon 2026-12-01 dan 2× | content_import, regen (Vertex) | $52 → $104/oy; Flex/Batch −50 % |
| 6 | Gemini implicit kesh ≥4 096 token; bizning prompt ~3 000 | content_import | tuzilma o'zgarmasa kesh yo'q |
| 7 | OpenAI `gpt-image-1` 2026-10-23 da o'chdi — ✅ 10-18 zinadan olingan | `organizations/assistant.py` | — |
| 8 | OpenAI editorial: Flex −50 %, 5.6-sol → 6.1-sol 2× arzon, statik prefiks oldinda (uzexam routine 10-20 olib tashlandi; EduStats hamon 5.6-sol) | edustats editorial | promo **2026-11-30** gacha (11-17 da uzaygan; keyingi narx hujjatda yo'q) |
| 9 | Grok kesh `prompt_cache_key`/`x-grok-conv-id`siz ishlamaydi; batch −20 % endi grok-4.7 uchun ham (pricing sahifasi 10-29; 10-18 da «yo'q» edi) | `provider_protocols.py` | kam ishlatiladi |
| 10 | DeepSeek: off-peak (Toshkent 23:00–06:00, dam olish) −50 %, kesh-hit 2 % | — | bulk uchun eng arzonlardan; sifat A/B kerak |
| 11 | `gemini-3.7-flash` deprecated (3.8 ga yo'naltiriladi) — ✅ 10-29 `mentor/0044` + `_FALLBACK`; `temperature` 3.6+ da e'tiborsiz | mentor, `assistant/providers.py` | yorliqlar noto'g'ri edi |
| 12 | Sonnet/Opus 5.5: majburiy tool_choice, thinking disabled, temperature → 400; effort/schema o'zgarsa kesh buziladi | hamma Claude yo'llar | — |
| 13 | OpenRouter `usage.cost` komissiyasiz; kredit-xarid komissiyasi Standard 5,5 % / Business 8 %, inference'ga ustama yo'q | `openrouter.fee_multiplier` (`openrouter_fee_x100=550`) | ×1.055 to'g'ri; Business'da 800, BYOK'da formula boshqa |
| 14 | `anthropic/claude-haiku-5.5` endpointlarida `temperature` yo'q → `require_parameters=true` = 404; `response_format` baribir structured-outputs'li endpointga boradi | `slides` `provider_prefs`, `chat_json` | 0.4 jim tashlanadi; parametrni modelga qarab olib tashlash |
| 15 | AI Slides sarfi: rasm (seedream $0.018/dona) 73 %; matnda reasoning ≈40 % (haiku `medium`, deepseek `high` default) | `slides/services.py` | `reasoning: {effort: low}` sinovi; rasm soni asosiy dastak |
| 16 | `data_collection: deny` = o'qitmaslik, saqlamaslik EMAS (faqat ZDR); Images API'da `data_collection` yo'q; gemini-2.5 OCR ZDR'siz va bitta provayder (429 failover yo'q) | `legal_slides.py`, `slides/material.py` OCR | huquqiy matn va OCR zaxirasini ko'rib chiqish |
| 17 | `/key` `limit_remaining` = kalit-limiti (balans emas); 402 in-flight-budget vaqtinchalik; non-stream timeout ham to'liq to'lanadi; `STATIC_PRICES`/rasm-narx zaxirasi eskirgan | `openrouter.py` `key_status`, `_parse_response`, `model_prices` | kalitga oylik limit; retry'ni qayta ko'rish |
| 18 | **Anthropic API `2026-10-21` + Python SDK 2.0.0** (10-21): `temperature/top_p/top_k` har qanday qiymatda 400, `document` assistant-xabarida / `citations` user-xabarida 400, `MessageParam` rol bo'yicha union, `httpx2`; eski versiya-sarlavha ishlayveradi | `requirements.txt` pin `anthropic==0.97.0` (10-29) | ko'chirish alohida ish: `sales_leads/providers.py` `temperature`, lab Haiku 4.5 `budget_tokens`, xom `anthropic-version` (`botproxy`, `credentials`) |
| 19 | Haiku 4.5 hali Active, lekin «eng erta o'chish» 2026-10-15 o'tgan; **Haiku 5.5** $0.10/$0.50 (>100K prompt — butun so'rov 5×), thinking default yoqiq, prefill/`temperature` 400 | uzexam ~15 chaqiruv joyi (insho FREE-tier, tasniflar, verifier'lar) | kod-migratsiya (`AIModelPrice` qatori tayyor); 10× arzon |
| 20 | **OpenAI `gpt-6.1-terra`** (10-26): $1 / kesh $0.05 / $5, vision, reasoning none…max, tool-calling faqat Responses, Batch/Flex −50 %; Decisions API GA (gpt-6-luna, faqat kirish $0.10/1M); Responses'da 12 soatlik kesh (yozish 2,5×) | `AIModelPrice` qatori tayyor | insho/speaking/OCR baholovchi nomzodi; yopiq tasniflar |
| 21 | Gemini: 10-26 dan **yangi** paid-loyihalarda `generateContent` `store=true` (55 kun; `config.store=false` yoki AI Studio Logs → Settings); `uzexam-bc26e` eskiroq → o'chiq | loyiha-sozlamasi | yangi loyiha ochilsa `store:false` |
| 22 | Gemini TTS preview'lari (`3.1-flash-tts-preview`, `2.5-*-tts`) o'chishi 2026-11-17 → **2026-12-18** ga surilgan (11-17 tekshiruvi) → `gemini-3.8-flash(-lite)-tts`; `gemini-3.1-flash-image` → `gemini-nano-banana-2.1` ($0.0336 vs $0.067 / 1K rasm) | lab-katalog ✅, badge default ochiq | — |
| 23 | xAI: grok-4.7 o'zgarmagan (retire yo'q); `guidelines` moderatsiya massivi; Grok Voice 3.0; Chat Completions «legacy», `max_tokens` deprecated | `provider_protocols.py` | Responses API + sticky kesh — ochiq |
| 24 | DeepSeek: o'zgarish yo'q (`deepseek-flash` = V4.1-Flash-1017). OpenRouter'da `deepseek/deepseek-v4.1-flash-1017` ham 35-provayderli (DeepSeek ulardan biri, uning endpointida `structured_outputs` yo'q → strict json_schema unga bormaydi; 0.15/0.60 faqat DeepSeek off-peak) — Slides zaxirasiga faqat A/B'dan keyin. 10-28 dan default routing narx + TTFT + throughput + ishonchlilik (429 −67 %, narx +6–7 %; faqat narx kerak bo'lsa `provider.sort:"price"`). `max_tokens` qolsin — endpointlar `max_completion_tokens`ni e'lon qilmaydi | `SlidesSettings`, `openrouter.py` | `v4.1-flash` top-level narxi suzadi (10-22 0.30/1.20 → 10-29 0.045/0.50, top `wafer/us` mxfp4) — `usage.cost` manba; `/models` 503 qaytarishi mumkin (vaqtinchalik) |
| 25 | ElevenLabs: narx $0.08/1K (v4, v3, multilingual_v2) va $0.04/1K (v4_turbo, v3_conversational, flash) — 09-09 dagi $0.10/$0.05 dan tushgan; `eleven_v4` joriy flagman (10K belgi, o'zbek bor), `turbo_v2_5` deprecated | `voice_pricing.py` ✅ 10-29 | mentor TTS v3 → v4/v4_turbo nomzodi |
| 26 | Mentor OpenAI (`gpt-6-luna`) 30 kunda 5,8M kesh-YOZISH, 0 o'qish — flat system-xabar har so'rovda 1,25× yozadi | `mentor/llm.py` | statik qism alohida `developer` + explicit breakpoint |
| 27 | Prod 30 kun ≈ $436: regen Sonnet 5.5 $400 (kesh-o'qish 0,66M / 87M — 10-18 dan oldingi yurishlar); narxsiz qatorlar: `eleven_v4` 1 373 (narx yo'q edi), `gpt-image-2` badge 11 (`api_surface` yo'q) — ikkalasi 10-29 tuzatildi | `AIUsageLog`, `badge_art.py` | — |
| 28 | `sync_docs.py`: Claude'da 1 490 «o'zgargan» = sayt-shablon (API-versiya banneri) — mazmun o'zgarishi faqat deprecation/pricing/changelog/migration sahifalarida; OpenRouter `_llms/*.txt` indekslari yo'qolgan | `tools/sync_docs.py` INDEXES | o'zgarganlarni mavzu bo'yicha o'qish, hammasini emas |
| 29 | **11-17 narx-tekshiruvi: UzExam `AIModelPrice`dagi 31 qatorning hammasi mos** (Claude 12, OpenAI 8, Gemini 8, xAI 1, DeepSeek 2) — narx o'zgarmagan | `content_import/0029` (`verified_on` 11-17) | — |
| 30 | **Claude Fable 5.2** (`claude-fable-5-2`, 11-09): $8/$40, kesh-o'qish $0.20, batch $4/$20; thinking doim yoqiq, default effort `high`; 30 kunlik saqlash majburiy (ZDR yo'q). Fable 5.1 dan har ko'rsatkichda arzon | narx-qatori ✅ `0029`; Fable 5.1 chaqiruvlari (18/oy) nomzod | regen/kalit-tekshiruv Opus 5.5 da qolsin (2× arzon) |
| 31 | Claude: RPM oshgan (Start/Build/Scale 4 000 / 10 000 / 13 000); yangi **ramp limit** — sarf keskin o'ssa limitdan past bo'lsa ham 429 `ramp_limit_exceeded` (kesh-o'qish sanalmaydi, Batch'ga tegmaydi) | `uzexam-qgen`, regen retry-logikasi | keskin start = 429; Batch xavfsiz |
| 32 | Claude muddatlar: Haiku 4.5 «Active (legacy)», deprecation hali e'lon qilinmagan (bizda 93 chaqiruv/oy qolgan); Opus 4.8 fast mode **2026-11-30** da olib tashlanadi; so'rov hajmi 32 → 128 MB | Haiku 4.5 qoldiq chaqiruvlar | e'londan keyin ≥ 60 kun |
| 33 | **OpenAI `gpt-6.2-sol` / `gpt-6.2-astra`** (11-17): $2/$10/$0.10 va $8/$40/$0.40; **Flex YO'Q** (Batch −50 %); tool-calling faqat Responses; effort `none` rad etiladi; prefiks o'zgarsa reasoning itemlari tashlanadi | narx-qatorlari ✅ `0029` | Flex bilan `gpt-6.1-sol` hozircha arzonroq |
| 34 | OpenAI Responses **background oynalari** (beta, 11-17): `2h` −30 %, `8h` −40 % (6.2-*, 6.1-terra, 6-luna; stream yo'q) | kechiktirsa bo'ladigan baholash | Batch'dan tez, Flex'ga muqobil |
| 35 | **`gpt-image-2` deprecated → 2027-02-10** da yopiladi (o'rniga `gpt-image-2.6-flare`/`-sunburst`, narx bir xil, faqat Images API); gpt-5/o3 oilasi 2026-12-11 da yopiladi | `badge_art.py`, `organizations/assistant.py` rasm-zinasi | 2027-02-10 gacha ko'chirish |
| 36 | **Gemini muddatlar o'zgarmagan:** `gemini-4-argon` 2026-12-01 dan 2× ($4/$20); `gemini-3.8-flash` / 3.6 2027-01-01 dan 2× ($1.50/$7.50) | prod 30 kun: argon $75 → ~$150; 3.8-flash $289 → ~$578 | Flex/Batch −50 %; `3.5-flash-lite` A/B |
| 37 | Gemini: `gemini-2.5-flash` / `2.5-pro` deprecated (11-02), **2026-12-01** dan avtomatik `3.5-flash-lite` / `3.8-flash` ga yo'naltiriladi va yangi model narxida; `2.5-flash-lite`ga sana yo'q. Yangi: `gemini-4-hydrogen` ($1.50/$7.50, promosiz), `gemini-4-carbon`, `gemini-decision-1` ($0.10/1M kirish). Hujjatlar `aistudio.google.com/docs/*.md` ga ko'chgan | DTM varaqa AI-zaxira (`google/gemini-2.5-flash`, OpenRouter) | 12-01 gacha sinash/almashtirish |
| 38 | xAI va DeepSeek: narx/model o'zgarmagan. xAI — `grok-imagine-image-quality` 11-02 da retire, Output Watermarking sahifasi. DeepSeek 11-13 — `deepseek-flash` uchun server-tool'lar (web search / read URL $0.75/1000), hujjat-parsing va OCR ($0.225/1000 sahifa), `safety_check` (ommaviy ilovalarga talab), TTS/ASR (o'zbek yo'q) | — | ishlatmaymiz; `safety_check` — egasi qarori |
| 39 | OpenRouter: komissiya 5,5 % / 8 % va `usage.cost` o'zgarmagan (×1.055 to'g'ri). `deepseek/deepseek-v4.1-flash` eng arzon endpoint narxi 0.045/0.50 → **0.30/1.20** (~7×); Safety Retention darajasi (Vertex-Gemini: shubhali prompt 90 kungacha); Images API `provider.zdr`/`data_collection` qabul qiladi; `strict` hamma endpointda kafolat emas; gemini-2.5 OCR modellarida 1 provayder, ZDR 0 | `slides` zaxira-modeli, `legal_slides.py`, Slides OCR | `provider.max_price`; huquqiy matnni qayta ko'rish |
| 40 | **ElevenLabs** (yangi papka): mentor ovozi v3 → **v4 oilasi** (`eleven_v4` / `eleven_v4_turbo`, narx bir xil $0.08 / $0.04); v4 da Style/Speed yo'q; Scribe v2 $0.22 → **$0.20/soat**, yangi **Scribe v3** ($0.20, FLEURS'da 27 % kam xato) | `mentor/0045`, `voice_pricing.py` ✅ 11-17 | 11-18 jonli sinov: `eleven_v4_turbo` HTTP `/stream` TTFB 0,21–0,27 s (v3_conv 0,66 s), `speed` v4 da e'tiborsiz; Scribe v3 — AI Bench taqqosidan keyin |

Fayllar — o'z so'zimiz bilan konspekt + manba-havola; provayder sahifalari so'zma-so'z ko'chirilmagan.

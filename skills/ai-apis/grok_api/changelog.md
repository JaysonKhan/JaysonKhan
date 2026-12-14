# Grok API — o'zgarishlar jurnali (release notes qisqacha)

Manba: https://docs.x.ai/developers/release-notes (2026-11-17 holati). Eng yangisi tepada.

## 2026
| Oy | O'zgarish |
|---|---|
| Noy | **`grok-imagine-image-quality` retire qilindi** (11-02): u va `grok-imagine-image-pro` so'rovlari `grok-imagine-image-2.0-low` (2.0, `quality: low`) da, arzonroq narxda; so'rovni o'zgartirish shart emas; `cost_in_usd_ticks` yangi narxni ko'rsatadi, gRPC'da `model` = `grok-imagine-image-2.0-low`. (Noyabrdagi yagona yozuv) |
| Okt | (10-29 → 11-17: oktyabrga yangi yozuv qo'shilmagan) **Custom moderation controls**: Chat Completions va Responses'da `guidelines` massivi — `nsfw` / `violence` / `profanity` uchun `decline` (10-18 dan keyin qo'shilgan). `grok-voice-3.0` chiqdi (2.0 narxida); `grok-voice-latest` → 3.0. `grok-voice-2.0` deprecated (retire sanasi yo'q). `grok-voice-transcribe-1.0` 10-02 da EOL → 2.0 |
| Sen | `safety_identifier` maydoni (Chat, Responses, deferred, Batch, gRPC). **Grok 4.7** chiqdi: 500k kontekst, $2/$0.50/$6 (≥200k: $4/$1/$12), effort low–xhigh (default high), Responses'da encrypted reasoning doim qaytadi, US endpoint'da ham; Fast varianti faqat Cursor/Grok Build. `grok-voice-transcribe-2.0`. `grok-imagine-image-quality` 11-02 da retire e'loni. X Search 09-21 dan post/profil bo'yicha undiriladi (tool sahifalari) |
| Avg | Imagine: `quality: auto` (default medium→auto), tahrirda 5 tagacha rasm (3 edi), 21:9 va 5:2 nisbatlar. **Grok 4.6** chiqdi (4.7 bilan bir xil narx). Grok Bot |
| Iyul | `grok-imagine-video-1.5` T2V/I2V/R2V, native 1080p. `grok-voice-2.0`. STT `vad_threshold`. Grok 4.5 EU'da. **Grok 4.5** ($2/$6, effort low/medium/high) |
| Iyun | **Priority Processing** (`service_tier: "priority"`, 2×). Files Public URL'lar; Imagine kirishida `file_id`, chiqishni Files'ga saqlash (`storage_options`) |
| May | STT Smart Turn. **Context Compaction API**. **WebSocket Responses mode**. Web Search `enable_image_search`. `grok-build-0.1` va Grok Build CLI (beta). Custom voices. **05-15: eski modellar retire** (grok-4-1-fast-*, grok-4-fast-*, grok-4-0709, grok-3, grok-code-fast-1, grok-imagine-image-pro) → grok-4.3 / grok-build-0.1 ga redirect, grok-4.3 narxida |
| Apr | **`cost_in_usd_ticks`** har javob usage'ida. Files API TTL (`expires_after`/`expires_at`). Grok Voice 1.0. STT GA |
| Mar | TTS GA. Batch API rasm/video va tool'larni qo'llaydi (media URL 1 soat). Batch JSONL yuklash. **Grok 4.20** va Multi-agent |
| Yan | Video generatsiya, yangi rasm generatsiyasi. **Batch API** hammaga |

## Release notes'da yo'q, lekin hujjatda o'zgargan (10-18 → 10-29)
- **Batch:** `grok-4.7`, `grok-4.6`, `grok-4.5` model sahifalari «Not supported» → «Supported, 20% discount»; pricing'ning −20% ro'yxatiga qo'shildi. 10-05 sanali ikki cookbook misoli hali «grok-4.7 batch'ni qabul qilmaydi» deydi — ziddiyat (`models-and-pricing.md` «Batch holati»).
- `grok-4.5` model sahifasi `xhigh` effort'ni «supported» deydi; reasoning sahifasi (o'zgarmagan) hali «xhigh → high».
- Chat Completions / Responses reference (lastmod 10-20): sampling cheklovi — temperature ≤ 1, top_p ≤ model default (0.95), yuqorisi jim qisiladi; `max_completion_tokens` / `max_output_tokens` default 128 000; `guidelines`.
- Batch guide (lastmod 10-20): model ro'yxati olib tashlandi («model sahifasiga qarang»).
- Voice sahifalari: STT model jadvalida faqat `grok-voice-transcribe-2.0`; TTS/S2S'da `speed`, `text_normalization`, `optimize_streaming_latency`, `with_timestamps`, IPA `replace`, `idle_timeout_ms`, `resumption`, binary transport, opus; SIP `refer`/`hangup`/DTMF (qaysi biri aynan 10-18 dan keyin qo'shilgani aniq emas — eski sahifa nusxasi saqlanmagan).
- Imagine reference: `output.upload_urls` / `upload_url` (natijani o'z omboringizga PUT); video-1.5 `last_frame`, ≤4 `keyframes`.
- Docs: yangi **Cookbook** bo'limi (28 misol: prompt caching, reasoning effort evals, batch map-reduce, voice agentlar va h.k.); llms.txt'da Docs MCP server card va API catalog (RFC 9727).

## Release notes'da yo'q, lekin hujjatda o'zgargan (10-29 → 11-17)
- **Yangi sahifa: Output Watermarking** (`advanced-api-usage/watermarking`): matn uchun SynthID Text — default o'chiq, Console'da har model uchun yoqiladi; audio uchun AudioSeal — default yoqiq, EU/EEA/Kaliforniya userlarida majburiy; `x-watermark` header (`regions-and-data.md`).
- Pricing / models / rate-limits: `grok-imagine-image-quality` qatorlari olib tashlandi; boshqa raqamlar o'zgarmagan.
- `models/grok-imagine-image-2.0`: Batch us-east-1/us-west-2 da, region ro'yxatida `us-saltlake-2`.
- Imagine/video qo'llanmalari, STT, custom voices, SIP, voice reference, Files public URLs, mTLS, Management API/billing reference, FAQ, quickstart, overview, cookbook indeksi — `.md` matni o'zgargan (35 sahifa), lekin 10-29 nusxasi saqlanmagani uchun aniq farq aniqlanmadi; kalit-so'z tekshiruvida yangi model, yangi sana yoki narx topilmadi.
- O'zgarmagan (`.md` hash 10-29 bilan bir xil): `models/grok-4.7`, `grok-4-7`, `batch-api`, prompt-caching (6 sahifa), Chat Completions va Responses reference, `legacy/chat-completions`, `may-15-retirement`, reasoning, structured outputs.

## 2025 (qisqa)
Dek — Speech-to-Speech GA. Noy — Grok 4.1 Fast Enterprise'da; tool narxlari ≤$5/1k ga tushdi; Files API GA; Collections Search va Remote MCP tool'lari; server+client tool aralashmasi. Okt — server-side tool'lar (web_search, x_search, code_execution) GA. Sen — Responses API GA. Avg — Collections API. Iyul — Grok 4. Iyun — Management API. **May — cached prompt (prompt caching) va Live Search**. Apr — Grok 3. Mar — rasm generatsiyasi. Fev — audit log'lar.

## 2024
Dek — structured outputs, grok-2-1212. Noy — API public beta, LangChain.

## Bizning kuzatuv qaydlari
- 2026-10-18: KB birinchi marta yig'ildi; grok-4.7 uchun deprecation yo'q.
- 2026-10-29: `sync_docs.py grok_api` — manifest'dagi 26 sahifa o'zgargan + yangi sahifalar (cookbook, custom-moderation-controls, `/api/mcp`); o'zgarganlar va 6 yangi sahifa qayta o'qildi. Yangi matn modeli yo'q; grok-4.7 / 4.6 uchun deprecation yoki retire sanasi yo'q; narxlar o'zgarmagan (grok-4.3 long-context qatori KB'ga qo'shildi). Batch: hujjat endi grok-4.7 ni −20% bilan qo'llaydi, cookbook zid — API'da sinalmagan. Bizning Chat Completions + `max_tokens` yo'li hujjatda hamon qabul qilinadi.
- 2026-11-17: `sync_docs.py grok_api` 149 «changed» / 10 yangi / 1 yo'qolgan dedi — ko'pi HTML-shablon va Grok Bot / X Subscription / Build iste'molchi sahifalari. Manifest'dagi 119 sahifa `.md` sifatida qayta yuklanib hash'landi: 35 tasi o'zgargan, 84 tasi bayt-aniq bir xil. Mazmuniy: release notes Noyabr (image-quality retire bajarildi), pricing/models/rate-limits'dan image-quality qatori olib tashlandi, yangi Watermarking sahifasi. Yangi matn modeli yo'q (grok-4.8 / grok-5 hech qayerda), grok-4.7 narxi va limitlari o'zgarmagan, grok-4.7 uchun retire sanasi yo'q. `api/mcp` — MCP endpoint (GET → 405), hujjat sahifasi emas.

# DeepSeek — reliz qaydlari va deprecation'lar

> Holat: 2026-11-17 (Change Log'dagi oxirgi yozuv 2026-11-13). Yangisi tepada. Manba: Change Log + News sahifalari.

## Deprecation / o'chirish jadvali (eng muhimi)

| Nima | Holat | Sana |
|---|---|---|
| `deepseek-chat`, `deepseek-reasoner` | **To'liq o'chirilgan**, chaqirib bo'lmaydi (oxirgi 3 oy V4-Flash non-thinking/thinking ga yo'naltirilgan edi) | 2026-07-24 15:59 UTC |
| `deepseek-v4-flash`, `deepseek-v4-flash-vision-exp` | Modellar retired; nomlar **vaqtincha** V4.1-Flash-1017 ga yo'naltiriladi, Flash narxida. Qachon o'chishi e'lon qilinmagan → `deepseek-flash`ga o'ting | 2026-09-10 dan |
| `deepseek-v4-pro` | 09-10 e'lonida «09-14 dan V4.1-Flash'ga yo'naltiriladi, bosqichma-bosqich o'chiriladi» deyilgan; **o'sha kuni Change Log'da bekor qilindi**: V4 Pro 09-14 dan keyin ham xizmatda, narx o'zgarmaydi, o'zgarish oldindan e'lon qilinadi. Pricing sahifasida `DeepSeek-V4-Pro-0813`. V4.1-Pro chiqishi kutilmoqda | 2026-09-10 |
| `frequency_penalty`, `presence_penalty` | Deprecated, jim e'tiborsiz | — |
| Off-peak chegirma (eski, V3 davri) | 2025-09-05 16:00 UTC da tugagan; 2026-08-16 dan yangi peak/off-peak (50 %) tizimi qaytdi | — |
| Vaqtinchalik endpointlar (V3.1-Terminus taqqoslash, V3.2-Speciale `.../v3.2_speciale_expires_on_20251215`) | O'chgan | 2025-10-15 / 2025-12-15 |

## 2026

- **2026-11-13** — **«Ilova-API'lar to'plami»**: `deepseek-flash` uchun Messages / Responses / Chat Completions'da server-tool'lar — `deepseek_web_search` (thinking o'chiq = web search, yoqiq = chuqur qidiruv; rasm-qidiruv ham), `deepseek_read_url`; Files API'da hujjat parsing (`text_recognition`, `rich_layout_recognition`); `safety_check: {level: high}` (ommaviy ilovalar uchun majburiy deyilgan); `title`; `latest_reminder` roli. Standalone API'lar: OCR, TTS, ASR (Search/Fetch bilan birga). Narx: qidiruv/fetch $0.75/1000, parsing/OCR $0.225/1000 sahifa, TTS $0.45/10K belgi va ASR $0.116/soat (ikkalasi vaqtinchalik −50 %). Token narxlari, model-ID va concurrency **o'zgarmagan**. Ochiq kodli demo-chat (`deepseek-ai/chat-demo`). Yangi qo'llanma «Build a Chatbot».
- **2026-10-17** — `deepseek-flash` → **DeepSeek-V4.1-Flash-1017** (narx va chaqirish usuli o'zgarmagan; chiqish qisqaroq, vazifa tezroq). Search & Fetch API hamma uchun ochildi ($0.75/1000 so'rov; Harness/Claude Code/Codex server-tool chaqiruvlari 10-31 16:00 UTC gacha bepul). Ochiq vazn: HF `deepseek-ai/DeepSeek-V4.1-Flash-1017`.
- **2026-09-10** — **DeepSeek-V4.1-Flash** (552B MoE, kirish 8B / chiqish 16B aktiv; nativ multimodal). Yangi model nomi `deepseek-flash`. KV-kesh 1/4 HBM, 1/8 SSD. Narxlar pasaytirildi (04:00 UTC dan): flash $0.30/$1.20, hit $0.006 (peak). V4-Flash va V4-Flash-Vision-Exp retired.
- **2026-08-21** — DeepSeek-V4-Flash-Vision-Exp (`deepseek-v4-flash-vision-exp`), Files API (bepul) ishga tushdi.
- **2026-08-13** — **DeepSeek-V4-Pro GA** (`deepseek-v4-pro`, versiya 0813). Responses API nativ qo'llab-quvvatlash (Codex). Effort darajalari `low/high/max`. **Peak/off-peak narxlash** (off-peak = 50 %) 2026-08-16 16:00 UTC dan.
- **2026-07-31** — V4-Flash rasmiy (0731) public beta; Responses API Flash'da.
- **2026-04-24** — **DeepSeek-V4 Preview**: V4-Pro (1.6T/49B) va V4-Flash (284B/13B), 1M kontekst standart, thinking/non-thinking. `deepseek-chat`/`deepseek-reasoner` 3 oydan keyin o'chishi e'lon qilindi.

## 2025

- **12-01** — V3.2 (`deepseek-chat` non-thinking / `deepseek-reasoner` thinking); thinking rejimida tool-use birinchi marta. V3.2-Speciale vaqtinchalik endpointda (tool'siz, 12-15 gacha).
- **09-29** — V3.2-Exp (DeepSeek Sparse Attention), API narxlari 50 %+ pasaydi.
- **09-22** — V3.1-Terminus (til aralashuvi kamaydi, agent yaxshilandi).
- **08-21** — V3.1: bitta gibrid model ikki rejim; 128K kontekst; Anthropic API format; strict function calling (Beta).
- **05-28** — `deepseek-reasoner` → R1-0528 (JSON output va function calling qo'shildi).
- **03-24** — `deepseek-chat` → V3-0324.
- **01-20** — `deepseek-reasoner` = DeepSeek-R1. (News sahifasi `news250120` hozir R1 e'loni o'rniga «Your First API Call» mazmunini ko'rsatadi.)
- **01-15** — DeepSeek mobil ilovasi.

## 2024

- **12-26** — `deepseek-chat` → V3. **12-10** — V2.5-1210. **11-20** — R1-Lite-Preview (faqat web). **09-05** — V2.5 (chat + coder birlashdi). **08-02** — Context Caching on Disk (hit narxi miss'ning ~10 %i edi). **07-25** — JSON Output, Function Calling, Chat Prefix Completion (Beta), FIM (Beta), 8K max_tokens (Beta). Undan oldingi V2/Coder-V2 yangilanishlari (05-17, 06-14, 06-28, 07-24) faqat Change Log'da.

## Bizning kuzatuv qaydlari
- 2026-10-18: KB yig'ildi (56 sahifa).
- 2026-10-29: `sync_docs.py deepseek_api` 3 sahifani «changed» dedi. Tekshiruv natijasi: `quick_start/pricing` — mazmun o'zgarmagan (slashsiz URL endi «Your First API Call» ni qaytaradi; `/quick_start/pricing/` hash'i 10-18 bilan bir xil); `guides/search` — asosiy o'zgarish Search/Fetch QPS 5/5 → **100/25**; operator (`after:`/`before:` yil yoki sana, `site:` OR) va Fetch 404 tavsiflari kengaytirilgan; `api/search/` — mazmunan bir xil (misol-sana build vaqti). Change Log'da yangi yozuv yo'q: V4.1-Pro chiqmagan, narx o'zgarmagan, yangi deprecation yo'q; `deepseek-flash` = V4.1-Flash-1017. Search/Fetch server-tool billing 2026-10-31 16:00 UTC (= 11-01 00:00 Pekin) dan — tasdiqlandi.
- 2026-11-17: `sync_docs.py` 57 «changed» + 3 yangi dedi. Barcha 56 manifest sahifasi qayta hash'landi — hammasi farq qiladi, sababi har sahifa boshiga qo'shilgan **«Open Markdown» tugmasi** (sayt-shablon; masalan news1120, news250120 matni shu satrdan boshqa o'zgarmagan). Mazmuniy o'zgarishlar: Change Log + news261113 (11-13 yozuvi), pricing (tool/fayl/ovoz narxlari qo'shilgan, token jadvali bir xil), Files API / Vision (hujjat `purpose`lari, rasm system-xabarda ham), Chat/Responses reference (`safety_check`, `title`, `latest_reminder`, `deepseek_web_search`/`deepseek_read_url`, `safety_tokens`), Search guide (Harness/Claude Code/Codex endi pullik). `sync_docs.py` ko'rmagan **12 yangi sahifa** sitemap'dan topildi va o'qildi: guides `web_tools`, `safety`, `conversation_title`, `latest_reminder`, `document_parsing`, `ocr`, `tts`, `asr`; api `create-message`, `ocr`, `tts`, `asr` (+ `build_a_chatbot`, `news261113`). Model-ID, token narxi, peak soatlari, concurrency, deprecation — o'zgarmagan; V4.1-Pro yo'q.

## Sources
- https://api-docs.deepseek.com/updates
- https://api-docs.deepseek.com/news/news261113
- https://api-docs.deepseek.com/news/news261017
- https://api-docs.deepseek.com/news/news260910
- https://api-docs.deepseek.com/news/news260821
- https://api-docs.deepseek.com/news/news260813
- https://api-docs.deepseek.com/news/news260424
- https://api-docs.deepseek.com/news/news251201
- https://api-docs.deepseek.com/news/news250929
- https://api-docs.deepseek.com/news/news250922
- https://api-docs.deepseek.com/news/news250821
- https://api-docs.deepseek.com/news/news250528
- https://api-docs.deepseek.com/news/news250325
- https://api-docs.deepseek.com/news/news250120
- https://api-docs.deepseek.com/news/news250115
- https://api-docs.deepseek.com/news/news1226
- https://api-docs.deepseek.com/news/news1210
- https://api-docs.deepseek.com/news/news1120
- https://api-docs.deepseek.com/news/news0905
- https://api-docs.deepseek.com/news/news0802
- https://api-docs.deepseek.com/news/news0725

# DeepSeek — Search va Fetch API

> Holat: 2026-11-17 (Search/Fetch QPS va narx o'zgarmagan; 11-13 dan model ichidagi web tool'lar — pastda). 2026-10-17 da hamma uchun ochildi. Qidiruv DeepSeek'ning o'z dvigatelida (Change Log: yuzlab milliard sahifa indeksi, ko'p tilli, SEO-spam / GEO-manipulyatsiya / sifatsiz AIGC filtrlanadi).

## Endpointlar

| API | Endpoint | Narx |
|---|---|---|
| Search | `POST https://api.deepseek.com/v1/tools/search` | $0.75 / 1000 muvaffaqiyatli so'rov |
| Fetch | `POST https://api.deepseek.com/v1/tools/fetch` | $0.75 / 1000 muvaffaqiyatli so'rov |

Auth: `Authorization: Bearer <key>`, `Content-Type: application/json`. Xom JSON API (LLM chaqirmaydi).

## Search so'rovi
- `query` (majburiy, 1–128 Unicode belgi, faqat bo'shliq bo'lmasin; operatorlar: `site:`, `-site:`, `-so'z`, `"aniq ibora"`, `-"ibora"`, `lang:uz,en`, `after:` / `before:` — yil (`after:2025`) yoki to'liq sana (`after:2025-01-01`); ko'p sayt: `site:github.com OR site:huggingface.co`). Noma'lum body maydonlari e'tiborsiz qoldiriladi.
- `count` 1–50 (default 10; narxga ta'sir qilmaydi), `ori_question` (1–128), `localization` (IP manzil), `need_content` (default false).
- Javob `results[]`: `rerank_score` (0–3; ≥ 1.5 sifatli), `title`, `url`, `snippet` (100–200 belgi), `summary` (600–800 belgi, model uchun), `content`, `site_name`, `site_icon`, `date` (RFC 3339 yoki null), `authority` (0–4, −1 noma'lum; ≥ 3 nufuzli).

## Fetch so'rovi
- `url` (≤ 8192, http/https, login:parol'siz) → `{title, content}` (Markdown).

## Billing va limitlar
- Faqat HTTP 200 + natija bo'lsa to'lanadi (bo'sh qidiruv, xato, timeout — bepul).
- QPS: **Search 100, Fetch 25** (10-18 da 5 / 5 edi) — hisob darajasida, qaysi API kalitdan qat'i nazar; ikkalasi bir-birining kvotasini yemaydi; model concurrency'dan alohida. Fetch'da domen bo'yicha QPS ham bor; har qanday oshish → 429.
- DeepSeek Harness / Claude Code / Codex (Codex Alpha Search ham) server-tool chaqiruvlari 2026-10-31 16:00 UTC dan **pullik** — 11-17 da guide «muvaffaqiyatli so'rov bo'yicha undiriladi» deydi, bepul davr eslatmasi olib tashlangan.

## Web tools — model ichida qidiruv (2026-11-13 dan)

Server-tool'lar: model o'zi onlayn chiqishni hal qiladi, qidiruv/fetch servisda bajariladi, klient tool ijro etmaydi. Messages, Responses va Chat Completions'da; **faqat `deepseek-flash`**.

| Imkoniyat | Yoqish | Nima qiladi |
|---|---|---|
| Web search | `tools: [{"type":"deepseek_web_search"}]` + thinking **o'chiq** | kerak bo'lsa qidiradi, iqtibos bilan javob |
| Chuqur qidiruv | `deepseek_web_search` + thinking **yoqiq** | ko'p bosqichli fikrlashda qidiradi, sahifa ochadi, sahifa ichida qidiradi |
| URL o'qish | `{"type":"deepseek_read_url"}` | user xabaridagi havolalarni o'qib kontekstga qo'shadi (thinking + web_search bo'lsa alohida o'qilmaydi — chuqur qidiruv o'zi ochadi) |

- Messages'da Anthropic shaklidagi bloklar: `server_tool_use` (`kind`: `search` / `deep_search` / `read_link` / `image_search` / `deep_image_search`) + `web_search_tool_result` / `web_fetch_tool_result`, matnda `citations` (`web_search_result_location`). Natija bloklarini keyingi turda o'zgartirmasdan qaytarish kerak; qidiruv natijalari keyingi turlar kontekstiga qo'shilmaydi — faqat javob matni.
- Rasm-qidiruv `deepseek_web_search` ichida (user xabarida rasm bo'lsa).
- Tool e'lon qilingan (yoki `safety_check: high`, yoki `title`) so'rovda servis o'zi hal qiladigan parametrlar e'tiborsiz: Chat'da `temperature`, `top_p`, `frequency/presence_penalty`, `stop`, `seed`, `n`, `parallel_tool_calls` va h.k. `max_tokens` har inference-qadamni cheklaydi, butun turni emas.
- `allowed_domains`, `blocked_domains`, `user_location` qo'llanmaydi.
- **Billing:** `usage.server_tool_use.tool_search / tool_fetch / tool_image_search` — undiriladigan sonlar (`web_search_requests`/`web_fetch_requests` faqat ko'rsatish uchun). Narx Search/Fetch API bilan bir xil ($0.75/1000): har query alohida, natijasiz/xato qidiruv bepul; rasm-qidiruvda har rasm + har tanlangan hudud; chuqur qidiruvda faqat internetdan olingan sahifa undiriladi, qayta ochish va `find_in_page` bepul. Javob boshlanganidan keyin xato bo'lsa ham HTTP 200, ungacha bajarilgan inference/qidiruv undiriladi.

## Xatolar
OpenAI-uslub `{"error":{message,type,param:null,code}}`. 400, 401, 402, 403 (Fetch xavfsizlik siyosati), 404 (Fetch yaroqli matn ololmadi: URL yo'q, sayt siyosati bloklagan, sayt xatosi, qo'llanmaydigan content-type yoki Markdown chiqmaydigan sahifa), 408, 413, 429, 500, 504. 408/429/5xx — kutib qayta urinish; 402 — balans; boshqa 4xx — so'rovni o'zgartirmasdan qaytarmang.

Search API reference (`/api/search/`) maydonlari guide bilan bir xil (yuqoridagi). Uning sxema-misolidagi `date` (`2026-10-19T05:41:50.090Z`) docs build vaqti ko'rinadi — 10-29 dagi hash o'zgarishining ehtimoliy sababi; mazmunan yangi maydon yo'q.

## UzExam uchun
`regen_questions` web-research qadami uchun nazariy arzon alternativa ($0.00075/qidiruv; Claude web search $10/1000 dan ~13× arzon), lekin o'zbek natijalari sifati sinalmagan; `meter_call` qoidasiga ko'ra har so'rov oldindan yozilishi kerak (narx so'rov boshiga, token emas). 100 QPS bulk ishlar uchun to'siq emas.

## Sources
- https://api-docs.deepseek.com/guides/search
- https://api-docs.deepseek.com/api/search/
- https://api-docs.deepseek.com/api/fetch
- https://api-docs.deepseek.com/quick_start/pricing/
- https://api-docs.deepseek.com/updates
- https://api-docs.deepseek.com/news/news261017
- https://api-docs.deepseek.com/guides/web_tools
- https://api-docs.deepseek.com/news/news261113

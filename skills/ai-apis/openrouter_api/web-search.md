# OpenRouter — Web search, web fetch va datetime

> Holat: 2026-10-22. Manba sahifalar shu kuni o'qildi. Jonli JSON (shu kun): `GET /api/v1/models` va
> `/models/<id>/endpoints` (`pricing.web_search`, `native_tools`). Umumiy server-tool/plugin tizimi —
> [structured-outputs-and-tools.md](structured-outputs-and-tools.md).

## 1. Uch yuza — qaysi biri

| | `openrouter:web_search` server tool | `web` plugin | `:online` model-suffiksi |
|---|---|---|---|
| Holat | **tavsiya etiladi** (beta) | **deprecated** | **deprecated** |
| Yoqish | `tools: [{"type": "openrouter:web_search", "parameters": {...}}]` | `plugins: [{"id": "web", ...}]` | `"model": "openai/gpt-5.2:online"` |
| Kim qaror qiladi | model (0..N qidiruv) | har so'rovda **doim 1 marta** | = `web` plugin |
| Engine | `auto`, `native`, `exa`, `firecrawl`, `parallel`, `perplexity` | `native`, `exa`, `firecrawl`, `parallel`, `perplexity`, berilmasa auto | plugin default |
| Natijalar umumiy qopqog'i | `max_total_results` bor | yo'q | yo'q |
| Narx | engine bo'yicha | engine bo'yicha (bir xil stavkalar) | engine bo'yicha |

([manba](https://openrouter.ai/docs/guides/features/server-tools/web-search),
[plugin](https://openrouter.ai/docs/guides/features/plugins/web-search), [online](https://openrouter.ai/docs/guides/routing/model-variants/online))

- Bitta so'rovda bitta yuza ishlating. Ikkalasi bo'lsa va tool native ishlasa, tool parametrlari (`allowed_domains`,
  `excluded_domains`, `max_results`, `user_location`, `max_uses`, `x_search`) plugin sozlamalarini bosadi; tool bermagan
  sozlama (masalan `search_prompt`) saqlanadi. Plugin non-native engine'ga pin qilingan bo'lsa yoki akkauntda «Prevent
  overrides» yoqilgan bo'lsa — plugin sozlamasi qoladi (server-tool sahifasi).
- Ilova OpenAI'ning built-in `web_search` tool turini yuborsa, OpenRouter uni avtomatik `openrouter:web_search` ga ko'taradi
  («hoist») — `:online` ni olib tashlash xavfsiz ([manba](https://openrouter.ai/docs/guides/routing/model-variants/online)).

## 2. `openrouter:web_search` server tool

Ish tartibi: model so'rov yozadi → OpenRouter engine orqali qidiradi → URL, sarlavha, kontent-parchalar modelga qaytadi →
model iqtibosli javob yozadi; kerak bo'lsa bir necha marta qidiradi
([manba](https://openrouter.ai/docs/guides/features/server-tools/web-search)).

| Parametr | Default | Izoh |
|---|---|---|
| `engine` | `auto` | `auto` = native bo'lsa native, aks holda Exa; `native` = provayder qidiruvi, bo'lmasa Exa (yoki workspace ro'yxatidagi birinchi non-native engine) |
| `mode` | engine defaulti | Exa: `instant`/`fast`/`auto`/`deep-lite`/`deep`/`deep-reasoning`; Parallel: `turbo`/`fast`/`basic`/`advanced` |
| `max_results` | 5 | bir qidiruvga 1–25 (Perplexity 1–20); native'da e'tiborsiz |
| `max_uses` | — | so'rovdagi qidiruvlar soni qopqog'i; native'da faqat Anthropic'ga uzatiladi |
| `max_total_results` | — (OpenAPI: 50) | barcha qidiruvlar bo'yicha jami natija qopqog'i |
| `search_context_size` | — | `low`/`medium`/`high`: Exa — natija boshiga 5K/15K/30K belgi (berilmasa Exa adaptiv ~2–4K); Parallel — jami; Perplexity — native parametr; native va Firecrawl'da e'tiborsiz |
| `max_characters` | — | natija boshiga aniq belgi (1–100 000), Exa/Parallel/Perplexity; `search_context_size` dan ustun |
| `user_location` | — | `{type: "approximate", city, region, country, timezone}`; faqat native qidiruvda |
| `allowed_domains` / `excluded_domains` | — | §4 jadvali |
| `x_search` | — | faqat SpaceXAI native; X/Twitter qidiruvi **opt-in** (2026-09-21 dan har post $5/1000, har profil $10/1000) |

- Native qidiruvli oilalar: OpenAI (GPT-4.1/4.1 mini/nano, GPT-5+, o3, o3 Pro, o4-mini), Anthropic (Claude 3.5 Haiku, 3.7 Sonnet,
  Claude 4+), Google (Gemini 3 Flash/Pro, 3.1 Flash/Lite, 3.5 Flash), SpaceXAI (Grok 4+), Perplexity (hammasi). GPT-4o va
  eskilarida native yo'q → Exa. Aniq tekshiruv: endpoint obyektidagi `native_tools` da `openrouter:web_search` kaliti.
- Byudjet: har qidiruv — so'rovning umumiy server-tool qadam byudjetidan 1 qadam (`max_tool_calls`, default va maksimum 30).
- Maxfiylik/mintaqa: ZDR yoqilgan bo'lsa `firecrawl` rad etiladi; boshqa engine'lar (Exa, Parallel, Perplexity, native) **o'z**
  saqlash siyosatini qo'llaydi. `us.openrouter.ai` da faqat Exa (`exa`/`auto`/omit); `eu.openrouter.ai` da hech qaysi.
- Workspace sozlamalari (Server Tools sahifasi): admin engine-ro'yxati va domenlarni **locked** (ro'yxatdan tashqari → 403) yoki
  **default** qilib qo'yadi. Plugins sahifasidagi sozlamalar server tool'larga ta'sir qilmaydi.
- Usage: `usage.server_tool_use.web_search_requests` (guide misoli); Chat Completions OpenAPI'da
  `usage.server_tool_use_details.web_search_requests` ([manba](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion)).
- Responses API'da ham `tools` orqali xuddi shunday ishlaydi.

## 3. Narxlar

Barcha narx **model tokenlariga qo'shimcha** (qidiruv natijalari input-token bo'lib ketadi)
([manba](https://openrouter.ai/docs/guides/features/server-tools/web-search)).

| Engine | Narx | Natijalar |
|---|---|---|
| **Exa** | `instant`/`fast`/`auto` **$0.007**/so'rov; `deep-lite`/`deep` $0.012; `deep-reasoning` $0.015 | 10 tagacha kiradi, keyin $0.001/natija |
| **Parallel** | `turbo`/`fast` $0.001/so'rov; `basic` (default)/`advanced` $0.005 | 10 tagacha kiradi, keyin $0.001/natija |
| **Perplexity** | $0.005/so'rov | — |
| **Firecrawl** | $0.005/qidiruv **+ $0.0125/qaytgan natija** (5 natija = $0.0675) | eng qimmat |
| **Native** | provayderdan o'tkaziladi (OpenAI/Anthropic/Google/Perplexity/SpaceXAI narxlari) | — |

Exa kechikishi: `instant` ~250 ms, `fast` ~450 ms, `auto` ~1 s, `deep-lite` ~4 s, `deep` 4–15 s, `deep-reasoning` 12–40 s.
Parallel: `turbo` ~200 ms (faqat EN/JA), `fast` ~550 ms, `basic` ~1 s, `advanced` ~3 s
([manba](https://openrouter.ai/docs/guides/features/plugins/web-search)).

**`/models` dagi `pricing.web_search`:** hujjat bo'yicha birligi — **USD / bitta web-qidiruv** (narx-obyektidagi barcha qiymatlar
USD per token/so'rov/birlik) ([manba](https://openrouter.ai/docs/guides/overview/models),
[API](https://openrouter.ai/docs/api/api-reference/models/list-all-models-and-their-properties)). Bu native-qidiruv haqi ekani
hujjatda bevosita yozilmagan, lekin qiymatlar provayder stavkalariga mos ⚠️:

| `pricing.web_search` | = 1000 qidiruvga | Misollar (jonli, 10-22) |
|---|---|---|
| `"0.01"` | $10 | 127 model: `anthropic/claude-haiku-5.5`, `openai/gpt-6-luna` (Anthropic/OpenAI $10/1k — lokal KB `../claude_api/README.md`, `../openai_api/models-and-pricing.md`) |
| `"0.014"` | $14 | 33 model: `google/gemini-3.1-flash-lite`, `gemini-2.5-flash(-lite)` (Google grounding $14/1k — `../gemini_api/models-and-pricing.md`) |
| `"0.005"` | $5 | 13: Grok 4.x, `perplexity/sonar`, `sonar-pro` |
| `"0.0025"` / `"0.007"` / `"0.018"` | $2.5 / $7 / $18 | Meta Muse (6) / `sakana/sakana-namazu` / `perplexity/sonar-pro-search` |
| yo'q | — | 287 model (masalan `deepseek/deepseek-v4.1-flash`) → qidiruv Exa orqali |

- ⚠️ Endpointga bog'liq: haiku-5.5 da native `web_search`/`web_fetch` faqat `anthropic` va `claude-on-aws` endpointlarida
  (`native_tools`); Azure/Vertex/Bedrock endpointlarida `engine: "auto"` → Exa ($0.007). gpt-6-luna — 6/7 endpoint native;
  gemini-3.1-flash-lite — 8/8. `gemini-2.5-flash(-lite)` da narx `0.014` ko'rsatilgan, lekin `native_tools` bo'sh va Gemini 2.5
  native ro'yxatda yo'q → amalda Exa bo'lishi kerak ⚠️ tekshirilmagan.

## 4. Domen filtri

| Engine | `allowed_domains` | `excluded_domains` | Izoh |
|---|---|---|---|
| Exa | ✅ | ✅ | ikkalasi birga mumkin |
| Parallel, Firecrawl, Native-Anthropic, Native-SpaceXAI | ✅ | ✅ | bir-birini istisno qiladi |
| Perplexity | ✅ | ✅ | ikkalasi berilsa server tool → 400 (plugin sahifasida: `include_domains` yutadi ⚠️ ziddiyat) |
| Native-OpenAI | ✅ | ❌ (jim e'tiborsiz) | — |
| Native-Google | ❌ | ❌ | `auto` → filtr bo'lsa Exa'ga o'tadi; `native` → 400 |

Plugin'da nomlar `include_domains` / `exclude_domains` (wildcard `*.substack.com` va yo'l `openai.com/blog` qo'llanadi).

## 5. `web` plugin (legacy) va `:online`

([manba](https://openrouter.ai/docs/guides/features/plugins/web-search))

- Maydonlar: `engine`, `mode`, `max_results` (default 5), `search_prompt`, `include_domains`, `exclude_domains`, `max_uses`,
  `user_location`, `x_search`, `enabled` ([OpenAPI](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion)).
- `search_prompt` default: qidiruv sanasini aytib, natijalarni javobga qo'shishni va manbani domen nomli markdown-havola bilan
  keltirishni so'raydigan ko'rsatma; o'z matningiz bilan almashtirsa bo'ladi.
- `engine` berilmasa: OpenAI/Anthropic/Google/Perplexity/SpaceXAI'da native, boshqalarda Exa (`auto` qidiruv usuli, Exa
  highlights — natija boshiga ~2–4K belgi). `"engine": "native"` qo'llamaydigan modelda xato berishi mumkin.
- Bepul modellarda ham (`openai/gpt-oss-20b:free:online`) qidiruv **pullik**.
- Narxni boshqarish (native): `web_search_options: {"search_context_size": "low" | "medium" | "high"}` — provayder native
  narxi kontekst hajmiga bog'liq ([manba](https://openrouter.ai/docs/guides/features/plugins/web-search),
  [parametrlar](https://openrouter.ai/docs/api_reference/parameters)). Jonli `/models`: faqat 19/468 model `supported_parameters`
  da `web_search_options` ga ega (haiku-5.5, deepseek-v4.1-flash, gemini-2.5-flash-lite — yo'q). ⚠️ Chat Completions OpenAPI
  sxemasida `web_search_options` topilmadi (grep) — server tool'ning `parameters.search_context_size` ishonchliroq.
- Mintaqaviy endpointda mintaqada bo'lmagan engine → **400** (server tool'da 403).
- ⚠️ `:online` ekvivalenti: online/plugin sahifalari `{"model": "openrouter/auto", "plugins": [{"id": "web"}]}` deb yozadi,
  Plugins sahifasi esa xuddi o'sha model + `plugins: [{"id": "web"}]` deydi — ikkinchisi mantiqan to'g'ri.

## 6. Iqtiboslar (annotations)

- **Chat Completions** — barcha modellar uchun (native-only Perplexity/OpenAI ham) OpenAI shakliga standartlashtirilgan
  ([manba](https://openrouter.ai/docs/guides/features/plugins/web-search)):
  `message.annotations[] = {"type": "url_citation", "url_citation": {"url", "title", "content", "start_index", "end_index"}}`.
  `content` — OpenRouter qo'shadi (bo'lsa); Exa'da bir sahifaning turli joylaridan olingan parchalar `[...]` bilan ajratiladi.
- **Responses API** — yassi: `output[].content[]` (`type: "output_text"`) ichida
  `annotations[] = {"type": "url_citation", "url", "start_index", "end_index", "content"?}`; streaming'da iqtiboslarni
  `response.completed` hodisasidagi to'liq javobdan oling ([manba](https://openrouter.ai/docs/api_reference/responses/web-search)).
- `start_index`/`end_index` — javob matnidagi iqtibos qilingan qism (`text[start:end]`).

## 7. Web fetch — `openrouter:web_fetch`

([manba](https://openrouter.ai/docs/guides/features/server-tools/web-fetch))

- Model aniq URL (sahifa yoki PDF) ni o'qishni so'raydi; javob: `{url, title, content, status: "completed", retrieved_at}`;
  xato: `{url, status: "failed", error: "HTTP 404: ..."}`.
- Parametrlar: `engine` (`auto`/`native`/`exa`/`openrouter`/`firecrawl`/`parallel`), `max_uses`, `max_content_tokens`
  (taxminiy token bo'yicha kesish), `allowed_domains`, `blocked_domains`.
- Engine: `auto` → native bo'lsa native, aks holda **Exa**; `native` → bo'lmasa **`openrouter`** (bepul) engine'ga tushadi.
  `exa` (BYOK ham mumkin), `openrouter` (to'g'ridan HTTP fetch + ekstraksiya), `firecrawl`, `parallel` (extract API).

| Engine | Narx | Qattiq limit |
|---|---|---|
| Exa | $1 / 1000 fetch | yo'q |
| Parallel | $1 / 1000 fetch | yo'q |
| Firecrawl | $2.50 / 1000 fetch ($0.0025/sahifa) | yo'q |
| OpenRouter | **bepul** | 50 / so'rov |
| Native | provayderdan (Anthropic web fetch — faqat tokenlar, `../claude_api/README.md`) | 50 / so'rov |

- ZDR'da `firecrawl` rad etiladi; `eu.`/`us.openrouter.ai` da **hech qaysi engine yo'q** → 403. Workspace sozlamalari web
  search'dagidek. OpenAPI'da shunga o'xshash `web-fetch` plugin ham bor (hujjatsiz ⚠️).

## 8. Datetime — `openrouter:datetime`

([manba](https://openrouter.ai/docs/guides/features/server-tools/datetime))

- Parametr: `timezone` (IANA, default `UTC`). Javob: `{"datetime": "2025-07-15T14:30:00.000-04:00", "timezone": "America/New_York"}`.
- **Bepul** (faqat tokenlar); OpenRouter in-process, barcha mintaqalarda mavjud, tashqi backend yo'q
  ([manba](https://openrouter.ai/docs/guides/features/server-tools)).

## 9. Responses API'da web search

- Server tool `tools` orqali Responses'da ham ishlaydi (tavsiya). Responses hujjatidagi `plugins: [{"id": "web", "max_results": N}]`
  misollari — deprecated yo'l ([manba](https://openrouter.ai/docs/api_reference/responses/web-search)).
- Iqtibos shakli — §6. Native ijroda provayder tool turi (`web_search_20260209` va h.k.) `native_tools` da ko'rinadi.
- Fusion server tool panel/analyst modellari web_search + web_fetch bilan ishlaydi (structured-outputs-and-tools.md §7).

## UzExam eslatmasi

- **Hozir ishlatilmaydi.** Activity-eksport (63 generatsiya, 10-21 19:59 → 10-22 08:07, jami $0.393229): web-qidiruv xarajati
  $0; `plugins` faqat OCR'da (`file-parser`). `:online` / `web` plugin / server tool yuborilmaydi — to'g'ri.
- **Qachon kerak bo'lishi mumkin:** slayddagi faktlarni tekshirish (yangi statistika, imtihon qoidalari/sanalari, «hozirgi»
  ma'lumot), manbali slaydlar. «Bugungi sana» uchun `openrouter:datetime` bepul, lekin sanani prompt'ga o'zimiz qo'yish
  oddiyroq va deterministik.
- **Narx taxmini (haiku-5.5):** lab o'rtacha ≈ $0.0022/chaqiruv. Bitta Exa-qidiruv $0.007 + ~5 natija × ~2–4K belgi ≈ 10–20K
  belgi ≈ ~2.5–5K token × $0.10/M ≈ $0.0003–0.0005 (token-belgi nisbati taxminiy ⚠️; agent-loop'da natijalar keyingi
  qadamlarda qayta kontekstga kiradi). Ya'ni **har qidiruv ≈ $0.0075 — matn chaqiruvidan ~3× qimmat**; 3 qidiruv/deck ≈ $0.023
  (≈10×). Anthropic native endpointiga tushsa $0.01/qidiruv. Ustiga UzExam 5,5 % komissiya koeffitsienti.
- **Agar yoqilsa:** server tool (plugin emas); `engine: "exa"` pin (endpointga qarab $0.007↔$0.01 sakrashining oldini oladi),
  `max_uses: 2–3`, `max_total_results: 10`, `max_characters: 2000`, top-level `max_tool_calls` past; `allowed_domains` bilan
  ishonchli manbalar (masalan uzbmb.uz, gov.uz). Firecrawl ishlatmang (eng qimmat, ZDR'da rad).
- **Hisob (CLAUDE.md «AI xarajat hisobi»):** qidiruv haqi `usage.cost` ga kiradimi — ⚠️ tekshirilmagan (FAQ: yordamchi
  xizmatlar, masalan web search, xatoli urinishda ham hisoblanishi mumkin). Yoqishdan oldin `usage.server_tool_use_details.web_search_requests`
  ni `meter_call` ga yozib, activity-eksportdagi web-ustun bilan solishtiring.
- **Maxfiylik:** `provider.data_collection: deny` faqat inference endpointlarini filtrlaydi — Exa/Parallel/Perplexity o'z
  saqlash siyosatida; foydalanuvchi shaxsiy ma'lumotini qidiruv so'roviga qo'ymang.
- `json_schema` + web search birga: iqtiboslar `message.annotations` da keladi, JSON ichiga avtomatik tushmaydi — kerak bo'lsa
  sxemaga `sources` maydonini qo'shing ⚠️ (birga ishlashi hujjatda tasvirlanmagan).

## Ziddiyatlar / tekshirilmaganlar

- Firecrawl kaliti: server-tool engine jadvalida «BYOK (your key)», Firecrawl bo'limida «OpenRouter-managed key, akkaunt shart emas».
- `max_total_results` default: guide'da yo'q, OpenAPI'da 50.
- Perplexity'da ikkala domen ro'yxati: server tool → 400, plugin → `include_domains` yutadi.
- Responses web-search sahifasidagi plugin `engine` ro'yxatida `perplexity` yo'q (boshqa sahifalarda bor).

## Sources
- https://openrouter.ai/docs/guides/features/server-tools/web-search
- https://openrouter.ai/docs/guides/features/plugins/web-search
- https://openrouter.ai/docs/guides/routing/model-variants/online
- https://openrouter.ai/docs/guides/features/server-tools/web-fetch
- https://openrouter.ai/docs/guides/features/server-tools/datetime
- https://openrouter.ai/docs/guides/features/server-tools
- https://openrouter.ai/docs/api_reference/responses/web-search
- https://openrouter.ai/docs/api_reference/parameters
- https://openrouter.ai/docs/guides/overview/models
- https://openrouter.ai/docs/api/api-reference/models/list-all-models-and-their-properties
- https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion (qisman: WebSearchPlugin/usage sxemalari grep bilan)
- https://openrouter.ai/docs/faq
- https://openrouter.ai/api/v1/models (jonli, 2026-10-22)
- https://openrouter.ai/api/v1/models/anthropic/claude-haiku-5.5/endpoints (jonli)
- https://openrouter.ai/api/v1/models/google/gemini-3.1-flash-lite/endpoints (jonli)
- https://openrouter.ai/api/v1/models/openai/gpt-6-luna/endpoints (jonli)

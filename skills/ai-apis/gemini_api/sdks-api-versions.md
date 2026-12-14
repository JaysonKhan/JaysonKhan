# Gemini — SDK'lar, API versiyalari, Interactions vs generateContent

## Hujjat manzili (2026-11-17)
- Hujjatlar `ai.google.dev/gemini-api/docs/*` dan **`aistudio.google.com/docs/*`** ga ko'chgan (eski URL'lar 301). Markdown: sahifa
  URL'iga `.md` qo'shiladi; generateContent varianti — `…/x.md?generate-content=true`; API reference — `aistudio.google.com/api-reference/*`
  (endi har metod alohida sahifa, `?api-version=v1` — v1 varianti). Indeks: `https://aistudio.google.com/llms.txt` (+ `llms-full.txt`).
  Eski `.md.txt` va `/generate-content/…` yo'llari qisman 404.
- `llms.txt` yo'riqnomasi: Interactions API default, generateContent "legacy, lekin qo'llanadi" — o'zgarmagan.

## Ikki API
- **Interactions API** (`interactions.create`, `/v1beta/interactions`, v1 da ham bor): 2026-06 dan **GA va yangi loyihalar uchun tavsiya**;
  barcha yangi model/tool/agent xususiyatlari shu yerda chiqadi. Server-side holat (`previous_interaction_id`),
  `background=true`, kuzatiladigan execution steps, managed agentlar, multi-turn'da yaxshiroq cache hit.
  Default **saqlaydi**: paid 55 kun, free 1 kun; `store=false` — stateless (background bilan mos emas).
  Paid'da retention 7/14/28/55 kun sozlanadi. 2026-05 breaking change: javob sxemasida `outputs` → `steps` (alohida sahifa).
- **generateContent** (`models/{m}:generateContent`, `:streamGenerateContent`): "legacy" deb atalgan, lekin **to'liq qo'llab-quvvatlanadi**.
  **Explicit caching va Batch API faqat shu yerda.** UzExam REST orqali shu API'ni ishlatadi.

## v1 vs v1beta
- v1 — barqaror; v1beta — yangi xususiyatlar. SDK'lar default **v1beta**.
- Faqat v1beta'da: audio output (speechConfig), **service tier (Flex/Priority)**, computer use, MCP, Live API, ephemeral tokens,
  Agents API, Webhooks API, **context caching**.
- Ikkalasida: Interactions, function calling, structured output, thinking, system instructions, code execution, Search/Maps,
  URL context, File Search, Models, Files.

## Rasmiy SDK'lar (Google GenAI SDK, GA 2025-05)
| Til | Paket |
|---|---|
| Python | `pip install google-genai` (long decode uchun ≥ 2.30.1; generateContent'da `store` uchun ≥ 2.33.0) |
| JS/TS | `npm install @google/genai` (≥ 2.29.1; `store` ≥ 2.31.0) |
| Go | `google.golang.org/genai` (`store` ≥ 1.76.0) |
| Java | `com.google.genai:google-genai` (Maven; `store` ≥ 1.79.0) |
| C#/.NET | `Google.GenAI` |
Eski kutubxonalar (`google-generativeai` va h.k.) — legacy, migratsiya tavsiya (`/migrate`).
SDK: 429/5xx ga avtomatik retry, thought signature'larni avtomatik qaytarish, `automatic_continuation`.

## Autentifikatsiya
- Header `x-goog-api-key: $GEMINI_API_KEY` (yoki `?key=`); kalit loyihaga bog'langan; OAuth ham mumkin.
- Kalitni URL query'ga qo'yish loglarda sizib chiqish xavfi — header afzal (UzExam inv. 80/116 ga mos).
- Kalit turlari (api-key sahifasi, 2026-10-29): **auth key** — servis-akkauntga bog'langan, default faqat Gemini API, sizgan kalit tez
  to'xtatiladi; 2026-05-28 dan AI Studio'da yaratilgan barcha yangi kalitlar shu turda. **Standart** kalit: API **cheklanmagan
  (unrestricted) standart kalitlarni rad etadi** (cheklangan standart kalitlar ishlaydi); uzoq ishlatilmagan cheklanmagan kalitlar
  2026-05-07 dan bloklanadi (AI Studio'da "Blocked").

## Gemini API CLI (`gemini-api`, beta, 2026-10-27)
- Stateless, bog'liqliksiz CLI (coding-agentlar, skriptlar, CI uchun); **faqat Interactions API** ustida (generateContent emas);
  bidirectional WebSocket/Live yo'q. Open-source beta — minor versiyalar orasida breaking change bo'lishi mumkin, CI'da versiyani
  pin qiling (`GEMINI_VERSION`).
- O'rnatish: install skript (macOS/Linux, Windows PowerShell), `go install github.com/google-gemini/gemini-api-cli/cmd/gemini-api@latest`
  yoki GitHub Releases. Auth: `GEMINI_API_KEY` yoki `gemini-api configure --api-key` (OS keychain; `--no-keyring` →
  `~/.config/gemini-api/config.yaml`); `gemini-api whoami`.
- Buyruqlar: `generate`, `analyze`, `transcribe`, `image`, `tts`, `music`, `video`, `agent run|status|cancel`, `files upload`, `models`;
  `--body` (xom JSON: sxema, tool'lar, `generation_config`, `"store": false`), `--dry-run`, `-o json`, `--jq`, `--agent-mode`.
  Exit kodlari: 0 OK, 1 runtime/API, 2 usage/validatsiya, 3 auth.
- Inline fayl ≤ 14 MB (base64 bilan 20 MB), kattasi — `files upload` (Files API 48 soat saqlaydi). Interactions default saqlaydi →
  maxfiy ma'lumotda `--body '{"store": false}'`.

## Migratsiyalar
- `migrate` (legacy SDK → GenAI SDK), `migrate-to-interactions` (generateContent → Interactions), `migrate-to-cloud`
  (Developer API → Gemini Enterprise Agent Platform, ilgari Vertex AI).
- Coding-agent skill'lari: `gemini-api-dev`, Gemini Docs MCP.

## Sources
- https://ai.google.dev/gemini-api/docs/libraries
- https://ai.google.dev/gemini-api/docs/api-versions
- https://ai.google.dev/gemini-api/docs/interactions-overview
- https://ai.google.dev/gemini-api/docs/interactions-breaking-changes-may-2026
- https://ai.google.dev/gemini-api/docs/migrate
- https://ai.google.dev/gemini-api/docs/migrate-to-interactions
- https://ai.google.dev/gemini-api/docs/migrate-to-cloud
- https://ai.google.dev/gemini-api/docs/get-started
- https://ai.google.dev/gemini-api/docs/generate-content/get-started
- https://ai.google.dev/gemini-api/docs/text-generation
- https://ai.google.dev/gemini-api/docs/streaming
- https://ai.google.dev/gemini-api/docs/api-key
- https://ai.google.dev/gemini-api/docs/oauth
- https://ai.google.dev/gemini-api/docs/cli
- https://ai.google.dev/gemini-api/docs/logs-datasets
- https://ai.google.dev/gemini-api/docs/coding-agents
- https://ai.google.dev/api/generate-content
- https://ai.google.dev/api/interactions-api

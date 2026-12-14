# DeepSeek — OpenAI / Anthropic / Responses moslik va Chat Completions parametrlari

> Holat: 2026-10-18; 11-17 qo'shimcha: uchala protokolda (Chat, Responses, Messages) DeepSeek-kengaytmalari paydo bo'ldi — `safety_check`, `title`, `tools[].type` = `deepseek_web_search` / `deepseek_read_url`, Chat va Messages'da `latest_reminder` roli, usage'da `safety_tokens`; Messages API uchun alohida reference sahifasi (`/api/create-message`). Tafsilot: `app-features.md`, `search-fetch.md`. Chat `model` enum hamon faqat `deepseek-flash`, `deepseek-v4-pro`.

## 1. OpenAI Chat Completions (`POST https://api.deepseek.com/chat/completions`)

Asosiy so'rov maydonlari (qisqa):
- `model`: `deepseek-flash` | `deepseek-v4-pro`.
- `messages[]`: `system` (content satr), `user` (satr yoki `text` / `image_url` / `file` qismlari), `assistant` (`content`, ixtiyoriy `prefix`, `reasoning_content`), `tool` (`tool_call_id`, content satr yoki qismlar). Har rolda ixtiyoriy `name`.
- `thinking.type` (`enabled` default | `disabled`), `reasoning_effort` (`none|low|high|max`).
- `max_tokens` 1…393 216; default 8K / 64K (thinking) / 128K (max).
- `response_format.type`: `text` | `json_object`.
- `stop`: satr yoki ≤ 16 satr.
- `stream`, `stream_options.include_usage` — `stream_options` faqat `stream: true` bilan, aks holda **400**. Usage oxirgi kontent chunk'ida keladi (alohida usage-chunk yo'q), keyin `data: [DONE]`.
- `temperature` 0–2 (default 1, thinking'da ta'sirsiz), `top_p` (modelga bog'liq — `reasoning.md`).
- `tools`, `tool_choice`, `logprobs`, `top_logprobs` (≤ 20).
- `user_id` — DeepSeek'ning o'z maydoni (OpenAI `user` emas): `[a-zA-Z0-9\-_]+`, ≤ 512; SDK'da `extra_body={"user_id": ...}`. Shaxsiy ma'lumot qo'ymang.
- `frequency_penalty`, `presence_penalty` — deprecated, jim e'tiborsiz.
- `finish_reason`: `stop`, `length`, `content_filter`, `tool_calls`, `insufficient_system_resource`, `aborted` — oxirgi ikkisi OpenAI'da yo'q, qayta urinish mantiqiga qo'shing.
- Javobda `system_fingerprint` va `model` — qaysi backend ishlaganini log qilish uchun.

## 2. Anthropic API (`base_url=https://api.deepseek.com/anthropic`)

- Anthropic SDK: `ANTHROPIC_BASE_URL=https://api.deepseek.com/anthropic`, `ANTHROPIC_API_KEY=<DeepSeek key>`.
- **Model nomi mapping:** `claude-opus*` → `deepseek-v4-pro` (V4 Pro narxida!); `claude-sonnet*`, `claude-haiku*` va boshqa `claude*` → `deepseek-flash`. `claude` bilan boshlanmaydigan noma'lum nom → 400.
- Header'lar: `x-api-key` ✓; `anthropic-version` e'tiborsiz; `anthropic-beta` e'tiborsiz, faqat `source.type="file"` rasm va Files endpointlari uchun `files-api-2025-04-14` kerak.
- Qo'llanadi: `max_tokens`, `stop_sequences`, `stream`, `system`, `temperature` (0–2), `thinking` (`budget_tokens` e'tiborsiz), `output_config` (faqat `effort`), `metadata.user_id`, `tool_choice` `none/auto/any/tool` (`disable_parallel_tool_use` e'tiborsiz).
- E'tiborsiz: `container`, `mcp_servers`, `service_tier`, `top_k`, va **barcha `cache_control`** (kesh baribir avtomatik).
- Content bloklari: `text` ✓, `image` ✓ (base64 jpeg/png/gif/webp, url, file), `thinking` ✓, `tool_use`/`tool_result` ✓ (`is_error` e'tiborsiz), `server_tool_use`/`web_search_tool_result` ✓; `document`, `search_result`, `redacted_thinking`, `code_execution_tool_result`, `mcp_tool_*`, `container_upload` — **qo'llanmaydi**. Ya'ni PDF/document yuborib bo'lmaydi.
- `citations` e'tiborsiz.
- Anthropic yuzasida suhbat o'rtasiga tool-call va system xabar qo'shish mumkin. System-prompt yangilanishi: `deepseek-flash` = `in-history` (oxirgi system xabar butun system-promptni almashtiradi), `deepseek-v4-pro` = `leading-only` (faqat boshidagi amal qiladi).

## 3. OpenAI Responses API (`POST https://api.deepseek.com/responses`)

- Codex uchun qilingan; **stateless**: `previous_response_id`, `conversation`, `store` (doim `false`), `background`, `metadata`, `include`, `prompt`, `truncation` (kontekstdan oshsa 400), `service_tier`, `safety_identifier`, `prompt_cache_key`/`prompt_cache_retention`, `context_management`, `stream_options` — qo'llanmaydi (jim e'tiborsiz).
- Qo'llanadi: `model`, `input` (satr yoki itemlar), `instructions` (birinchi system xabar), `stream`, `temperature`, `top_p`, `max_output_tokens` (reasoning'ni ham o'z ichiga oladi), `top_logprobs` 0–20, `tool_choice`, `reasoning.effort` (`summary` qabul qilinadi, lekin yaratilmaydi), `text.format` (`verbosity` ta'sirsiz), `user`.
- `parallel_tool_calls`, `max_tool_calls` e'tiborsiz (parallel doim yoqiq).
- Tools: `function` ✓; `custom` faqat `apply_patch`; `web_search` faqat `deepseek-v4-pro` bilan (server-side qidiruv), `deepseek-flash`da e'tiborsiz; `file_search`/`code_interpreter`/`computer_use`/`mcp` e'tiborsiz.
- Input itemlar: `message` (rollar user/assistant/system/developer; developer = user), `function_call`, `function_call_output`, `reasoning` (faqat plain text; `encrypted_content` yo'q), `custom_tool_call(_output)`, `web_search_call`. Fayl kirishi yo'q.
- Stream: semantik SSE hodisalari, `sequence_number`; tugash `response.completed` / `response.incomplete` / `response.failed` — **`data: [DONE]` yo'q**.
- Usage: `input_tokens` (+ `input_tokens_details.cached_tokens`), `output_tokens` (+ `output_tokens_details.reasoning_tokens`).

## 4. Agent integratsiyalari (qisqa)

Hujjatda tayyor konfiglar bor: Claude Code, Codex, OpenCode, OpenClaw, Hermes, Reasonix, WorkBuddy/CodeBuddy, Qoder, va DeepSeek Harness. Claude Code uchun: `ANTHROPIC_BASE_URL=https://api.deepseek.com/anthropic`, `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_MODEL=deepseek-flash[1m]`, `CLAUDE_CODE_EFFORT_LEVEL=max`, `CLAUDE_CODE_AUTO_COMPACT_WINDOW=786432`. Claude Code'dagi Web Search DeepSeek Search API orqali ketadi (qo'shimcha token + Search narxi; server-side tool qidiruvi 2026-11-01 00:00 Pekin vaqti / 10-31 16:00 UTC gacha bepul). UzExam backend uchun bevosita kerak emas.

## Sources
- https://api-docs.deepseek.com/api/create-chat-completion
- https://api-docs.deepseek.com/guides/anthropic_api
- https://api-docs.deepseek.com/guides/responses_api
- https://api-docs.deepseek.com/api/create-response
- https://api-docs.deepseek.com/api/list-models
- https://api-docs.deepseek.com/guides/tool_calls
- https://api-docs.deepseek.com/quick_start/agent_integrations/claude_code
- https://api-docs.deepseek.com/quick_start/agent_integrations/codex
- https://api-docs.deepseek.com/quick_start/agent_integrations/opencode
- https://api-docs.deepseek.com/quick_start/agent_integrations/openclaw
- https://api-docs.deepseek.com/quick_start/agent_integrations/hermes
- https://api-docs.deepseek.com/quick_start/agent_integrations/reasonix
- https://api-docs.deepseek.com/quick_start/agent_integrations/workbuddy
- https://api-docs.deepseek.com/quick_start/agent_integrations/qoder

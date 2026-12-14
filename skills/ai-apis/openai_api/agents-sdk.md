# Agents: Agents SDK, Agents API (beta), Agent Builder (deprecated)

> Holat: **2026-10-18**. Uch yo'l: (1) **Agents SDK** — agent sikli SIZNING ilovangizda; (2) **Agents API** (public beta, 2026-09-10) — OpenAI boshqaradigan
> sessiya/harness; (3) Responses API'ni to'g'ridan-to'g'ri ishlatish. Agent Builder **2026-11-30 da o'chadi** (ChatKit qoladi).

## Agents SDK
- O'rnatish: `pip install openai-agents` (Python), `npm install @openai/agents` (TypeScript; 2026-05-06 dan sandbox + ochiq harness bilan).
- Asosiy tushunchalar: `Agent` (instructions, `model`, `model_settings` — reasoning effort, verbosity, tool behavior; tools; `handoffs`), `Runner.run` / `Runner.run_streamed`
  (`max_turns`, `RunConfig`), `@function_tool`, hosted tools va MCP, **guardrails** (`input_guardrails`/`output_guardrails`) va inson-tasdig'i, sessiyalar
  (masalan `SQLiteSession`), **tracing** (dashboard'da), `SandboxAgent` (konteynerda fayl/komanda/paket, snapshot, mount).
- Model: production'da aniq belgilang (agent darajasida, run darajasida yoki `OPENAI_DEFAULT_MODEL`); SDK hujjati yangi ishlar uchun `gpt-6-astra` dan boshlashni, keyin kichikroqqa tushishni tavsiya qiladi.
- Transport: ko'p Responses aylanishlari uchun Responses WebSocket transporti; ovoz uchun alohida Realtime/voice yo'l. Boshqa provayder modellari — adapter orqali.
- 2026-04-15: sandbox'lar, ochiq harness, xotira (memory) boshqaruvi qo'shildi.

## Agents API (beta; API referensida `beta → agents` bo'limi)
- OpenAI sessiya orkestratsiyasi, kontekst compaction va recovery'ni boshqaradi; siz toollarni (functions, MCP connections, plugins, vaults) va muhitni tanlaysiz.
- Muhit: OpenAI-hosted sandbox, prewarmed, self-hosted yoki provayderlar (AWS, Cloudflare, Daytona, E2B, Modal, Vercel, …). Computer use (hosted brauzer) — 2026-09-29.
- Tushunchalar: Environment, Session (doimiy agent nusxasi), turn, events/items; webhooks; tracing va trace eksporti.
- Narx: model tokenlari oddiy narxda + tool va sandbox compute; subagentlar va retry'lar ham hisobga. Prompt caching Responses bilan bir xil
  (sessiya ichida kontekst prefiksi saqlanadi, lekin hit kafolat emas; cache-write haqi bor modellarda yozish ham pullik).
- Funksiyalar default eager yuklanadi; `{type: "tool_search"}` + `defer_loading: true` bilan kechiktirish. Programmatic Tool Calling default yoqilgan (`exec` tool).

## Multi-agent (Responses, beta)
`gpt-6.1-sol` va GPT-5.6 da modelning o'zi subagentlarga ish taqsimlashi mumkin (bitta Responses so'rovida). Astra subagentlarga kamroq delegatsiya qiladi — prompt bilan sozlanadi.

## Deprecated
- **Agent Builder** → 2026-11-30 shutdown (migratsiya: Agents SDK yoki ChatGPT Workspace Agents).
- **Evals platformasi** → 2026-10-31 read-only, 2026-11-30 shutdown (Promptfoo'ga migratsiya qo'llanmasi bor).
- **Reusable prompts** (`v1/prompts`) → 2026-11-30.
- **Assistants API** → 2026-08-26 o'chgan.

## UzExam eslatmasi
UzExam'da agent-orkestratsiya Django ichida (mentor zaxira-zanjiri, editorial writer→reviewer). SDK/Agents API'ga ehtiyoj yo'q; agar kerak bo'lsa,
`meter_call` qoidasi (har pullik chaqiriq oldidan) SDK ichidagi retry'larni ham qamrashi shart — SDK retry'larini o'chirib, o'zimiz boshqarish xavfsizroq.

## Sources
- https://developers.openai.com/api/docs/guides/agents
- https://developers.openai.com/api/docs/guides/agents/sdk
- https://developers.openai.com/api/docs/guides/agents/quickstart
- https://developers.openai.com/api/docs/guides/agents/models
- https://developers.openai.com/api/docs/guides/agents/running-agents
- https://developers.openai.com/api/docs/guides/agents/guardrails-approvals
- https://developers.openai.com/api/docs/guides/agents/sandboxes
- https://developers.openai.com/api/docs/guides/agents-api/overview
- https://developers.openai.com/api/docs/guides/agents-api/observability
- https://developers.openai.com/api/docs/guides/agents-api/sessions
- https://developers.openai.com/api/docs/deprecations

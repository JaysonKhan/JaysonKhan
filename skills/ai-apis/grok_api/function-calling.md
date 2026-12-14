# Grok — Function calling (client-side tool'lar)

## Oqim
1. `tools` ga `{"type":"function", name, description, parameters}` qo'shiladi (Responses'da tekis, Chat Completions'da `{"type":"function","function":{...}}`).
2. Model `tool_call` (Chat) / `function_call` output item (Responses) qaytaradi.
3. Siz bajarasiz va natijani qaytarasiz (Responses: `function_call_output` item; Chat: `role:"tool"` xabar).
4. Model davom etadi.

## Parametrlar
| Parametr | Qiymatlar |
|---|---|
| `tool_choice` | `"auto"` (default), `"required"`, `"none"`, `{"type":"function","function":{"name":"..."}}` |
| `parallel_tool_calls` | default yoqiq; `false` → bitta chaqiruv |
| `max_turns` (Responses) | faqat server-side agentik turlar soni; client-tool chaqiruvi "checkpoint" — keyingi so'rov hisobni qaytadan boshlaydi |

## Sxema qoidalari
- `parameters` ildizi **object** bo'lishi shart (yoki har tarmog'i object bo'lgan `anyOf`/`oneOf`). Skalyar/massiv ildiz → **400** (tool nomi bilan).
- Argumentlar doim strict sxemaga mos (structured-output qoidalari bilan bir xil).
- `description` ixtiyoriy, lekin tavsiya etiladi.
- Tool soni chegarasi hujjatlarda **mos emas**: guide "max 350 tools per request", reference "max 1000 tools/functions" (chat batch reference'da 128). Xavfsiz chegara: ≤128.

## Gotchalar
- **Streaming'da function call bitta chunk'da to'liq keladi**, bo'laklab emas.
- Reasoning modelda agent-loop: chiqish massividagi `reasoning` item'ini `function_call` bilan birga **o'zgartirmay** qaytaring — aks holda model rejasini yo'qotadi va kesh buziladi. Tipik xatolar: faqat `output_text` ni assistant xabari qilib qo'shish; item'larni filtrlash/qayta tartiblash; Chat Completions formatiga qayta qurish.
- Server-side tool'lar (`web_search`, `x_search`, `code_interpreter`, `file_search`, `mcp`) bilan aralashtirish mumkin: server tool'lar avtomatik bajariladi, client tool'da ijro to'xtaydi va sizga qaytadi.
- Tur aniqlash (Responses): `output[].type` — `function_call` = client; `web_search_call`, `custom_tool_call` (X search, `call_id` `xs_`; attachment search `as_`), `code_interpreter_call`, `file_search_call`, `mcp_call` = server.
- Multi-agent modeli (`grok-4.20-multi-agent`) client-side function'larni **qo'llamaydi**.
- Batch'da function tool'lar ishlaydi, lekin ko'p bosqichli loop har bosqichda yangi batch so'rovini talab qiladi.

## Sources
- https://docs.x.ai/developers/tools/function-calling
- https://docs.x.ai/developers/tools/advanced-usage
- https://docs.x.ai/developers/tools/tool-usage-details
- https://docs.x.ai/developers/model-capabilities/text/best-practices
- https://docs.x.ai/developers/rest-api-reference/inference/responses

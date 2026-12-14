# DeepSeek — Thinking mode va `reasoning_content`

> Holat: 2026-10-18.

## Yoqish / o'chirish va effort

**Thinking DEFAULT YOQILGAN**, default effort `high`. Ya'ni parametr bermasangiz har so'rov reasoning tokenlarini (output narxida) sarflaydi.

| | OpenAI Chat Completions | Anthropic `/messages` | Responses API |
|---|---|---|---|
| Yoqish/o'chirish | `thinking: {"type": "enabled" \| "disabled"}` | `thinking: {"type": ...}` (`budget_tokens` e'tiborsiz) | `reasoning: {"effort": "none" \| "low" \| "high" \| "max"}` (`none` = o'chiq) |
| Effort | `reasoning_effort: "low" \| "high" \| "max"` (`"none"` ham thinking'ni o'chiradi) | `output_config: {"effort": ...}` | `reasoning.effort` |

- OpenAI Python SDK'da `thinking` — `extra_body={"thinking": {"type": "disabled"}}` orqali; `reasoning_effort` — oddiy argument.
- Moslik uchun qabul qilinadigan qiymatlar: `minimal`→low, `medium`→high, `xhigh`→high, `ultra`→max.
- Tavsiya (DeepSeek): `low` — oddiy vazifa, `high` — kundalik agent, `max` — murakkab.

## Parametr cheklovlari thinking rejimida

- `temperature`, `presence_penalty`, `frequency_penalty` — xatosiz qabul qilinadi, lekin **ta'sirsiz**. (`frequency_penalty`/`presence_penalty` umuman deprecated — har ikki rejimda ta'sirsiz.)
- `top_p`: `deepseek-flash` — faqat thinking'da ishlaydi, diapazon 0.95–1.0 (pastrog'i 0.95 ga tortiladi), non-thinking'da 1.0 ga qotirilgan. `deepseek-v4-pro` — thinking'da e'tiborsiz (tools bo'lsa 0.95, bo'lmasa 1.0), non-thinking'da ishlaydi.
- `max_tokens` default: non-thinking 8K, thinking 64K, `max` effort'da 128K; yuqori chegara 384K (393 216). Reasoning ham shu limitga kiradi.
- `tool_choice: required`/nomli — thinking'da 400.
- FIM — faqat non-thinking.

## `reasoning_content` bilan ishlash

- Javobda `message.reasoning_content` (stream'da `delta.reasoning_content`) — `content` bilan bir sathda. Responses API'da alohida `reasoning` output item (`reasoning_text`).
- **Tools YO'Q so'rovlar:** keyingi turda `reasoning_content` qaytarish shart emas; yuborilsa ham e'tiborsiz va kontekstga qo'shilmaydi (prefiks keshiga ham ta'sir qilmaydi).
- **Tools BOR so'rovlar:** oldingi BARCHA turlardagi `reasoning_content`ni (tool chaqirilmagan turlarnikini ham) qaytarish SHART, aks holda **400**. Eng oson: `messages.append(response.choices[0].message)`.
- Chat prefix completion + thinking: oxirgi assistant xabarda `reasoning_content` (Beta) berib, CoT'ni davom ettirish mumkin (`prefix: true` majburiy).
- `logprobs` ham `content`, ham `reasoning_content` uchun alohida qaytadi.
- Billing: reasoning tokenlari `completion_tokens` ichida (alohida `completion_tokens_details.reasoning_tokens`) — output narxida.

## UzExam uchun

Bulk kontent (tarjima, tasniflash, formatlash) uchun `thinking: disabled` aniq yuborilsin — aks holda default `high` reasoning output xarajatini bir necha baravar oshiradi. `provider_protocols.chat_payload` allaqachon non-quality chaqiruvlarda `disabled` yuboradi. Yechim tekshirish (ko'r-yechish) kabi vazifalarda `low`/`high` sinab ko'ring.

## Sources
- https://api-docs.deepseek.com/guides/thinking_mode
- https://api-docs.deepseek.com/guides/multi_round_chat
- https://api-docs.deepseek.com/api/create-chat-completion
- https://api-docs.deepseek.com/api/list-models
- https://api-docs.deepseek.com/news/news260813

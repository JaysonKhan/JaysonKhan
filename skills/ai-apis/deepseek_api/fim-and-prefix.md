# DeepSeek — FIM va Chat Prefix Completion (Beta)

> Holat: 2026-10-18. Ikkalasi ham `base_url="https://api.deepseek.com/beta"` talab qiladi.

## FIM — `POST /completions`

- Model: `deepseek-flash` yoki `deepseek-v4-pro`, **faqat non-thinking rejimda**.
- Maydonlar: `prompt` (majburiy, prefiks), `suffix` (ixtiyoriy), `max_tokens` (FIM uchun maksimum **4K**), `stop` (≤ 16 ta; qaytgan matnda stop-satr bo'lmaydi), `echo` (`suffix`/`logprobs` bilan birga ishlamaydi), `logprobs` (≤ 20), `stream` + `stream_options.include_usage`, `temperature`, `top_p`. `frequency_penalty`/`presence_penalty` — deprecated, ta'sirsiz.
- Javob: `choices[].text`.
- Misol: `client.completions.create(model="deepseek-flash", prompt="def fib(a):", suffix="    return fib(a-1) + fib(a-2)", max_tokens=128)`.

## Chat Prefix Completion

- Oxirgi xabar `role: "assistant"` bo'lishi va unda `"prefix": true` bo'lishi shart; model shu matndan davom ettiradi.
- Foydasi: chiqish formatini majburlash (masalan prefiks `"```json\n"` + `stop=["```"]`), yoki `max_tokens` sababli kesilgan javobni davom ettirish (kesilgan matnni prefiks qilib qayta yuborish).
- Thinking rejimida oxirgi assistant xabarga `reasoning_content` ham berish mumkin (Beta).

## Gotcha

- Beta endpointlar barqaror kontrakt emas; production quvurida fallback bo'lsin.
- Stream'da usage alohida chunk'da kelmaydi: oxirgi kontent chunk'i (bo'sh delta + `finish_reason`) `usage`ni olib keladi.

## Sources
- https://api-docs.deepseek.com/guides/fim_completion
- https://api-docs.deepseek.com/guides/chat_prefix_completion
- https://api-docs.deepseek.com/api/create-completion
- https://api-docs.deepseek.com/api/create-chat-completion

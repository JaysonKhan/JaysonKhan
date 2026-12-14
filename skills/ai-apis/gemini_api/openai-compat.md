# Gemini — OpenAI-compatible endpoint

- Base URL: `https://generativelanguage.googleapis.com/v1beta/openai/`; kalit = Gemini API key; `model="gemini-3.8-flash"`.
  OpenAI Python/JS kutubxonalari va REST. Hali **beta**; Google yangi integratsiyalar uchun to'g'ridan-to'g'ri Gemini API'ni tavsiya qiladi.
- Qo'llanadi: chat completions (streaming), function calling, rasm/audio tushunish, structured output, embeddings
  (`gemini-embedding-2-preview`, `gemini-embedding-001`), rasm generatsiyasi (`gemini-2.5-flash-image`,
  `gemini-3-pro-image-preview`; `prompt, model, n, size, response_format`), video (`/v1/videos`, Veo — 2026-10-22 da o'chirilgan;
  Omni Flash faqat native SDK / Interactions API orqali),
  models list/retrieve, Batch (create/status/results; fayl yuklash/yuklab olish genai SDK bilan).
- **`service_tier`** nomi va mantiqi OpenAI bilan bir xil: `flex`, `priority`; default `standard` (OpenAI `default`).

## reasoning_effort → Gemini mapping
| `reasoning_effort` | 4 Argon | 3.1 Flash-Lite | 3 Flash | 2.5 (`thinking_budget`) |
|---|---|---|---|---|
| `minimal` | `low` | `minimal` | `minimal` | 1,024 |
| `low` | `low` | `low` | `low` | 1,024 |
| `medium` | `medium` | `medium` | `medium` | 8,192 |
| `high` | `high` | `high` | `high` | 24,576 |
- `none` faqat 2.5 (Pro'dan tashqari) uchun thinking'ni o'chiradi; Gemini 3 da o'chirib bo'lmaydi.
- `reasoning_effort` va `thinking_level/budget` ni birga berib bo'lmaydi.

## extra_body (Gemini-ga xos maydonlar)
```python
extra_body={"extra_body": {"google": {
    "thinking_config": {"thinking_level": "low", "include_thoughts": True},
    "cached_content": "cachedContents/abc123"}}}
```
Rasm uchun `aspect_ratio`, `generation_config`, `safety_settings`, `tools` ([{"google_search": {}}]); video uchun
`duration_seconds` (4/6/8), `resolution`, `negative_prompt`, `seed`, `reference_images` va b. Ro'yxatda yo'q
parametrlar **jimgina e'tiborsiz** qoldiriladi.
- Gemini 3 thought signature'lari chat completions'da ham qo'llanadi.

## Gotchas
- Gemini xususiyatlarining hammasi ham yo'q (masalan explicit cache yaratish, `responseFormat` nozik sozlamalari) — to'liq nazorat uchun native API.
- Search grounding faqat Gemini 3+ da.

## Sources
- https://ai.google.dev/gemini-api/docs/openai
- https://ai.google.dev/gemini-api/docs/thought-signatures
- https://ai.google.dev/gemini-api/docs/optimization

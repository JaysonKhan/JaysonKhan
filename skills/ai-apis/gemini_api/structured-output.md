# Gemini — structured output (JSON Schema)

## Asosiy
- Yangi maydon (REST generateContent): `generationConfig.responseFormat` →
  `{"text": {"mimeType": "APPLICATION_JSON", "schema": {...JSON Schema...}}}`. API reference'da (2026-10-29) `TextResponseFormat.mimeType`
  — **enum** (`APPLICATION_JSON`, `TEXT_PLAIN`), `"application/json"` satri emas; rasmiy REST misoli ham enum bilan. `schema` faqat
  `APPLICATION_JSON` bilan; bu yerda schema — JSON Schema (`"type": "object"`, nullable = `["string", "null"]`).
- Rasmiy SDK misollari (Python/JS/Go, generateContent) hozir ham `response_mime_type: "application/json"` + `response_json_schema`
  bilan yozilgan. Interactions API'da esa `response_format: {"mime_type": "application/json", "schema": ...}` (kichik harfli satr).
- Eski maydonlar: reference'da `responseSchema` (OpenAPI-subset `Schema`: `type` enum `STRING`/`OBJECT`…, `nullable`) va
  `_responseJsonSchema` — **"Deprecated. Use `responseFormat` instead"**; `responseMimeType` o'zi deprecated deb belgilanmagan.
  Hammasi hali qabul qilinadi.
- `responseMimeType` qiymatlari: `text/plain` (default), `application/json`, `text/x.enum`.
- Javob sintaktik to'g'ri JSON, kalitlar **sxemadagi tartibda** chiqadi.
- Streaming: bo'laklar qisman JSON satrlari, birlashtirilganda to'liq obyekt.

## Qo'llanadigan JSON Schema qismi
- `type`: `string`, `number`, `integer`, `boolean`, `object`, `array`, `null` (nullable: `"type": ["string","null"]`).
- Umumiy: `title`, `description`, `enum`, `format` (`date-time`, `date`, `time`), `$ref`, `$defs`, `$anchor`, `anyOf`,
  `oneOf` (= anyOf).
- object: `properties`, `required`, `additionalProperties`; array: `items`, `prefixItems`, `minItems`, `maxItems`;
  son: `minimum`, `maximum`. Nostandart `propertyOrdering` ham mumkin (Gemini 2.0 uchun majburiy edi).
- Qo'llanmaydigan xossalar **jimgina e'tiborsiz** qoldiriladi. Juda katta/chuqur sxema rad etilishi mumkin —
  nomlarni qisqartiring, nesting'ni kamaytiring. Rekursiya cheklangan darajada ochiladi, faqat required bo'lmagan maydonlarda.

## Tool'lar bilan birga (Preview, faqat Gemini 3+ / 4)
Structured output + Google Search, URL context, code execution, file search, function calling bitta so'rovda.
Function calling + structured output birga bo'lsa default mode `VALIDATED`.

## Qo'llab-quvvatlovchi modellar
4 Argon, 3.8 Flash, 3.6 Flash, 3.5 Flash-Lite, 3.1 Flash-Lite, 3.1 Pro Preview, 2.5 Pro/Flash/Flash-Lite (2.0 — `propertyOrdering` bilan).

## Best practice / gotchas
- Har maydonga aniq `description`; cheklangan qiymatlar uchun `enum`; hamma maydonni `required` qiling.
- Promptda maydonlar tartibini alohida aytmang — sxema tartibidan farq qilsa matn takrorlanishi mumkin.
- Prompt/misollarda `\u`, `\t` kabi escape ketma-ketliklar takroriy `\n` ga olib kelishi mumkin — UTF-8 belgilar yozing.
- Gemini 3.6+ da "prefilled model turn" (oxirgi turn `model` bo'lishi) **400** — JSON'ni majburlash uchun prefill o'rniga structured output ishlating.
- Structured output = yakuniy javob formati; function calling = model sizdan amal so'rashi.
- `responseSchema` → `responseFormat` ko'chishda sxemani OpenAPI-uslubdan JSON Schema'ga aylantiring (`OBJECT` → `object`,
  `nullable: true` → `["...", "null"]`) va `mimeType` enum'ini yozing; `"application/json"` satri bilan yuborish sinovdan o'tmagan.
- Nano Banana (rasm) modellarida structured output yo'q.

## Sources
- https://ai.google.dev/gemini-api/docs/structured-output
- https://ai.google.dev/gemini-api/docs/generate-content/structured-output
- https://ai.google.dev/api/generate-content
- https://ai.google.dev/gemini-api/docs/troubleshooting
- https://ai.google.dev/gemini-api/docs/whats-new-gemini-3.6

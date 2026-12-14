# Structured Outputs (JSON Schema)

> Holat: **2026-10-18**.

## Ikki shakl
1. **Javob formati** — model foydalanuvchiga javobni sxema bo'yicha qaytaradi:
   - Responses: `text: {format: {type: "json_schema", name: "...", strict: true, schema: {...}}}`
   - Chat Completions: `response_format: {type: "json_schema", json_schema: {name: "...", strict: true, schema: {...}}}`
2. **Function calling** `strict: true` — tool argumentlari sxemaga qat'iy mos (qarang `tools.md`).
Qoida: tizimingizdagi funksiya/ma'lumotga ulansa — function calling; foydalanuvchiga javob tuzilmasi kerak bo'lsa — `text.format`.

JSON mode (`{type: "json_object"}`) — faqat yaroqli JSON kafolati, sxema emas. Imkon bo'lsa Structured Outputs ishlating.
SDK yordamchilari: Python `pydantic.BaseModel` (`client.responses.parse`), JS `zod`, Ruby Sorbet `T::Struct`.

## Sxema cheklovlari (qat'iy rejim)
- Turlar: string, number, integer, boolean, object, array, enum, `anyOf`. `$defs`/definitions va rekursiya (`#`) qo'llanadi.
- **Root** — `object` bo'lishi shart, root'da `anyOf` mumkin emas (Zod discriminated union tuzog'i).
- **Hamma maydon `required`**; ixtiyoriylikni `["string","null"]` union bilan bering.
- **Har obyektda `additionalProperties: false`**.
- String: `pattern`, `format` (`date-time`, `time`, `date`, `duration`, `email`, `hostname`, `ipv4`, `ipv6`, `uuid`).
  Number: `multipleOf`, `minimum`, `maximum`, `exclusiveMinimum`, `exclusiveMaximum`. Array: `minItems`, `maxItems`.
- Qo'llanmaydi: `allOf`, `not`, `dependentRequired`, `dependentSchemas`, `if/then/else`. Fine-tuned modellarda qo'shimcha cheklovlar.
- Hajm: ≤5 000 obyekt xususiyati, ≤10 daraja ichma-ich; nomlar+enum+const jami ≤120 000 belgi; ≤1 000 enum qiymati
  (250 dan ortiq string-enum bo'lsa jami ≤15 000 belgi).
- Chiqish kalitlari sxemadagi tartibda keladi.

## Gotcha
- Yangi sxemaning **birinchi** so'rovi qo'shimcha kechikish beradi (sxema qayta ishlanadi), keyingilari yo'q.
- `text.format` / sxema o'zgarishi **kesh prefiksini buzadi** (`text_format_changed`) — sxemani barqaror tuting.
- Rad etish: javobda `refusal` maydoni keladi (sxemaga mos bo'lmasligi mumkin) — alohida ishlang.
- `max_output_tokens` ga yetsa javob to'liq bo'lmaydi → `status: incomplete` ni tekshiring.
- Kirish sxemaga umuman mos kelmasa model baribir to'ldirishga urinadi (gallyutsinatsiya) — promptda «mos kelmasa bo'sh qaytar» qoidasini bering.
- Streaming bilan ishlaydi (SDK yordamchilari bilan qisman JSON).

## UzExam eslatmasi
Editorial (`apps/routine/services/editorial_prompt.py`) hozir JSON'ni matn ichida so'raydi va `parse_object` bilan o'qiydi (``` o'ramini olib tashlab).
`gpt-6.1-sol`/`gpt-5.6-sol` Chat Completions'da `response_format: json_schema, strict: true` ni qo'llaydi — parse-xatolari va qayta urinishlarni kamaytiradi.
Sxemani statik prefiks qismi sifatida barqaror ushlang (kesh uchun).

## Sources
- https://developers.openai.com/api/docs/guides/structured-outputs
- https://developers.openai.com/api/docs/guides/function-calling
- https://developers.openai.com/api/docs/guides/prompt-caching/diagnostics

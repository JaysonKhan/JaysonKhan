# Grok — Structured Outputs

## Yoqish
| API | Parametr |
|---|---|
| Chat Completions | `response_format: {"type":"json_schema","json_schema":{"name":"...","schema":{...}}}`; yoki `{"type":"json_object"}` (istalgan to'g'ri JSON); default `{"type":"text"}` |
| Responses | `text: {"format": {...}}` (OpenAI Responses shakli; OpenAI SDK: `client.responses.parse(..., text_format=PydanticModel)`) |
| xai_sdk | `chat.parse(PydanticModel)` → `(response, obj)`; yoki `response_format=Model` + `sample()/stream()` (JSON satr qaytadi, o'zingiz parse qilasiz; streaming shu yo'l bilan) |
| Tool calling | tool `parameters` sxemasi doim **strict** (`strict` yashirincha `true`) |

"Qo'llab-quvvatlanadigan sxema xususiyatlari ishlatilsa, javob sxemaga mos kelishi kafolatlanadi." Barcha joriy matn modellari (grok-4.7, 4.3, 4.20, …) `Structured outputs: Yes`. Structured output + tool'lar birga faqat Grok 4 oilasida.

## JSON Schema qo'llovi
- Draft 2020-12 eng yaxshi; Draft-07 ham qabul qilinadi.
- Turlar: `string, number, integer, boolean, null, enum, const, array, object, anyOf, oneOf (= anyOf), allOf (bitta subschema), $ref/$defs (siklik emas)`.
- **`additionalProperties` default `false`** — qo'shimcha kalitlar kerak bo'lsa aniq `true`.
- `required` da yo'q maydon — ixtiyoriy. Nullable: `{"type":["string","null"]}` yoki `anyOf` ichida `null`.
- Majburiy `format`: `date, time, date-time, email, uuid, ipv4, ipv6, uri`; boshqalari best-effort.
- Kafolatlangan chegaralar: `minLength/maxLength` ≤ 2048, `minItems/maxItems` ≤ 256, `minProperties/maxProperties` ≤ 64, min/max sonlar — cheksiz. Undan katta qiymatlar qabul qilinadi, lekin faqat model xulqiga tayanadi.
- Best-effort (majburlanmaydi): `not`, `if/then/else`, ko'p subschema'li `allOf`, ro'yxatdan tashqari `format`.
- **400 bilan rad**: bo'sh `enum`/`anyOf`; xossa sxemasi `true`/`false`; `maxContains/minContains`; `items` massiv sifatida (tuple uchun `prefixItems`).

## `pattern` (regex) farqlari
- Qo'llanadi: sinflar, `.`, `|`, guruhlar, `* + ? {n,m}`, `\d \w \s`, `\xHH \uHHHH \u{...}`.
- Yo'q: backreference, `\p{L}` Unicode xossalari, `\b`, lookahead/lookbehind, `(?i)` modifikatorlar.
- `.` yangi qatorni ham tutadi; `^`/`$` yashirin — pattern doim **butun satrga** mos keladi; capturing guruhlar ta'sirsiz.
- Diqqat (UzExam): o'zbek apostrofi `’`/`ʻ` bilan `\p{L}` ishlatib bo'lmaydi — aniq belgilar sinfini yozing.

## Gotchalar
- OpenAI `zodResponseFormat` / Pydantic `parse()` ishlaydi (OpenAI SDK, `base_url` almashtirilsa).
- Sxema juda katta/murakkab bo'lsa ham qabul qilinadi, lekin cheklovlardan oshgan qism kafolatsiz — server tarafida qayta validatsiya qiling.

## Sources
- https://docs.x.ai/developers/model-capabilities/text/structured-outputs
- https://docs.x.ai/developers/tools/function-calling
- https://docs.x.ai/developers/rest-api-reference/inference/responses
- https://docs.x.ai/developers/rest-api-reference/inference/chat-completions

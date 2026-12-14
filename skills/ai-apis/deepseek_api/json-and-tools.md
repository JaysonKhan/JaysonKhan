# DeepSeek — JSON Output va Tool Calls

> Holat: 2026-10-18.

## JSON Output (`response_format`)

- Yoqish: `response_format={"type": "json_object"}` (qiymatlar faqat `text` | `json_object`). **`json_schema` turi YO'Q** — sxemaga qat'iy rioya kerak bo'lsa `strict` tool-call ishlating (pastda).
- Majburiy shartlar:
  1. system yoki user promptda «json» so'zi bo'lsin va kerakli tuzilma namunasi berilsin. Bo'lmasa model to `max_tokens`gacha bo'sh joy (whitespace) chiqarib «qotib qolgandek» bo'lishi mumkin — pul ham yonadi.
  2. `max_tokens`ni yetarli qo'ying; `finish_reason="length"` bo'lsa JSON kesilgan.
- Ma'lum muammo: ba'zan `content` bo'sh qaytadi — promptni o'zgartirish tavsiya qilinadi; kodda bo'sh/yaroqsiz JSON uchun qayta urinish bo'lsin.
- Responses API'da `text.format` to'liq qo'llanadi.

## Tool Calls (function calling)

Chat Completions parametrlari:
- `tools[]`: faqat `{"type":"function","function":{name, description, parameters, strict}}`. `name` — `a-zA-Z0-9_-`, ≤ 128 belgi, takrorlanmas. `parameters` bo'lmasa — parametrsiz funksiya. 2024 e'lonida bitta so'rovda 128 tagacha funksiya va parallel chaqiruv ko'rsatilgan.
- `tool_choice`: `none` | `auto` | `required` | `{"type":"function","function":{"name":...}}`. Default: tools bo'lmasa `none`, bo'lsa `auto`.
- **Gotcha:** `required` va nomli tool_choice **thinking rejimida 400** qaytaradi — avval `thinking: {"type":"disabled"}` qiling.
- Javob: `message.tool_calls[]{id, type:"function", function{name, arguments}}`, `finish_reason="tool_calls"`. `arguments` — JSON satr, har doim ham yaroqli emas va sxemada yo'q parametr bo'lishi mumkin → kodda validatsiya qiling.
- Natijani qaytarish: `{"role":"tool","tool_call_id":..., "content": ...}` (content satr yoki rasm qismlari massivi bo'lishi mumkin).
- Stream'da har tool call'ning birinchi chunk'i `id/type/function.name`ni, keyingilari faqat `arguments` bo'laklarini olib keladi (`index` bo'yicha yig'ing).
- Thinking rejimida tool call (V3.2 dan): har sub-so'rovda oldingi **barcha** turlarning `reasoning_content`ini qaytarish SHART, aks holda 400 (`reasoning.md`).
- Suhbat o'rtasiga model yaratmagan tool-call qo'shish: Chat Completions'da **mumkin emas** (faqat system xabar qo'shish mumkin); buning uchun Anthropic `/messages` yoki Responses API ishlating.

### `strict` rejim (Beta)

- `base_url="https://api.deepseek.com/beta"` + **har bir** funksiyada `"strict": true`. Thinking va non-thinking rejimlarida ishlaydi.
- Server sxemani tekshiradi; qo'llanmaydigan tip bo'lsa xato qaytaradi.
- Qo'llanadigan tiplar: `object`, `string`, `number`, `integer`, `boolean`, `array`, `enum`, `anyOf`, hamda `$ref` + `$def` (rekursiya ham).
- `object`: barcha xossalar `required`da, `additionalProperties: false` majburiy.
- `string`: `pattern`, `format` (`email`, `hostname`, `ipv4`, `ipv6`, `uuid`) bor; `minLength`/`maxLength` YO'Q.
- `number`/`integer`: `const`, `default`, `minimum`, `maximum`, `exclusiveMinimum`, `exclusiveMaximum`, `multipleOf`.
- `array`: `minItems`/`maxItems` YO'Q (masalan «aniq 4 variant» ni sxema bilan majburlab bo'lmaydi — kodda tekshiring).

Qisqa misol:
```json
{"type":"function","function":{"name":"save_question","strict":true,
 "parameters":{"type":"object","properties":{"stem":{"type":"string"},"answer":{"type":"string","enum":["A","B","C","D"]}},
  "required":["stem","answer"],"additionalProperties":false}}}
```

## UzExam uchun

Savol-generatsiyada (MCQ) `strict` tool + `enum` javob kaliti — eng ishonchli tuzilma; `json_object` esa sxema kafolati bermaydi. Variantlar sonini (`minItems`) sxema tekshirmaydi — import gate'larida (`import_rules.py`) tekshiruv qolsin.

## Sources
- https://api-docs.deepseek.com/guides/json_mode
- https://api-docs.deepseek.com/guides/tool_calls
- https://api-docs.deepseek.com/api/create-chat-completion
- https://api-docs.deepseek.com/news/news0725

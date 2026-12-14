# OpenRouter — reasoning (thinking) tokenlari

> Holat: 2026-10-22. Manba sahifalar shu kuni o'qildi. Model-faktlar — jonli `GET /api/v1/models` (2026-10-22).

## Asosiy qoidalar

- Reasoning tokenlari **chiqish (output) tokeni sifatida** to'lanadi va ko'p provayderda `max_tokens` (yoki `max_completion_tokens`) byudjetini ko'rinadigan javob bilan **bo'lishadi** ([reasoning tokens](https://openrouter.ai/docs/guides/best-practices/reasoning-tokens)).
- Model reasoning qaytarsa, default'da javobda bo'ladi: `choices[].message.reasoning` (matn) va `reasoning_details[]` (strukturali). Ba'zi modellar (masalan OpenAI o-seriya) reasoning matnini qaytarmaydi, lekin baribir to'lanadi.
- `usage.completion_tokens` reasoning'ni **o'z ichiga oladi**; alohida soni — `usage.completion_tokens_details.reasoning_tokens`. Ko'rinadigan chiqish = `completion_tokens − reasoning_tokens`.
- Byudjet tugasa: `finish_reason: "length"`, `content` bo'sh, reasoning tokenlari **baribir to'lanadi**. Masalan `max_tokens: 300` → `completion_tokens: 302`, `reasoning_tokens: 301` = bitta ko'rinadigan token.
- `/models` narxida `internal_reasoning` kaliti bo'lsa (Gemini'larda u `completion` ga teng), reasoning shu narxda; bo'lmasa `completion` narxida.

## `reasoning` parametri (Chat Completions)

```json
"reasoning": {
  "effort": "high",        // "max" | "xhigh" | "high" | "medium" | "low" | "minimal" | "none"
  "max_tokens": 2000,      // effort YOKI max_tokens — ikkalasi emas
  "exclude": false,        // true: model o'ylaydi, lekin javobda ko'rsatilmaydi (baribir to'lanadi)
  "enabled": true          // default effort/max_tokens'dan kelib chiqadi; true yolg'iz = "medium"
}
```

| Kalit | Ma'nosi |
|---|---|
| `effort` | OpenAI-uslub daraja. Faqat budget qo'llaydigan modellarda `max_tokens` ulushiga aylantiriladi: `max`/`xhigh` ≈ 95 %, `high` ≈ 80 %, `medium` ≈ 50 %, `low` ≈ 20 %, `minimal` ≈ 10 %, `none` = o'chirish |
| `max_tokens` | Reasoning uchun to'g'ridan-to'g'ri token-byudjet (Gemini thinking, eski Anthropic budget-modellari, ba'zi Qwen). Faqat effort qo'llaydigan modelda effort shundan aniqlanadi |
| `exclude` | Reasoning'ni javobdan olib tashlaydi; **narxni kamaytirmaydi** |
| `enabled` | `true` → default (`medium`) bilan yoqish; `false` → o'chirish (model ruxsat bersa) |
| `context` | `auto` \| `all_turns` \| `current_turn` — qaytarilgan reasoning'dan qaysini ko'rish; faqat OpenAI GPT-5.6+ |
| `mode` | `standard` \| `pro` — pro-variantga yo'naltirish; faqat GPT-5.6+, OpenAI/Azure; bir xil token-narx, lekin ko'proq token |

Qo'llanmaydigan non-`none` effort barcha slug'larda eng yaqin qo'llanadigan darajaga tushiriladi (`xhigh` → `high`); majburiy-reasoning modelga `none` aniq slug'da 400 qaytaradi ([latest](https://openrouter.ai/docs/guides/routing/routers/latest-resolution)).

### Model nimani qo'llashini bilish — `/models` → `reasoning`

| Maydon | Ma'nosi |
|---|---|
| `supported_efforts` | ruxsat etilgan effortlar (kamayish tartibida); `null` = hammasi; yo'q = effort tanlab bo'lmaydi |
| `default_effort` | reasoning yoqilganda default effort (`"none"` = default'da o'chiq) |
| `default_enabled` | `reasoning.enabled` berilmaganda yoqilganmi |
| `supports_max_tokens` | `true` bo'lsa token-byudjet qo'llanadi |
| `mandatory` | `true` → o'chirib bo'lmaydi, `effort: "none"` yubormang |

Non-reasoning modellar va dinamik router'lar (`openrouter/auto`, `openrouter/free`) bu maydonni qaytarmaydi.

### Eski (legacy) parametrlar

| Parametr | Ekvivalenti |
|---|---|
| `include_reasoning: true` | `reasoning: {}` |
| `include_reasoning: false` | `reasoning: {exclude: true}` (parametrlar sahifasida «deprecated alias») |
| `reasoning_effort` (top-level) | OpenAI-uslub; enum `xhigh, high, medium, low, minimal, none` ([parameters](https://openrouter.ai/docs/api_reference/parameters)) |
| `verbosity` | Anthropic modellarida `output_config.effort` ga map qilinadi (`low…max`) |
| `:thinking` model-suffiksi | **deprecated**, o'chirilmoqda — `reasoning` ishlating ([thinking](https://openrouter.ai/docs/guides/routing/model-variants/thinking)) |

## Provayderga xos xatti-harakat

**Anthropic (umumiy qo'llanma).** Faqat `reasoning.effort` yoki `reasoning.max_tokens` bilan yoqiladi. Budget-modellarda `budget_tokens = max(min(max_tokens × ratio, 128000), 1024)` (ratio: max/xhigh 0.95, high 0.8, medium 0.5, low 0.2, minimal 0.1); `max_tokens` budget'dan qat'iy katta bo'lishi shart. Default'da **summarized thinking** (`thinking.display: "summarized"`) — ko'rinadigan matn qisqaroq, lekin to'lov model haqiqatda yaratgan tokenlar bo'yicha. ⚠️ Claude 5.5 avlodida budget umuman uzatilmaydi (pastdagi bo'lim) — umumiy formula ularga tegishli emas.

**Gemini 3** — `reasoning.effort` → Google `thinkingLevel`: `minimal`, `low`, `medium`, `high` to'g'ridan-to'g'ri, `xhigh` → `high`. Token soni Google ichida aniqlanadi (`low` ham bir necha yuz token bo'lishi mumkin). `reasoning.max_tokens` → `thinkingBudget`, lekin Gemini 3 uni baribir darajaga aylantiradi. Gemini 2.5 eski `thinkingBudget` API'da.

**Anthropic Messages API** (`/api/v1/messages`) moslik jadvali:

| Messages API | Unified `reasoning` |
|---|---|
| `output_config: {effort}` | `reasoning: {effort}` |
| `thinking: {type: "enabled", budget_tokens}` | `reasoning: {max_tokens}` |
| `thinking: {type: "adaptive"}` | `reasoning: {enabled: true}` |
| `thinking: {type: "disabled"}` | `reasoning: {enabled: false}` |

`output_config.effort` adaptive'dan ustun; `disabled` effort bo'lsa ham reasoning'ni o'chiradi.

## Claude 5.5 migratsiyasi (OpenRouter orqali)

Manba: [claude 5.5 migration](https://openrouter.ai/docs/cookbook/evaluate-and-optimize/model-migrations/claude-5-5).

| | Opus 5.5 | Sonnet 5.5 | Haiku 5.5 |
|---|---|---|---|
| Thinking | adaptive, doim yoqiq | adaptive, Chat Completions'da doim yoqiq | adaptive default, **o'chirsa bo'ladi** |
| Default effort | `medium` | `high` | `medium` |
| O'chirish (`enabled: false` / `effort: "none"`) | 400 «Reasoning is mandatory...» | 400 (Messages API'da `thinking: {type: "between_tools"}`) | ishlaydi (effort ≤ `high` bilan; `xhigh`/`max` + disabled → 400) |
| Kontekst / max chiqish | 1M / 128K | 1M / 128K | 1M / 128K |

Uchalasida umumiy:
- **Effort — yagona boshqaruv** (`low`, `medium`, `high`, `xhigh`, `max`); `reasoning.effort` va Messages `output_config.effort` → Anthropic `output_config.effort` (o'rtadagi effort-update'larda Claude uchun `minimal` → `low`, `none` rad etiladi — [reasoning tokens](https://openrouter.ai/docs/guides/best-practices/reasoning-tokens)).
- **Budget uzatilmaydi:** `reasoning.max_tokens` / `thinking.budget_tokens` qabul qilinadi, lekin upstream'ga budget'siz adaptive bo'lib ketadi. Effort qo'ying.
- **Sampling parametrlari olib tashlangan:** non-default `temperature`, `top_p`, `top_k` qo'llanmaydi (Haiku 5.5: `temperature` ≠ 1, default'dan boshqa `top_p`, har qanday `top_k`, `temperature`+`top_p` birga — rad). Assistant-prefill (oxirgi assistant xabari) — 400; o'rniga structured outputs.
- Thinking va javob `max_tokens` ni bo'lishadi: Haiku 4.5 uchun hisoblangan `max_tokens` endi matnsiz `stop_reason: "max_tokens"` bilan tugashi mumkin. Javobni blok-turi bo'yicha o'qing.
- Haiku 5.5: Claude 4.7+ tokenizer (~30 % ko'proq token), minimal keshlanadigan prompt 512 token; forced tool use ishlaydi, lekin bunda model o'ylamaydi. Opus/Sonnet 5.5 forced `tool_choice` ni rad etadi.
- **Account-bound thinking:** Haiku 5.5 thinking-bloklarini faqat ularni yaratgan provayder-akkaunt o'qiydi — OpenRouter bloklar qaytarilgan so'rovni o'sha provayderda ushlab turadi; `provider.only/ignore` uni chiqarsa 400. Sonnet 5.5 bloklari Anthropic / Claude Platform on AWS / Azure guruhida aylanadi.
- **Preserved thinking:** blok uni yaratgan prefiksga bog'langan; Anthropic'da prefiks tahrirlansa 400 bo'lishi mumkin, OpenRouter orqali esa majburlanmaydi — baribir prefiksni barqaror saqlang (kesh uchun ham).

## Reasoning'ni turnlar orasida saqlash

- Assistant xabarida qaytaring: `reasoning` (matn; alias `reasoning_content`) yoki `reasoning_details` (to'liq massiv — shifrlangan/summary turlar uchun shart). Ketma-ket bloklar **o'zgartirilmasdan, tartibi buzilmasdan** qaytarilishi kerak. Ayniqsa tool-calling'da muhim.
- `reasoning_details[]` turlari: `reasoning.summary`, `reasoning.encrypted` (stream'da `[REDACTED]` bo'lishi mumkin), `reasoning.text` (signature bilan). Umumiy maydonlar: `id`, `format` (`anthropic-claude-v1`, `openai-responses-v1`, `google-gemini-v1`, `xai-responses-v1`...), `index`. Non-stream — `message.reasoning_details`, stream — `delta.reasoning_details`.
- **Effort'ni suhbat o'rtasida o'zgartirish:** so'rov-darajasidagi effortni almashtirish prefiksni, demak keshni buzadi. Ba'zi modellar (Claude Fable 5.1, Opus 5, GPT-6 Astra) tarix ichidagi «update» elementini qabul qiladi (Chat/Messages: kontentsiz system-xabar; Responses: `configuration_update`). Qo'llamaydigan modelga — 400; Batch API'da rad.

## Responses API'da reasoning

`POST /api/v1/responses` — `reasoning: {effort}` (sahifadagi jadval: `minimal`, `low`, `medium`, `high`) va `max_output_tokens`. Javobda `output[]` ichida `type: "reasoning"` elementi (`encrypted_content`, `summary[]`), usage: `output_tokens_details.reasoning_tokens`. Ko'p turnli holatda reasoning-elementlarni qaytarish va `include` bilan `reasoning.context` ([responses reasoning](https://openrouter.ai/docs/api_reference/responses/reasoning)).

## Message transforms (qisqa)

Hozirgi nomi — **context-compression** plugini: `plugins: [{"id": "context-compression"}]`. Kontekstga sig'magan promptning **o'rtasidagi** xabarlarni olib tashlaydi/qisqartiradi (router-metadata'da `engine: "middle-out"`). Avval kontekst-uzunligi kerakli tokenlarning kamida yarmi bo'lgan modelni qidiradi. Konteksti ≤8 192 bo'lgan endpointlarda default yoqiq — o'chirish: `{"id": "context-compression", "enabled": false}`. Faqat rasm chiqaradigan modellarda o'tkazib yuboriladi. ⚠️ Eski `transforms: ["middle-out"]` parametri o'qilgan sahifada tilga olinmagan ([message transforms](https://openrouter.ai/docs/guides/features/message-transforms)).

## UzExam eslatmasi

`openrouter.py` `reasoning` parametrini **yubormaydi** — ya'ni har model o'z default'ida ishlaydi:

| Model | Jonli `reasoning` (10-22) | Activity'da (10-21 → 10-22) |
|---|---|---|
| `anthropic/claude-haiku-5.5` | `mandatory: false`, default `medium` (migratsiya: so'ralmasa ham adaptive thinking) | 22 chaqiruv, 72 182 chiqish tokenidan **27 634 reasoning (38 %)**, o'rtacha ≈1 256/chaqiruv |
| `deepseek/deepseek-v4.1-flash` | `default_enabled: true`, default `high`, effort `max/high/low/none` | 13 chaqiruv, 84 206 dan **48 331 reasoning (57 %)**, o'rtacha ≈3 718/chaqiruv |
| `google/gemini-3.1-flash-lite` | `default_enabled: true`, default `minimal` | 3 chaqiruv, reasoning 0 |
| `google/gemini-2.5-flash-lite` | faqat `mandatory: false` | 9 chaqiruv, reasoning 4 |

**Narxga ta'siri (hisob — activity yig'indisi × 10-22 endpoint narxlari):**
- haiku: 27 634 × $0.50/1M ≈ **$0.0138** — haiku jami $0.0402 ning ≈34 %.
- deepseek: provayderlar bo'yicha taxmin ≈ **$0.028** — jami $0.0484 ning ≈59 % (Baidu narxi noaniq, ⚠️ taxmin).
- Ikkalasi birga ≈ $0.042 — matn-xarajatining (jami $0.105, rasmsiz) ≈40 %. Reasoning deepseek'ning 39 s o'rtacha kechikishiga ham hissa qo'shadi (⚠️ alohida o'lchanmagan).

**Slayd-JSON uchun reasoning'ni kamaytirish (hujjat qo'llaydigan yo'llar):**
- `reasoning: {"effort": "low"}` — ikkala model ham `low` ni qo'llaydi, shuning uchun `models=[haiku, deepseek]` fallback'ida bitta qiymat ikkalasiga yaraydi. Migratsiya qo'llanmasi Haiku uchun o'chirishdan oldin `low` ni sinashni maslahat beradi.
- To'liq o'chirish: `reasoning: {"effort": "none"}` yoki `{"enabled": false}` — Haiku 5.5 da ruxsat (`thinking: disabled` yuboriladi); deepseek `supported_efforts` da `none` bor. ⚠️ 38 deepseek endpointining hammasi `none` ni bir xil bajarishi tekshirilmagan (hammasining `supported_parameters` ida `reasoning` bor) — `usage.completion_tokens_details.reasoning_tokens` bilan tasdiqlang.
- `reasoning.max_tokens` ishlatmang: Haiku 5.5 uchun upstream'ga uzatilmaydi; deepseek'da `supports_max_tokens` yo'q.
- `reasoning.exclude: true` xarajatni **kamaytirmaydi** — faqat matnni yashiradi.
- `medium` qo'ymang: deepseek'da `medium` yo'q (eng yaqin darajaga map qilinadi — qaysiga, ⚠️ hujjatda aniq emas).
- Sifat: lab'dagi 10/10 natija default effortda olingan; `low`/`none` bilan slayd sifatini qayta lab qiling.

**Boshqa xavflar:**
- `max_tokens=12000` reasoning bilan bo'lishiladi; deepseek `high` da `finish_reason: "length"` ehtimoli oshadi — UzExam to'g'ri qilib qayta urinmaydi, lekin sarflangan reasoning tokenlari baribir to'lanadi.
- Hisob: `completion_tokens` reasoning'ni o'z ichiga oladi, shuning uchun `usage.cost` to'g'ri. Monitoring uchun `completion_tokens_details.reasoning_tokens` ni ham AIUsageLog metadata'ga yozish foydali.
- `temperature=0.4` haiku-5.5 ga yetib bormaydi (sampling parametrlari olib tashlangan) — `provider-routing.md`.

## Sources
- https://openrouter.ai/docs/guides/best-practices/reasoning-tokens
- https://openrouter.ai/docs/cookbook/evaluate-and-optimize/model-migrations/claude-5-5
- https://openrouter.ai/docs/guides/routing/model-variants/thinking
- https://openrouter.ai/docs/api_reference/responses/reasoning
- https://openrouter.ai/docs/guides/features/message-transforms
- https://openrouter.ai/docs/api_reference/parameters
- https://openrouter.ai/docs/guides/routing/routers/latest-resolution
- https://openrouter.ai/docs/guides/features/router-metadata
- https://openrouter.ai/api/v1/models (jonli, 2026-10-22)

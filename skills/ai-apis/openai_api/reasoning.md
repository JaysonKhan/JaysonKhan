# Reasoning: effort, mode, summaries, persisted reasoning

> Holat: **2026-11-17** (11-17: `gpt-6.2-*`; model-tanlash xaritasi 8 pog'onaga yangilandi). Barcha GPT-5.x/6 modellari reasoning modellari. Reasoning tokenlari ko'rinmaydi, lekin **OUTPUT narxida** to'lanadi
> va kontekstni egallaydi (`usage.output_tokens_details.reasoning_tokens` / Chat'da `completion_tokens_details.reasoning_tokens`).

## `reasoning.effort` (Responses) / `reasoning_effort` (Chat Completions)
Qiymatlar: `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, `max` — model bo'yicha qo'llanishi farq qiladi.

| Model | Qo'llanadi | Default |
|---|---|---|
| `gpt-6.2-astra`, `gpt-6.2-sol` (11-17) | `none` rad etiladi; migratsiya qo'llanmasi: `none`/`minimal` o'rniga `low`, yangi integratsiya `medium` dan | medium |
| `gpt-6-astra` | low, medium, high, xhigh, max (**`none` → HTTP 400**) | medium |
| `gpt-6.1-sol` | low, medium, high, xhigh, max (**`none`/`minimal` yo'q**) | medium |
| `gpt-6.1-terra` (10-26) | none, low, medium, high, xhigh, max | medium |
| `gpt-6-sol`, `gpt-6-luna` | none, low, medium, high, xhigh, max | medium |
| `gpt-5.6-sol/terra/luna` | none, low, medium, high, xhigh, max | medium |
| `gpt-5.5` | none, low, medium, high, xhigh | medium |

Yo'riqnoma: `none` — ovoz, tasniflash, tez qidiruv; `low` — chat-yordamchi, drafting, support; `medium` — ko'p ishlar uchun balans;
`high` — murakkab, sifat muhim; `xhigh`/`max` — faqat eval aniq foyda ko'rsatsa (uzoq tadqiqot, kod-review).
Model-tanlash xaritasi (rasmiy, **11-17 da 8 pog'ona**): Luna·low → aniq kichik tahrir, maydon ajratish; Luna·xhigh → ilovalar bo'ylab yangilik topish, aniq cheklovli masalalar;
6.1 Terra·medium → desktop-ilovada harakat, yozuvlarni yangilash, tekshiriladigan tor tuzatishlar; **6.2 Sol·medium** → mavjud kodda bug/feature, ko'rib chiqiladigan hujjat qoralamasi;
6.2 Sol·xhigh → sinov va qayta ishlashli ko'p bosqichli ish; 6.2 Astra·low/medium/xhigh → tayyor sayqallangan ish / murakkab loyiha / ochiq trade-off masalalari.
6.2 Astra yozuvi sukut bo'yicha qisqaroq va to'g'ridan-to'g'ri (migratsiyada «qisqa yoz» ko'rsatmalarini qayta ko'ring).
Eski (10-29, 7 pog'ona): Luna·low → aniq kichik tahrir va oddiy ajratish; Luna·xhigh → bir necha manbadan kontekst topish, aniq cheklovli masalalar;
6.1 Sol·medium → murakkab texnik ish; 6.1 Sol·xhigh → sayqallangan natija, zid dalillardan qaror; Astra·low → faktni saqlovchi qisqa yozuv/adaptatsiya;
Astra·medium → keng kontekstli katta loyiha; Astra·xhigh → eng talabchan tahlil. **6.1 Terra** (alohida bo'lim): berilgan materialga asoslangan qisqa yozuv,
natijasi aniq computer use, tor kod tuzatishlari — 6.1 Sol bilan bir xil kirish va effort'da solishtiring; `medium` dan boshlab, foyda bo'lsagina oshiring.
Tez birinchi ko'rinadigan token uchun: modeldan qisqa «preambula» so'rang.

## `reasoning.mode` (GPT-5.6 va GPT-6, Responses)
`standard` (default) yoki `pro` — ko'proq model-ishi, ko'proq token va latency; alohida narx yo'q (tokenlar oddiy narxda).
Deprecated `gpt-5-pro`/`o3-pro` o'rniga tavsiya: `gpt-5.6-sol` + `reasoning.mode: "pro"`.

## Persisted reasoning — `reasoning.context`
- `auto` (default modelniki), `current_turn`, `all_turns`. GPT-5.6 oilasi va `gpt-6.1-sol` `all_turns` ni qo'llaydi (5.6 da default `all_turns`).
  `gpt-6.1-terra` uchun hujjatda aytilmagan (10-29) — tekshirilmagan.
- Faqat oldingi itemlar mavjud bo'lsa ta'sir qiladi: `previous_response_id`, Conversation, yoki to'liq qo'lda replay (`store:false` da `encrypted_content` bilan).
- Bir oila ichida qayta ishlatiladi (5.6-sol/terra/luna o'zaro), oilalar orasida — yo'q.

## `configuration_update` (GPT-6, standard single-agent)
Suhbat o'rtasida effort'ni o'zgartirish **kesh prefiksini buzmasdan**: request-level `reasoning.effort` o'zgarmaydi, `input` ga
`{"type":"configuration_update","reasoning":{"effort":"high"}}` qo'shiladi (keyingi user xabaridan oldin). Ikki update yonma-yon bo'lmasin; avtomatik compaction/truncation bilan birga ishlamaydi.
Javobdagi `reasoning.effort` baribir request-level qiymatni ko'rsatadi.

## Reasoning summaries
`reasoning: {summary: "auto" | "concise" | "detailed"}` — `output` dagi `reasoning` itemining `summary` massivi. Ba'zi modellarda tashkilot verifikatsiyasi talab qilinadi.

## `phase` (GPT-5.5/5.4 uzoq tool-oqimlari)
Assistant xabarida `phase: "commentary"` (oraliq) / `"final_answer"`; qo'lda replay'da saqlang.

## Xarajat nazorati
- `max_output_tokens` (Responses) / `max_completion_tokens` (Chat) reasoning + ko'rinadigan + formatlash tokenlarini birga cheklaydi.
- Kichik limit → `status: incomplete` (`incomplete_details.reason: "max_output_tokens"`) — matnsiz to'lov. Tajriba boshida ≥25 000 zaxira.
- Reasoning effort `none` bo'lmasa `temperature`/`top_p`/`logprobs` yuborilmaydi.
- Effort o'zgarishi kesh prefiksini o'zgartiradi (yashirin ko'rsatmalar) — bir guruhda barqaror tuting.

## UzExam eslatmasi
- Mentor (`apps/mentor/llm.py::_openai_reasoning`) GPT-5.6/6 uchun `reasoning_effort: "low"` beradi — `gpt-6.1-sol` va Astra'da ham ishlaydigan eng past qiymat. To'g'ri.
  Prefiks-qoidasi (`gpt-6.` ham) `gpt-6.1-terra`ni ham qamraydi; Terra `none`ni ham qabul qiladi (Astra/6.1 Sol'dan farqli).
- `apps/content_import/ai_models.py` JSON-yo'li (`_REASONING_PREFIXES` = `gpt-6-`, `gpt-6.`, `gpt-5.6-`) default `effort='medium'` beradi — Terra'ning ham default'i;
  insho/speaking baholashda `low` va `medium` ni sifat-evali bilan solishtiring (reasoning tokenlari output narxida: Terra $5/M, Luna $0.50/M).
- Lab/editorial (`ai_bench._ttt_openai`, `quality=True`) **`high`** — reasoning tokenlari output narxida ($10/M 6.1-sol, $20/M 5.6-sol). Editorial uchun `medium` ni
  sifat-evali bilan sinash eng katta output-xarajat dastagi bo'lishi mumkin (`usage.completion_tokens_details.reasoning_tokens` ni loglang).

## Sources
- https://developers.openai.com/api/docs/guides/reasoning
- https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra
- https://developers.openai.com/api/docs/guides/model-selection
- https://developers.openai.com/api/docs/models/gpt-6.1-sol
- https://developers.openai.com/api/docs/models/gpt-6.1-terra
- https://developers.openai.com/api/docs/guides/latest-model (GPT-6 qo'llanmasi: cheklovlar, migratsiya)
- https://developers.openai.com/api/docs/deprecations

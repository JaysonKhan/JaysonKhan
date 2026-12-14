# Grok — reasoning, effort, shifrlangan fikrlash (holat: 2026-10-29)

## Effort parametri
| API | Parametr |
|---|---|
| Responses | `reasoning: {"effort": "low"}` (yoki nostandart `reasoning_effort` — faqat `reasoning` berilmasa o'qiladi) |
| Chat Completions | `reasoning_effort: "low"` |
| xai_sdk | `reasoning_effort="low"` |

| Model | Qiymatlar | Default | O'chirish |
|---|---|---|---|
| `grok-4.7`, `grok-4.6` | low, medium, high, xhigh | **high** | **mumkin emas** |
| `grok-4.5` | low, medium, high (`xhigh` → high deb olinadi) — ⚠️ 10-29 da model sahifasi `xhigh` ni ham «supported» deydi, reasoning sahifasi (o'zgarmagan) hali «→ high»; ziddiyat, bizga ta'siri yo'q | high | mumkin emas |
| `grok-4.3` | **none**, low, medium, high, xhigh | **low** | `none` |
| `grok-4.20-0309-reasoning` / `-non-reasoning` | reasoning / reasoning-siz variant | — | non-reasoning slug |
| `grok-4.20-multi-agent` | low/medium → **4 agent**, high/xhigh → **16 agent** | — | — |

Ma'nosi: `low` — tez, oddiy tool calling; `medium` — murakkab tahlil/long-context; `high` — qiyin masalalar; `xhigh` — maksimal chuqurlik, eng sekin. Hujjat tavsiyasi: **har so'rovda effort'ni aniq yozing**, default'ga tayanmang.

## Narx va limit ta'siri
- Reasoning tokenlari **output narxida** ($6/1M grok-4.7 da) va TPM'ga kiradi. Usage: Chat `completion_tokens_details.reasoning_tokens`, Responses `output_tokens_details.reasoning_tokens`.
- `max_output_tokens` / `max_completion_tokens` faqat **ko'rinadigan** javobni cheklaydi — reasoning va function-call tokenlari kirmaydi (default 128 000). Ya'ni reasoning xarajatini bu parametr bilan to'xtatib bo'lmaydi; faqat effort orqali.
- Truncation: Responses'da `status: "incomplete"`.
- Reasoning modellarda `presence_penalty`, `frequency_penalty`, `stop` → **xato** qaytaradi.
- Sampling tavsiyasi: `temperature: 0.7`, `top_p: 0.95` — boshqa qiymatlarda sifat tushadi deyiladi.
- **Sampling cheklovi (2026-10, Chat Completions va Responses reference + best practices):** server amalda ko'pi bilan `temperature` 1 va ko'pi bilan modelning default `top_p` i (hozirgi Grok matn modellarida 0.95) bilan sample qiladi. API `temperature` 0–2 va `top_p` ≤ 1 ni qabul qiladi, chegaradan yuqori qiymat jim chegaraga qisiladi; Responses javobi siz yuborgan qiymatni qaytaradi (qisilganini emas). Maydon berilmasa — model default'i. Ikkalasini har so'rovda aniq yuboring.
- Timeout: kamida **900 s**, uzoq eval'lar uchun 1800 s+; streaming afzal (uzoq generatsiyada ulanish uzilmasligi uchun).

## Effort tanlash — cookbook o'lchovi (2026-10, «Reasoning Effort Evals»)
- Qisqa vazifa (30 ta support-ticket, `grok-4.7`): medium/high/xhigh har javobga ~600 reasoning token (narxi deyarli bir xil), `low` ~140 → taxminan **yarim narx**. Aniqlik barcha effort'larda 87–93%, eng yaxshisi yurishdan yurishga almashgan.
- Usul: har effort'ni o'z test-to'plamingizda yurgizing; eng yaxshi aniqlikdan ≤5 punkt ichidagi eng arzonini oling (30 holatda bitta holat >3 punkt — shovqin); pastroq effort kamida 10% arzon bo'lsagina afzal.
- Baholash: avval kod-tekshiruv (to'g'ri javobi bor maydonlar), faqat o'tganlarini LLM-sudyaga; sudya `grok-4.7` `low` effort'da, structured output bilan, qaysi effort yozganini ko'rmaydi; juft taqqoslashda tartibni almashtirib ikki marta so'raladi.
- Streaming'da 60 s jim qolgan so'rovni osilgan deb qayta yuboring — SDK faqat birinchi output kelmasdan oldingi xatolarni o'zi qayta urinadi. 24 ta parallel so'rov, `maxRetries: 5`.
- Namuna yurish: 120 javob + ≤ ~180 baholash so'rovi, 4–6 daqiqa, ~$1.05.
- UzExam: zaxira yo'lidagi `low` (quality rejimida `high`) tanlovimiz shu ma'lumotga mos; `high` ni faqat o'z bench'imiz farq ko'rsatsa.

## Shifrlangan reasoning (Responses API)
- So'rov: `include: ["reasoning.encrypted_content"]` (xai_sdk: `use_encrypted_content=True`).
- **`grok-4.7` uni doim qaytaradi** — `include` bo'lmasa ham; server-side tool chiqishlari ham shifrlangan holda keladi.
- Keyingi turda `reasoning` item'larini **o'zgartirmay** `input` ga qaytaring, yoki `previous_response_id` (`store: true`, default) bilan zanjir qiling — model oldingi fikrini saqlaydi va prompt keshi buzilmaydi.
- `store: false` + shifrlangan item'lar = har so'rov o'z-o'zidan to'liq (ZDR uchun yo'l).
- **Chat Completions'da** shifrlangan reasoning uchun maydon yo'q — ko'p turli/tool suhbatlarda oldingi fikrlash yo'qoladi; hujjat Chat Completions natijalari "Grok imkoniyatini kam ko'rsatadi" deydi. Chat javobida `message.reasoning_content` (xom trace, deferred'da ham) mavjud.
- Reasoning xulosasi: grok-4.7 streaming'da reasoning summary deltalarini beradi; `reasoning.summary` faqat moslik uchun (doim "detailed").

## Sources
- https://docs.x.ai/developers/model-capabilities/text/reasoning
- https://docs.x.ai/developers/model-capabilities/text/best-practices
- https://docs.x.ai/developers/model-capabilities/text/generate-text
- https://docs.x.ai/developers/model-capabilities/text/multi-agent
- https://docs.x.ai/developers/models/grok-4.3
- https://docs.x.ai/developers/rest-api-reference/inference/responses
- https://docs.x.ai/developers/rest-api-reference/inference/chat-completions
- https://docs.x.ai/developers/models/grok-4.5
- https://docs.x.ai/cookbook/examples/reasoning-effort-evals

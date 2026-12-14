# Gemini — safety sozlamalari, ma'lumot saqlash va maxfiylik

## Safety settings
- `safetySettings: [{"category": "HARM_CATEGORY_...", "threshold": "..."}]` — har so'rov uchun.
- Sozlanadigan kategoriyalar: harassment, hate speech, sexually explicit, dangerous content (`HARM_CATEGORY_HARASSMENT`,
  `HARM_CATEGORY_HATE_SPEECH`, `HARM_CATEGORY_SEXUALLY_EXPLICIT`, `HARM_CATEGORY_DANGEROUS_CONTENT`; API reference'da `HARM_CATEGORY_CIVIC_INTEGRITY` va `HARM_CATEGORY_JAILBREAK` ham bor).
  Bolalar xavfsizligi kabi asosiy himoyalar o'chirilmaydi.
- Thresholdlar: `OFF`, `BLOCK_NONE`, `BLOCK_ONLY_HIGH`, `BLOCK_MEDIUM_AND_ABOVE`, `BLOCK_LOW_AND_ABOVE`,
  `HARM_BLOCK_THRESHOLD_UNSPECIFIED`.
- **Gemini 2.5 va yangilarida default = `OFF`** (modelning ichki xavfsizligiga tayaniladi). Kamroq cheklovli sozlama ToS bo'yicha ko'rib chiqilishi mumkin.
- Bloklanganda `promptFeedback.blockReason` yoki `finishReason: SAFETY`; `safetyRatings` kategoriya + ehtimollik.
- `RECITATION` — mualliflik matnini takrorlashdan to'xtash; promptni o'zgartiring.

## Ma'lumotdan foydalanish va saqlash
- **Free tier**: prompt/javoblar mahsulotni yaxshilash uchun ishlatiladi — maxfiy/shaxsiy ma'lumot yubormang.
- **Paid tier**: prompt, system instruction, cache, fayllar va javoblar o'qitishga **ishlatilmaydi**.
- Contributor tier (taklif bilan, 50% gacha arzon; 4 Argon, 3.1 Pro Preview, 3.8 Flash, 3.5 Flash-Lite): shu modellar ma'lumoti
  "Unpaid Services" shartlarida o'qitishga beriladi — shaxsiy/maxfiy ma'lumot yubormang.
- Abuse-monitoring uchun prompt loglash va Interactions API saqlashi (paid 55 kun, free 1 kun) — ZDR uchun `store=false`
  va tegishli sozlamalar (zdr sahifasi), grounding'da ham alohida saqlash bor.
- AI Studio Logs/Datasets va `store` — keyingi bo'limda.
- Mavjud hududlar ro'yxatida **Uzbekistan bor**.

## Loglash va `store` (2026-10-26 dan, holat: 2026-10-29)
- **Interactions API** — barcha loyihalarda default saqlaydi (`store=true`; server-side tarix shunga tayanadi, `background=true`
  `store=false` bilan xato beradi).
- **generateContent / streamGenerateContent / batchGenerateContent** — **2026-10-26 yoki undan keyin yaratilgan** paid-tier loyihalarda
  default `store=true`. Undan oldingi loyihalar o'z sozlamasini saqlaydi: AI Studio'da yoqilmagan bo'lsa — o'chiq (`store=false`).
- **Loyiha darajasi:** AI Studio → Logs → **Settings**; generateContent va Interactions uchun alohida tugma. Interactions loglashi
  o'chirilsa, so'rovda aniq `store=true` berilmaguncha server suhbat tarixini saqlamaydi.
- **So'rov darajasi (loyiha sozlamasidan ustun):** REST'da `GenerateContentRequest` tanasidagi **top-level `store`** (boolean) —
  `contents`, `generationConfig`, `cachedContent`, `serviceTier` bilan bir qatorda (`generationConfig` ichida EMAS):
  `{"contents": [...], "generationConfig": {...}, "store": false}`. SDK: `config={"store": False}` (`GenerateContentConfig.store`);
  talab: `google-genai` (Python) ≥ 2.33.0, `@google/genai` ≥ 2.31.0, Java `google-genai` ≥ 1.79.0, Go `google.golang.org/genai` ≥ 1.76.0.
  Interactions'da `store` — so'rovning top-level maydoni.
- **Saqlash muddati:** default 55 kun; loyiha uchun 7 / 14 / 28 / 55 kun. Dataset'ga olingan loglar muddatsiz saqlanadi.
- Loglar faqat billing yoqilgan (paid) loyihalarda, loyihaga xususiy va abuse-monitoring loglaridan alohida. Loglarni ko'rish uchun
  loyihada kamida bitta faol API kalit bo'lishi kerak.
- **O'qitishga ketadimi?** Default — yo'q. logs-policy sahifasi: "prompts and responses within logs are not used for product improvement
  or development". Faqat dataset'ni Google bilan ulashsangiz yoki logga baho/izoh (feedback) qoldirsangiz, o'sha qism "Unpaid Services"
  shartlarida ishlatiladi (inson-reviewer o'qishi mumkin; oldin hisob, kalit va loyihadan uziladi). Dataset yaratishda ulashishdan
  voz kechish mumkin; variantlar mamlakatga bog'liq.
- Loglanmaydi: Imagen/Veo, embedding, Robotics, **video/GIF/PDF bor kirishlar**, Public Preview agentlar. OpenAI-compat endpoint
  chaqiruvlari loglanadi (u yerda `store` qanday berilishi hujjatlanmagan — loyiha tugmasi bilan boshqaring).

## UzExam uchun
- Paid-tier kaliti ishlatilayotganiga ishonch hosil qiling (talaba javoblari, insho rasmlari).
- Free-tier kalitni prod'da ishlatmang.
- **`store` (2026-10-29):** prod loyiha `uzexam-bc26e` 2026-10-26 dan oldin yaratilgan → generateContent loglashi default o'chiq
  (agar AI Studio'da qo'lda yoqilmagan bo'lsa) — Logs → Settings'da bir marta tasdiqlang. Yangi loyiha/kalit ochilsa, generateContent
  so'rovlariga top-level `"store": false` qo'shing yoki loyiha tugmasini o'chiring — aks holda talaba matnlari va rasmlar 55 kun
  AI Studio Logs'da turadi (o'qitishga ketmaydi, lekin loyihaga kirishi bor har kimga ko'rinadi). Vertex (Gemini Enterprise Agent
  Platform) yo'li AI Studio loglashiga kirmaydi.
- Gemini API CLI (`gemini-api`) Interactions API ustida ishlaydi — default saqlaydi; prod ma'lumot bilan `--body '{"store": false}'`.

## Sources
- https://ai.google.dev/gemini-api/docs/safety-settings
- https://ai.google.dev/gemini-api/docs/generate-content/safety-settings
- https://ai.google.dev/gemini-api/docs/safety-guidance
- https://ai.google.dev/gemini-api/docs/usage-policies
- https://ai.google.dev/gemini-api/docs/feedback-policies
- https://ai.google.dev/gemini-api/docs/logs-policy
- https://ai.google.dev/gemini-api/docs/logs-datasets
- https://ai.google.dev/gemini-api/docs/changelog
- https://ai.google.dev/api/generate-content
- https://ai.google.dev/gemini-api/docs/background-execution
- https://ai.google.dev/gemini-api/docs/cli
- https://ai.google.dev/gemini-api/docs/zdr
- https://ai.google.dev/gemini-api/docs/available-regions
- https://ai.google.dev/gemini-api/docs/interactions-overview

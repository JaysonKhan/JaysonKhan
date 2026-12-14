# Prompt caching (OpenAI)

> Holat: **2026-11-17** (kesh qoidalari 10-29 dan o'zgarmagan; 11-17: `gpt-6.2-*` ham 0.05× read; yangi «Keep the prefix unchanged» qo'llanmasi; 2026-10-20: Responses API'da 12 soatlik kesh). GPT-5.6 (2026-07-09) bilan kesh mexanikasi **tubdan o'zgardi** — eski (GPT-5.5 va undan oldingi)
> qoidalar bizning modellarimizga (`gpt-6.1-sol`, `gpt-6.1-terra`, `gpt-5.6-sol`, `gpt-6-luna`) TEGISHLI EMAS.

## Asosiy tushunchalar
- Kesh avtomatik yoqilgan; KV-holatlar saqlanadi (token emas). Faqat **prefiks** qayta ishlatiladi: birinchi farq qilgan tokendan keyin hammasi oddiy narxda.
- Keshlanadigan «rendered» kontekst: OpenAI'ning yashirin system qismi + developer/system xabarlar + **tools** ta'riflari + tarix (matn, rasm, fayl, audio).
- Prefiksga ta'sir qiluvchi sozlamalar: `model`, `tools` (nom/tavsif/sxema/tartib), `parallel_tool_calls`, `text.format` (Structured Outputs sxemasi),
  `reasoning.effort`, `text.verbosity`, `context_management` (compaction), **`service_tier`** ham (diagnostika `service_tier_changed` beradi).
- Kesh tashkilotlar orasida bo'linmaydi va regional processing chegarasidan o'tmaydi.
- Keshdagi tokenlar ham TPM rate limitga hisoblanadi. Qo'lda tozalab bo'lmaydi.

## GPT-5.6 va undan keyingi modellar (bizning holat)

| Xususiyat | Qiymat |
|---|---|
| Minimal keshlanadigan prefiks | **1 024 ko'rinadigan input token** (yashirin OpenAI tokenlari hisobga kirmaydi) |
| Cache read narxi | 0.1× input (`gpt-6-luna`, `gpt-6-sol`, `gpt-6-astra`, `gpt-5.6-*`); **`gpt-6.2-astra`, `gpt-6.2-sol`, `gpt-6.1-sol`, `gpt-6.1-terra` — 0.05×** (ikkala muddatda bir xil) |
| Cache write narxi | **1.25× input** — `"30m"`; **2.5× input — `"12h"`** (faqat Responses API, 2026-10-20). Qo'shimcha haq emas: token yo oddiy, yo cached, yo write narxida |
| TTL (minimal umr) | `"30m"` (default): oxirgi yozish YOKI o'qishdan keyin kamida 30 daqiqa (o'qish muddatni yangilaydi, qayta write haqi yo'q); `"12h"` — faqat Responses (pastda). Bu minimal muddat, o'chirish muddati emas: KV-tenzorlar ko'pi bilan 24 soat saqlanadi |
| Breakpoint | implicit (default) yoki explicit; har so'rov **≤4 cache write** |
| `prompt_cache_key` | routing uchun **KERAK EMAS**; faqat mijoz/foydalanuvchi bo'yicha alohida kesh-hisobi va «cache-hit probing»ga qarshi |
| `cached_tokens` hisoboti | aniq breakpoint chegarasi, yashirin tokenlarsiz, **128 ga yaxlitlanmaydi** |
| Eski `prompt_cache_retention` | deprecated → `prompt_cache_options.ttl` (eskisi — maksimal saqlash siyosati, `ttl` — minimal umr; bir-biriga ta'sir qilmaydi) |

Hisob: bir marta yozib bir marta o'qish = 1.35× (keshsiz 2×); 1 write + 9 read = 2.15× (keshsiz 10×) — 0.1× read narxida.

### Implicit rejim (default, `prompt_cache_options.mode: "implicit"`)
- OpenAI breakpoint'ni **oxirgi «eligible» xabar oxiriga** qo'yadi. Eligible: user xabari; ketma-ket tool-javoblar guruhining oxirgisi;
  **boshlang'ich ketma-ket developer xabarlar blokining oxirgisi**.
- Lookup chegaralari (eng uzundan qisqaga): birinchi 2 va oxirgi 50 explicit breakpoint, implicit breakpoint, **oldingi ≤20 ta eligible xabar oxiri**,
  boshlang'ich developer-blok oxiri. Chat Completions referensi: «oxirgi 80 breakpoint» ko'riladi.
- ⚠️ **Asosiy tuzoq:** `[statik developer][dinamik user]` shaklida implicit kesh dinamik qism oxirigacha YOZADI; keyingi so'rovda user matni boshqa →
  uzun prefiks mos kelmaydi, statik qism oxirida esa alohida breakpoint yo'q (agar statik qism bitta xabar bo'lib, unga dinamik matn yopishtirilgan bo'lsa).
  Natija: har so'rov 1.25× write to'laydi, read esa 0. Davo — statik qism oxiriga explicit breakpoint.
- Xabarni kengaytirish (`A` → `A+B` bitta xabar ichida) eski chegarani xabar ichiga «yutib yuboradi» → reuse yo'q. Yangi xabar qo'shing.
- Boshlang'ich blokdan keyingi developer xabarlar avtomatik chegara emas — explicit breakpoint qo'ying.

### Explicit rejim
- So'rovda `"prompt_cache_options": {"mode": "explicit"}` va content-blokka `"prompt_cache_breakpoint": {"mode": "explicit"}`.
- Breakpoint yo'q bo'lsa — kesh umuman ishlatilmaydi va **write ham bo'lmaydi** (o'zgaruvchan suffiks uchun ortiqcha 1.25× to'lamaslik).
- Oxirgi breakpoint'dan keyingi kontent oddiy narxda, write haqisiz.
- Implicit rejimda ham explicit breakpoint qo'shish mumkin (implicit 1 slotni oladi → 3 explicit qoladi).
- Top-level `instructions` ichiga breakpoint qo'yib bo'lmaydi → statik ko'rsatmani developer xabardagi `input_text` blokiga qo'ying.
- `additional_tools` itemlari breakpoint qabul qilmaydi.
- Implicit'dan explicit'ga o'tgan zahoti oldingi implicit yozuv ishlatilmaydi (agar explicit breakpoint aynan o'sha chegarada bo'lmasa).

### 12 soatlik kesh (2026-10-20, faqat Responses API)
- Muddat ikki joyda beriladi: so'rov darajasida `prompt_cache_options.ttl` (`"30m"` | `"12h"`) — implicit breakpoint va o'z `ttl`i yo'q explicit breakpoint'larga;
  alohida breakpoint uchun `prompt_cache_breakpoint.ttl` (ustun turadi). Ikkalasi ham berilmasa — `"30m"`. Qo'llanmaydigan qiymat → `400 invalid_request_error`.
  ⚠️ 2026-10-29 holatida Responses **referensi** so'rov darajasidagi `ttl` uchun hali faqat `"30m"`ni ko'rsatadi, breakpoint darajasida esa `"30m" | "12h"`;
  qo'llanma misoli ham 12h ni breakpoint'da beradi → eng xavfsiz shakl: `"prompt_cache_breakpoint": {"mode": "explicit", "ttl": "12h"}`.
- Bitta so'rovda aralashtirish mumkin: kun bo'yi qayta ishlatiladigan statik qism (ko'rsatma, ma'lumotnoma) — `"12h"`, sessiya konteksti — `"30m"`;
  explicit rejimda joriy savol oxirgi breakpoint'dan keyin qoladi (write haqi yo'q).
- Hisob qoidalari:
  - Har token bir marta, uni qoplagan tanlangan yozuvlarning ENG UZUN muddati narxida to'lanadi; keyingi 12h yozuv o'z ichidagi oldingi breakpoint'larga ham 12h qoplama beradi.
  - Kesh bo'sh bo'lsa: 12h@2 000 + 30m@5 000 → 2 000 ta 12h-write + 3 000 ta 30m-write; 30m@2 000 + 12h@5 000 → 5 000 ta 12h-write.
  - Amaldagi 30m qoplamani 12h ga «ko'tarish» — shu tokenlar uchun to'liq yangi 12h-write (oldingi yozuv hisobga olinmaydi); amaldagi 12h qoplama ostidagi qism — read.
  - 12h yozuvni 30m so'rov o'qisa: muddat = max(mavjud muddat, o'qish + 30 daq); 12 soatlik hisob qayta boshlanmaydi, yangi write yo'q.
  - Minimal muddat faqat read-narxga huquq beradi; KV qayta ishlatilishini yoki latency pasayishini kafolatlamaydi.
- Usage (Responses): `input_tokens_details.cache_write_tokens_details.{ttl_30m_tokens, ttl_12h_tokens}` — kesishmaydi, yig'indisi `cache_write_tokens`,
  ikkalasi doim keladi (0 bo'lsa ham). `cached_tokens` — faqat read deb undirilganlar (30m→12h ko'tarish write hisoblanadi).
  Input narxi = oddiy × in + `cached_tokens` × read + `ttl_30m_tokens` × 1.25 × in + `ttl_12h_tokens` × 2.5 × in (`cache_write_tokens`ni qayta qo'shmang).
  Qo'llanma misoli: 12 000 input = 1 000 oddiy + 4 000 read + 3 000 (30m) + 4 000 (12h); $1 / $0.10 narxda → $0.01515.
  ⚠️ Responses referensining usage sxemasida `cache_write_tokens_details` hali yo'q (faqat qo'llanmada); Chat Completions usage'da muddat bo'linishi yo'q.
- Qachon arziydi: prefiks 30 daqiqadan uzun tanaffuslar bilan qayta ishlatilsa. 12 soat ichida tanaffusi >30 daq bo'lgan N so'rovda
  30m rejim ≈ N × 1.25, 12h ≈ 2.5 + (N − 1) × r (r = 0.1 yoki 0.05) → **N ≥ 3 da 12h arzonroq**, N = 2 da deyarli teng.
  So'rovlar 30 daqiqadan tez-tez kelsa 30m qoplama o'qish bilan o'zi uzayadi — 12h kerak emas.

### Chat Completions'da ham ishlaydi (UzExam shu yo'lda)
Chat Completions referensi (alohida `create` sahifasi: 10-18 da 404 edi, 10-29 da bor) `prompt_cache_options {mode, ttl}` va content-part'larda `prompt_cache_breakpoint {mode, ttl}` ni
qabul qiladi — developer **va system** xabarlarida ham (faqat `type: "text"` part). **`ttl` faqat `"30m"`** («hozircha yagona qiymat»); breakpoint sxemasida
`"12h"` ham ko'rinadi, lekin qo'llanma 12h ni faqat Responses uchun e'lon qiladi → Chat Completions'da 12h ga tayanmang (sinamaguncha 400 kuting).
```json
{"model": "gpt-6.1-sol",
 "prompt_cache_options": {"mode": "explicit"},
 "messages": [
   {"role": "developer", "content": [
      {"type": "text", "text": "<STATIK: ovoz, qoidalar, JSON-kontrakt, misollar ≥1024 token>",
       "prompt_cache_breakpoint": {"mode": "explicit"}}]},
   {"role": "developer", "content": "Bugun: 2026-10-18 ... dinamik"},
   {"role": "user", "content": "<DATA_ONLY>...</DATA_ONLY>"}]}
```
Usage maydoni: Chat Completions → `usage.prompt_tokens_details.cached_tokens` va `.cache_write_tokens` (muddat bo'yicha bo'linishsiz);
Responses → `usage.input_tokens_details.cached_tokens`, `.cache_write_tokens` va `.cache_write_tokens_details.{ttl_30m_tokens, ttl_12h_tokens}`.
(UzExam `metering.record` `cached_tokens`/`cache_write_tokens`ni o'qiydi; 12h ishlatila boshlasa write'ni muddat bo'yicha 1.25× / 2.5× ga ajratish kerak.)

### UzExam uchun nima amal qiladi (2026-10-29)
- **Mentor** (`apps/mentor/llm.py`, Chat Completions, `{"role": "system", "content": flat_system(system)}`): 12h yo'q (Responses'ga o'tmasdan). Eng kichik tuzatish —
  rolni o'zgartirmay system xabarini ikki text-part qilish: `[{"type": "text", "text": static, "prompt_cache_breakpoint": {"mode": "explicit"}}, {"type": "text", "text": dynamic}]`
  (implicit rejim qoladi → suhbat tarixi ham keshlanadi; explicit uchun 3 slotdan 1 tasi ketadi). Statik qism ~3K token — minimumdan katta.
  Pul foydasi oyiga sentlar, asosiy foyda TTFT. 12h statik qismni kun bo'yi foydalanuvchilar aro saqlardi, lekin `gpt-6-luna`da bu oyiga ~$0.1 dan kam —
  faqat shu uchun Responses'ga ko'chish arzimaydi.
- **Editorial** (writer→reviewer soniyalar oralig'ida): 30m yetarli; 12h faqat bir xil statik prefiks (VOICE + JSON-kontrakt, ≥1 024 token) kun davomida
  bir necha run'da qayta ishlatilsa foyda beradi — u ham Responses talab qiladi.
- **`apps/content_import/ai_models.py`** (insho/speaking baholash va OCR, Chat Completions JSON-rejim): kod izohiga ko'ra gpt-6 oilasi rasmli so'rovda
  `cache_write_tokens` qaytarmagan (2026-10-11 probe) — `gpt-6.1-terra` uchun ham tekshirish kerak.
- **Decisions API** (GA 2026-10-22): umumiy `input` oxirida implicit breakpoint, prefiks ≥1 024 token; `questions` (savol rasmlari ham) prefiksga kirmaydi —
  bitta hujjat/rasm ustida turli savollarni alohida so'rovlarda bersangiz ham prefiks keshlanadi. Breakpoint savol ko'rsatmalarida qo'llanmaydi.

### Qo'shimcha boshqaruvlar (GPT-5.6+, Responses)
- **Prewarm**: `prompt_cache_options.prewarm: true` — output'siz keshni oldindan to'ldiradi (tanlangan muddatning write narxida: 1.25× yoki 12h da 2.5×). Interaktiv ilova startida foydali.
- **Diagnostika** (GA 2026-09-08): `prompt_cache_options.comparison_response_id: "<oldingi response id>"` → javobda `prompt_cache_diagnostics`
  (`type`: `cache_hit` | `cache_miss` | `comparison_response_not_found` | `unavailable`; `reason`: `model_changed`, `prompt_cache_key_changed`,
  `service_tier_changed`, `tools_changed`, `text_format_changed`, …; `cache_missed_tokens`, `comparison_reusable_tokens`). Faqat Responses API.
- **Reasoning'ni prefiksni buzmasdan o'zgartirish** (GPT-6): top-level `reasoning.effort` o'zgarmasin; `input` ga `{"type":"configuration_update","reasoning":{"effort":"high"}}` itemi qo'shiladi.
- Toollar: ro'yxatni o'zgartirmang — `tool_choice: "none"` yoki `allowed_tools` bilan cheklang; ko'p tool bo'lsa tool search + `defer_loading: true`
  (yuklangan toollar kontekst OXIRIGA qo'shiladi → kesh saqlanadi).
- Dashboard: platform.openai.com/usage → Prompt caching (2026-08-20): hit-rate, reads/write, read/write/uncached bo'linishi, model va tier bo'yicha.

### Prefiksni o'zgartirmaslik (2026-11-17, `guides/keep-prefix-unchanged`)
- 6.2 dan boshlab API prefiks o'zgarishidan **keyingi reasoning itemlarini tashlaydi** (himoya chorasi) → model qayta o'ylaydi: ko'proq token, narx, latency, ba'zan sifat pasayadi.
  Kesh ham o'zgarish nuqtasidan keyin ishlamaydi. Tavsiya — «append-only» integratsiya.
- Prefiksni bilmasdan o'zgartiradiganlar: `tools`, `instructions`, `text.format` ni o'zgartirish yoki oldingi `input` itemlarini tahrirlash.
  O'rniga: effort/sxema → `configuration_update` itemi; toollar → `additional_tools` itemi yoki `tool_choice.allowed_tools`; yangi ko'rsatma → yangi `developer` xabari
  (bitta turnlik ko'rsatmadan oldin explicit breakpoint); eski tool-natijasi/rasmni keyin qisqartirmang — birinchi yuborishda qisqartiring yoki OpenAI compaction ishlating.
- O'z compaction'ingiz bo'lsa — xulosani kontekst OXIRIGA qo'ying. OpenAI compaction (`/responses/compact`, `context_management`) reasoning'ni saqlaydi.
- Audit: diagnostika (`comparison_response_id`) + javobdagi `input_transformations` (qaysi reasoning item nega olib tashlangan; `prefix_mismatch`).
- UzExam: mentor/insho yo'llari Chat Completions'da va reasoning itemlarini qaytarmaydi — bevosita ta'sir 6.2 ga Responses bilan o'tilsa paydo bo'ladi.

### Kesh joylashuvi
Kesh ayrim mashinalarda; bir prefiks guruhi uchun ~15 RPM dan ortiq trafik «overflow routing»ga olib kelishi mumkin. GPT-5.6+ da routing'ni OpenAI o'zi hal qiladi.

### «Minimal uzunlik tuzog'i» formulasi
Prefiks L < M (=1024) bo'lsa, uni M gacha foydali statik matn bilan uzaytirish N ta so'rovda tejaydimi:
`L_breakeven = M · (r + (w − r)/N)`, r = read ko'paytiruvchi, w = 1.25.
- r = 0.1 (`gpt-5.6-sol`, `gpt-6-luna`): N=10 → 221 token; N→∞ → 102 token.
- r = 0.05 (`gpt-6.1-sol`, `gpt-6.1-terra`): N=10 → ~174 token; N=50 → ~75 token.
Ya'ni 30 daqiqa ichida 10+ marta takrorlanadigan ≥200 tokenli statik qism bo'lsa — 1024 gacha kengaytirish arziydi (sifat evali bilan).
12h yozuvda w = 2.5 → chegara balandroq: r = 0.1, N = 10 → ~348 token; r = 0.05, N = 10 → ~302 token.

## GPT-5.5 va eski modellar (taqqoslash uchun)
- Faqat implicit; breakpoint'lar oraliqda (5.5: har 2 048 token); minimum so'rov sozlamalariga bog'liq.
- `cached_tokens` = mos kelgan breakpoint − yashirin tokenlar, **128 ga pastga yaxlitlanadi**.
- Cache write haqi yo'q; read narxi modelga bog'liq (odatda 10 %; 4o/4.1 da 25–50 %).
- `prompt_cache_key` routing uchun MUHIM: guruh ~15 RPM; ko'p trafikda deterministik bo'lib kalitlarga taqsimlang.
- `prompt_cache_retention`: `in_memory` (~5–10 daq, ≤1 soat) yoki `24h`. ZDR'siz tashkilotlarda default `24h` (2026-05-29 dan);
  `gpt-5.5`/`-pro` faqat `24h` (`in_memory` → xato).

## GPT-5.6'ga migratsiya chek-listi (hujjatdan)
1. Statik prefikslarni saqlang; vaqt-belgisi, request-ID, foydalanuvchi qiymatlarini prefiksdan chiqaring.
2. `prompt_cache_retention` → `prompt_cache_options.ttl: "30m"` (uzoq tanaffusli statik prefiks uchun Responses'da `"12h"`); aralash modelli tizimda 5.6-maydonlarini eski routelarga yubormang.
3. Reusable prefiks ≥1 024 tokenmi — tekshiring (`POST /v1/responses/input_tokens`).
4. Default breakpoint o'zgaruvchan kontentni ham qamrasa — statik chegaraga explicit breakpoint.
5. Keyingi kontent yozishga arzimasa — `mode: "explicit"`.
6. `cached_tokens`, `cache_write_tokens`, latency va umumiy narxni oldin/keyin solishtiring. «Hammasini explicit qilish» tavsiya etilmaydi.

## Sources
- https://developers.openai.com/api/docs/guides/prompt-caching
- https://developers.openai.com/api/docs/guides/prompt-caching/diagnostics
- https://developers.openai.com/api/docs/guides/keep-prefix-unchanged
- https://developers.openai.com/api/docs/guides/upgrading-to-gpt-5p6-sol
- https://developers.openai.com/api/docs/guides/latest-model/gpt-5.6
- https://developers.openai.com/api/docs/guides/deployment-checklist
- https://developers.openai.com/api/docs/guides/your-data
- https://developers.openai.com/api/reference/resources/chat (prompt_cache_options, prompt_cache_breakpoint, usage)
- https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create (ttl faqat "30m"; system/developer text-part breakpoint)
- https://developers.openai.com/api/docs/guides/decisions (Decisions kesh qoidalari)
- https://developers.openai.com/api/docs/changelog (2026-10-20 — 12 soatlik kesh)
- https://developers.openai.com/api/reference/resources/responses/methods/create

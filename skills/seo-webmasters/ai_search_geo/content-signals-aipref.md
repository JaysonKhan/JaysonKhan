# Content Signals (Cloudflare) va IETF AIPREF: robots.txt'da AI-foydalanish afzalliklari

> Holat: **2026-11-08**. Manbalar: https://contentsignals.org/ (JS-sahifa — matn bundle'dan olindi), Cloudflare blog 2025-09-24, IETF datatracker draft'lari,
> Google/Anthropic e'lonlari. O'z so'zimiz bilan. Bu signallar **afzallik**, texnik to'siq emas — buzuvchi bot uchun WAF/rate-limit kerak (Cloudflare o'zi shunday deydi).

## 1. Content-Signal (contentsignals.org, Cloudflare, 2025-09-24, CC0)

| Signal | Ma'nosi (sahifa matni bo'yicha) |
|---|---|
| `search=yes/no` | Qidiruv indeksi qurish, havola + qisqa parcha ko'rsatish — **AI-xulosa bundan mustasno** |
| `ai-input=yes/no` | Kontentni AI-modelga kiritish: RAG, grounding, «generativ qidiruv-javob uchun real-vaqt olish» |
| `ai-train=yes/no` | O'qitish/fine-tuning |

Sintaksis: robots.txt guruhida `Content-Signal: search=yes, ai-input=yes, ai-train=no` (vergul bilan; yozilmagan signal = fikr yo'q). Sahifadagi uch preset:
«eng qattiq» (hech narsa — Google saytni chiqarib yuborishi mumkin), «Search + AI Input, o'qitishsiz», «hammasi». Guruhga xos ham bo'lishi mumkin
(masalan, qidiruv-crawler'larga Search=yes, o'qitish yo'q). Cloudflare managed-robots'da 3,8 mln domenga default `search=yes, ai-train=no` (ai-input yozilmaydi);
huquqiy ramka: EU 2019/790 4-modda bo'yicha «aniq huquq-rezervatsiyasi». **Kim hurmat qiladi** — Cloudflare hech kimni nomlamaydi («ba'zilar e'tiborsiz qoldirishi mumkin»).

## 2. IETF AIPREF (standartlashuv yo'li)

| Hujjat | Mazmuni | Versiya / sana |
|---|---|---|
| `draft-ietf-aipref-vocab` — «A Vocabulary For Expressing AI Usage Preferences» (Keller/Open Future, Thomson/Mozilla) | Kategoriyalar **`train-ai`** (parametrlarni o'zgartirish), **`ai-use`** (foydalanuvchi bermagan kontentni AI-ga kiritish), **`search`** (asosiy maqsad tanlash+havola; search o'z doirasida train-ai/ai-use'dan ustun). Qiymat `y`/`n`; boshqasi = unknown; kichik harf; ziddiyatda `n` yutadi | -08, 2026-09-14, WG «Proposed Standard» niyati; «konsensus emas» eslatmasi |
| `draft-ietf-aipref-attach` — «Associating AI Usage Preferences with Content in HTTP» (Illyes/Google, Thomson/Mozilla) | robots.txt'da yangi qoida **`Content-Usage:`** (`Content-Usage: train-ai=n`, yo'l bilan `Content-Usage: /ai-ok/ train-ai=y`; Allow/Disallow kabi eng uzun prefiks; faqat crawl ruxsatli yo'llarga) va HTTP javob-sarlavhasi `Content-Usage: train-ai=n`; robots 24 soat keshlanishi mumkin; RFC 9309'ni yangilaydi | -05, 2026-08-19 |
| `draft-kelley-aipref-training-preference-signal` (Kelley/Anthropic) | Yangi grammatika yo'q: policy-token **`User-Agent: __usage_ai-training`** guruhi + oddiy `Disallow/Allow` (misol: `Disallow: /`, `Allow: /press-kit/`); `*` guruhi unga taalluqli emas; crawler-tokenga xos qoidalar mustaqil va aniqroq hisoblanadi | -00, 2026-10-30, individual draft |

Kim va qachon:
- **Anthropic** — 2026-10-30 dan tan oladi; ClaudeBot nomli qoida yo'l uchun ustun ([anthropic-claude.md](anthropic-claude.md)).
- **Google** — 2027 da (`__usage_ai-training` → Google-Extended Disallow kabi, Google-Extended aniq yozilmagan bo'lsa) ([google-crawlers-controls.md](google-crawlers-controls.md)).
- OpenAI, Microsoft, Meta, Apple, Amazon — bu hujjatlar o'qilgan sanada bayonot **yo'q** (Tekshirilmagan).

Terminologiya xaritasi: contentsignals `ai-input` ≈ AIPREF `ai-use`; `ai-train` ≈ `train-ai`; `search` ≈ `search`. Ikkalasi parallel yashaydi; AIPREF `Content-Usage`
hali RFC emas — robots.txt'ga qo'shilsa crawler'lar e'tiborsiz qoldiradi (zarar yo'q).

## 3. Bizning holat (2026-11-08 jonli tekshiruv)
- **uzexam.uz/robots.txt** `User-agent: *` guruhida: `Content-Signal: search=yes, ai-input=yes, ai-train=yes` (+ izoh: 2026-10-19 egasi qarori). Nomlangan bot-guruhlar
  bilan mos: GPTBot/ClaudeBot/Google-Extended ochiq, CCBot/Bytespider/Meta/Amazon/Applebot-Extended yopiq. ⚠️ `docs/archive/GEO-ASK-AI-2026-10.md` §5 hali
  «ai-input=yes, ai-train=no» deb yozadi — hujjat eskirgan, kod to'g'ri.
- **edustats.uz**, **jaysonkhan.com** — Content-Signal **yo'q**; AI-botlar ochiq (amalda «hammasi yes»). Istalsa bir qator qo'shish arzon; Cloudflare'siz saytda
  faqat deklaratsiya.
- `Content-Usage:` yoki `__usage_ai-training` guruhi uchalasida **yo'q** — ai-train=yes siyosatimiz uchun kerak ham emas (signal opt-out uchun). Agar egasi qarori
  o'zgarsa: `User-Agent: __usage_ai-training` / `Disallow: /` qo'shish Anthropic'ga darhol, Google'ga 2027 dan ta'sir qiladi; GPTBot'ga faqat o'z tokeni.
- Content-Signal'ni kim o'qiganini log'dan bilib bo'lmaydi; AI-botlarning haqiqiy xatti-harakati — `daily_health_report` «🤖 Botlar» bo'limi (inv. 143).

## 4. Tekshirilmagan
- Content-Signal'ni OpenAI/Google/Anthropic rasman o'qiydimi — hech birining hujjatida yo'q (2026-11-08).
- Cloudflare «AI Crawl Control»/pay-per-crawl — biz Cloudflare ishlatmaymiz (siyosat: No Cloudflare), o'rganilmadi.
- `draft-romm-aipref-contentsignals` (uzexam robots izohida tilga olingan) — datatracker WG ro'yxatida yo'q; individual draft holati tekshirilmadi.

## Sources
https://contentsignals.org/ (bundle `assets/index-DmI7GCMY.js` matni) · https://blog.cloudflare.com/content-signals-policy/ · https://datatracker.ietf.org/wg/aipref/documents/ ·
draft-ietf-aipref-vocab-08 · draft-ietf-aipref-attach-05 · draft-kelley-aipref-training-preference-signal-00 · Google blog 2026-10-30 · Anthropic support 8896518.

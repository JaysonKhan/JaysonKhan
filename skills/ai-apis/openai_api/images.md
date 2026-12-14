# Rasm generatsiyasi va tahriri (GPT Image)

> Holat: **2026-11-17**. Joriy modellar: **`gpt-image-2.6-sunburst`** (batafsil vizual ish) va **`gpt-image-2.6-flare`** (tez iteratsiya) — 2026-11-04;
> `gpt-image-2.5-sunburst`/`-flare`; `gpt-image-2` **deprecated → 2027-02-10**. Snapshotlar: `gpt-image-2.5-*-2026-09-08`, `gpt-image-2-2026-04-21`.

## Ikki yo'l
- **Image API**: `POST /v1/images/generations`, `POST /v1/images/edits` — bitta prompt → bitta rasm.
- **Responses API** `image_generation` tool — ko'p bosqichli, suhbatli tahrir; `action: "auto" | "generate" | "edit"` (rasm yo'q holda `edit` → xato);
  top-level `model` — oddiy matn modeli, tool ichida `model` — GPT Image modeli. Kesh narxi (cached input) GPT Image 2/2.5 uchun **faqat Responses'da**.

## GPT-Image-2.6 (2026-11-04)
- Faqat Image API (`/v1/images/generations`, `/v1/images/edits`); model sahifasida Responses va `v1/batch` «Not supported» (pricing sahifasi esa Batch narxini ko'rsatadi — ziddiyat, sinab ko'ring).
- `complexity`: `low` | `medium` | `high` (default `high`) — rasmdan oldin qancha rejalashtirish; alohida haqi yo'q. Past — tor tahrir (fon, yozuv), yuqori — zich matn/murakkab kompozitsiya
  (latency oshadi, keraksiz o'zgarishlar ham bo'lishi mumkin). `quality` alohida: `low`…`max`.
- `output_format: "svg"` (faqat generations, `n=1`, stream/partial yo'q; avval rasterli reference yaratiladi — narx: reference rasm + SVG yozgan model tokenlari) va animatsion GIF.
- Markup-guided edit (2.5 va 2.6): rasm ustiga chizilgan belgi bilan tahrir; oddiy tahrir narxida.
- Narx: 2.5 bilan bir xil token stavkalari (image in $8 / cached $2 / out $30, text in $5 / cached $1.25).

## Parametrlar
- `size`: `1024x1024`, `1536x1024`, `1024x1536`, `auto`; 2.5 va 2 da maxsus `WIDTHxHEIGHT` (16 ga karrali, nisbat 1:3…3:1, tomon ≤3840 px, umumiy piksel 655 360 … 8 294 400 (4K)).
- `quality`: `low`, `medium`, `high`, `auto` (default); **2.5 da qo'shimcha `xhigh`, `max`**.
- `background`: `transparent` | `opaque` | `auto` (transparent → `png`/`webp`; `gpt-image-2` da preview).
- `output_format`: `png` | `jpeg` | `webp`; `output_compression` 0–100 (jpeg/webp).
- `partial_images`: 0–3 (stream); har qisman rasm **+100 image output token**.
- Tahrir: bir nechta kirish rasmi; `mask` (alfa-kanalli, rasm bilan bir o'lcham/format, <50 MB, birinchi rasmga qo'llanadi) — maska prompt-asosida, aniq piksel emas.
- `moderation`: `auto` (default) yoki `low`. `safety_identifier` — oxirgi foydalanuvchi xeshi (≤128 belgi). Images API'dagi `user` deprecated:
  bo'sh bo'lmagan `safety_identifier` ustun turadi, eski `user` hozircha ishlaydi.

## Narx
Token asosida (1M token): image input $8, cached image $2, **image output $30**, text input $5, cached text $1.25 — 2.5 Sunburst/Flare va 2 uchun bir xil;
Batch −50 % (image out $15). Bir xil token narxi ≠ bir xil rasm narxi: token sarfi model/sifat/o'lchamga bog'liq.
Taxminiy chiqish narxi (`gpt-image-2`, 1024×1024): low ≈ **$0.006**, medium ≈ **$0.053**, high ≈ **$0.211** (1536×1024: $0.005 / $0.041 / $0.165).
Eski: `gpt-image-1.5` low $0.009 / medium $0.034 / high $0.133.

## Deprecation
- `gpt-image-1` — **2026-10-23 da o'chdi** (qo'llanmada narxi faqat tarixiy taqqoslash uchun qolgan, pricing jadvalidan olingan).
- `gpt-image-1-mini`, `gpt-image-1.5`, `chatgpt-image-latest` — 2026-12-01.
- **`gpt-image-2` (+ `-2026-04-21`) — 2027-02-10** (e'lon 2026-11-10; rasm modellari uchun ogohlantirish ≥3 oy).
- Almashtirish (11-17): `gpt-image-2.6-sunburst` yoki `-flare` (10-29 da 2.5 edi). DALL·E 2/3 2026-05-12 da o'chgan. Videos API / Sora 2 2026-09-24 da o'chgan.

## UzExam eslatmasi
`apps/organizations/assistant.py` rasm zinasi 10-18 da yangilangan: `["gpt-image-2.5-flare", "gpt-image-2"]` (`gpt-image-1` olib tashlangan; 10-29 da ko'rildi).
⚠️ 11-17: zinaning `gpt-image-2` pog'onasi va badge-art (`gpt-image-2`, 30 kunda 7 chaqiriq) **2027-02-10 gacha** `gpt-image-2.6-flare`/`-sunburst` ga ko'chirilsin (token narxi bir xil;
2.6 Responses'da yo'q — Images API yo'li kerak).
Faqat `OPENAI_IMAGE_MODEL` sozlamasi `gpt-image-1` ga qo'yilmaganini tekshiring. `apps/content_import/image_pricing.py` dagi `gpt-image-1` narx qatori — tarix uchun.

## Sources
- https://developers.openai.com/api/docs/guides/image-generation
- https://developers.openai.com/api/docs/guides/tools-image-generation
- https://developers.openai.com/api/docs/guides/image-cost-calculator
- https://developers.openai.com/api/docs/models/gpt-image-2.5-sunburst
- https://developers.openai.com/api/docs/models/gpt-image-2.5-flare
- https://developers.openai.com/api/docs/models/gpt-image-2
- https://developers.openai.com/api/docs/models/gpt-image-2.6-sunburst
- https://developers.openai.com/api/docs/models/gpt-image-2.6-flare
- https://developers.openai.com/api/docs/pricing
- https://developers.openai.com/api/docs/deprecations

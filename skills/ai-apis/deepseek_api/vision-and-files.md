# DeepSeek — Vision (rasm kirishi) va Files API

> Holat: 2026-11-17 (10-18 matni; 11-13 dan Files API hujjat-parsingni qabul qiladi — pastda «Hujjat parsing va OCR»). Rasm faqat `deepseek-flash` bilan (`deepseek-v4-pro` — matn-only).
>
> **11-17 tuzatishlar:** Vision sahifasi endi rasmni **user, system va tool** xabarlarida ruxsat beradi (assistant'da 400) — pastdagi «system → 400» eskirgan. `safety_check: high` bo'lsa rasmlar ham tekshiriladi. Files API endi «faqat rasm, bepul» EMAS: `purpose` = `user_data` | `text_recognition` | `rich_layout_recognition`.

## Rasm yuborish (3 usul, Chat Completions / Responses / Anthropic)

| Usul | Chat Completions qismi | Cheklov |
|---|---|---|
| base64 inline | `{"type":"image_url","image_url":{"url":"data:image/jpeg;base64,..."}}` yoki `{"type":"file","file_data":"data:...","filename":"x.jpg"}` | 48 MiB so'rov tanasi, rasm ≤ 32 MiB |
| tashqi URL | `image_url.url = "https://..."` | URL ≤ 8192 belgi, fayl ≤ 32 MiB, yuklab olish ≤ 60 s |
| Files API | `{"type":"file","file_id":"file-api-..."}` | rasm ≤ 64 MiB, 32 MiB tekshiruvi qo'llanmaydi |

- Formatlar: JPEG, PNG, GIF, WebP — fayl **mazmunidan** aniqlanadi (nom/MIME emas).
- `detail`: `low` (512×512 ga kichraytiriladi, arzon), `high` = `original` = `auto` (asl o'lcham). Responses'da `file_id` bilan `detail` e'tiborsiz.
- Responses: `input_image` qismi (`image_url` yoki `file_id`, ikkalasi ham bo'lsa yoki hech biri bo'lmasa 400). Anthropic: `image` bloki, `source.type` = `base64` (media_type majburiy) | `url` | `file` (+ `anthropic-beta: files-api-2025-04-14`).
- Rasm faqat **user** (Responses'da user/developer) xabarlarda va tool natijalarida (`role:"tool"` content / `function_call_output`) ruxsat; system/assistant ichida → 400.

## Tokenlar va limitlar

- Har rasm avtomatik o'lchamlanadi: ~544×544 dan kichigi kattalashtiriladi, kattasi ~1300×1300 piksel-maydonga kichraytiriladi → **bitta rasm ≤ 1024 token**, matn narxida (flash peak $0.30/1M → bitta to'liq rasm ≈ $0.0003). Har rasm alohida hisoblanadi.
- (2026-08-21 e'londagi «≤ 384 token/rasm» V4-Flash-Vision-Exp uchun edi — hozirgi Vision sahifasi 1024 deydi; 1024 ni oling.)
- So'rovda ≤ 600 rasm; jami rasm hajmi 64 MiB (file_id bilan 200 MiB gacha); tomon ≤ 8192 px, 15+ rasm bo'lsa ≤ 4096 px.
- Token kalkulyatori: Token & Token Usage sahifasida.

## Files API (bepul)

- `POST /files` (multipart): `file`, `purpose="user_data"` (yagona qiymat), ixtiyoriy `expires_after[anchor]=created_at` + `expires_after[seconds]` 3600…2 592 000 (1 soat–30 kun); berilmasa doimiy saqlanadi. Yuklash ≤ 64 MiB, ≤ 10 daqiqa.
- `GET /files` (`after`, `limit` 1–1000, `order` asc|desc, `purpose`), `GET /files/{id}`, `DELETE /files/{id}`.
- Limitlar: fayl nomi ≤ 512 bayt, hisobga 25 GiB, ≤ 10 000 fayl. Fayllar hisobga tegishli (hamma kalitlar bo'lishadi). Faqat rasm formatlari — PDF/hujjat qabul qilinmaydi.
- Anthropic-mos variant: `/anthropic/v1/files` (header `anthropic-beta: files-api-2025-04-14` majburiy; `after_id/before_id`, default limit 20, `size_bytes`, `type`, `created_at` RFC 3339).

## Hujjat parsing va OCR (2026-11-13 dan)

| `purpose` | Fayl | Model nimani oladi | Narx |
|---|---|---|---|
| `user_data` | rasm (≤ 64 MiB); oddiy matn, kod, csv/json; XLSX/XLS, EPUB/MOBI (Markdown'ga o'giriladi; ≤ 32 MiB, matn ≤ 8 MiB) | rasm yoki matn | bepul |
| `text_recognition` | PDF, DOC/DOCX, PPT/PPTX, rasm (PNG/JPEG/WebP/GIF/BMP/TIFF) | faqat matn | $0.225 / 1000 sahifa (yuklashda bir marta) |
| `rich_layout_recognition` | o'sha | matn + kesib olingan rasm/diagrammalar asl joyida (input token va rasm-limitiga kiradi) | o'sha |

- Parsing yuklash paytida; `file_id` faqat muvaffaqiyatdan keyin qaytadi (javob kelguncha kutish — timeout'ni oshiring). `purpose` maydoni `file`dan OLDIN yuborilishi shart; PDF'ni `user_data` bilan yuklash → 400. Asl fayl ham, parsing natijasi ham yuklab olinmaydi; klient uzilsa ham parsing tugaydi va undiriladi.
- Chatda faqat `file_id` bilan (Chat: `{"type":"file","file_id":...}`, Responses: `input_file`, Messages: `document` + `anthropic-beta: files-api-2025-04-14`); so'rovda ≤ 20 hujjat, jami matn ≤ 8 MiB; hujjat butun suhbat davomida kontekstda qoladi (kesilmaydi — oshsa 400). Chatda qayta parsing puli yo'q, faqat input tokenlar.
- Limitlar: ≤ 100 MiB, ≤ 1 000 sahifa, yuklash ≤ 120 s, parsing ≤ 120 s (504), hisobda bir vaqtda ≤ 15 hujjat-yuklash (OCR'dan alohida).
- **OCR API** (`/v1/tools/ocr` — standalone, faylni saqlamaydi, modelga bermaydi): sahifa-bo'yicha matn, `<｜ref｜>`/`<｜box｜>` koordinatalari (0–1000 normallangan); $0.225 / 1000 muvaffaqiyatli sahifa; bir vaqtda ≤ 15; uzilish bekor qilmaydi.
- Qo'llanadigan tillar ro'yxati OCR sahifasida berilmagan; o'zbek qo'lyozmasi sifati hujjatda yo'q.

## UzExam uchun

Insho-rasmidan OCR (`essay_checker/transcribe.py`, hozir `gpt-6-luna`) va savol-rasmlarini tavsiflash uchun `deepseek-flash` arzon nomzod (≤ 1024 token/rasm). O'zbek qo'lyozmasi sifati hujjatda yo'q — `ai_bench` OCR laboratoriyasida sinash kerak. Inv. 93: rasm saqlanmaydi — Files API'ni ishlatsangiz `expires_after[seconds]=3600` bering yoki darhol `DELETE` qiling; inline base64 afzal.

## Sources
- https://api-docs.deepseek.com/guides/vision
- https://api-docs.deepseek.com/guides/files_api
- https://api-docs.deepseek.com/api/create-file
- https://api-docs.deepseek.com/api/list-files
- https://api-docs.deepseek.com/api/retrieve-file
- https://api-docs.deepseek.com/api/delete-file
- https://api-docs.deepseek.com/quick_start/token_usage
- https://api-docs.deepseek.com/news/news260821
- https://api-docs.deepseek.com/guides/document_parsing
- https://api-docs.deepseek.com/guides/ocr
- https://api-docs.deepseek.com/api/ocr

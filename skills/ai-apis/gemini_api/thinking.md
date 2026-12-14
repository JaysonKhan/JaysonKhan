# Gemini — thinking, thought signatures, long context / long decode

## thinkingLevel (Gemini 3 va 4)
REST: `generationConfig.thinkingConfig.thinkingLevel` (top-level `thinkingLevel` → 400). Python: `thinking_config={"thinking_level": "low"}`.

| Level | 3.8 Flash | 3.6 Flash | 4 Argon / 4 Carbon | 4 Hydrogen | 3.5 / 3.1 Flash-Lite | 3 Flash (preview) |
|---|---|---|---|---|---|---|
| `minimal` | **xato** | bor | **xato** | **xato** | bor (**default**) | bor |
| `low` | bor | bor | bor | bor | bor | bor |
| `medium` | **default** | **default** | **default** | bor | bor | bor |
| `high` | bor (dynamic) | bor | bor (maks.) | **default** | bor | **default** |
| `xhigh` | — | — | — | bor (yangi, 2026-11-12) | — | — |

- 2026-11-17: **4 Hydrogen** default `high` (Carbon/Argon `medium`), `xhigh` faqat Hydrogen'da. Carbon bir turnda Argon'dan ko'proq
  thinking sarflaydi; Carbon uchun `max_output_tokens` ≥ 32,768 tavsiya. Non-streaming REST hop: Hydrogen 65,536, Carbon/Argon 32,768.

- `minimal` — "deyarli o'chiq", lekin murakkab savolda ozgina o'ylashi mumkin (kafolatli o'chirish yo'q).
- Gemini 3 Flash/Flash-Lite va 4 Argon'da thinking'ni **to'liq o'chirib bo'lmaydi**.
- Narx/kechikish uchun asosiy richag: `max_output_tokens`ni kichraytirish emas, **`thinking_level`ni pasaytirish**
  (kichik `max_output_tokens` → `MAX_TOKENS` bilan bo'sh javob, thinking tokenlari baribir to'lanadi).

## thinkingBudget (Gemini 2.5)
- 2.5 Pro: 128–32768, o'chirib bo'lmaydi; 2.5 Flash: 0–24576 (`0` = o'chiq, `-1` = dynamic default);
  2.5 Flash-Lite: default o'ylamaydi, 512–24576.
- Gemini 3/4 da `thinkingBudget` o'rniga `thinkingLevel`; 4 Argon'da budget eng yaqin levelga map qilinadi + warning;
  ikkalasini birga yuborish → **400**.

## Thought summaries va narx
- `includeThoughts: true` → javob `parts`ida `thought: true` bo'lgan qisqa xulosa (streaming'da bosqichma-bosqich).
- To'lov = to'liq thinking tokenlari (`usageMetadata.thoughtsTokenCount`) + output, output narxida.

## Thought signatures
- Gemini 3/4 istalgan part'da shifrlangan `thoughtSignature` qaytarishi mumkin; keyingi turnda **o'zgartirmasdan** qaytaring
  (function calling'da majburiy — aks holda `missing_thought_signature` xatosi). SDK chat obyekti avtomatik qiladi.
- Qaytarilgan imzolar **input token** sifatida to'lanadi.

## Long context
- 3.x Flash: 1,048,576 input / 65,536 output. Gemini 4 Argon: **umumiy 1M** oyna (input + thinking + output);
  input + `max_output_tokens` > 1M bo'lsa output avtomatik qisqartiriladi.
- Ko'p qayta ishlatiladigan katta kontekst uchun caching tavsiya etiladi (caching.md).

## Long decode (Gemini 4 Argon)
- Bitta so'rov cheklovi: streaming **65,536**, non-streaming **32,768** token. Undan ko'pi `continuation_token` bilan davom ettiriladi
  (1M − input gacha). `google-genai` ≥ 2.30.1 / `@google/genai` ≥ 2.29.1 da `automatic_continuation=True` default.
- `MAX_TOKENS` + `continuation_token` → davom ettirish uchun original so'rov + token + **kattaroq** `max_output_tokens` (aks holda 400).
- Bir "hop" butunlay thinking'ga ketib bo'sh matn qaytarishi normal.
- Client timeout ≥ 20 daqiqa tavsiya.

## Gotchas
- 3.6+ dan `temperature`, `top_p`, `top_k` **deprecated va e'tiborsiz**; kelajak avlodlarda 400. `candidate_count` Gemini 3+ da yo'q.
- Thinking'ga "qanday o'ylash" bo'yicha buyruq bermang — faqat natijani so'rang (takrorlanish xavfi).

## Sources
- https://ai.google.dev/gemini-api/docs/thinking
- https://ai.google.dev/gemini-api/docs/generate-content/thinking
- https://ai.google.dev/gemini-api/docs/thought-signatures
- https://ai.google.dev/gemini-api/docs/generate-content/thought-signatures
- https://ai.google.dev/gemini-api/docs/long-context
- https://ai.google.dev/gemini-api/docs/long-decode
- https://ai.google.dev/gemini-api/docs/generate-content/long-decode
- https://ai.google.dev/gemini-api/docs/generate-content/latest-model
- https://ai.google.dev/gemini-api/docs/whats-new-gemini-3.6

# DeepSeek — Context Caching on Disk (KV cache)

> Holat: 2026-10-18.

## Asosiy qoida

- **Avtomatik, hamma uchun yoqilgan**, kodni o'zgartirish shart emas. Yoqish/o'chirish parametri, `cache_control`, `prompt_cache_key`, TTL sozlamasi YO'Q (Anthropic yuzasidagi `cache_control` va Responses'dagi `prompt_cache_key`/`prompt_cache_retention` jim e'tiborsiz qoldiriladi).
- Faqat **prefiks** keshlanadi: so'rov boshidan (0-tokendan) boshlab mos kelgan qism. O'rtadagi mos bo'laklar hit bermaydi.
- Narx: hit `deepseek-flash` $0.006 peak / $0.003 off-peak, `deepseek-v4-pro` $0.044 / $0.022 (miss narxining 2 %i). Yozish ustamasi yo'q, saqlash bepul.
- Best-effort: 100 % hit kafolatlanmaydi. Kesh qurilishi bir necha soniya oladi; ishlatilmagan kesh odatda bir necha soatdan bir necha kungacha o'chiriladi.
- `user_id` KV-keshni ham ajratadi — har xil `user_id` bilan yuborilgan bir xil prefiks bir-birining keshiga tushmaydi (maxfiylik uchun). Bulk-ishda `user_id` bermang yoki bitta doimiy qiymat bering.

## Hit qachon bo'ladi (V4.x sliding-window qoidasi)

Har bir keshlangan prefiks — mustaqil «birlik»; keyingi so'rov faqat birlikni **to'liq** qamrab olsa hit bo'ladi. Birliklar uch yo'l bilan yoziladi:
1. **So'rov chegarasida** — har so'rov ikki birlik qoldiradi: foydalanuvchi kirishi oxirida va model chiqishi oxirida. (Ko'p-turli chat: keyingi tur oldingi butun tarixni to'liq qayta ishlatadi → hit.)
2. **Umumiy prefiksni aniqlash** — tizim bir nechta so'rovda umumiy boshlanishni ko'rsa, uni alohida birlik qilib saqlaydi. Natija: `A+B`, keyin `A+C` → ikkinchisi MISS, lekin shundan keyin `A` saqlanadi va uchinchi `A+D` HIT.
3. **Qat'iy token oralig'ida** — juda uzun kirish/chiqishni ma'lum interval bilan bo'laklarga bo'lib saqlaydi.

**Gotcha (bulk uchun muhim):** bir xil system-prompt + o'zgaruvchan item bilan ishlaganda **dastlabki ikki so'rov miss** bo'ladi, umumiy prefiks faqat ular tugagandan keyin «persist» qilinadi. Shuning uchun: avval 2 ta so'rovni ketma-ket yuborib, bir necha soniya kutib, keyin parallel oqimni boshlang — aks holda birinchi parallel to'lqin to'liq miss narxida ketadi.

- 2024-yilgi e'londagi «64 tokenlik saqlash birligi, 64 tokendan qisqasi keshlanmaydi» qoidasi eski (V2/MLA davri); hozirgi Context Caching sahifasida bu raqam yo'q — ishonmang, `usage`ni o'lchang.
- V4.1-Flash KV keshi oldingi avlodga nisbatan 1/4 HBM va 1/8 SSD egallaydi (DeepSeek buni cache-hit xarajatini kamaytirish sababi deb ko'rsatadi).

## Monitoring

Javobning `usage` qismida:
- `prompt_cache_hit_tokens` — keshdan olingan kirish tokenlari;
- `prompt_cache_miss_tokens` — keshlanmagan qism;
- `prompt_tokens = hit + miss`; `prompt_tokens_details.cached_tokens` = hit (OpenAI-uslub nusxa).
- Responses API: `usage.input_tokens_details.cached_tokens`.

UzExam `provider_protocols.normalized_usage('deepseek', …)` allaqachon `prompt_cache_hit_tokens`ni `cached_tokens`ga ko'chiradi va hit+miss≠prompt bo'lsa usage'ni noma'lum deb belgilaydi — to'g'ri.

## Keshni maksimal qilish bo'yicha amaliy qoidalar

- Statik qism (system prompt, rubrika, few-shot misollar, uzun matn) — **eng boshda**, so'zma-so'z bir xil; o'zgaruvchan qism (savol, item ID, sana) — **eng oxirida**.
- Prompt boshiga timestamp, tasodifiy ID, aralashtirilgan misollar qo'ymang.
- Tool ro'yxati va JSON-sxemalarini barqaror tartibda yuboring (ular ham prefiks ichida).
- Chiqish randomligi keshga bog'liq emas — kesh faqat kirishni qisqartiradi.

## Sources
- https://api-docs.deepseek.com/guides/kv_cache
- https://api-docs.deepseek.com/news/news0802
- https://api-docs.deepseek.com/quick_start/rate_limit
- https://api-docs.deepseek.com/api/create-chat-completion
- https://api-docs.deepseek.com/news/news260910

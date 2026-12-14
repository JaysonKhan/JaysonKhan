# Bunzy (AI blog-yozuvchi) — uzexam `/blog/` foydasini o'lchash

> Holat: 2026-11-08. **Bunzy — CDN emas**, uzexam.uz `/blog/` bo'limiga avtomatik maqola yozadigan obuna-xizmat
> (`uzexam/backend/apps/blog`, `reconcile_bunzy` cron). Bizda **CDN yo'q**: uzexam.uz, edustats.uz, jaysonkhan.com DNS'i
> to'g'ridan-to'g'ri `144.91.69.225` (nginx) ga qaraydi (2026-11-08 `dig` + `Server: nginx` sarlavhasi). Shu sababli
> «CDN real-IP», «edge-IP crawler-tasdiqni buzadi» kabi xavflar bizga **tegishli emas**.

## 1. Fakt (2026-11-08)
| Ko'rsatkich | Qiymat | Manba |
|---|---|---|
| Postlar | 20 ta (2026-10-19 … 11-08), ~730–1 180 so'z, 0–3 ichki havola, SEO-maydonlar to'ldirilgan | uzexam DB |
| Google | 2-hafta (11-01…07): **7 klik / 189 ko'rsatish**; eng yaxshisi «SAT imtihon sanalari 2026» (6 klik) | GSC, sahifa-filtr `/blog/` |
| Nginx, 14 kun | `/blog/` ga 925 inson-UA 200-so'rov; shundan **634 tasi indeks-sahifa** (asosan Mac Chrome/Firefox — egasi va auditlar), postlar 10–28 so'rov, 213 noyob IP | `uzexam_safe` access log |
| Taqqos | bitta qo'llanma `/qollanma/milliy-sertifikat-sanalari/` — **316 klik/hafta** | GSC |
| Obuna | bekor qilingan, **2026-11-19 gacha** faol; `reconcile_bunzy` cron 2026-11-20 dan keyin olib tashlanadi | uzexam `TASK.md` |

**Verdikt:** past ROI. 20 post bir haftada qo'llanmalar bitta sahifasining ~2 % klikini beradi; mavzular qo'llanmalar bilan
ustma-ust (kannibalizatsiya xavfi). Obunani uzaytirmaslik qarori to'g'ri.

## 2. Postlar bilan nima qilish
1. O'chirmang — indekslangan, zarari yo'q; har postdan mos qo'llanmaga (`/qollanma/...`) va test sahifasiga 1–2 kontekstli ichki havola.
2. Qo'llanma bilan bir xil intent'li postda (masalan, «DTM'ga qanday tayyorlanish») — qo'llanmaga `canonical` emas, kontent-havola; 3 oyda klik 0 bo'lsa — qo'llanmaga 301.
3. Yangi kontent — qo'llanma formatida (ma'lumotga asoslangan, sanali, jadvalli): GSC'da u ishlayapti, blog-format ishlamayapti.

## 3. Qayta o'lchash (oyiga bir, 2026-12-08 da)
- GSC → Эффективность → sahifa-filtr «содержит `/blog/`» → 28 kun klik/ko'rsatish, top-sahifalar.
- Metrika → «Страницы входа» → `/blog/` (inson tashrif, robotlarsiz); Bing WMT → Search Performance → Pages `/blog/`.
- Bing AI Performance → Pages: `/blog/` iqtibos oladimi (Copilot grounding).
- Natija `seo-measure-*` xotirasiga.

# Search Console API + BigQuery bulk export + saqlash muddati

> Holat: 2026-11-08. Manba: developers.google.com/webmaster-tools + Search Console Help (EN). Konspekt; manba raqamlari [n].

## 1. Search Analytics API — `searchanalytics.query` [1]

| Parametr | Qiymat |
|---|---|
| `startDate` / `endDate` | YYYY-MM-DD, Pacific time, ikkalasi inklyuziv; tarix — 16 oy (performance-report.md §1) |
| `dimensions` | `country`, `device`, `page`, `query`, `searchAppearance`, `date`, **`hour`** (2025-04 dan [2]); har biri bir marta |
| `type` | `web` (default), `discover`, `googleNews`, `news`, `image`, `video` (`searchType` eskirgan). **Multimodal, AI Overviews, AI Mode uchun alohida qiymat YO'Q** (2026-11-08) |
| `dimensionFilterGroups` | faqat `and`; operatorlar `equals` (page/query uchun case-sensitive), `notEquals`, `contains`, `notContains`, `includingRegex`, `excludingRegex` (RE2) |
| `aggregationType` | `auto` / `byPage` / `byProperty` (discover, googleNews'da yo'q) / `byNewsShowcasePanel` |
| `rowLimit` / `startRow` | 1…**25 000** (default 1 000) / 0-based sahifalash |
| `dataState` | `final` (default), `all` (yangi, to'liq bo'lmagan kunlar bilan), `hourly_all` (`hour` bilan) |
| Javob | `rows[]{keys, clicks, impressions, ctr(0–1), position}`, `responseAggregationType`, `metadata.first_incomplete_date` / `first_incomplete_hour` |

- API **top qatorlarni** qaytaradi, hamma qatorni kafolatlamaydi; saralash clicks bo'yicha, `date`da sana bo'yicha; bo'sh
  kunlar tushib qoladi.
- FAQ search appearance: Search'dan 2026-05-07 ketgan; API'da 2026-08 da deprecation [1].
- Anonim so'rovlar API'da ham jadvalga kirmaydi; mulk-darajali yig'indi uchun `dimensions=[]`.
- **2026-11-16 yangiliklari [7]:** (1) `brandedClassification` — branded/non-branded bo'yicha guruhlash/filtr (faqat «eligible»
  mulklarda; bo'lmasa javobda qator yo'q — bizning URL-prefix mulklarda tekshirilmagan); (2) `type=webMultimodal` — BigQuery bulk
  export'da ham; (3) `filterLists` — bir so'rovda bir nechta mamlakat yoki qurilma filtri. Bizga: haftalik o'lchovni API bilan
  avtomatlashtirsak, «Uzbekistan+Russia» va branded ajratish bitta chaqiruvda.

## 2. Kvotalar [3]

| Resurs | Chegara |
|---|---|
| Search Analytics | 1 200 QPM / sayt; 1 200 QPM / foydalanuvchi; 30 000 000 QPD va 40 000 QPM / loyiha |
| Search Analytics «load quota» | QPS'dan alohida: qisqa muddat (10 daqiqalik bo'laklar — oshsa 15 daqiqa kuting) va uzoq muddat (1 kunlik); page+query guruhlash, katta oraliq, takroriy so'rov qimmat |
| URL Inspection | **2 000 QPD va 600 QPM / sayt**; 10 000 000 QPD, 15 000 QPM / loyiha |
| Qolgan resurslar (sitemaps, sites…) | 20 QPS, 200 QPM / foydalanuvchi; 100 000 000 QPD / loyiha |

## 3. BigQuery bulk export [4][5][6]
- **Nima**: har kuni Search Console performance ma'lumotini BigQuery'ga yozish (barcha ma'lumot, anonim so'rovlar matnisiz).
  Tarix **o'rnatilgan kundan** boshlanadi (backfill yo'q); eski 16 oy uchun API/hisobot.
- **Jadvallar**: `searchdata_site_impression` (mulk bo'yicha), `searchdata_url_impression` (URL bo'yicha), `ExportLog`
  (muvaffaqiyatli eksportlar). Maydonlar: `data_date`, `site_url`, `url`, `query`, `is_anonymized_query`,
  `is_anonymized_discover`, `country` (ISO-3166-1 alpha-3), `search_type` (`web`, `image`, `video`, `news`, `discover`,
  `googleNews`), `device`, `is_<appearance>` bayroqlari (bekor qilingan turlar yangi ma'lumotda NULL), `impressions`, `clicks`,
  `sum_top_position` / `sum_position` (**0-based**).
- **Formulalar**: avg position = `SUM(sum_position)/SUM(impressions) + 1`; CTR = clicks/impressions; qatorlar siqilmagan —
  har doim agregat qiling. **Gen-AI / AI Mode maydoni yo'q** (2026-11-08).
- **O'rnatish**: Cloud loyiha + billing, BigQuery API + Storage API; IAM'da `search-console-data-export@system.gserviceaccount.com`
  ga *BigQuery Job User* + *BigQuery Data Editor*; GSC → Settings → Bulk data export → project **ID** (number emas), dataset
  nomi (`searchconsole` prefiks), lokatsiya (keyin o'zgartirish qiyin). Birinchi eksport ≤48 soat; sxema o'zgartirmang
  (ustun qo'shish eksportni buzadi); partition expiration ≥14 kun (table expiration hammasini o'chiradi).
- **Narx**: BigQuery storage/query — bepul limitdan oshgani to'lanadi. Bir mulk — bir dataset; bir loyihada bir nechta mulk
  — turli dataset nomlari.
- **Yangilanish**: kuniga bir marta (jadvallar turli vaqtda); vaqtinchalik xato darhol, doimiy xato keyingi kun; o'tkazib
  yuborilgan kunlar ~1 hafta qayta uriniladi; qayta ishlangan kun atomik almashtiriladi. Anomaliya: 2026-02-28 va 03-01
  ba'zi mulklarda eksportda yo'q, tiklanmaydi [7].

## 4. Saqlash muddati va eksport strategiyasi
- GSC interfeysi/API — **16 oy** [8]; BigQuery — biz saqlaganimizcha. Uch kichik mulk uchun BigQuery shart emas: haftalik API
  pull (date × page × query, `dataState=all`) + lokal saqlash yetadi; yillik taqqoslash kerak bo'lsa — 2027-03 gacha
  eksportni yoqish (2025-11 dan oldingi ma'lumot yo'qola boshlaydi).

## 5. Bizning foydalanish — eslatmalar
- UzExam'da GSC-ma'lumot (`gsc-*` memory, seo-measure) hozir qo'lda/MCP orqali; API'ga o'tsak: 3 mulk × (date,page) +
  (date,query) + Discover/Gen-AI uchun alohida (`type=discover`; gen-AI API'da yo'q — faqat UI/eksport).
- Regex filtr API'da ham RE2 (`includingRegex`); `page` `equals` case-sensitive — kanonik to'liq URL bering.
- Kvota 1 200 QPM / foydalanuvchi — bir servis-akkaunt bilan 3 mulk bemalol.

```python
# minimal pull (google-api-python-client), uzexam.uz, oxirgi 7 to'liq kun, sahifa × sana
body = {"startDate": "2026-10-31", "endDate": "2026-11-06",
        "dimensions": ["date", "page"], "type": "web", "dataState": "all",
        "dimensionFilterGroups": [{"filters": [{"dimension": "page", "operator": "includingRegex",
                                                 "expression": r"^https://uzexam\.uz/(c|q)/"}]}],
        "rowLimit": 25000, "startRow": 0}
rows = svc.searchanalytics().query(siteUrl="sc-domain:uzexam.uz", body=body).execute().get("rows", [])
```

## Tekshirilmagan
- `hour` o'lchovi qo'shilgan sana (2025-04) — blog indeksidagi sarlavhadan («The Search Analytics API now supports hourly
  data»); API hujjatida `hour` va `hourly_all` rasmiy.
- 16 oy jumlasi — Google Analytics yordamidan; Webmasters/API hujjatlarida aniq jumla topilmadi.

## Sources
- [7] https://developers.google.com/search/blog/2026/11/search-analytics-api-update (2026-11-16; o'qildi 2026-11-23)
1. https://developers.google.com/webmaster-tools/v1/searchanalytics/query
2. https://developers.google.com/search/blog — indeks sarlavhasi (2025-04)
3. https://developers.google.com/webmaster-tools/limits
4. https://support.google.com/webmasters/answer/12918484 — Bulk data export (overview, qisman o'qildi)
5. https://support.google.com/webmasters/answer/12917675 — Start a new bulk data export
6. https://support.google.com/webmasters/answer/12917991 — Table guidelines and reference
7. https://support.google.com/webmasters/answer/6211453 — Data anomalies
8. https://support.google.com/analytics/answer/13682862 — «Search Console keeps data for the last 16 months»

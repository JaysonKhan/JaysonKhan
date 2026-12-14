# IndexNow — protokol, limitlar, «batch vs streaming», WMT hisoboti, bizning sxema

> Holat: 2026-11-08. Manbalar: indexnow.org (documentation, faq, searchengines, searchengines.json), bing.com/indexnow,
> WMT help `indexnow-0z209wby` va `url-submission-62f2860b` (2026-11-06), Bing blog postlari (2024-03-03, 2024-09-12,
> 2024-12-12, 2025-05-19, 2025-07-31), SER 2024-10-29 (batch-mode tavsiyasi skrinshoti), bizning kod va WMT ma'lumotlari.

## 1. Protokol (indexnow.org/documentation)

- **Kalit:** 8–128 belgi, `a-z A-Z 0-9 -`. Fayl `https://host/{key}.txt` (UTF-8, ichida faqat kalit) ildizda yoki
  `keyLocation` bilan boshqa joyda — lekin kalit-fayl joylashgan katalog qaysi URL'larni tasdiqlay olishini cheklaydi
  (`/catalog/` dagi kalit `/help/` ni tasdiqlamaydi). **Har subdomen = alohida host va kalit** (FAQ). Kalit maxfiy emas,
  faqat egalikni bildiradi; almashtirish — yangi faylni qo'yib, yangi kalit bilan yuborish (qayta tekshiruv avtomatik).
- **Bitta URL:** `GET https://<engine>/indexnow?url=<url-encoded>&key=<key>[&keyLocation=…]`.
- **Paket:** `POST https://api.indexnow.org/indexnow`, `Content-Type: application/json; charset=utf-8`,
  tana `{host, key, keyLocation?, urlList[]}` — **≤ 10 000 URL / so'rov**; http va https aralash bo'lishi mumkin.
- **Javoblar:** 200 — qabul qilindi (indekslandi degani EMAS); 202 — qabul, kalit tekshiruvi kutilmoqda; 400 — format;
  403 — kalit yaroqsiz (fayl yo'q / mos emas); 422 — URL host'ga tegishli emas yoki sxema buzilgan; 429 — juda ko'p /
  spam deb belgilangan.
- **Nimani yuborish:** qo'shilgan, yangilangan, o'chirilgan (404/410) va **redirect bo'lgan** (301/302) URL'lar.
  O'zgarmaganini qayta yubormaslik — crawl-kvotani sarflaydi, 422 berishi mumkin. Tez-tez o'zgaradigan sahifa uchun
  yangilanishlar orasida ≥ 5 daqiqa; 429'dan keyin ≥ 10 daqiqa kutish (FAQ). Har yuborilgan URL **crawl-kvotaga kiradi**,
  lekin odatda ustuvor crawl qilinadi (bing.com/indexnow/getstarted).
- **Kafolat yo'q:** crawl ham, indeks ham kafolatlanmaydi; faqat tezroq topilish ehtimoli.
- Kunlik limit **ochiq e'lon qilinmagan** — har tizim o'z sayt-chegarasini qo'yadi (FAQ).
- UGC uchun rasmiy inkremental jadval (Bing, 2024-09-12): 1–20 har hodisada, 20–100 har 5 tada, 100–1 000 har 10 tada.

## 2. Kim iste'mol qiladi (rasmiy ro'yxat)

`https://www.indexnow.org/searchengines.json` (2026-11-08): **bing, yandex, seznam, naver, yep, internetarchive,
amazonbot** — 7 ishtirokchi. Bittasiga yuborilgan URL 10 soniya ichida boshqalarga ulashiladi (ishtirokchi talabi);
`api.indexnow.org` — umumiy endpoint. **Google ishtirok etmaydi** (sitemap + lastmod bilan ishlaydi). Ishtirokchi bo'lish
sharti: bozorda sezilarli ulush yoki yuborish hajmiga katta hissa; `meta.json`, ochiq kalitlar, hamkorlar ro'yxatini
24 soatda tekshirish, loglarni ≥ 1 hafta saqlash (searchengines sahifasi, 2024-03). Yandex 2021-10'dan hammuallif;
Naver/Seznam/Yep (Ahrefs) 2023–2024'da qo'shilgan (Yep: Bing blog 2024-03-21). Amazon: 2025 iyun o'rtasidan (Bing blog
2025-05-19), Internet Archive: 2024-12-12 post.

CMS/CDN: WordPress, Shopify, Wix, Duda, Joomla, Drupal, Bitrix24, PrestaShop, MODX, Shopware, OpenCart, Typo3, Umbraco…;
Cloudflare (Crawler Hints) — bizda Cloudflare yo'q (siyosat), o'zimiz yuboramiz («Self» manbasi).

## 3. Streaming vs batch — Bing nimani «qabul qilinadigan» deb hisoblaydi

- WMT Recommendations qoidasi: **«IndexNow is in batch mode.» — Moderate**; bosh sahifa kartasi: «Avoid IndexNow Batch
  Mode to prevent excessive server load and potential indexing delays». Rasmiy tushuntirish (SER 2024-10-29 skrinshoti):
  batch — URL'lar guruh-guruh yuboriladi → server yuki va indeks kechikishi; streaming — **o'zgarish bo'lgan zahoti,
  yakka yoki kichik guruhlar**. Fabrice Canel (o'sha post): kunlik paket kerak emas — sitemap baribir kuniga kamida bir
  marta o'qiladi, to'g'ri `lastmod` ustuvorlik oladi; URL qo'shilganda/yangilanganda/o'chirilganda yuboring.
- **Son chegarasi e'lon qilinmagan** (Tekshirilmagan: qoida qaysi hajm/chastota'da yonadi). Bizning kuzatuv:
  - uzexam: kuniga bir marta ~220–550 URL (05:37) → 2026-08'da qoida yonib turdi; 2026-08-08'da paket 10 000 → 1 000
    qilingani yordam bermadi; **2026-10-25'dan har soat :37 faqat o'zgarganlar** (kuniga ~130, o'zgarish yo'q soatda
    POST yo'q) → 2026-11-06'da uzexam Recommendations'da IndexNow qoidasi **yo'q**. 10-25…10-28 kunlari 3.7K/5K/4.8K/2.2K
    (universitet-import) ham qoidani qaytarmadi.
  - edustats: har kuni 09:17 (05:17 Berlin) ~1.2K URL, butun katalog → 2026-11-06'da qoida **hali yonib turibdi**.
  - Xulosa: «qabul qilinadigan» ≈ o'zgarish bo'lganda soatlik kichik portsiyalar; bir kunlik bitta katta paket = batch.
- Rasmiy «getstarted»: faqat IndexNow'ni yoqqandan keyin o'zgargan URL'lar yuborilsin, eski arxiv emas.
- URL Submission help (2026): IndexNow «Strongly Recommended»; URL/Content Submission API «kelajakda deprecate bo'lishi
  mumkin»; Content Submission FAQ: minglab URL bir vaqtda o'zgarsa — **throttle** qiling, aks holda Bing throttle qiladi.

## 4. WMT IndexNow hisoboti (help `indexnow-0z209wby`)

- Yuqori qism: **URLs submitted in last 12 hours**, **Sources** (Self / WordPress / Cloudflare / Shopify / Joomla / …).
- **IndexNow Insights**: kunlik yuborish grafigi; «View complete report» → Submitted / Crawled / Indexed URL sonlari +
  solishtirma grafik; pastda toifalar: **Indexed**, **Need Attention**, **Informational**; muammo turlari: Content Quality,
  Canonical URL Exists, Redirect URLs, No-Index Tag, Robots Disallowed, Not Crawled, Deadlink — har biriga namuna URL'lar
  va tuzatish yo'li. Eksport CSV/Excel.
- **Submitted URLs list** — oxirgi **1 000** URL: vaqt (UTC), manba, «View» → crawl status, index status, first indexed
  time, **Late submission** (URL IndexNow'dan oldin boshqa manba, masalan sitemap orqali indekslangan). Hover → Inspect URL.
- **Important URLs Missed** — oxirgi 7 kunda indekslangan, lekin IndexNow orqali yuborilmagan muhim URL'lar — bizning
  bo'lim-ro'yxatimizdan nimadir tushib qolganini ko'rsatadi.

Bizning ko'rsatkichlar (2026-11-06): uzexam — jami 59.3K yuborilgan (2026-06-28'dan), Insights: Indexed 13.9K, Crawled
14K; oxirgi 12 soat 3 URL; edustats — 152.5K yuborilgan, oxirgi 12 soat 1.2K; jaysonkhan — IndexNow **ulanmagan**
(landing ko'rinadi; Recommendations: «Learn how IndexNow boosts site visibility» — High).

## 5. Bizning sxema (kod)

| | uzexam.uz | edustats.uz | jaysonkhan.com |
|---|---|---|---|
| Kalit | `INDEXNOW_KEY` (settings), `/<key>.txt` route (`apps/dashboard/views.py:indexnow_key`) | `web/config/settings.py`, `seo_views.py:indexnow_key` | yo'q |
| Buyruq | `apps/dashboard/management/commands/indexnow.py` | `web/apps/ops/management/commands/indexnow.py` | yo'q |
| Cron | `ops/crontab.engagement.txt`: `37 * * * *` (har soat), deploy.sh o'rnatadi | `web/ops/crontab.edustats.txt`: `17 5 * * *` (kunlik), qo'lda `install_cron.sh` | — |
| Nima yuboriladi | DEFAULT_SECTIONS: static, categories, subjects, guides, universities, miniapps, ielts, blog, certifications (questions/concepts EMAS — hajm); **faqat oxirgi muvaffaqiyatli yurishdan beri** yangi / lastmod yangilangan / sitemap'dan chiqqan (o'chirilgan → 404/410 qayta crawl); lastmod'siz bo'limlar `RECONCILE_DAYS=7` da bir marta to'liq; holat `CronRun.meta` | butun katalog har kuni (static, top-universities, universities, yonalishlar) | — |
| Paket | `BATCH = 1000`, `ENDPOINT = api.indexnow.org/indexnow`, 200/202 qabul, 429/5xx/tarmoq → Retry-After yoki 2 s/4 s bilan 3 urinish, 4xx qayta emas; hech bir paket qabul qilinmasa `CommandError` → `cron_run` FAILED + alert | `BATCH = 10000`, oddiy POST | — |
| Qo'shimcha | blog e'lonida sitemap keshi + darhol IndexNow (`445c2237`); universitet-import faqat o'zgarganini yozadi, :37 da ketadi | — | — |

Birinchi yurish gotchasi: 403 `SiteVerificationNotCompleted` — kalit-fayl asinxron tekshiriladi, keyingi yurish o'tadi.

## 6. Harakat rejasi

1. **edustats**: uzexam naqshini ko'chirish — soatlik cron + faqat o'zgarganlar (lastmod / holat `CronRun.meta`) +
   `BATCH` 1 000 + xatoda FAILED. Natija: «IndexNow is in batch mode» Moderate qoidasi yo'qolishi kerak (uzexam'da
   ~2 hafta ichida yo'qoldi).
2. **jaysonkhan**: kalit-fayl + 13 ta URL uchun o'zgarish-asosli yuborish (kontent kam — faqat blog/loyiha sahifasi
   o'zgarganda); shunda «Set up IndexNow» High qoidasi yopiladi.
3. Haftalik: «Important URLs Missed» ≠ 0 bo'lsa → o'sha bo'limni DEFAULT_SECTIONS'ga qo'shish; «Need Attention»
   toifalarini (Content Quality / Canonical / Deadlink) ko'rib chiqish.
4. O'chirilgan/yo'naltirilgan URL'larni ham yuborishda davom etish — rasmiy tavsiya (removal detection tezlashadi).
5. Google uchun bu kanal ishlamaydi — sitemap `lastmod` ISO 8601 (vaqt bilan), kontent o'zgargan sanasi (generatsiya
   emas); `changefreq`/`priority` Bing e'tiborsiz (2025-07-31 post).

## Tekshirilmagan
- Batch-mode qoidasining aniq trigger-chegarasi; qoida yo'qolish muddati (bizda ≈ 2 hafta kuzatildi).
- Kunlik sayt-limitlar (har tizim yashirin).

## Sources
- https://www.indexnow.org/documentation · https://www.indexnow.org/faq · https://www.indexnow.org/searchengines · https://www.indexnow.org/searchengines.json
- https://www.bing.com/indexnow · https://www.bing.com/indexnow/getstarted
- https://www.bing.com/webmasters/help/indexnow-0z209wby · https://www.bing.com/webmasters/help/url-submission-62f2860b
- https://blogs.bing.com/webmaster/2024/3/Optimize-your-Impact-with-IndexNow-Insights/ (2024-03-03)
- https://blogs.bing.com/webmaster/2024/9/IndexNow-When-and-How-Websites-Should-Notify-Search-Engines/ (2024-09-12)
- https://blogs.bing.com/webmaster/2024/12/Look-How-Far-We-ve-Come-IIndexNow-Expands-Adoption-Across-Industries/ (2024-12-12; >3.5 mlrd URL/kun)
- https://blogs.bing.com/webmaster/2025/5/IndexNow-Drives-Smarter-and-Faster-Content-Discovery/ · https://blogs.bing.com/webmaster/2025/5/IndexNow-Enables-Faster-and-More-Reliable-Updates-for-Shopping-and-Ads/ (2025-05-19)
- https://blogs.bing.com/webmaster/2025/7/Keeping-Content-Discoverable-with-Sitemaps-in-AI-Powered-Search/ (2025-07-31)
- Ikkilamchi: https://www.seroundtable.com/bing-indexnow-batch-mode-38293.html (2024-10-29)

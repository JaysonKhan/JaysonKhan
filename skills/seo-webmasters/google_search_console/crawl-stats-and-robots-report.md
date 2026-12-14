# Crawl stats («Статистика сканирования») va robots.txt hisoboti — «Googlebot bizni ko'ryaptimi?» savolining javob joyi

> Holat: 2026-11-08. Manba: Search Console Help (Crawl stats, robots.txt report), Search Central (Googlebot tasdiqlash,
> crawler IP-fayllari); jonli tekshiruv — edustats.uz mulki (RU interfeys). Konspekt; manba raqamlari [n] pastda.
> Nega alohida fayl: anti-scraping 403/ban (uzexam inv. 143), tungi 5xx-burstlar (unattended-upgrades) va **infra/deploy
> o'zgarishidan keyingi** har qanday o'zgarish avval shu ikki hisobotda ko'rinadi. Haftalik ro'yxatga kiritildi (weekly §1 №16–17).

## 1. Qayerda va kim uchun [1][2]

- Ikkalasi **Settings** (RU «Настройки → Сканирование») ichida: «robots.txt — ОТКРЫТЬ ОТЧЕТ», «Статистика сканирования — ОТКРЫТЬ ОТЧЕТ».
- Faqat **ildiz-darajali mulk**: Domain property (`sc-domain:`) yoki yo'lsiz URL-prefix (`https://edustats.uz/`). Papka-mulkda yo'q.
- Crawl stats ma'lumoti — faqat Google crawler'lari (Bing/Yandex/AI-botlar — server-log).

## 2. Crawl stats — bo'limlar va nimaga qarash [1]

| Bo'lim (EN / RU) | Nima | Normal | Qizil chiziq |
|---|---|---|---|
| Total crawl requests / «Всего запросов на сканирование» | hamma urinish (muvaffaqiyatsiz va robots.txt yo'qligidan qilinmaganlar ham) | barqaror, kontent o'sishi bilan sekin o'sadi | kunlik soni ×2 yoki ÷2 sababsiz |
| Total download size / «Общий размер скачивания» | yuklangan bayt (kesh — bir marta) | — | keskin o'sish = yangi katta resurslar |
| **Average response time** / «Среднее время ответа (мс)» | hamma resurslar bo'yicha o'rtacha | bizda: edustats **460 ms** (11-08 baza) | **×2** oldingi 4 haftaga nisbatan; CDN'dan keyin kamayishi kutiladi — kamaymasa CDN origin'ga tegmayapti |
| **Host status** / «Статус хоста» — 3 toifa | (a) **robots.txt fetching** — yaroqli fayl / bo'sh / 404 bo'lmasa Google crawl'ni sekinlatadi yoki to'xtatadi; (b) **DNS resolution**; (c) **Server connectivity** | yashil = 90 kunda muammo yo'q («За последние 90 дней проблем с хостом не возникало») | o'rta = 90 kun ichida, >1 hafta oldin; **qizil = oxirgi haftada** jiddiy muammo (grafikda qizil chegara-chiziq, masalan DNS xatolari > 5 %/kun) |
| By response / «По ответу» | 200 (OK), 301/302, 404, 403/401/407, 4XX boshqa, **5xx**, 429, «Страница недоступна», robots.txt not available… | 200 + «Good» ko'pchilik; bizda 11-08: 200 **94 %**, 301 4 %, 404 2 % | **5xx > 1 %**; **403 Googlebot'ga > 0** (anti-scraping soxta-bot deb ban qilgan); 429 ulushi; «robots.txt not available» paydo bo'lishi |
| By purpose / «По цели» | Refresh («Обновление») vs Discovery («Как обнаружено») | edustats 86 / 14 | Discovery → 0 uzoq vaqt = yangi URL topilmayapti (sitemap/IndexNow) |
| By file type / «По типу файла» | HTML, Image, JS, CSS, boshqa (ulush — so'rov bo'yicha, bayt emas) | HTML 85 % | JS/rasm ulushi sakrashi = render/resurs muammosi |
| By Googlebot type / «По типу робота Googlebot» | Smartphone («Смартфоны»), Desktop («ПК»), Image, Page resource load («Загрузка объектов страницы»), Other agent | Smartphone ustun (87 %) | Desktop sakrashi; «Agent другого типа» ↑ |

Rasmiy talqin qoidalari [1]: 5xx — «availability warnings», tuzatish kerak; **429 robots.txt uchun 5xx kabi** (crawl to'xtashi
mumkin); 503/429 faqat haqiqiy sig'im chegarasida qaytarilsin — uzoq davom etsa Google kamroq crawl qiladi; robots.txt'ga 403 =
«fayl yo'q» (muvaffaqiyatli) — lekin oddiy sahifalarga 403 bizning anti-scraping'dan bo'lsa, u Googlebot'ni bloklagan bo'ladi.

## 3. robots.txt hisoboti [2]

- Domain property'da **top-20 host** (http+https → 40 qatorgacha), URL-prefix — bitta origin. Subdomen ko'rinmasa — o'sha
  subdomen uchun Domain property oching.
- Ustunlar: fayl yo'li; **Fetch status** — Fetched / Not fetched – Not found (404) (30 kundan keyin ro'yxatdan tushadi, fon-tekshiruv
  davom etadi) / Not fetched – Any other reason; Checked on (mahalliy vaqt); Size; **Issues** (errors qoidani ishlamaydigan
  qiladi, warnings — yo'q).
- **Versions** = oxirgi 30 kundagi fetch'lar; yozuv faqat fayl yoki natija o'zgarganda qo'shiladi → kutilmagan yangi versiya =
  kimdir robots'ni o'zgartirgan (deploy, CDN qoidasi).
- «Request a recrawl» — fetch-xatosi tuzatilgach yoki muhim URL'lar ochilgach; odatda kerak emas (Google tez-tez o'qiydi).

## 4. Googlebot'ni tasdiqlash (anti-scraping bilan to'qnashmaslik) [3]

- rDNS (`googlebot.com` / `google.com` / `googleusercontent.com`) + forward lookup, yoki IP-ro'yxatlar (CIDR, JSON):
  `https://developers.google.com/static/crawling/ipranges/common-crawlers.json` (Googlebot),
  `…/special-crawlers.json` (AdsBot va h.k.), `…/user-triggered-fetchers.json`, `…/user-triggered-fetchers-google.json`,
  `…/user-triggered-agents.json` (Google-Agent). `googlebot.json` nomli fayl **yo'q** (eski hujjatlar shunday deydi).
- uzexam inv. 143 shu ro'yxatlar bilan ishlaydi (`sync_crawler_ranges`); `user-triggered-agents.json` kodda yo'q
  (`../ai_search_geo/our-sites-audit-weekly.md` §2 №6). Bizda CDN yo'q (2026-11-08) — nginx haqiqiy IP'ni ko'radi; kelajakda proksi/CDN qo'yilsa real IP sarlavhadan olinmasa hamma bot «SPOOFED» bo'ladi.

## 5. Tekshiruv protokoli («sayt tushib qoldimi?»)

1. Crawl stats → Host status: qizil/o'rta bo'lsa qaysi toifa (robots / DNS / server) va sana.
2. By response → 5xx va 403/429 ulushi + sana; bizning «false alarm» ro'yxati: 22:30–22:50 CEST unattended-upgrades restart'lari
   (1–2 daqiqa, oyiga 1–3 marta) — 5xx ulushi < 0,1 % bo'lib qoladi; undan katta bo'lsa haqiqiy.
3. Average response time trendi (90 kun) → deploy/infra sanasi bilan solishtiring (annotatsiya — performance-report.md §7).
4. robots.txt hisoboti → Fetched, issues 0, Versions'da kutilmagan o'zgarish yo'q.
5. 403 Googlebot'ga > 0 bo'lsa: uzexam `uzexam_safe` log + `unban_ip`; Googlebot IP-ro'yxati yangilanganmi (`sync_crawler_ranges`).
6. Faqat shundan keyin Page indexing / Performance'ga o'ting (data-freshness-and-anomalies.md §4).

## 6. Infra o'zgarishidan keyingi 4 hafta — kuzatish nuqtalari

- Bizda CDN yo'q (2026-11-08). Server/nginx/anti-scraping qoidasi o'zgarganda: By response'da yangi 403/429 (Googlebot ushlangan),
  «robots.txt not available», 5xx; Average response time trendi.
- robots.txt Versions'da kutilmagan o'zgarish.

### 6a. CDN'ga o'tish — Google blogi (2026-11-11) [5]
- Edge tez javob bergani uchun Google crawl capacity limit'ni (hostload) **oshiradi**, lekin sovuq keshda har yangi URL — cache miss → origin'ga;
  shuning uchun CDN'dan keyin origin'da crawler-so'rovlar **sakrashi kutiladi**, bu hujum emas.
- Blanket bot-protection / CAPTCHA'ni verified-bot istisnosiz yoqmang — Googlebot challenge'dan o'tolmaydi, sahifalar qidiruvdan tusha boshlaydi.
  Verified bots toggle (Google IP-diapazonlari) yoki robots.txt bilan nishonli bloklash.
- Kesh oldindan isitish (top-trafik va eng ko'p kraul qilinadigan URL'lar); origin og'ir bo'lsa vaqtincha 429/503 (bir necha soat, ko'pi 1–2 kun).
- Bizga: CDN qo'yilsa (2026-11-16 holatida yo'q) — §6 dagi 4-haftalik kuzatuv + bu uch qoida; anti-scraping 403 Googlebot'ga tegmasligini tekshirish.

## 7. Bizning baza (2026-11-08, jonli)

| Mulk | Crawl requests / 90 kun | Download | Avg response | Host status | 200 / 301 / 404 | Purpose refresh/discovery | HTML | Smartphone |
|---|---|---|---|---|---|---|---|---|
| https://edustats.uz/ | 163 ming | 4,58 GB | **460 ms** | yashil | 94 / 4 / 2 % | 86 / 14 % | 85 % | 87 % |
| uzexam.uz, jaysonkhan.com | — (keyingi dushanba yozib olinadi; `sc-domain:uzexam.uz` bu akkauntda tasdiqlanmagan — URL-prefix mulkni oching) | | | | | | | |

## Tekshirilmagan
- Crawl stats umumiy saqlash muddati (sahifada faqat Host status va subdomen ro'yxati uchun 90 kun aytilgan).
- 403 oddiy sahifalar uchun Google qanday tasniflaydi («Other client error» deb taxmin) — sahifa to'g'ridan-to'g'ri aytmaydi.

## Sources
1. https://support.google.com/webmasters/answer/9679690 — Crawl Stats report
2. https://support.google.com/webmasters/answer/6062598 — robots.txt report
3. https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot — rDNS + IP-ro'yxat fayllari
4. Jonli: `https://search.google.com/search-console/settings/crawl-stats?resource_id=https%3A%2F%2Fedustats.uz%2F` (2026-11-08, RU)
5. https://developers.google.com/search/blog/2026/11/crawling-cdn — «Moving to a CDN without overwhelming your origin (or blocking Googlebot)», 2026-11-11 (o'qildi 2026-11-16)

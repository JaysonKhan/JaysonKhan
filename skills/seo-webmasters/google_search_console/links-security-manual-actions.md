# Links, Security issues, Manual actions — va 2026 dagi jazo-siyosati o'zgarishlari

> Holat: 2026-11-08. Manba: Search Console Help + Search Central blog/docs (EN). Konspekt; manba raqamlari [n] pastda.

## 1. Links report («Ссылки») [1]
- **External**: Top linked pages (kanonik bo'yicha), Top linking sites (root domen bo'yicha — subdomen/protokol/katalog
  birlashadi), Top linking text (anchor). **Internal**: eng ko'p ichki havola olgan sahifalar.
- **Namuna**, to'liq ro'yxat emas; indekslanmagan/dedup sahifalar tushib qolishi, o'chirilgan havolalar qolishi mumkin;
  **nofollow belgisi ko'rsatilmaydi**; yangilanish jadvali aytilmagan.
- Ekran/jadval eksporti 1 000 qator; «Export external links» 100 000 gacha («Latest links» + «More sample links»).
- Disavow — faqat oxirgi chora (spam domen, olib tashlash so'rovi ishlamasa).
- Biz uchun: oyda bir «Top linking sites»da noma'lum/spam domenlar; uzexam↔edustats↔jaysonkhan o'zaro havolalar Internal
  emas, External'da ko'rinadi (alohida mulklar).

## 2. Security issues («Проблемы безопасности») [2]
- Turlar: Hacked content (code/content/URL injection), Malware & unwanted software, Deceptive pages (social engineering),
  Harmful downloads, Uncommon downloads (ogohlantirish darajasi, avtomatik ketadi), unclear mobile billing.
- Hisobot = haqiqat manbai (Safe Browsing ogohlantirishi kontekstga bog'liq, qayta ishlab chiqarish qiyin).
- Review: hamma sahifada tuzat → test → **Request Review** (nima, qanday, natija) → kunlar/haftalar; kutayotganda qayta
  yubormang (takroriy buzuvchi belgisi). Noto'g'ri bayroq — Safe Browsing xato-formasi.

## 3. Manual actions («Меры, принятые вручную») [3]
- Inson tekshiruvchi spam-siyosat buzilishini topgan; natija — pastga tushish yoki chiqarib tashlash, foydalanuvchiga
  ko'rinmaydi. Yashil belgi = harakat yo'q.
- Turlar: Back button hijacking; Site abused with third-party spam; User-generated spam; Spammy free host; Structured data
  issue (job/review/product/event/recipe/ClaimReview…); Unnatural links to/from; Thin content; Cloaking / sneaky redirects;
  Major spam problems (scaled content abuse, cloaking misollari); Cloaked images; Hidden text / keyword stuffing; AMP mismatch;
  Sneaky mobile redirects; **Site reputation policy** (EEA'ga ta'sir qilmaydi); News & Discover siyosatlari.
- Reconsideration: hamma sahifani tuzating (qisman tuzatish = qisman qaytish yo'q), Google kira olishini tekshiring (login/
  paywall/robots/noindex yo'q), **Request Review**, qaror kelguncha kuting; havola-ishlari uzoqroq.

## 4. 2026 siyosat-o'zgarishlari (jazoga ta'sir qiladi)

| Sana | O'zgarish | Bizga ta'siri | Manba |
|---|---|---|---|
| 2026-04-13 (kuchga 2026-06-15) | **Back button hijacking** — «malicious practices» spam-siyosatiga aniq kiritildi; manual action + avtomatik demotion; tekshiring: skriptlar, kutubxonalar, reklama platformalari tarixni manipulyatsiya qilmaydimi | Telegram Mini App/`history.pushState` ishlatadigan UzExam oqimlari — faqat legitim navigatsiya; reklama SDK'lari | [4] |
| 2026-04-14 / 04-23 | Google **spam report**lar asosida manual action olishi mumkin (hujjat aniqlashtirildi) | Raqobatchi shikoyati = tekshiruv; UGC toza bo'lsin | [5] |
| 2026-05-15 | Spam-siyosatlar **gen-AI javoblariga ham** tegishli deb aniqlandi | AI Overviews/AI Mode uchun manipulyatsiya ham spam | [5] |
| 2026-08-28 (kuchga 08-30) | **Site reputation policy**: EEA foydalanuvchilari uchun manual action ta'siri qo'llanmaydi, bo'lim alohida reytinglanishi mumkin; boshqa hududlarda avvalgidek; Yevropa Komissiyasi bilan kelishuv; xabarnoma GSC'da qoladi, reconsideration + CEDR mediatsiya | O'zbekiston EEA emas — bizga to'liq qo'llanadi; uchinchi tomon kontenti (hamkor maqolalari) host reputatsiyasidan foydalanish uchun bo'lmasin | [6] |
| 2026-10-26 | UGC spam-oldini olish qo'llanmasi: havola-ulashilgan kontentni indekslashdan to'sish, GSC'da suiiste'molni kuzatish | **EduStats sharhlar, UzExam foydalanuvchi savollari** — spam-akkauntlar, havola-spam; noindex/moderatsiya | [5] |

## 5. Spam-siyosatlar ichida bizga eng yaqinlari [7]
- **Scaled content abuse** — ko'p sahifa, kam foyda; gen-AI bilan ommaviy ishlab chiqarish, scraping, spinning kiradi.
  UzExam AI-regen (9,5k savol) → har savol insonga foyda beradigan, tekshirilgan bo'lishi; «faqat hajm uchun» sahifalar yo'q.
- **User-generated spam** — forum/sharh/profil orqali; **Scraped content** — manba ko'rsatilsa ham; **Doorway** — bir xil
  so'rovlar uchun ko'p o'xshash sahifa (katalog sahifalari farqli bo'lsin); **Keyword stuffing** — shahar/fan ro'yxatlari.
- **Machine-generated traffic** — Google'ga avtomatik so'rov (rank-check scraping) taqiq; o'z skriptlarimiz Google SERP'ni
  parse qilmasin (keyword tadqiqoti uchun autocomplete fallback — alohida qaror).

## 6. Haftalik
Security issues = 0; Manual actions = yashil; Links → yangi spam domen yo'q (oylik). Xabar kelsa — email + GSC, review
oldidan hamma sahifada tuzatish.

## Sources
1. https://support.google.com/webmasters/answer/9049606 — Links report
2. https://support.google.com/webmasters/answer/9044101 — Security Issues report
3. https://support.google.com/webmasters/answer/9044175 — Manual Actions report
4. https://developers.google.com/search/blog/2026/04/back-button-hijacking
5. https://developers.google.com/search/updates — Latest documentation updates
6. https://developers.google.com/search/blog/2026/08/update-site-reputation-policy
7. https://developers.google.com/search/docs/essentials/spam-policies

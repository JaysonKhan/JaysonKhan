# URL Submission (kvota), Content Submission va Bing Webmaster API

> Holat: 2026-11-08. Manbalar: WMT help `url-submission-62f2860b` va `soap-pox-api-deprecation-s0appox01`
> (2026-11-06), learn.microsoft.com/bingwebmaster (index, getting-access, oauth2, api-protocols, getting-started,
> IWebmasterApi), Bing blog 2019-06 (2025-11 yangilanish izohi bilan).

## 1. URL yuborish usullari — rasmiy ustuvorlik

| Usul | Limit | Kimga | Holat (2026) |
|---|---|---|---|
| **IndexNow** | so'rovda ≤ 10 000 URL; kunlik limit ochiq emas | hamma | **Strongly Recommended**; ko'p qidiruv tizimiga birdan |
| Manual URL Submission (WMT → Submit URLs) | **10 000 URL / domen / kun**, kvota 00:00 UTC'da tiklanadi, domen darajasida (subdomenlar alohida emas); oxirgi 1 000 tarixda | qo'lda, bitta-bitta | qo'llab-quvvatlanadi; «takroriy qo'lda yuborish indekslashni tezlashtirmaydi» |
| URL Submission API (`SubmitUrl`, `SubmitUrlBatch`) | 10 000 / domen / kun; **paketda ≤ 500 URL**; SLA 99.9 % | maxsus CMS, granulyar nazorat, faqat Bing | «may be deprecated in the future»; 404 URL yuborish mumkin |
| Content Submission API (`SubmitContent`) | sahifa kontenti base64 `httpMessage`da, ≤ 10 MB (gzip bor); kvota hajmga bog'liq | real-vaqt nashr quvurlari | faqat Bing; **robots.txt'da yopiq kontentni ham qabul qiladi va indekslashi mumkin** (robots'ni hurmat qilmaydi!), NOINDEX hurmat qilinadi |

Kvota oshirish — WMT support orqali so'rov. 2019-06 blog (2025-11 izoh): Adaptive URL Submission API «advanced
use cases uchun qoladi», IndexNow — asosiy. Help-sahifa: minglab-millionlab URL bir vaqtda o'zgarsa — yuborishni
throttle qiling.

Bizga: URL Submission API ishlatmaymiz (IndexNow yetarli); «Request indexing» tugmasi (URL Inspection / Site Explorer)
shu kunlik kvotadan yeydi — yangi qo'llanma uchun qo'lda bosish mumkin, lekin IndexNow baribir yuboradi.

## 2. Bing Webmaster API — kirish

- **OAuth 2.0 (tavsiya)**: Settings → API Access → OAuth Client (nom + redirect URI) → `client_id`/`client_secret`.
  Authorize: `GET https://www.bing.com/webmasters/oauth/authorize?response_type=code&client_id=…&redirect_uri=…&scope=webmaster.manage`;
  kod **5 daqiqa** yashaydi; token: `POST https://www.bing.com/webmasters/oauth/token` (`grant_type=authorization_code`),
  javob `access_token` (`expires_in` 3599 s), `refresh_token` (bekor qilinguncha), `token_type: Bearer`; yangilash
  `grant_type=refresh_token`. Scope'lar: `webmaster.read`, `webmaster.manage`. Chaqiruv: `Authorization: Bearer …`,
  masalan `POST https://www.bing.com/webmaster/api.svc/json/SubmitUrl` tanasi `{"siteUrl":"…","url":"…"}`.
- **API key**: Settings → API Access → Generate API Key; **bir foydalanuvchiga bitta kalit**, barcha tasdiqlangan
  saytlariga ishlaydi; sizib chiqsa — Delete + Generate (eski kalitga bog'langan skriptlar to'xtaydi).
- **Protokol va URL:** JSON/HTTP `https://ssl.bing.com/webmaster/api.svc/json/METHOD?apikey=KEY&param=…` (GET) yoki
  POST JSON tanasi; javob `{"d": …}` o'ramida; xato HTTP 400 `{"ErrorCode":3,"Message":"InvalidApiKey"}`.
- **SOAP va POX 2026-08-31'da o'chirildi** (help: «requests to these endpoints will no longer be served»; Learn
  bannerida hamon «will be retired» — Tekshirilmagan: amalda o'chganmi). Migratsiya: `/pox/`→`/json/`, Content-Type
  `application/json`, sanalar `\/Date(ticks)\/` formatida, enum — butun son, massivlar oddiy JSON, WSDL yo'q;
  kalit, kvota, metodlar o'zgarmaydi.

## 3. Metodlar (IWebmasterApi, docs 2023-11-14) — soha bo'yicha

- **Trafik:** `GetRankAndTrafficStats(siteUrl)` (kunlik impressions/clicks), `GetQueryStats`, `GetQueryPageStats`,
  `GetQueryPageDetailStats`, `GetQueryTrafficStats`, `GetPageStats`, `GetPageQueryStats`.
- **Crawl:** `GetCrawlStats`, `GetCrawlIssues`, `GetCrawlSettings` / `SaveCrawlSettings` (crawl control).
- **Indeks:** `GetUrlInfo`, `GetChildrenUrlInfo`, `GetUrlTrafficInfo`, `GetChildrenUrlTrafficInfo`, `FetchUrl`,
  `GetFetchedUrls`, `GetFetchedUrlDetails`.
- **Yuborish:** `SubmitUrl`, `SubmitUrlBatch`, `GetUrlSubmissionQuota`, `SubmitContent`, `GetContentSubmissionQuota`,
  `SubmitFeed` (sitemap), `GetFeeds`, `GetFeedDetails`, `RemoveFeed`.
- **Havolalar:** `GetLinkCounts`, `GetUrlLinks`, `GetConnectedPages`, `AddConnectedPage`.
- **Kalit so'zlar:** `GetKeyword`, `GetKeywordStats`, `GetRelatedKeywords`.
- **Sayt/rol:** `GetUserSites`, `AddSite`, `VerifySite`, `RemoveSite`, `GetSiteRoles`, `AddSiteRoles`,
  `RemoveSiteRole`, `GetSiteMoves`, `SubmitSiteMove`, country/region settings.
- **Bloklash/normalizatsiya:** `GetBlockedUrls`, `AddBlockedUrl`, `RemoveBlockedUrl`, page-preview block'lar,
  `GetQueryParameters` / `AddQueryParameter` / `RemoveQueryParameter` / `EnableDisableQueryParameter`;
  deep-link metodlari **Obsolete**.
- **Yo'q:** AI Performance, IndexNow Insights, Recommendations, Site Scan uchun API metodi **yo'q** (ro'yxatda
  ko'rinmaydi; eksport faqat UI'dan CSV).

## 4. Bizga tegishli xulosalar

1. Haftalik avtomat-hisobot kerak bo'lsa: API key (bir marta) + `GetRankAndTrafficStats` / `GetQueryStats` /
   `GetCrawlStats` — JSON protokoli; bu GSC-eksportga o'xshash «Bing qatori» beradi. Hozircha bunday skript yo'q.
2. `SubmitUrlBatch` (500) emas, IndexNow (1 000-lik paket, o'zgarish bo'lganda) — biz allaqachon to'g'ri kanaldamiz.
3. Content Submission API'ni ishlatmaymiz: robots'ni chetlab o'tadigan xulqi bor, foydasi yo'q.
4. WMT'da **http va https bitta mulk** sifatida ko'rinadi (Krishna Madhavan, 2026-05-12, SER): «we don't distinguish
   between http and https»; https kutiladi, bo'lmasa http'ga tushadi — GSC'dan import qilganda ham birlashadi.
   Bizda http→https 301 bor; muammo yo'q.

## Tekshirilmagan
- SOAP/POX endpointlari 2026-08-31'dan keyin amalda javob bermayaptimi (biz ishlatmaymiz, tekshirilmadi).
- URL Submission API kvotasi «siteUrl» uchun qanday hisoblanadi (ba'zi saytlarda pastroq — «multiple parameters»).

## Sources
- https://www.bing.com/webmasters/help/url-submission-62f2860b
- https://www.bing.com/webmasters/help/soap-pox-api-deprecation-s0appox01 (`…-retirement-…` shunga yo'naltiradi)
- https://learn.microsoft.com/en-us/bingwebmaster/ · https://learn.microsoft.com/en-us/bingwebmaster/getting-access · https://learn.microsoft.com/en-us/bingwebmaster/oauth2 · https://learn.microsoft.com/en-us/bingwebmaster/api-protocols · https://learn.microsoft.com/en-us/bingwebmaster/getting-started
- https://learn.microsoft.com/en-us/dotnet/api/microsoft.bing.webmaster.api.interfaces.iwebmasterapi?view=bing-webmaster-dotnet
- https://blogs.bing.com/webmaster/june-2019/bingbot-Series-Introducing-Batch-mode-for-Adaptive-URL-submission-API (2025-11 izohi)
- Ikkilamchi: https://www.seroundtable.com/bing-webmaster-tools-http-and-https-41299.html (2026-05-12)

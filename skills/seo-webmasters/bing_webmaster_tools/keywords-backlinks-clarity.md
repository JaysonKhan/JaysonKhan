# Keyword Research, Backlinks + Similar sites, Microsoft Clarity, Copilot in WMT

> Holat: 2026-11-08. Manbalar: WMT help `keyword-research-628070b6`, `backlinks-c3a334e8`, `microsoft-clarity-55a30306`
> (2026-11-06); Bing blog 2020-12-14, 2025-03-18 (Copilot in WMT), 2025-06-17; Clarity hujjatlari (ai-channel-group,
> ai-visibility/*, faq).

## 1. Keyword Research

- Kirish: root keyword → **Related keywords** (relevantlik bo'yicha), **Question keywords** (foydalanuvchi savollari),
  **Newly discovered** (oxirgi 30 kunda root'ga relevant bo'lgan — «yangi so'rov» degani emas). Har biri uchun qidiruv
  hajmi + trend; **Global breakdown** (mamlakatlar bo'yicha hajm).
- Filtrlar: mamlakat, til, qurilma; davr — oxirgi **6 oy** ichida istalgan oraliq, sukut **3 oy**. Sahifa ochilganda
  saytlarga trafik olib kelayotgan kalit so'zlar ro'yxati ko'rsatiladi (bosish → qidiruv).
- **URLs and topics**: root uchun top-10 URL + Bing aniqlagan mavzular — mavzuni yangi root sifatida ishlatish.
- Bing tavsiyasi: trend ortidan emas, o'z ekspertiza sohangizda yozing.
- Bizga: filtr Uzbekistan + uz/ru; mavsumiy root'lar («dtm», «milliy sertifikat», «multilevel», «ielts reading»,
  «universitet kirish ballari», «kontrakt narxlari») — Question keywords → qo'llanma FAQ-bloklari (guidelines §11/§18).
  Hajmlar Bing auditoriyasi (UZ'da kichik) — nisbiy taqqoslash uchun, mutlaq raqam uchun emas.

## 2. Backlinks va «Similar sites»

- Bing **reprezentativ** to'plamni ko'rsatadi, to'liq profil emas. Uch ko'rinish: **Domains** (1 500 domen; har
  domen ichida 10 000 backlink; manba URL → maqsad URL → anchor), **Anchor texts** (1 500; har biri uchun 10 000
  sahifa), **Pages** (100 000 URL). CSV «Download all».
- **Backlinks to any site**: o'z saytingizni **2 tagacha boshqa sayt** bilan solishtirish; vosita o'zi **o'xshash
  saytlarni taklif qiladi** («Similar sites» kartasi bosh sahifada); tanlov sessiyalar aro saqlanadi, vaqtincha
  o'chirish mumkin. Natija: referring domains / anchors yig'indisi, top-10 domen va anchor; filtrlar: hammasi · **faqat
  umumiy domenlar** · **bizga havola bermaydigan domenlar** (= havola-imkoniyatlar); top-500 bo'yicha hisob; tafsilot
  100 sahifa.
- Hammamizda Recommendations «lacks inbound links from high-quality domains» (Moderate) — bu texnik emas, strategik:
  o'xshash saytlar (masalan test/ta'lim portallari) → «domains not linking to my site» ro'yxati → tabiiy
  qamrov (PR, hamkor universitetlar, o'quv markazlari). Havola sotib olish/almashish — guidelines «Link Schemes»
  bandiga kiradi, qilmaymiz.

## 3. Microsoft Clarity — WMT integratsiyasi va AI-kuzatuv

- WMT ichida (chap menyu «Microsoft Clarity»): tasdiqlangan sayt → Clarity'da loyiha → Terms → `<head>`ga skript →
  heatmap/sessiya yozuvlari; loyiha o'chirilsa WMT'dan ham ketadi; har foydalanuvchi alohida qo'shadi (help). 2020-12-14
  e'lon; keyinchalik «chuqurroq integratsiya» va'dasi — bugungi holatda **ikki tomonlama ma'lumot almashinuvi yo'q**
  (WMT'da Clarity metrikalari ko'rinmaydi; Clarity'da Bing search performance yo'q), lekin Clarity AI Visibility'da
  **domen tasdiqlash BWT orqali** bo'ladi.
- Clarity'dagi AI'ga oid imkoniyatlar (rasmiy hujjatlar): AIPlatform/PaidAIPlatform kanallari (2025-08-29); AI
  Visibility → **Citations** (GA 2026-05-13 — ikkilamchi; doc 2026-09-12: page citations, share of authority
  (branded/non-branded), AI referral traffic %, query topics, grounding queries, cited pages); **Bot Activity**
  (CDN/edge integratsiyasi shart — ro'yxat: Cloudflare/Fastly/CloudFront/Azure Front Door; bizda CDN yo'q → mavjud emas); **Topic Insights** (prompt-simulyatsiya; 10–15 prompt/mavzu, 10 hisobot/hafta, 1/mavzu/hafta,
  raqobatchilar; FAQ 2026-10-16); Copilot in Clarity (chat, sessiya/heatmap insight'lari).
- Bizda Clarity o'rnatilganligi — **Tekshirilmagan** (xotira: Yandex Metrika har saytda; Clarity yozuvi yo'q). Tavsiya:
  uzexam + edustats'ga o'rnatish — bepul, AIPlatform kanali (ChatGPT/Claude/Copilot/Gemini/Perplexity standalone
  referer'lari) va Citations (BWT-tasdiq) — AI-trafik va iqtibosni bitta joyda ko'rish. Maxfiylik: Clarity cookie'lari
  — siyosat sahifasi va 13 yoshgacha auditoriya (uzexam) masalasini hisobga olish (xotira `reference_analytics_counters`).

## 4. Copilot in Bing Webmaster Tools

- 2024-10-16 yopiq preview → **2025-03-18 hammaga** (Madhavan, Nigam): WMT ichida chat — sayt-maxsus savol-javob,
  hisobot tushuntirish, muammo topish; **faqat ingliz tilida** (boshqa tillar «rejada», sanasiz). Fikr — WMT support.
- Foydasi: «why did impressions drop», «which pages have title too long» kabi tabiiy savollar; lekin javoblari sample
  ma'lumotga asoslanadi — raqamlarni hisobotdan tasdiqlash.

## 5. Boshqa kartalar (bosh sahifa, 2026-11-06)

«Monetize your site with Microsoft» (pilot, veb-monetizatsiya), «Dynamic search ads» (Microsoft Advertising),
«Are you a news site? Reach millions with Bing PubHub» (karta hamon ko'rsatiladi, lekin PubHub **retired** — qarang
`web-iq-and-ecosystem.md`).

## Tekshirilmagan
- Keyword Research hajmlari qaysi davr/bozorga normallashtirilgan (hujjatda yo'q).
- Clarity Citations ma'lumoti BWT AI Performance bilan bir xil manbadanmi (ikkalasi Microsoft grounding loglari, lekin
  Share of authority formulasi boshqacha — rasmiy taqqoslash yo'q).

## Sources
- https://www.bing.com/webmasters/help/keyword-research-628070b6 · https://www.bing.com/webmasters/help/backlinks-c3a334e8 · https://www.bing.com/webmasters/help/microsoft-clarity-55a30306
- https://blogs.bing.com/webmaster/december-2020/Microsoft-Clarity-Bing-Webmaster-Tools · https://blogs.bing.com/webmaster/2025/3/Copilot-in-Bing-Webmaster-Tools-is-Now-Available-to-All-Users/ · https://blogs.bing.com/webmaster/2025/6/Start-Using-Bing-Webmaster-Tools-to-Improve-Your-Site-Visibility/
- https://learn.microsoft.com/en-us/clarity/insights/ai-channel-group · https://learn.microsoft.com/en-us/clarity/ai-visibility/ai-citations-overview · https://learn.microsoft.com/en-us/clarity/ai-visibility/citations-dashboard · https://learn.microsoft.com/en-us/clarity/ai-visibility/bot-activity-overview · https://learn.microsoft.com/en-us/clarity/faq
- https://clarity.microsoft.com/blog/ai-channel-groups/ (2025-08-29) · Ikkilamchi: https://ppc.land/microsoft-clarity-citations-goes-ga-now-track-how-ai-answers-cite-your-site/ (2026-05-14)

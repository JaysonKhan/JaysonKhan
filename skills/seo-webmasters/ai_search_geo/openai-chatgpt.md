# OpenAI / ChatGPT: crawler'lar, qidiruvga kirish va `utm_source=chatgpt.com` masalasi

> Holat: **2026-11-08**. Manbalar: https://developers.openai.com/api/docs/bots (eski `platform.openai.com/docs/bots` shu yerga 301),
> OpenAI Help Center «Searching the web with ChatGPT» (https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt, ~2026-10-20 yangilangan;
> Chrome orqali o'qildi — oddiy fetch 403/JS-challenge). O'z so'zimiz bilan.

## 1. To'rt agent — vazifasi va robots.txt

| Token | Vazifa | robots.txt | IP ro'yxati | UA (versiya o'zgaradi) |
|---|---|---|---|---|
| **OAI-SearchBot** | ChatGPT **qidiruv**ida saytni topish/ko'rsatish; **qidiruvga kirishni aynan shu agent hal qiladi** | Rioya qiladi; yopilsa javoblarda chiqmaydi, lekin navigatsion havola sifatida chiqishi mumkin | https://openai.com/searchbot.json | `…Chrome/131…; compatible; OAI-SearchBot/1.4; +https://openai.com/searchbot` (robots.txt'ni olganda `robots.txt` belgisi qo'shiladi) |
| **GPTBot** | Asos-modellarni **o'qitish** uchun crawl | Disallow = «o'qitishga ishlatma» signali | https://openai.com/gptbot.json | `Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; GPTBot/1.4; +https://openai.com/gptbot` |
| **ChatGPT-User** | Foydalanuvchi so'rovi bo'yicha sahifani ochish (ChatGPT, Custom GPT, GPT Actions) | **Qo'llanmasligi mumkin** (foydalanuvchi boshlagan); avtomatik crawl emas; qidiruvga kirishni aniqlamaydi | https://openai.com/chatgpt-user.json | `…; compatible; ChatGPT-User/1.0; +https://openai.com/bot` |
| OAI-AdsBot | ChatGPT reklama-landinglarini tekshirish (faqat reklama sifatida yuborilgan sahifalar; o'qitishga emas) | Aytilmagan | https://openai.com/adsbot.json | `…; compatible; OAI-AdsBot/1.0; +https://openai.com/adsbot` |

Muhim qoidalar (bots sahifasi): robots.txt o'zgarishi qidiruv-tizimlarda ~**24 soat**da aks etadi; sayt OAI-SearchBot va GPTBot'ga birga ruxsat bersa,
OpenAI **bitta crawl natijasini ikkala maqsadda** ishlatishi mumkin. Help-maqola: qidiruvga kirish uchun OAI-SearchBot'ga ruxsat + xost/CDN
OpenAI'ning e'lon qilingan searchbot IP'laridan trafikni o'tkazishi shart; «placement is not guaranteed».

## 2. ChatGPT qidiruvi qanday ishlaydi (help-maqola, 2026-10)

- Web-qidiruv Free/Go/Plus/Pro/Business/Enterprise/Edu'da va **kirmagan** foydalanuvchilarda ham bor; avtomatik yoki `/`→Search bilan.
- Javobdagi iqtiboslar bosiladi, «Sources» paneli — manbalar + «boshqa tegishli havolalar».
- ChatGPT so'rovni qayta yozib **hamkor qidiruv-provayderlarga** yuboradi — nomlangan hamkorlar: **Microsoft** (Bing) va Shopify; IP emas,
  umumiy joylashuv ulashiladi. Ya'ni Bing-indeks va Bing Webmaster sog'lig'i ChatGPT-ko'rinishga bilvosita ta'sir qiladi
  (→ [microsoft-bing-copilot.md](microsoft-bing-copilot.md)); Bing-ga tayanish darajasi rasmiy raqam bilan berilmagan.
- Reyting «bir nechta omil», kafolat yo'q. ChatGPT Atlas brauzeri **tugatilgan** (help: «ChatGPT Atlas retirement», 2026-10) — Atlas-trafikni kutmang.

## 3. `utm_source=chatgpt.com` — rasmiy holat

- Qidiruv-snippet'da (2026-11-08) OpenAI help-maqolasi «Publishers and developers FAQ» (`/articles/12627856`) dan iqtibos: ChatGPT referral-URL'larga
  `utm_source=chatgpt.com` ni **avtomatik qo'shadi**. Lekin shu kuni o'sha URL **«ChatGPT Atlas retirement» maqolasiga yo'naltirildi** — ya'ni
  rasmiy FAQ hozir topilmaydi; joriy «Searching the web» maqolasida UTM haqida hech narsa yo'q. **Tekshirilmagan** deb saqlaymiz.
- Ikkilamchi manbalar: 2025-06 da «More» bo'limi havolalariga ham UTM qo'shilgan (ppc.land); 2025-10 da ~1/3 iqtibos UTM'siz (Profound);
  2026-10-14/15 GPT-6 interfeysida UTM va referer vaqtincha yo'qolgan, «bug» deb tuzatilgan (remoteworkeurope.eu — bitta manba). Hech biri rasmiy emas.
- **Bizning dalil (nginx, 8 kun 01–08.11.2026, uzexam+edustats+jaysonkhan):** `utm_source=chatgpt.com` so'rovi **0**, `chatgpt.com` referer bilan **1** tashrif
  (uzexam `/c/pedagog/`, 03.11). Hajm shunchalik kichikki, UTM qo'shilish-qo'shilmasligini o'z loglarimizdan isbotlab bo'lmaydi.
- Amaliy qoida: GA4/Metrika'da ChatGPT'ni **referer `chatgpt.com` + `chat.openai.com` (legacy) + utm_source=chatgpt.com** uchalasi bo'yicha segment qiling
  ([analytics-attribution.md](analytics-attribution.md)).

## 4. Bizning holat (2026-11-08 audit)

- robots: uzexam — OAI-SearchBot, ChatGPT-User, GPTBot umumiy «javob-botlar» guruhida ochiq (GPTBot 2026-10-19 dan, ai-train=yes); edustats — ochiq;
  jaysonkhan — `*` guruhidan meros (ochiq). Shaxsiy yo'llar uchalasida yopiq.
- uzexam crawler-tasdiq (inv. 143): OAI-SearchBot/GPTBot/ChatGPT-User IP-ro'yxat bilan tekshiriladi; `/q/<id>/` inson-darvozasidan **faqat qidiruv-crawler**
  o'tadi — OAI-SearchBot «qidiruv» oilasiga kirmaydi (`is_verified_search_bot` ro'yxatini `apps/core/human_gate.py`da tekshiring) → savol-sahifalari ChatGPT
  qidiruvida ko'rinmasligi mumkin; bu ataylab (kontent-himoya), lekin shu hujjatda qayd.
- Prod-dalil (CRAWLER-POLICY, 10-17…24): OAI-SearchBot 4 418 so'rov/7 kun, GPTBot 2 017, ChatGPT-User 1 272 (415 IP).
- Footer «Ask AI» deep-link: `https://chatgpt.com/?q={prompt}` (+`&hints=search` «Web search» chipini yoqadi) — `apps/core/ask_ai.py`.

## 5. Tekshirilmagan / ochiq
- UTM rasmiy matni yo'qolgan (yuqorida). ChatGPT-agent (Operator) UA va Web Bot Auth imzosi — bots sahifasida yo'q (CRAWLER-POLICY'da «imzo» deb yozilgan, manbasi ko'rsatilmagan).
- ChatGPT qidiruvida o'zbek/rus so'rovlari uchun Bing-indeks ulushi — raqam yo'q.

## Sources
https://developers.openai.com/api/docs/bots · https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt ·
https://help.openai.com/en/articles/12627856-publishers-and-developers-faq (2026-11-08: Atlas-retirement sahifasiga redirect) · ikkilamchi: ppc.land, tryprofound.com, seerinteractive.com.

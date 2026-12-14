# Search Central 2025–2026: reyting-yangilanishlar taqvimi, spam-siyosatlar, AI-kontent, gen-AI uchun optimizatsiya

> Holat: 2026-11-08. Manba: Google Search Status Dashboard, Search Central docs/blog/updates (EN). Konspekt; [n] pastda.

## 1. Reyting-yangilanishlar taqvimi (Status Dashboard) [1]

| Boshlanish | Nomi | Davomiylik |
|---|---|---|
| 2025-03-13 | March 2025 core update | 13 kun 21 soat |
| 2025-06-30 | June 2025 core update | 16 kun 18 soat |
| 2025-08-26 | August 2025 spam update | 26 kun 15 soat |
| 2025-12-11 | December 2025 core update | 18 kun 2 soat |
| 2026-02-05 | February 2026 **Discover** update (discover.md §4) | 21 kun 17 soat |
| 2026-03-24 | March 2026 spam update | 19 soat 30 daqiqa |
| 2026-03-27 | March 2026 core update | 12 kun 4 soat |
| 2026-05-21 | May 2026 core update | 11 kun 21 soat |
| 2026-06-24 | June 2026 spam update | 2 kun 1 soat |
| 2026-08-18 | August 2026 spam update | 2 kun 16 soat |
| 2026-09-24 | September 2026 spam update | 13 kun 16 soat |
| 2026-11-10 | **November 2026 core update** (global, hamma til; 11-24 06:03 PT da tugadi) | 13 kun 20 soat |
| 2026-12 (e'lon 11-24) | **December 2026 core update** — oldindan e'lon, hali chiqmagan: uzun/murakkab savollar, shaxsiylashtirish (https://status.search.google.com/incidents/AXrqxXXdtSjj3672ux7X) | — |

2026-11-30 holatida so'nggi tugagan core update — **2026-11-10 … 11-24**. Google 2025-12-09 dan hujjatda
e'lon qilinmaydigan **kichik, uzluksiz core-o'zgarishlar** ham borligini yozadi [2][3] — «yangilanish bo'lmagan» haftada
ham tebranish normal.

## 2. Tushish bo'lsa nima qilish (rasmiy tartib) [2]
1. Dashboard'da rollout **tugaganini** tasdiqlang (boshlanish/tugash sanasi). 2. Kamida **bir hafta** kutib, GSC'da
rollout'dan oldingi hafta bilan solishtiring. 3. Tushish kichik bo'lsa keskin harakat yo'q; katta va barqaror bo'lsa —
butun sayt bo'yicha **self-assessment** (helpful content savollari), eng ko'p zarar ko'rgan sahifalar, tashqi fikr.
4. Tez «tuzatish» emas, foydalanuvchiga foyda; o'chirish — oxirgi chora. 5. Tiklanish kunlar–oylar, ba'zan keyingi core
update'gacha.
Bizning odat: har core/spam update boshlanish+tugash sanasini GSC annotatsiyasi qilib qo'yish (performance-report.md §7).

## 3. Spam-siyosatlar — ro'yxat va 2025–2026 o'zgarishlar [4][5]
Cloaking, Doorway, Expired domain abuse, Hacked content, Hidden text/links, Keyword stuffing, Link spam (pullik havola
`nofollow`/`sponsored` bilan ruxsat), Machine-generated traffic, Malware/unwanted software, **Back button hijacking**
(siyosat e'loni 2026-04-13, kuchga kirish 2026-06-15 — «two months in advance of enforcement on June 15, 2026» [11]), Misleading functionality, Scaled content abuse, Scraped content, **Site reputation abuse**,
Sneaky redirects, Thin affiliation, User-generated spam; qo'shimcha: legal/personal-info removals, policy circumvention,
scam & fraud.
- **Scaled content abuse** — «gen-AI yoki shunga o'xshash vositalar bilan ko'p sahifa» aniq misol; qanday yaratilgani
  emas, **foyda** mezon.
- **Site reputation abuse** — uchinchi tomon kontenti host reputatsiyasidan foydalanish uchun; 2025-01-21 tahririy
  aniqlik; 2026-08-30 dan EEA'da manual action ta'siri yo'q (bo'lim alohida reytinglanadi) — biz EEA emasmiz
  (links-security-manual-actions.md §4) [6].
- 2026-04-14/23: **spam report** asosida manual action bo'lishi mumkin. 2026-05-15: siyosatlar **gen-AI javoblari**ga ham.

## 4. AI bilan yaratilgan kontent — Google pozitsiyasi [7][5]
- Hujjat 2025-05-21 da chiqdi («Using generative AI content»); 2026-10-01 da Search Quality Rater Guidelines havolalari:
  **4.6.5** (scaled content abuse) va **4.6.6** (kam mehnat/original'lik/qo'shimcha qiymatsiz asosiy kontent); rater
  baholari reytingga bevosita ta'sir qilmaydi, tizimlarni baholaydi.
- Talablar: gen-model faktni emas, ehtimoliy so'zni bashorat qiladi → **nashrdan oldin fakt-tekshiruv** (title, meta,
  structured data, alt ham); avtomatlashtirish qanday ishlatilganini auditoriyaga mos tushuntirish; rasm metadata (IPTC
  `DigitalSourceType=TrainedAlgorithmicMedia`); e-commerce'da Merchant Center AI-kontent siyosati.
- **UzExam**: AI-regen savollar + yechimlar — «foyda» va «tekshirilganlik» isboti (human-review bayrog'i, manba, xatolik
  hisoboti) saytda ko'rinsin; `source_kind`/AI-badge bor — davom ettirish to'g'ri. EduStats editorial (OpenAI) — fakt-tekshiruv.

## 5. Gen-AI funksiyalar uchun optimizatsiya (2026-05-15 qo'llanma) [8][9]
- Noyob, «non-commodity» kontent; people-first; texnik shart: indekslangan + snippet'ga yaroqli + Search generative AI
  control = Include; crawl/JS-SEO/dublikat tartibi; sahifa tajribasi; structured data (maxsus AI-schema yo'q); rasm/video;
  Merchant Center/Business Profile.
- **Kerak emas**: llms.txt, Markdown, «AI fayllari», maxsus markup, kontentni bo'laklash, AI uchun qayta yozish, soxta
  eslatmalar (2026-06-15 llms.txt aniqlashtirildi [5]).
- O'lchov: Gen-AI performance report (generative-ai-reports.md).
- **Preferred sources** (2026-01-30 hujjat; 04-30 barcha tillarda; 05-27 dan AI Overviews/AI Mode'da ham) — foydalanuvchi
  «sevimli» manbani belgilaydi; yangilik nashriyotlari uchun; EduStats yangiliklari uchun kuzatib boring [5].

## 6. Crawler/infra hujjat ko'chishlari (bilib qo'yish uchun) [5]
2025-11-20 crawling hujjatlari alohida saytga; 2026-03 crawler IP-diapazon fayllari `developers.google.com/crawling/ipranges/`
ga (anti-scraping allowlist'imiz shu manbani o'qisin); user-triggered fetcher'lar: `Google-NotebookLM` (2025-10-09),
`Google-CWS` (2025-11-03), `Google-Pinpoint` (2025-11-12); `Google-Extended` tavsifi aniqlashtirildi (2025-04-25);
2026-10-21 «Control what you share» sahifasiga Search generative AI control qo'shildi; 2026-10-30 — rasmiy blog-post
«Supporting a shared AI training control for websites» (J. Mueller): umumiy robots.txt AI-training «policy token»ni
«2027 da» qo'llab-quvvatlash rejasi, Google-Extended qoladi; token nomi `__usage_ai-training` va «early 2027» —
google-common-crawlers sahifasida [10].

## 7. Boshqa 2026 hujjat-yangiliklari
- **2026-11-24** — «Ranking» bo'limi (`/search/docs/ranking`): natijalar bir xil foydalilik mezonida baholanadi; core/siyosat yangilanishi bo'yicha fikr
  GSC'dagi «Submit Feedback» orqali, xeshteg bilan (masalan `#NovemberCoreUpdate2026`), so'rov va URL misollari bilan.
- **2026-11-24** — gen-AI controls / attribution sahifalari → `../ai_search_geo/google-crawlers-controls.md` §4.
- **2026-11-23** back-button hijacking FAQ; **11-27** 404 qo'llanmasi Search Central'ga ko'chdi.
2026-06-05 uchinchi tomon SEO-vositalar/maslahat haqida ko'rsatma; 2026-09-08/18 mintaqaviy (EEA) aggregator/supplier
unit'lar — bizga tegishli emas; 2026-07-29 ijtimoiy/video kontent tahlili qo'llanmasi (platform properties); 2026-10-23
URL'da defis vs pastki chiziq aniqlik [5].

## Sources
1. https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history
2. https://developers.google.com/search/updates/core-updates
3. https://developers.google.com/search/updates (2025-12-09)
4. https://developers.google.com/search/docs/essentials/spam-policies
5. https://developers.google.com/search/updates — Latest documentation updates (2025–2026 yozuvlari)
6. https://developers.google.com/search/blog/2026/08/update-site-reputation-policy
7. https://developers.google.com/search/docs/fundamentals/using-gen-ai-content
8. https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
9. https://developers.google.com/search/blog/2026/05/a-new-resource-for-optimizing (qidiruv-xulosa orqali)
10. https://developers.google.com/search/blog/2026/10/ai-training-control (2026-10-30) + https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers (token va «early 2027»)
11. https://developers.google.com/search/blog/2026/04/back-button-hijacking (2026-04-13; kuchga kirish 2026-06-15)

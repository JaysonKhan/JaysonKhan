# Search Console ↔ GA4 bog'lanishi

> Holat: 2026-11-08. Manba: https://support.google.com/analytics/answer/10737381 (GA4 Help, EN) + What's new arxivi
> https://support.google.com/analytics/answer/13420269. O'z so'zimiz bilan konspekt.

## 1. Qoidalar (bir qarashda)

| Nima | Qiymat | Manba |
|---|---|---|
| Kim bog'laydi | GA4 property'da **Editor** + Search Console property'da **tasdiqlangan egasi** (bitta Google-akkaunt) | 10737381 |
| Cheklov | 1 web data stream ↔ 1 SC property; bitta GA4 property'da SC'ga ulangan **faqat bitta** stream | 10737381 |
| Tahrir | Link tahrirlanmaydi — o'chirib qaytadan yaratiladi (o'chirish ham Editor) | 10737381 |
| Chuqurlik | SC 16 oy saqlaydi → GA4'da ham ko'pi bilan 16 oy | 10737381 |
| Kechikish | SC yig'ganidan **48 soat** keyin GA4'da ko'rinadi | 10737381 |
| Grafik | time-series (chiziqli) grafik qo'llanmaydi | 10737381 |
| Boshlanish sanasi | stream avval, sayt-verifikatsiya keyin → verifikatsiya kunidan; aksincha → stream yaratilgan kundan | 10737381 |

## 2. Qanday bog'lanadi (yo'l)

1. Admin → **Product links → Search Console Links** → Link → property'lar ro'yxatidan tanlash → Confirm → Next.
2. Saytning **web data stream**'ini tanlash → Next → Review → Submit.
3. Reports → **Library** → «Search Console» to'plami default **nashr qilinmagan** → Publish. Aks holda link bor,
   lekin chap menyuda hisobot yo'q («bog'ladim, lekin ko'rinmayapti» sababi odatda shu).

## 3. Nima ochiladi — 2 ta hisobot

- **Google organic search queries** — so'rovlar + Search Console metrikalari (GA4 sahifasi «SC metrikalari» deydi;
  SC tomonida bu clicks/impressions/CTR/position). Drill-down faqat SC o'lchovlari bo'yicha, GA4 dimensionlari qo'shilmaydi.
- **Google organic search traffic** — landing page kesimida SC metrikalari + GA4 metrikalari (users, engagement,
  key events). Drill-down: Country, Device.
- Hisobotlar link yaratilganda tanlangan stream'ni ishlatadi; boshqa stream bilan qayta bog'lansa, **hamma** sana
  oraliqlari yangi stream'ga o'tadi (tarix aralashmaydi, almashadi).
- 2023-06-09 dan GA4 bog'lanmagan SC-akkaunt uchun o'zi tavsiya (recommendation) chiqaradi; 2026-04-29 dan bu
  Task Assistant'da ham ko'rinadi (`reports-explorations-and-ai-features.md`).

## 4. Bizga tegishli (uzexam.uz, edustats.uz, jaysonkhan.com)

- 3 sayt = 3 alohida GA4 property → 3 alohida link; har birida Library'da to'plam nashr qilinganini tekshiring.
- GA4'dagi SC raqamlari SC interfeysi bilan 1:1 emas: 48 soat kechikish, 16 oy chegara, SC'ning anonim so'rov
  filtri (bu GA4 sahifasida yozilmagan — SC tomonidan ma'lum). Kundalik SEO-tahlil uchun manba = GSC; GA4'dagi
  SC-hisobot «klik → xatti-harakat → key event» zanjirini bitta jadvalda ko'rish uchun.
- Haftalik ko'rish: **Google organic search traffic** → landing page × Sessions × Session key event rate —
  qaysi SEO-sahifa trafikni natijaga aylantiradi (GSC'da bu ustun yo'q).
- Subdomenlar (ads.uzexam.uz va h.k.) alohida stream bo'lsa, ular SC'ga ulanmaydi (property'da bitta stream).

## 5. Tekshirilmagan

- Domain property (`sc-domain:`) vs URL-prefix farqi — GA4 sahifasi aytmaydi; amalda ikkalasi ham bog'lanadi
  (egalik tasdiqlangan bo'lsa) — o'z property'larimizda tekshirilsin.
- SC «anonymized queries» GA4 hisobotida qanday ko'rsatilishi — rasmiy sahifada yo'q.

## Sources
- https://support.google.com/analytics/answer/10737381
- https://support.google.com/analytics/answer/13420269

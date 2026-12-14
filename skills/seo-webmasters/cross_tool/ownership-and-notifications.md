# Egalik va bildirishnoma gigiyenasi — GSC / Bing / Yandex × uzexam.uz / edustats.uz / jaysonkhan.com

> Holat: 2026-11-08. Manbalar: GSC Settings (jonli, edustats: «Подтверждение права собственности — Вы являетесь подтвержденным владельцем»,
> «Пользователи и разрешения — Jahongir (Khan)», mulk qo'shilgan 26.04.2026), Search Console yordam (manual actions / security xabarlari),
> Bing WMT (DNS CNAME/XML/meta tasdiq), Yandex «Подтверждение прав» (service/rights: meta/HTML/DNS/registrator β/GTM-YTM) va «Уведомления»
> (service/notifications). Konspekt; inventar jadvali egasi tomonidan to'ldiriladi.

## 1. Qaysi xabar HARAKAT talab qiladi (shovqindan ajratish)

| Vosita | Xabar | Harakat | Shovqin (o'qish kifoya) |
|---|---|---|---|
| GSC (email + «Сообщения») | **Manual action** («Меры, принятые вручную»), **Security issue**, «Ownership verification failed / новый владелец», «robots.txt fetch error», yangi **indexing issue** turi (5xx, Soft 404 ↑), Core Web Vitals «Poor» yangi guruh, Search generative AI control o'zgardi (bola-mulk) | darhol: `../google_search_console/links-security-manual-actions.md` §2–3, `crawl-stats-and-robots-report.md` §5 | Achievements («Достижения»), oylik performance-dayjest, «yangi hisobot mavjud» |
| Bing WMT (email) | Site verification lost, Security/malware, crawl errors sakrashi, IndexNow key invalid (403) | `../bing_webmaster_tools/weekly-checklist.md` | «Recommendations» oylik dayjest, Copilot-tavsiyalar |
| Yandex Вебмастер (email/Telegram/push — «Уведомления → Настроить») | «ошибки сайта» (Диагностика «Ошибки»), «Безопасность и нарушения», «изменение robots.txt», «изменение региона», «обновление поисковой базы» (katta chiqarilish bilan), «запросы от Метрики» (Metrika bog'lash so'rovi), muhim sahifalar (title/kod/status/canonical o'zgardi), «поддомены в поиске» (kutilmagan subdomen) | `../yandex_webmaster/security-violations-and-excluded-pages.md`, `weekly-checklist.md` §2 | «обновление ИКС», haftalik dayjest, «рекомендации» |
| Metrika (email/Telegram) | hisoblagich ma'lumot kelmayapti (sayt yotgan/kod yo'q), kvota, «Изменения в API» | `../yandex_metrika/filters-robots-and-data-gaps.md` §3 | haftalik hisobot, Инсайты |

Sozlama: Yandex — Telegram kanali yoqiq (weekly §2); GSC — «Пользовательские настройки → Сообщения» email turlari; Bing — profil email.

## 2. Egalik inventari (3 domen × 3 vosita) — CDN/DNS o'zgarganda birinchi tekshiriladi

| Domen | GSC mulk turi + tasdiq usuli | Bing tasdiq | Yandex tasdiq | Egalar (kim, qaysi akkaunt) |
|---|---|---|---|---|
| uzexam.uz | `https://uzexam.uz/` URL-prefix (11-08: `sc-domain:uzexam.uz` bu akkauntda **tasdiqlanmagan** — domain property yo'q yoki boshqa akkauntda) — usul: ? (HTML-fayl/meta/GA/DNS) | ? (GSC-import / XML / CNAME) | meta/HTML/DNS? | Jahongir + ? |
| edustats.uz | `https://edustats.uz/` URL-prefix (26.04.2026) **va** ota domain-mulk `edustats.uz` bor (gen-AI control «Наследовать настройки edustats.uz») — DNS TXT | ? | ? | Jahongir (Khan) |
| jaysonkhan.com | ? | ? | ? | ? |

To'ldirish: GSC Settings → «Подтверждение права собственности» (usul va token), «Пользователи и разрешения»; Bing Settings → Verification; Yandex «Настройки →
Права доступа». **Qoida:** har domen uchun kamida **2 usul** (DNS TXT + HTML-fayl/meta) — DNS-provayder/CDN ko'chganda TXT yo'qolsa HTML qoladi; domain property
(`sc-domain:`) uchun DNS TXT majburiy → DNS-provayder almashsa hamma TXT ko'chirilsin (2026-11-08: CDN yo'q, DNS qo'lda — `CLAUDE.md` «No Cloudflare»).

## 3. Begona egalar auditi (choraklik)
- GSC: «Пользователи и разрешения» — ro'yxatdagi har email tanish; «Unverify» qilingan eski egalar tokenlari (HTML-fayl/meta/DNS) saytdan olib tashlanmaguncha
  ega bo'lib qoladi — eski `google-site-verification` meta/TXT'larni tozalang. Bola-mulk ota-sozlamani bekor qilsa top-level ega xabar oladi.
- Bing: Users; Yandex: «Права доступа» (2025-07-04 dan rollar — «Владелец» emas, cheklangan rol jamoaga).
- GA4/Metrika kirishlari — o'z papkalarida (GA4 weekly chorak №7; Metrika access-filters).

## Tekshirilmagan
- Inventar jadvalining «?» kataklari — egasi to'ldiradi (11-08 da faqat edustats GSC Settings ochildi).
- `sc-domain:uzexam.uz` mavjud emasmi yoki boshqa akkauntda — tekshirish.

## Sources
- GSC jonli: `https://search.google.com/search-console/settings?resource_id=https%3A%2F%2Fedustats.uz%2F` (2026-11-08)
- https://support.google.com/webmasters/answer/9044175 · 9044101 — manual actions / security xabarlari
- https://yandex.ru/support/webmaster/ru/service/notifications — mavzular va kanallar
- https://yandex.ru/support/webmaster/ru/service/rights — tasdiq usullari
- https://www.bing.com/webmasters/help/add-and-verify-site-12184f8b (sarlavha darajasida; tasdiq usullari) — Tekshirilmagan (o'qilmadi)

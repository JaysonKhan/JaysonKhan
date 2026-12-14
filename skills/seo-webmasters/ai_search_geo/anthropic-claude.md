# Anthropic / Claude: ClaudeBot, Claude-User, Claude-SearchBot va «no AI training» signali

> Holat: **2026-11-08**. Manba: https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
> (2026-11-08 da o'qildi). O'z so'zimiz bilan.

## 1. Uch agent

| Token | Vazifa | Yopilsa nima bo'ladi |
|---|---|---|
| **ClaudeBot** | Model-o'qitish uchun bo'lishi mumkin bo'lgan kontentni yig'adi | Kelajakdagi material o'qitish-to'plamidan chiqariladi |
| **Claude-User** | Claude foydalanuvchisi savol berganda sahifani oladi | Foydalanuvchi so'roviga sahifa olinmaydi → «user-directed search»da ko'rinish kamayadi |
| **Claude-SearchBot** | Qidiruv natijalari sifati uchun indekslaydi | Qidiruv-indeksdan chiqadi → ko'rinish/aniqlik kamayadi |
| Claude-Agent | Anthropic xosting qilgan brauzerlar (Claude Duet va h.k.) — alohida maqola | — |

Qoidalar: robots.txt «do not crawl» direktivalariga rioya; CAPTCHA kabi himoyani aylanib o'tmaydi; `Crawl-delay` (nostandart) qo'llab-quvvatlanadi
(misol `User-agent: ClaudeBot` / `Crawl-delay: 1`); har subdomen alohida robots.txt. **IP-bloklash tavsiya etilmaydi** (robots.txt'ni o'qiy olmay qoladi).
IP-ro'yxat: https://claude.com/crawling/bots.json (uchala agent bitta ro'yxatda; rDNS yo'q).

**Sahifada YO'Q:** eski `anthropic-ai` va `Claude-Web` tokenlari — ular hali hurmat qilinadimi, hujjat aytmaydi (Tekshirilmagan). Bizning uzexam
robots'da `anthropic-ai: Disallow /` qolgan — zarari yo'q, lekin ta'siri ham isbotlanmagan; edustats/jaysonkhan ularni ochiq qoldirgan.

## 2. Yangi: mashina-o'qiydigan «no AI training» signali (2026-10-30)

- Anthropic 2026-10-30 dan IETF AIPREF ishchi-guruhi draft'iga asoslangan umumiy signalni tan oladi (rollout global, «yangilanishlar bo'ladi»).
  Draft: `draft-kelley-aipref-training-preference-signal-00` (muallif Kevin Kelley, Anthropic, 2026-10-30) — robots.txt'da
  `User-Agent: __usage_ai-training` guruhi ([content-signals-aipref.md](content-signals-aipref.md)).
- **Ustuvorlik:** robots.txt'da ClaudeBot nomi bilan yozilgan qoida o'sha yo'l uchun umumiy signaldan ustun; ClaudeBot nomi bo'lmasa umumiy signal amal qiladi.
- Google shu signalni 2027 da qo'llaydi (Google-Extended bilan bir xil mantiq) — ikki yirik provayder bir draft atrofida birlashdi.

## 3. Claude qidiruvi qaysi indeksda?
- Rasmiy hujjat indeks manbasini aytmaydi. GEO-hisobotimizda (2026-10-23) Claude web-qidiruvi Brave Search'ga tayanishi TechCrunch (2025-03-21) ga havola bilan
  yozilgan — **ikkilamchi**. Claude-SearchBot'ning o'z indeksi ham bor (hujjat «indekslaydi» deydi). Amaliy xulosa: Brave'da brend-ko'rinish ham tekshirilsin.

## 4. Bizning holat (2026-11-08)
- robots: uzexam — ClaudeBot (10-19 dan), Claude-User, Claude-SearchBot ochiq; edustats — ClaudeBot/Claude-Web/anthropic-ai ochiq (`anthropic-ai` ro'yxatda bor);
  jaysonkhan — meros bilan ochiq.
- uzexam crawler-tasdiq: uchala agent `claude.com/crawling/bots.json` bilan tekshiriladi; **Claude-User'ning 34 IP'si Anthropic `160.79.104.0/21` tarmog'ida, lekin
  bots.json'da yo'q** → `UNKNOWN` (anonim kabi) — prod-dalil CRAWLER-POLICY §3. Shuning uchun Claude foydalanuvchi so'rovi `/q/` darvozasidan o'tmaydi.
- Prod-hajm (10-17…24, 7 kun): ClaudeBot 24 196 so'rov (Anthropic `216.73.216.0/22`), **2 259 × 429** — UA-oila kunlik byudjeti 1 500 edi; inv. 143 dan keyin
  VERIFIED crawler byudjet ko'rmaydi. Claude-SearchBot 28 verified / 96 spoofed (GCP'dan soxta).
- EduStats: `ALLOWED_BOTS` bot-lane 120 sahifa/min (ClaudeBot 157 sahifa/min burst'lari 503 bergan edi, `config/middleware.py` izohi).
- Footer deep-link: `https://claude.ai/new?q={prompt}` (prefill, avto-yuborish yo'q).

## 5. Tekshirilmagan
- `anthropic-ai`/`Claude-Web` legacy tokenlar; Claude-User IP'larining bots.json'ga kirish-kirmasligi (Anthropic'ga so'rov yuborilmagan).
- Claude'da `utm` qo'shilmaydi (rasmiy bayonot yo'q); bizning loglarda `claude.ai` referer 8 kunda **0**.

## Sources
https://support.claude.com/en/articles/8896518-… · https://datatracker.ietf.org/doc/html/draft-kelley-aipref-training-preference-signal-00 ·
uzexam `docs/archive/CRAWLER-POLICY-2026-10.md`, `apps/core/crawlers.py`.

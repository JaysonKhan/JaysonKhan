# Perplexity: PerplexityBot va Perplexity-User

> Holat: **2026-11-08**. Manba: https://docs.perplexity.ai/guides/bots (2026-11-08 da o'qildi; sahifada sana yo'q). O'z so'zimiz bilan.

## 1. Ikki agent

| Token | Vazifa | robots.txt | IP ro'yxati | UA |
|---|---|---|---|---|
| **PerplexityBot** | Perplexity qidiruv natijalarida saytlarni topish va havola qilish; **asos-model o'qitish uchun EMAS** (rasmiy) | Ruxsat berish tavsiya etiladi (aks holda natijalarda chiqmaydi) | https://www.perplexity.ai/perplexitybot.json | `Mozilla/5.0 (compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot)` |
| **Perplexity-User** | Foydalanuvchi savoliga javob uchun sahifani ochadi va javobda havolani ko'rsatadi; crawl/o'qitish emas | **Odatda robots.txt'ni e'tiborsiz qoldiradi** (foydalanuvchi so'ragan) | https://www.perplexity.ai/perplexity-user.json | `Mozilla/5.0 (compatible; Perplexity-User/1.0; +https://perplexity.ai/perplexity-user)` |

- Har sozlama mustaqil, o'zgarish **24 soatgacha** kuchga kiradi. Cloudflare/AWS WAF uchun rasmiy retsept: UA + IP birga tekshiriladi, Skip-qoida
  bloklovchi qoidalardan yuqorida; Bot Fight Mode'ni WAF-qoida aylanib o'tolmaydi.
- Hujjatda `utm` yoki referer haqida hech narsa yo'q; Perplexity o'z indeksini quradi (GEO-hisobot §5).
- ⚠️ uzexam `crawlers.py` IP-ro'yxatni `https://www.perplexity.com/perplexitybot.json` dan oladi, rasmiy hujjat `www.perplexity.ai/...` ni ko'rsatadi —
  ikkala domen ham ishlasa yaxshi, lekin manzilni rasmiy bilan tenglashtirish kerak (sync `OK` bo'layotganini `sync_crawler_ranges` chiqishida tekshiring).

## 2. Bizning holat (2026-11-08)
- robots: uchala saytda ochiq (uzexam/edustats nomlangan guruhda, jaysonkhan meros).
- Prod-dalil (10-17…24): PerplexityBot 3 695 so'rov (AWS, ro'yxatda), `/q/` 378 — PerplexityBot «qidiruv-crawler» sifatida `/q/` darvozasidan o'tadimi,
  `human_gate.is_verified_search_bot` ro'yxatiga bog'liq (tekshiring). Perplexity-User'da user_triggered=True → spoof-ban yo'q.
- AI-ko'rinish testi (2026-10-23, GEO-hisobot §4): Perplexity 9 savoldan 7 tasida UzExam'ni nomladi — eng yaxshi yordamchi; brend-savolda faqat uzexam.uz
  sahifalariga tayandi (uchinchi manba yo'q).
- Loglar (8 kun): `perplexity.ai` referer **0** tashrif — ko'rinish bor, klik hali yo'q (yoki referer yo'qolmoqda).
- Footer deep-link: `https://www.perplexity.ai/search/new?q={prompt}` (loginsiz, ~2 s da avto-yuboradi).

## 3. Tekshirilmagan
- Perplexity havolalariga UTM qo'shiladimi — rasmiy bayonot yo'q; GA4 «AI Assistant» kanali Perplexity'ni misol sifatida nomlamaydi (Source Group'da bor) —
  [analytics-attribution.md](analytics-attribution.md).
- Comet brauzeri/agentlari uchun alohida UA — hujjatda yo'q.

## Sources
https://docs.perplexity.ai/guides/bots · uzexam `docs/archive/GEO-ASK-AI-2026-10.md`, `docs/archive/CRAWLER-POLICY-2026-10.md`.

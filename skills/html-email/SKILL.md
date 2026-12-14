---
name: html-email
description: Chiroyli, did bilan qilingan HTML-email yozish qoidalari (UzExam va boshqa loyihalar). HAR qanday email yuborishdan yoki email-shablon (Django template, bulk e'lon, tranzaksion xat, reliz-xabar) yozishdan OLDIN ishlat — quruq matn email yuborilmaydi. Trigger: email, xat, newsletter, e'lon, send_mail, EmailMultiAlternatives, email template.
---

# HTML-email — qoidalar

Egasi (2026-11-03): «EMaildan barcha yuborayotgan xabarlaring quruq text, boshqalar chiroyli chiroyli xabarlar, did bilan
jo'natishadi sen ham shunday usulni qo'llashing kerak hamma xatlarda». Har email = HTML + oddiy-matn muqobili (multipart).

## 1. Tuzilish (email-mijozlar uchun xavfsiz)
- Layout faqat `<table role="presentation">`; flex/grid YO'Q. Kenglik 600px (`max-width:600px; width:100%`).
- CSS faqat INLINE (`style=""`); `<style>` bloki faqat dark-mode va mobil media-query uchun (Gmail uni ba'zan tashlaydi —
  usiz ham chiroyli ko'rinishi shart).
- Shriftlar: `-apple-system, Segoe UI, Roboto, Helvetica, Arial, sans-serif`. Tana 16px / 1.6, sarlavha 24–28px.
- Rasmlar: absolyut https URL, `width`/`height` atributlari, `alt` matni, `display:block`. Rasm o'chiq bo'lsa ham xat
  tushunarli bo'lsin (asosiy ma'lumot matnda, rasmda emas). SVG ishlatma (Gmail ko'rsatmaydi), PNG/JPG.
- Tugma «bulletproof»: `<a>` ga `display:inline-block; padding; border-radius; background` + atrofida `<td bgcolor>`.
- Preheader: `<body>` boshida yashirin matn (inbox ro'yxatida ko'rinadigan 1 qator, 40–110 belgi).
- Dark mode: `<meta name="color-scheme" content="light dark">` + `@media (prefers-color-scheme: dark)` da fon/matn;
  ochiq fonlardagi oq matnli tugmalar ikkala rejimda ham kontrastli bo'lsin.
- Mobil: 600px'dan tor ekranda kartochkalar ustma-ust (`.stack {display:block!important; width:100%!important}`).

## 2. Did (vizual)
- Brend-rangi bitta (UzExam: indigo `#4f46e5`, gradient `#4f46e5 → #7c3aed`), neytrallar slate (`#0f172a`, `#475569`,
  `#e2e8f0`, fon `#f1f5f9`). Ko'p rang ishlatma.
- Ierarxiya: logo → katta sarlavha (shaxsiy, odamning ismi/raqami bilan) → 1 qisqa paragraf → raqam-kartochkalar
  (katta raqam + kichik yorliq) → «nima yangi» ro'yxati (ikonka/emoji + 1 qator) → bitta asosiy CTA → footer.
- Raqamlar kartochkada katta va qalin (28–36px), yorliq kichik kulrang. Bitta xatda bitta asosiy harakat (CTA).
- Bo'sh joy: kartochka ichida 24–32px padding, bo'limlar orasida 24px. Burchaklar 12–20px.
- Matn qisqa: ko'zdan kechirib o'qiladi; har paragraf ≤ 3 qator.

## 3. Yetkazilish va huquqiy
- Ommaviy/marketing xat: `List-Unsubscribe: <https://…/unsubscribe/<token>/>, <mailto:…>` +
  `List-Unsubscribe-Post: List-Unsubscribe=One-Click` sarlavhalari va footerda ko'rinadigan «Obunadan chiqish» havolasi
  SHART (Gmail/Yahoo bulk-qoidasi). Opt-out va yosh-cheklovlari (masalan UzExam inv. 147 — 13 gacha roziliksiz marketing
  yo'q) auditoriyada qo'llanadi.
- `Message-ID` barqaror va noyob; `Precedence: bulk`, `Auto-Submitted: auto-generated`.
- Oddiy-matn qismi ham to'liq (havolalar bilan) — HTML'ni o'qimaydigan mijozlar va spam-filtrlar uchun.
- Foydalanuvchi matni/ismi HAR DOIM escape (Django autoescape; `|safe` faqat o'zing qurgan HTML'ga).
- Yuborishdan oldin: `--test-to` bilan o'zingga/egasiga sinov-xat, Gmail (light+dark) va telefonda ko'rish.

## 4. UzExam'da
- Shablonlar `backend/templates/notifications/email_*.html`. Bulk e'lon naqshi:
  `apps/notifications/management/commands/send_email_announcement.py` (SMTP lokal Postfix, rate 5/s, ulanish har 100 da
  yangilanadi). Shaxsiy reliz-e'lon: `release_announcement` buyrug'i (2026-11-03).
- Kontakt: `info@uzexam.uz` / `support@uzexam.uz` — boshqa manzil o'ylab topilmaydi.

# Haftalik / oylik GA4 tekshiruv ro'yxati (uzexam.uz, edustats.uz, jaysonkhan.com)

> Holat: 2026-11-08. Har band tegishli mavzu fayliga ishora qiladi; yo'llar GA4 UI (EN) bo'yicha.
> Uchala property'da takrorlanadi (har biri alohida property — `cross-domain-and-referral-exclusions.md` §2).

**Til qarori (README 12 bilan bir xil): GA4'ni English interfeysda ishlatamiz** — Ask Advisor sharti «properties with English as
the selected language», hujjat va yo'llar EN. Egasi GSC'ni RU'da ko'radi; GA4 RU'da ochilsa quyidagi mo'ljal-jadval
(**taxminiy** — jonli UI'da tekshirilmagan; Google RU-lokalizatsiyasi bo'yicha). Tekshirilgach «ko'rilgan» deb belgilang.

| EN (checklist yo'li) | RU (taxminiy) |
|---|---|
| Reports → Acquisition → Traffic acquisition | Отчёты → Источники трафика → Привлечение трафика |
| Reports → Manual (Manual source/medium) | Отчёты → Источники трафика → Вручную (Источник/канал, указанные вручную) |
| Reports → Search Console → Google organic search traffic | Отчёты → Search Console → Трафик из обычного поиска Google |
| Reports → Engagement → Key events | Отчёты → Вовлечение → Ключевые события |
| Reports → Realtime / Library | Отчёты → В реальном времени / Библиотека |
| Explore | Исследования |
| Admin → Data display → Channel groups | Администратор → Отображение данных → Группы каналов |
| Admin → Data collection and modification → Data filters | Администратор → Сбор и изменение данных → Фильтры данных |
| Admin → Data streams → web → Configure tag settings → List unwanted referrals | Администратор → Потоки данных → веб → Настроить параметры тега → Список нежелательных переходов |
| Admin → Product links → Search Console Links | Администратор → Связи с продуктами → Ссылки на Search Console |
| Admin → Data settings → Data retention | Администратор → Настройки данных → Хранение данных |
| Admin → Consent settings | Администратор → Настройки согласия |
| Tasks (chap menyu pastida) | Задачи |
| Home «AI overviews» / Insights | Главная → Обзор от ИИ / Статистика |

## Har hafta (15–20 daqiqa, 3 property)

| # | Nima | Qayerda | Nimaga qarash | Fayl |
|---|---|---|---|---|
| 1 | Kanal tarkibi | Reports → Acquisition → **Traffic acquisition**, 7 kun vs oldingi 7 kun | Organic Search, **AI Assistant**, Referral, Organic Social, Direct, **Unassigned %** (>3 % = UTM muammo) | channel-grouping… §1, §6 |
| 2 | AI trafik | o'sha hisobot, qidiruv `chatgpt|gemini|claude|perplexity|copilot|deepseek|grok|ya.ru` | source × medium: `ai-assistant` / `referral` / `(not set)` ulushi; yangi AI-host paydo bo'ldimi (custom regex'ga qo'shish) | channel-grouping… §3, §5 |
| 3 | Saytlararo trafik | Session source = `edustats.uz` (uzexam'da) / `uzexam.uz` (edustats'da) | sessiyalar, engagement, Session key event rate; medium `referral` bo'lishi kerak (`(not set)` bo'lsa UTM tuzatilmagan) | utm… §4, cross-domain… §4 |
| 4 | UTM gigiyenasi | Reports → **Manual** hisoboti (Session manual medium) | ro'yxatdan tashqari medium (`post`, `footer`, `social_proof`, bosh harf) | utm… §2, §5 |
| 5 | (not set)/direct | Traffic acquisition: `(direct)/(none)` va `(not set)` trendi; hisobot tepasidagi ogohlantirish ikonkalari | keskin o'sish = tag/consent/redirect muammo | channel-grouping… §6 |
| 6 | SC landing'lar | Reports → Search Console → **Google organic search traffic** (nashr qilingan bo'lsa) | landing × sessions × key event rate — tushgan sahifalar | search-console-linking.md |
| 7 | Key events | Reports → Engagement → Key events / Traffic acquisition «Session key event rate» | 0 ga tushgan key event (tag buzilgan?), kanal bo'yicha sifat | key-events… |
| 8 | Home «AI overviews» + Insights | Home | Google ko'rsatgan anomaliya/integratsiya xabarlari; custom insight emaillari | reports… §3 |
| 9 | Realtime sinov (deploy'dan keyin) | Reports → Realtime | bitta sahifa ochib `page_view` + key event keladimi; DebugView | — |

## Har oy

| # | Nima | Qayerda | Fayl |
|---|---|---|---|
| 1 | Referral top-20 | Traffic acquisition, medium = referral | o'z domenlari/IP `144.91.69.225`/to'lov-auth hostlari yo'qligi | cross-domain… §3–4, filters §5 |
| 2 | Data filters holati | Admin → Data collection and modification → Data filters | Testing'da unutilgan filtr; 10 limit; hostname include ro'yxati to'liq (www, subdomenlar) | filters §1, §4 |
| 3 | Unwanted referrals | Admin → Data streams → web → Configure tag settings → Settings → List unwanted referrals | ≤50; edustats/uzexam/t.me/AI hostlar **yo'q** | cross-domain… §3 |
| 4 | Tasks (Task Assistant) | chap menyu → Tasks | yangi tavsiya; «Link to Google Ads» → skip; SC link, key events, consent | reports… §3 |
| 5 | Consent settings | Admin → Consent settings | EEA ulushi; ogohlantirish bo'lsa — ta'siri faqat EEA/Ads | consent… §1 |
| 6 | Annotatsiya | grafikda «+» | oydagi deploy/SEO o'zgarishlari (Analyst+) | key-events… §5 |
| 7 | Custom channel group regex | Admin → Data display → Channel groups | yangi AI/qidiruv hostlari | channel-grouping… §5 |

## Har chorak

| # | Nima | Qayerda |
|---|---|---|
| 1 | Data retention = **14 oy** (3 property) | Admin → Data settings → Data retention |
| 2 | Google signals / reporting identity / gtag bayroqlari — qaror o'zgarmaganmi | Admin → Data collection; `uzexam base.html` |
| 3 | SC link bor, Library'da to'plam nashr qilingan | Admin → Product links → Search Console Links; Reports → Library |
| 4 | Key events ≤30, eskilarini arxivlash; counting method | Admin → Data display → Events / Key events |
| 5 | Explorations/Dashboards shablonlarini property'lararo nusxalash (2025-01-21 funksiyasi) | Explore → ⋮ → Copy to property |
| 6 | **What's new** sahifasini o'qib, shu papka `changelog.md`ni yangilash | /answer/9164320 |
| 7 | Access: kimda qaysi rol (Tasks/Ask Advisor ko'rinishi rolga bog'liq) | Admin → Property access management |

## Deploy/kod o'zgarganda

- `base.html`dagi gtag bloki o'zgarsa: Realtime + DebugView; `allow_google_signals/allow_ad_personalization_signals`
  qarori hujjatlashtirilgan (consent… §2); uzexam testi `apps/dashboard/tests_metrica.py` bor.
- Yangi tashqi havola/CTA qo'shilsa: UTM standart (utm… §5) — medium faqat ro'yxatdan.
- Server-side event qo'shilsa: `/debug/mp/collect` bilan sinov; `session_id`+`engagement_time_msec` (mp… §1).
- Yangi hostname (subdomen) ochilsa: hostname Include filtri ro'yxatiga qo'shish — aks holda eventlar bloklanadi (filters §4).

# cross_tool — bir nechta vositaga tegishli mavzular (UTM-matritsa, CDN, Telegram, egalik/bildirishnomalar)

> **Holat: 2026-11-08.** Bu papka 6 vosita-papkasi (GSC, GA4, Bing, Yandex Webmaster, Metrika, AI/GEO) o'rtasida takrorlanadigan yoki
> bir-biriga zid bo'lib qolgan mavzularning **yagona manbasi**. Qoida: vosita-papkalari o'z jadvalini yozmaydi, shu yerga havola beradi.
> Manbalar — har faylda; `manifest.json` (url, title, topic_file, fetched_at, sha256, read_depth, kind, hash_of).

| Fayl | Nima |
|---|---|
| [utm-standard.md](utm-standard.md) | **Yagona UTM-matritsa**: source × medium → GA4 kanal / Metrika tur; saytlararo, Telegram kanal/bot/Mini App, email, QR, cpc, ilova; admin UTM-generator select-ro'yxati shundan |
| [bunzy-blog-roi.md](bunzy-blog-roi.md) | **Bunzy (AI blog-yozuvchi) foydasi**: 20 post, GSC 7 klik/hafta vs qo'llanma 316; verdikt past ROI, postlar bilan nima qilish, oylik qayta o'lchov. Bizda CDN yo'q (nginx to'g'ridan-to'g'ri) |
| [telegram-attribution.md](telegram-attribution.md) | Telegram (bot, kanal, **Mini App**) → GA4/Metrika: in-app webview referer bermaydi → Direct; `t.me` vs `telegram`; `?start=`/`tgWebAppStartParam` → UTM qoidasi; EduStats @TalabaOvvoziBot; Metrika «Переход в мессенджер» |
| [ownership-and-notifications.md](ownership-and-notifications.md) | 3 vosita × 3 domen: qaysi email/Telegram xabari harakat talab qiladi; DNS-TXT tasdiq-tokenlari va egalar inventari (CDN/DNS o'zgarganda yo'qoladi); begona egalar auditi |
| [changelog.md](changelog.md) | Papka jurnali |

## Egasining savollariga javob
- «UTM'lar professional bo'lsin: edustats → uzexam qancha, ChatGPT'dan kelyaptimi» → [utm-standard.md](utm-standard.md) + AI-host ro'yxati
  `../ai_search_geo/analytics-attribution.md` §6 + o'lchov §7.
- «Bunzy qo'shdim — foydasi tegyaptimi» → [bunzy-blog-roi.md](bunzy-blog-roi.md) §1 (fakt va verdikt), §3 (qayta o'lchov).
- «Bot/Mini App trafigi qayerda» → [telegram-attribution.md](telegram-attribution.md).

## Yangilash
`python3 -I ../tools/sync_docs.py cross_tool` — rasmiy sahifalar; jonli faktlar (nginx, GSC) — dushanba marshruti (`../README.md`).

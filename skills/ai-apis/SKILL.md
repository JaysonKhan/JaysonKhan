---
name: ai-apis
description: AI provayderlar (Claude/Anthropic, Gemini, xAI Grok, DeepSeek, OpenAI, OpenRouter, ElevenLabs) hujjatlarining lokal bilim bazasi — narxlar, prompt caching, Batch API, structured output, tool'lar, limitlar, deprecation'lar. AI-chaqiruv kodini yozish/o'zgartirish, model tanlash, AI xarajatini kamaytirish, provayder xati («cache hit rate low» va h.k.) yoki yangi API imkoniyati haqida savol bo'lganda ishlat. Yangilash: tools/sync_docs.py.
---

# AI provayder hujjatlari (JaysonServer)

Bilim bazasi shu skill papkasining o'zi: `/Users/mac/Documents/Skills/ai-apis/` (egasi 10-18: barcha shu kabi skill'lar
`~/Documents/Skills/` da turadi, `~/.claude/skills/<nom>` — unga symlink). Git'siz, uzexam/edustats/vaygo uchun umumiy.

| Papka | Manba |
|---|---|
| `claude_api/` | https://platform.claude.com/docs (llms.txt) |
| `gemini_api/` | https://aistudio.google.com/docs, https://ai.google.dev/gemini-api/docs |
| `grok_api/` | https://docs.x.ai |
| `deepseek_api/` | https://api-docs.deepseek.com |
| `openai_api/` | https://developers.openai.com/api/docs |
| `openrouter_api/` | https://openrouter.ai/docs (llms.txt) — UzExam AI Slides shu orqali (`content_import/openrouter.py`) |
| `elevenlabs_api/` | https://elevenlabs.io/docs (llms.txt — indekslar indeksi), https://elevenlabs.io/pricing/api — UzExam ovoz: mentor TTS (Eleven v4), STT (Scribe) |
| `USAGE-AUDIT.md` | bizning kodda har AI-chaqiruv joyi va tejash tavsiyalari |

Har provayder papkasida: `README.md` (indeks + «UzExam uchun eng muhim»), mavzu fayllari, `manifest.json`
(o'qilgan har sahifa: url, sarlavha, mavzu-fayli, sana, hash), `changelog.md`.

## Qachon nima qilish

1. AI-chaqiruvga tegishdan OLDIN o'sha provayderning `README.md` va kerakli mavzu faylini o'qi (narx, caching,
   batch, structured output parametrlari — xotiradan emas, shu yerdan).
2. Fayldagi «as of» sanasi 30 kundan eski bo'lsa yoki egasi provayder xatini keltirsa — avval yangilash (pastda).
3. Loyiha qoidalari bekor bo'lmaydi: uzexam'da har pullik chaqiruv `meter_call` bilan, kesh-tokenlar ham
   (`cache_read_tokens` / `cache_write_tokens`) yozilsin; narx `ai_bench.TTT_PRICES`da (ovoz — `assistant/voice_pricing.py`).
4. Hujjatda topilmagan fakt — taxmin qilinmaydi; rasmiy sahifani WebFetch bilan o'qib, keyin faylga qo'shiladi.

## Yangilash tartibi

```bash
python3 /Users/mac/Documents/Skills/ai-apis/tools/sync_docs.py            # hammasi yoki: ... claude_api
```
Chiqish: YANGI / O'ZGARGAN / YO'QOLGAN sahifalar (`tools/last_report.json`). Har biri uchun: sahifani o'qi →
mavzu faylini yangila → `manifest.json` (fetched_at, sha256) → provayder `changelog.md`ga sana bilan qisqa qayd →
README'dagi «UzExam uchun eng muhim» o'zgargan bo'lsa egasiga ayt. Tugagach:
```bash
python3 /Users/mac/Documents/Skills/ai-apis/tools/sync_docs.py --baseline
```
Ko'p sahifa o'zgargan bo'lsa — parallel agentlar, faqat `model: "opus"` (egasi qoidasi), har biri o'z papkasida.

## Mualliflik

Fayllar — o'z so'zimiz bilan qisqa konspekt + manba-havola; sahifalar so'zma-so'z ko'chirilmaydi.

## Joriy xulosalar

Umumiy jadval: `/Users/mac/Documents/Skills/ai-apis/README.md` («Eng muhim xulosalar») — har ishdan oldin o'qi.

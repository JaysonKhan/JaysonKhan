# Gemini — managed agentlar, Deep Research, robotics, AI Studio va boshqa sahifalar

UzExam uchun ikkinchi darajali; qisqa ma'lumotnoma.

## Managed agents (Public Preview, Interactions API)
- Bitta chaqiruv Google hostidagi izolyatsiyalangan Linux sandbox ochadi: kod bajarish, fayllar, web.
- **Antigravity agent** `antigravity-preview-09-2026` (default model **2026-11-12 dan `gemini-4-hydrogen`**, avval 3.8 Flash; sozlanadi). `-05-2026` 2026-10-05 da o'chgan;
  09-2026 da tool nomlari PascalCase va qator-oralig'i bilan tahrir (`replace_file_content`, `view_file`, `grep_search` ...).
- Narx: faqat model tokenlari + tool'lar; bitta interaction odatda **100k–3M token**; preview davrida environment compute bepul.
  Tarmoq default ochiq — `network` allowlist bilan cheklang. `background=true` majburiy.
- 2026-10-27 dan Gemini API CLI orqali ham: `gemini-api agent run --agent ... --background` (sdks-api-versions.md).
- Environments (snapshot, oldindan o'rnatilgan dasturlar), agent hooks, agent credentials, custom agents API'lari.

## Deep Research
- `deep-research-preview-04-2026` (tez, UI'ga stream), `deep-research-max-preview-04-2026` (to'liq). `deep-research-pro-preview-12-2025`
  **2026-10-23 da o'chirilgan**. Bir necha daqiqa ishlaydi; `background=True` (+ stream uchun `stream=True`). Narx — standart token + tool narxi.

## Robotics
- `gemini-robotics-er-2-preview`, `...-er-2-streaming-preview` (Live API orqali); 1.6 preview 2026-08-31 da o'chgan.
  Narx $1/$5 (2027 dan 2×).

## AI Studio
- Build mode (vibe coding), full-stack ilovalar, Android ilova yaratish, deploy (Google Cloud Starter Tier: 2 ta full-stack ilova),
  Agents playground. AI Studio UI'dan foydalanish bepul.
- `https://aistudio.google.com/docs` — JS SPA; mazmunan ai.google.dev/gemini-api/docs bosh sahifasini ko'rsatadi.

## Boshqa
- Fine-tuning Gemini API va AI Studio'da **yo'q** (faqat Enterprise Agent Platform). LearnLM alohida model emas — 2.5 dan boshlab Gemini'ga qo'shilgan (ta'lim uchun).
- Integratsiya misollari: LangGraph, CrewAI, LlamaIndex, Vercel AI SDK, Temporal; partner integration; Workspace.
- Gemini for research (akademik dastur).

## Decisions API + Gemini Decision 1 (2026-11-11)
- `gemini-decision-1`: bitta prefill o'tishda matn/rasm/video/audio/PDF ustida yozilgan savollarga **kalibrlangan ehtimol** qaytaradi,
  **0 output token**. Turlar: ha/yo'q (0.01–0.99 + ishonch), bitta tanlov (2–255 variant), rubrika (2–255 daraja, kutilgan ball).
  Bir so'rovda ≤ 1,000 savol, umumiy kirish ≤ 262,144 token. SDK `client.decisions.create(...)`, v1beta.
- Narx: kirish **$0.10/1M** (umumiy kirish bir marta, har savol o'z ko'rsatma tokenlarini qo'shadi), output yo'q; caching va Batch yo'q.
- Rate limit: Free 200 RPM / 50k TPM / 10k RPD; Tier 1 1,500 / 1M / 50k; Tier 2 5,000 / 4M / cheksiz; Tier 3 15,000 / 10M / cheksiz.
- UzExam uchun nomzod: yopiq tasniflar (moderatsiya-triaj, mavzu/daraja yorlig'i, ha/yo'q tekshiruvlar) — hozirgi LLM-tasniflardan
  ancha arzon bo'lishi mumkin; A/B kerak.

## Sources
- https://aistudio.google.com/docs/decisions-api
- https://aistudio.google.com/docs/models/gemini-decision-1
- https://aistudio.google.com/api-reference/decisions
- https://ai.google.dev/gemini-api/docs/agents
- https://ai.google.dev/gemini-api/docs/managed-agents-quickstart
- https://ai.google.dev/gemini-api/docs/antigravity-agent
- https://ai.google.dev/gemini-api/docs/custom-agents
- https://ai.google.dev/gemini-api/docs/agent-environment
- https://ai.google.dev/gemini-api/docs/agent-hooks
- https://ai.google.dev/gemini-api/docs/agent-credentials
- https://ai.google.dev/gemini-api/docs/deep-research
- https://ai.google.dev/gemini-api/docs/robotics-overview
- https://ai.google.dev/gemini-api/docs/aistudio-build-mode
- https://ai.google.dev/gemini-api/docs/aistudio-deploying
- https://ai.google.dev/gemini-api/docs/model-tuning
- https://aistudio.google.com/docs

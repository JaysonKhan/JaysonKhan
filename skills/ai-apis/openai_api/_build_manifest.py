#!/usr/bin/env python3
"""manifest.json yaratuvchi (faqat stdlib).

    python3 _build_manifest.py PAGES.tsv [--date 2026-10-18]

PAGES.tsv: har qatorda `url<TAB>lokal_fayl` (fayl yo'q/bo'sh bo'lsa `url<TAB><TAB>sabab`).
sha256 = bo'shliqlari siqilgan (re.sub(r'\\s+', ' ')) to'liq matn — `tools/sync_docs.py` `.md`/.txt URL'lar uchun
xuddi shunday hisoblaydi, shuning uchun qiymatlar mos keladi. `topic_file` — shu sahifa ishlatilgan mavzu fayli
(faqat yuklangan, mavzuga kirmagan sahifalar uchun null).
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOCS = 'https://developers.openai.com/api/docs/'

TOPICS = {
    'models-and-pricing.md': ['pricing', 'models', 'models/all', 'models/compare', 'guides/model-selection',
                              'guides/latest-model', 'guides/latest-model/gpt-6.2-astra', 'guides/latest-model/gpt-6-astra',
                              'guides/latest-model/gpt-5.6', 'guides/csam-classifier',
                              'models/*'],
    'prompt-caching.md': ['guides/prompt-caching', 'guides/prompt-caching/diagnostics', 'guides/keep-prefix-unchanged', 'guides/upgrading-to-gpt-5p6-sol',
                          'guides/deployment-checklist', 'guides/your-data'],
    'batch-and-flex.md': ['guides/batch', 'guides/flex-processing', 'guides/fast-mode', 'guides/priority-processing', 'guides/ultrafast-mode',
                          'guides/background', 'guides/cost-optimization', 'ref:resources/batches/methods/create'],
    'responses-api.md': ['guides/migrate-to-responses', 'guides/conversation-state', 'guides/streaming-responses',
                         'guides/websocket-mode', 'guides/compaction', 'guides/token-counting',
                         'guides/production-best-practices', 'guides/latency-optimization',
                         'ref:resources/responses/methods/create', 'ref:resources/chat',
                         'ref:resources/chat/subresources/completions/methods/create'],
    'structured-outputs.md': ['guides/structured-outputs'],
    'tools.md': ['guides/tools', 'guides/function-calling', 'guides/tools-web-search', 'guides/tools-file-search',
                 'guides/tools-code-interpreter', 'guides/tools-tool-search', 'guides/tools-shell',
                 'guides/tools-connectors-mcp', 'guides/tools-computer-use', 'guides/tools-image-generation',
                 'guides/tools-skills', 'guides/tools-programmatic-tool-calling', 'guides/images-vision'],
    'reasoning.md': ['guides/reasoning'],
    'realtime-voice.md': ['guides/audio', 'guides/live', 'guides/realtime', 'guides/realtime-conversations',
                          'guides/realtime-vad', 'guides/voice-webrtc', 'guides/transcription', 'guides/speech-to-text',
                          'guides/text-to-speech', 'guides/voice-latency-cost'],
    'images.md': ['guides/image-generation', 'guides/image-cost-calculator'],
    'embeddings-moderation.md': ['guides/embeddings', 'guides/moderation', 'guides/decisions', 'guides/file-inputs',
                                 'guides/retrieval'],
    'rate-limits-errors.md': ['guides/rate-limits', 'guides/error-codes', 'guides/spend-limits', 'guides/chatgpt-api-credits'],
    'agents-sdk.md': ['guides/agents', 'guides/agents/sdk', 'guides/agents/quickstart', 'guides/agents/models',
                      'guides/agents/running-agents', 'guides/agents/guardrails-approvals', 'guides/agents/sandboxes',
                      'guides/agents/define-agents', 'guides/agents/orchestration', 'guides/agents/results',
                      'guides/agents/integrations-observability', 'guides/agents-api/overview',
                      'guides/agents-api/observability', 'guides/agents-api/sessions'],
    'deprecations.md': ['deprecations'],
    'changelog.md': ['changelog'],
    'README.md': ['idx:llms.txt', 'idx:api/llms.txt', 'idx:api/docs/llms.txt', 'idx:api/reference/llms.txt'],
}


def slug(url: str) -> str:
    if url.endswith('llms.txt'):
        return 'idx:' + url.split('developers.openai.com/', 1)[1]
    if url.startswith(DOCS):
        return url[len(DOCS):].removesuffix('.md')
    if url.startswith('https://developers.openai.com/api/reference/') and url.endswith('.md'):
        return 'ref:' + url.split('/api/reference/', 1)[1].removesuffix('.md')
    return 'idx:' + url.split('developers.openai.com/', 1)[1]


def topic_for(s: str):
    for topic, keys in TOPICS.items():
        for key in keys:
            if s == key or (key.endswith('/*') and s.startswith(key[:-1])):
                return topic
    return None


def main(argv):
    tsv = Path(argv[0])
    date = argv[argv.index('--date') + 1] if '--date' in argv else '2026-10-18'
    rows = []
    for line in tsv.read_text().splitlines():
        url, path, *reason = line.split('\t') + ['']
        s = slug(url)
        row = {'url': url, 'title': None, 'topic_file': topic_for(s), 'fetched_at': date, 'sha256': None}
        if path and Path(path).is_file() and Path(path).stat().st_size:
            body = Path(path).read_text(encoding='utf-8', errors='replace')
            m = re.search(r'^#\s+(.+)$', body, re.M)
            row['title'] = m.group(1).strip() if m else s
            row['sha256'] = hashlib.sha256(re.sub(r'\s+', ' ', body).strip().encode()).hexdigest()
        else:
            row['reason'] = (reason[0] if reason and reason[0] else 'fetch failed')
        rows.append(row)
    rows.sort(key=lambda r: (r['topic_file'] is None, r['topic_file'] or '', r['url']))
    (HERE / 'manifest.json').write_text(json.dumps(rows, indent=1, ensure_ascii=False) + '\n')
    used = sum(1 for r in rows if r['topic_file'])
    print(f'{len(rows)} sahifa, {used} tasi mavzu fayllarida ishlatilgan, {sum(1 for r in rows if not r["sha256"])} xeshsiz')


if __name__ == '__main__':
    main(sys.argv[1:])

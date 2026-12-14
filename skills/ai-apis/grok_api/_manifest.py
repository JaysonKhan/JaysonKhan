#!/usr/bin/env python3
"""Build manifest.json for the Grok KB from locally fetched docs.x.ai `.md` pages.

Usage: python3 -I _manifest.py PAGES_DIR URLS_FILE OUT_JSON
PAGES_DIR holds files named like the URL path with '/' -> '__' (e.g. developers__pricing.md).
sha256 = sha256 of the page markdown with all whitespace collapsed to single spaces.
"""
import hashlib, json, os, re, sys

TOPICS = [  # first matching substring wins
    ('/developers/models', 'models-and-pricing.md'),
    ('/prompt-caching', 'caching.md'), ('batch', 'batch.md'), ('deferred', 'batch.md'), ('/async', 'batch.md'),
    ('structured-outputs', 'structured-output.md'), ('function-calling', 'function-calling.md'),
    ('/tools/image-generation', 'multimodal.md'), ('/tools/', 'tools-search.md'), ('collections', 'tools-search.md'),
    ('chat-with-files', 'tools-search.md'), ('reasoning', 'reasoning.md'), ('multi-agent', 'latency-and-advanced.md'),
    ('/audio/', 'voice.md'), ('inference/voice', 'voice.md'), ('/images/', 'multimodal.md'), ('/video/', 'multimodal.md'),
    ('imagine', 'multimodal.md'), ('/files', 'multimodal.md'), ('inference/images', 'multimodal.md'),
    ('inference/videos', 'multimodal.md'), ('rate-limits', 'rate-limits-errors.md'), ('debugging', 'rate-limits-errors.md'),
    ('regions', 'regions-and-data.md'), ('faq/security', 'regions-and-data.md'), ('migration', 'models-and-pricing.md'),
    ('/models', 'models-and-pricing.md'), ('pricing', 'models-and-pricing.md'), ('cost-tracking', 'models-and-pricing.md'),
    ('grok-4-7', 'models-and-pricing.md'), ('release-notes', 'changelog.md'), ('streaming', 'latency-and-advanced.md'),
    ('priority', 'latency-and-advanced.md'), ('websocket', 'latency-and-advanced.md'),
    ('compaction', 'latency-and-advanced.md'), ('best-practices', 'reasoning.md'),
]


def topic(url):
    for key, name in TOPICS:
        if key in url:
            return name
    return 'compatibility.md'


def main(pages_dir, urls_file, out_json):
    rows = []
    for url in [u.strip() for u in open(urls_file) if u.strip()]:
        name = url.replace('https://docs.x.ai/', '').replace('/', '__')
        path = os.path.join(pages_dir, name)
        if url.endswith('/llms.txt'):
            path = os.path.join(pages_dir, '..', 'llms.txt')
        row = {'url': url, 'title': None, 'topic_file': 'README.md' if url.endswith('llms.txt') else topic(url),
               'fetched_at': '2026-10-18', 'sha256': None}
        try:
            text = open(path, encoding='utf-8').read()
            if len(text.strip()) < 200:
                row['reason'] = 'page body nearly empty (stub)'
            head = re.search(r'^# (.+)$', text, re.M)
            row['title'] = head.group(1).strip() if head else text.splitlines()[0].lstrip('# ').strip()
            row['sha256'] = hashlib.sha256(re.sub(r'\s+', ' ', text).strip().encode()).hexdigest()
        except OSError as exc:  # record, do not hide
            row['reason'] = f'not fetched: {exc.__class__.__name__}'
        rows.append(row)
    json.dump(rows, open(out_json, 'w'), ensure_ascii=False, indent=1)
    print(len(rows), 'rows;', sum(1 for r in rows if r['sha256'] is None), 'without hash')


if __name__ == '__main__':
    main(*sys.argv[1:4])

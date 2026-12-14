#!/usr/bin/env python3
"""AI-provayder hujjatlari o'zgarganini aniqlash (faqat stdlib).

    python3 docs/ai_apis/tools/sync_docs.py                 # hammasi
    python3 docs/ai_apis/tools/sync_docs.py claude_api      # bitta provayder
    python3 docs/ai_apis/tools/sync_docs.py --baseline      # joriy holatni asos qilib yozish

Har provayderning `manifest.json`dagi sahifalarni va indeks-sahifadagi (llms.txt / docs bosh sahifasi) havolalarni
yuklaydi, HTML'dan matnni ajratib, bo'shliqlarni siqib sha256 hisoblaydi va `tools/state.json`dagi oldingi qiymat
bilan solishtiradi. Natija: YANGI / O'ZGARGAN / YO'QOLGAN sahifalar ro'yxati — shu sahifalar qayta o'qilib, mavzu
fayllari, manifest va changelog.md yangilanadi (SKILL.md: «Yangilash tartibi»).

Eslatma: manifest'dagi `sha256` agent o'qigan matndan, bu yerdagisi xom HTML-matndan — ular bir-biriga teng
bo'lishi shart emas; solishtirish faqat shu vositaning o'z holati (`state.json`) bilan.
"""
from __future__ import annotations

import hashlib
import html.parser
import json
import re
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / 'tools' / 'state.json'
INDEXES = {
    'claude_api': ['https://platform.claude.com/llms.txt', 'https://platform.claude.com/docs/en/home'],
    # 2026-10-29: `ai.google.dev/llms.txt` 404 — haqiqiy indekslar docs/llms.txt (qo'llanmalar) va api/llms.txt (referens).
    'gemini_api': ['https://ai.google.dev/gemini-api/docs/llms.txt', 'https://ai.google.dev/api/llms.txt',
                   'https://ai.google.dev/gemini-api/docs', 'https://aistudio.google.com/docs',
                   # 2026-11-17: hujjatlar aistudio.google.com/docs/*.md ga ko'chdi (ai.google.dev → 301).
                   'https://aistudio.google.com/llms.txt'],
    'grok_api': ['https://docs.x.ai/llms.txt', 'https://docs.x.ai/overview'],
    'deepseek_api': ['https://api-docs.deepseek.com/'],
    'openai_api': ['https://developers.openai.com/llms.txt', 'https://developers.openai.com/api/docs'],
    # 2026-10-29: `_llms/docs.txt` va `_llms/api-reference.txt` 404 — yagona indeks `docs/llms.txt` (519 havola);
    # butun hujjat bitta faylda `docs/llms-full.txt`, sayt-indeksi `openrouter.ai/llms.txt` (pricing.md, per-model llms.txt).
    # 2026-11-17: sub-indekslar yana 200 qaytaradi va `docs/llms.txt`da yo'q sahifalarni beradi — uchalasi ham kuzatiladi.
    'openrouter_api': ['https://openrouter.ai/docs/llms.txt', 'https://openrouter.ai/docs/_llms/docs.txt',
                       'https://openrouter.ai/docs/_llms/api-reference.txt'],
    # 2026-11-17: `docs/llms.txt` — indekslar indeksi (bo'lim-indekslarga havola). Faqat bizga kerakli bo'limlar:
    # overview (modellar, TTS/STT), haftalik changelog, TTS va STT referensi. Agents/Creative/Music kuzatilmaydi.
    'elevenlabs_api': ['https://elevenlabs.io/docs/overview/llms.txt', 'https://elevenlabs.io/docs/changelog/llms.txt',
                       'https://elevenlabs.io/docs/api-reference/text-to-speech/llms.txt',
                       'https://elevenlabs.io/docs/api-reference/speech-to-text/llms.txt'],
}
DOMAINS = {
    'claude_api': ('platform.claude.com/docs/en/',),
    'gemini_api': ('ai.google.dev/gemini-api/docs', 'aistudio.google.com/docs'),
    'grok_api': ('docs.x.ai/',),
    'deepseek_api': ('api-docs.deepseek.com/',),
    'openai_api': ('developers.openai.com/api/docs',),
    'openrouter_api': ('openrouter.ai/docs/',),
    'elevenlabs_api': ('elevenlabs.io/docs/', 'elevenlabs.io/pricing/api'),
}
UA = 'Mozilla/5.0 (uzexam-docs-sync)'


class _Text(html.parser.HTMLParser):
    SKIP = {'script', 'style', 'nav', 'header', 'footer', 'svg', 'noscript'}

    def __init__(self):
        super().__init__()
        self.parts, self.skip, self.links = [], 0, []

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skip += 1
        if tag == 'a':
            href = dict(attrs).get('href') or ''
            if href:
                self.links.append(href)

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def fetch(url: str) -> tuple[str, list[str]]:
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=30) as resp:
        body = resp.read().decode('utf-8', 'replace')
    if url.endswith('.txt') or not body.lstrip().startswith('<'):
        return re.sub(r'\s+', ' ', body).strip(), re.findall(r'https?://[^\s)\]>"]+', body)
    parser = _Text()
    parser.feed(body)
    return re.sub(r'\s+', ' ', ' '.join(parser.parts)).strip(), parser.links


def absolute(base: str, href: str) -> str:
    from urllib.parse import urldefrag, urljoin
    return urldefrag(urljoin(base, href))[0].rstrip('/')


def provider_urls(name: str) -> set[str]:
    urls = set()
    manifest = ROOT / name / 'manifest.json'
    if manifest.exists():
        urls |= {row['url'].rstrip('/') for row in json.loads(manifest.read_text()) if row.get('url')}
    for index in INDEXES[name]:
        try:
            _, links = fetch(index)
        except Exception as exc:  # noqa: BLE001 — indeks yetmasa manifest bilan davom etamiz
            print(f'  ! indeks {index}: {exc}', file=sys.stderr)
            continue
        for link in links:
            url = absolute(index, link)
            if any(d in url for d in DOMAINS[name]):
                urls.add(url)
    return urls


def check(name: str, state: dict) -> dict:
    old = state.get(name, {})
    urls = sorted(provider_urls(name))

    def one(url):
        try:
            text, _ = fetch(url)
            return url, hashlib.sha256(text.encode()).hexdigest()
        except Exception as exc:  # noqa: BLE001
            return url, f'error:{type(exc).__name__}'
    with ThreadPoolExecutor(max_workers=6) as pool:
        new = dict(pool.map(one, urls))
    added = [u for u in new if u not in old]
    changed = [u for u in new if u in old and old[u] != new[u] and not new[u].startswith('error:')]
    removed = [u for u in old if u not in new]
    errors = [u for u, h in new.items() if h.startswith('error:')]
    return {'hashes': new, 'added': added, 'changed': changed, 'removed': removed, 'errors': errors}


def main(argv):
    baseline = '--baseline' in argv
    names = [a for a in argv if not a.startswith('--')] or list(INDEXES)
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    report = {'checked_at': time.strftime('%Y-%m-%d %H:%M'), 'providers': {}}
    for name in names:
        print(f'== {name}')
        result = check(name, state)
        for key in ('added', 'changed', 'removed', 'errors'):
            if result[key]:
                print(f'  {key}: {len(result[key])}')
                for url in result[key][:40]:
                    print(f'    {url}')
        if not any(result[k] for k in ('added', 'changed', 'removed')):
            print('  o\'zgarish yo\'q')
        report['providers'][name] = {k: result[k] for k in ('added', 'changed', 'removed', 'errors')}
        if baseline or not state.get(name):
            state[name] = {u: h for u, h in result['hashes'].items() if not h.startswith('error:')}
    STATE.write_text(json.dumps(state, indent=1, sort_keys=True))
    (ROOT / 'tools' / 'last_report.json').write_text(json.dumps(report, indent=1, ensure_ascii=False))
    if not baseline:
        print('Holat yangilanmadi (o\'zgarishlarni o\'qib bo\'lgach: --baseline).')


if __name__ == '__main__':
    main(sys.argv[1:])

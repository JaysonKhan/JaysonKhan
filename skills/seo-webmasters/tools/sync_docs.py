#!/usr/bin/env python3
"""seo-webmasters bilim bazasi: manba-sahifalar o'zgarganini aniqlash (faqat stdlib; ai-apis/tools/sync_docs.py bilan bir xil yondashuv).

    python3 /Users/mac/Documents/Skills/seo-webmasters/tools/sync_docs.py                        # 7 papka ham
    python3 /Users/mac/Documents/Skills/seo-webmasters/tools/sync_docs.py google_search_console   # bitta (yoki bir nechta) papka
    python3 /Users/mac/Documents/Skills/seo-webmasters/tools/sync_docs.py --baseline              # o'qib bo'lgach joriy holatni asos qilib yozish
    python3 /Users/mac/Documents/Skills/seo-webmasters/tools/sync_docs.py --links                 # faqat .md ichidagi nisbiy havolalar mavjudligi
    python3 /Users/mac/Documents/Skills/seo-webmasters/tools/sync_docs.py --schema                # faqat manifest sxemasi (minimal umumiy maydonlar)
    python3 /Users/mac/Documents/Skills/seo-webmasters/tools/sync_docs.py --dry                   # tarmoqsiz: manifest bo'yicha nechta URL tekshiriladi

Har papkaning `manifest.json`idagi sahifalarni (ro'yxat yoki {'pages': [...]} — yandex_webmaster) va INDEXES'dagi rasmiy indeks-sahifalardan
(GSC «All reports»/updates/blog, GA4 «What's new», Bing bloglari + indexnow.org, Вебмастер llms.txt + blog, Metrika ikki llms.txt + changelog,
AI-crawler sahifalari) DOMAINS'ga mos havolalarni yig'adi, HTML'dan matnni ajratib (<article>/<main>, bo'lmasa <body>; script/style/nav/footer
tashlanadi), bo'shliqlarni siqib sha256 hisoblaydi va `tools/state.json`dagi oldingi qiymat bilan solishtiradi. Natija: YANGI / O'ZGARGAN /
YO'QOLGAN / XATO sahifalar (`tools/last_report.json`) — shu sahifalar qayta o'qilib, mavzu-fayllar, manifest va changelog.md yangilanadi
(SKILL.md «Yangilash tartibi»). Birinchi yurish = asos. Alohida sahifadagi tarmoq-xato yakuniy emas — faqat `errors` ro'yxatida chiqadi.

O'tkazib yuboriladi: `hash_of` ichida «Chrome» bo'lgan JS-sahifalar (Bing help, OpenAI help — Chrome'da qo'lda, `bing_webmaster_tools/snapshots/`),
`kind: live` / `our-data…` (kabinet-sahifalar, hujjat emas), http bo'lmagan yozuvlar. Eslatma: manifest'dagi `sha256` agent o'qigan matndan
(papkalarda usullar turlicha), bu yerdagisi xom HTML-matndan — ular teng bo'lishi shart emas; solishtirish faqat shu vositaning o'z holati bilan.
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
from urllib.parse import urldefrag, urljoin, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / 'tools'
STATE = TOOLS / 'state.json'
FOLDERS = ['google_search_console', 'google_analytics_4', 'bing_webmaster_tools', 'yandex_webmaster',
           'yandex_metrika', 'ai_search_geo', 'cross_tool']
# Rasmiy indeks-sahifalar (2026-11-08 da hammasi 200). Havolalari DOMAINS'ga mos kelsa tekshiruv ro'yxatiga qo'shiladi; indeksning o'zi ham xeshlanadi.
INDEXES = {
    'google_search_console': [
        'https://support.google.com/webmasters/topic/9456557',        # All reports and tools
        'https://support.google.com/webmasters/answer/9133276',       # Reports at a glance
        'https://developers.google.com/search/updates',               # Latest documentation updates
        'https://developers.google.com/search/blog',                  # Search Central blog
    ],
    'google_analytics_4': [
        'https://support.google.com/analytics/answer/9164320',        # What's new in Google Analytics
        'https://support.google.com/analytics/answer/13420269',       # What's new archive
    ],
    'bing_webmaster_tools': [
        'https://blogs.bing.com/webmaster',
        'https://blogs.bing.com/search',
        'https://www.indexnow.org/documentation',
        'https://www.indexnow.org/searchengines.json',
    ],
    'yandex_webmaster': [
        'https://yandex.ru/support/webmaster/ru/llms.txt',            # Spravka indeksi (Diplodoc, .md-versiyalar)
        'https://webmaster.yandex.ru/blog/',
    ],
    'yandex_metrika': [
        'https://yandex.ru/support/metrica/ru/llms.txt',
        'https://yandex.ru/dev/metrika/ru/llms.txt',
        'https://yandex.ru/support/metrica/ru/changelog.md',
    ],
    'ai_search_geo': [
        'https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers',
        'https://developers.openai.com/api/docs/bots',
        'https://docs.perplexity.ai/guides/bots',
    ],
    'cross_tool': [],   # faqat manifest (core.telegram.org, egalik sahifalari)
}
DOMAINS = {
    'google_search_console': ('support.google.com/webmasters/', 'developers.google.com/search/',
                              'developers.google.com/webmaster-tools', 'status.search.google.com/'),
    'google_analytics_4': ('support.google.com/analytics/', 'developers.google.com/analytics/'),
    'bing_webmaster_tools': ('blogs.bing.com/', 'indexnow.org/', 'learn.microsoft.com/en-us/bingwebmaster',
                             'learn.microsoft.com/en-us/clarity'),
    'yandex_webmaster': ('yandex.ru/support/webmaster/', 'webmaster.yandex.ru/blog/', 'yandex.ru/dev/webmaster/'),
    'yandex_metrika': ('yandex.ru/support/metrica/', 'yandex.ru/dev/metrika/'),
    'ai_search_geo': ('developers.google.com/search/docs/crawling-indexing/', 'developers.openai.com/api/docs/',
                      'docs.perplexity.ai/guides/'),
    'cross_tool': (),
}
UA = ('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) '
      'Chrome/130.0 Safari/537.36 (seo-webmasters-docs-sync)')
TIMEOUT = 25
ASSET_EXT = ('.png', '.jpg', '.jpeg', '.gif', '.svg', '.webp', '.ico', '.zip', '.mp4', '.css', '.js', '.woff', '.woff2')
SECONDARY = ('seroundtable.com', 'searchengineland.com', 'searchenginejournal.com', 'ppc.land', 'ppc.world',
             'habr.com', '3dnews', 'unite.ai', 'techwyse', 'seerinteractive', 'tryprofound', 'remoteworkeurope',
             'kod.ru', 'adindex', 'nua.ie', 'sostav.ru', 'blog.click.ru', 'postium.ru', 'seosherpa', 'embryo.com',
             'blog.mean.ceo', 'wikipedia.org', 'metricfixer.com', 'seresa.io')
REQUIRED = ('url', 'title', 'topic_file', 'fetched_at', 'sha256', 'read_depth', 'kind', 'hash_of')


class _Text(html.parser.HTMLParser):
    SKIP = {'script', 'style', 'nav', 'header', 'footer', 'svg', 'noscript', 'button'}

    def __init__(self):
        super().__init__()
        self.main, self.body, self.links, self.in_main, self.skip = [], [], [], 0, 0

    def handle_starttag(self, tag, attrs):
        if tag in ('article', 'main'):
            self.in_main += 1
        if tag in self.SKIP:
            self.skip += 1
        if tag == 'a':
            href = dict(attrs).get('href') or ''
            if href:
                self.links.append(href)

    def handle_endtag(self, tag):
        if tag in ('article', 'main') and self.in_main:
            self.in_main -= 1
        if tag in self.SKIP and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            (self.main if self.in_main else self.body).append(data)


def fetch(url: str) -> tuple[str | bytes, list[str]]:
    """Sahifa → (siqilgan matn yoki binar bayt, havolalar). HTML: <article>/<main> matni, bo'lmasa <body>."""
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Language': 'ru,en;q=0.8'})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        raw = resp.read()
        ctype = resp.headers.get('Content-Type', '')
    is_html = 'html' in ctype or raw.lstrip()[:1] == b'<'
    if not is_html:
        if 'text/' in ctype or 'json' in ctype or url.endswith(('.md', '.txt', '.json')):
            text = raw.decode('utf-8', 'replace')
            text = re.sub(r'^---.*?---\s*', '', text, count=1, flags=re.S)                 # Diplodoc front-matter
            text = re.sub(r'^> \*\*Documentation Index:\*\*.*$', '', text, flags=re.M)
            links = re.findall(r'https?://[^\s)\]>"\'<]+', text) + re.findall(r'\]\(([^)\s]+)\)', text)
            return re.sub(r'\s+', ' ', text).strip(), links
        return raw, []                                                                     # PDF/binar — xom bayt
    parser = _Text()
    parser.feed(raw.decode('utf-8', 'replace'))
    main = ''.join(parser.main)
    text = main if main.strip() else ''.join(parser.body)
    return re.sub(r'\s+', ' ', text).strip(), parser.links


def digest(payload: str | bytes) -> str:
    return hashlib.sha256(payload if isinstance(payload, bytes) else payload.encode()).hexdigest()


def absolute(base: str, href: str) -> str:
    """Indeks-havolani mutlaq URL'ga keltiradi: fragment va query tashlanadi (?hl=, ?ref_topic=), oxirgi '/' olinadi."""
    href = href.strip()
    if not href or href.startswith(('mailto:', 'javascript:', 'tel:', '#', 'data:')):
        return ''
    url = urldefrag(urljoin(base, href))[0]
    parts = urlsplit(url)
    if parts.scheme not in ('http', 'https'):
        return ''
    return urlunsplit((parts.scheme, parts.netloc, parts.path, '', '')).rstrip('/')


def load_manifest(folder: str) -> list[dict]:
    p = ROOT / folder / 'manifest.json'
    if not p.exists():
        return []
    data = json.loads(p.read_text(encoding='utf-8'))
    rows = data['pages'] if isinstance(data, dict) else data
    return [r for r in rows if isinstance(r, dict)]


def normalize(row: dict) -> dict:
    """Papkalar manifest'ini minimal umumiy sxemaga keltiradi (yetishmagan maydonlarga default)."""
    url = (row.get('url') or '').strip()
    out = dict(row)
    out['url'] = url
    out.setdefault('title', '')
    out.setdefault('topic_file', '')
    out.setdefault('fetched_at', '')
    out.setdefault('sha256', None)
    out.setdefault('read_depth', 'full' if out.get('sha256') else 'none')
    if not out.get('kind'):
        if not url.startswith('http'):
            out['kind'] = 'live'
        elif any(d in url for d in SECONDARY):
            out['kind'] = 'secondary'
        elif url.endswith(('llms.txt', 'searchengines.json')):
            out['kind'] = 'index'
        else:
            out['kind'] = 'official'
    if not out.get('hash_of'):
        note = (out.get('note') or '') + (out.get('reason') or '')
        out['hash_of'] = 'body.innerText (Chrome)' if 'Chrome' in note else ('raw' if url.lower().endswith('.pdf') else 'text')
    return out


def folder_urls(name: str, with_index: bool = True) -> dict:
    """Tekshiriladigan URL'lar: manifest (Chrome/live/our-data'siz) + INDEXES havolalari (DOMAINS bo'yicha)."""
    rows = [normalize(r) for r in load_manifest(name)]
    web = [r for r in rows if r['url'].startswith('http')]
    skipped = sorted({r['url'].rstrip('/') for r in web if 'Chrome' in r['hash_of']})
    urls = {r['url'].rstrip('/') for r in web if 'Chrome' not in r['hash_of']
            and r['kind'] != 'live' and not str(r['kind']).startswith('our-data')}
    from_manifest = len(urls)
    if with_index:
        for index in INDEXES.get(name, []):
            urls.add(index.rstrip('/'))
            try:
                _, links = fetch(index)
            except Exception as exc:  # noqa: BLE001 — indeks yetmasa manifest bilan davom etamiz
                print(f'  ! indeks {index}: {type(exc).__name__}: {exc}', file=sys.stderr)
                continue
            for link in links:
                url = absolute(index, link)
                if (url and url not in skipped and not url.lower().endswith(ASSET_EXT)
                        and any(d in url for d in DOMAINS.get(name, ()))):
                    urls.add(url)
    return {'urls': sorted(urls), 'skipped': skipped, 'from_manifest': from_manifest}


def check(name: str, state: dict, dry: bool = False) -> dict:
    old = state.get(name, {})
    found = folder_urls(name, with_index=not dry)
    res = {'hashes': {}, 'added': [], 'changed': [], 'removed': [], 'errors': [], **found}
    if dry:
        return res

    def one(url):
        try:
            payload, _ = fetch(url)
            return url, digest(payload)
        except Exception as exc:  # noqa: BLE001 — bitta sahifa xatosi yakuniy emas
            return url, f'error:{type(exc).__name__}'
    with ThreadPoolExecutor(max_workers=6) as pool:
        new = dict(pool.map(one, found['urls']))
    res['hashes'] = new
    res['added'] = [u for u in new if u not in old and not new[u].startswith('error:')]
    res['changed'] = [u for u in new if u in old and old[u] != new[u] and not new[u].startswith('error:')]
    res['removed'] = [u for u in old if u not in new]
    res['errors'] = [u for u, h in new.items() if h.startswith('error:')]
    return res


def check_schema() -> int:
    bad = 0
    for folder in FOLDERS:
        for row in load_manifest(folder):
            missing = [k for k in REQUIRED if k not in row]
            if missing:
                bad += 1
                print(f'  {folder}: {row.get("url", "?")[:80]} — yo\'q: {", ".join(missing)}')
    print(f'schema: {bad} qator minimal sxemadan tashqari (normalize() default beradi)')
    return bad


LINK = re.compile(r'\]\(([^)\s]+?)(?:#[^)]*)?\)')


def check_links() -> int:
    bad = 0
    for md in sorted(ROOT.rglob('*.md')):
        if '.archive' in md.parts:
            continue
        for target in LINK.findall(md.read_text(encoding='utf-8')):
            if target.startswith(('http://', 'https://', 'mailto:')) or target.startswith('`'):
                continue
            if '.' not in target and '/' not in target:   # `[nom](url)` kabi placeholder-misollar
                continue
            if not (md.parent / target).exists():
                bad += 1
                print(f'  {md.relative_to(ROOT)} → {target} (yo\'q)')
    print(f'links: {bad} buzuq nisbiy havola')
    return bad


def main(argv: list[str]) -> None:
    if '--links' in argv:
        sys.exit(1 if check_links() else 0)
    if '--schema' in argv:
        check_schema()
        return
    baseline, dry = '--baseline' in argv, '--dry' in argv
    names = [a for a in argv if not a.startswith('--')] or FOLDERS
    unknown = [n for n in names if n not in FOLDERS]
    if unknown:
        sys.exit(f'noma\'lum papka: {", ".join(unknown)} (bor: {", ".join(FOLDERS)})')
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    report = {'checked_at': time.strftime('%Y-%m-%d %H:%M'), 'baseline': baseline, 'folders': {}}
    for name in names:
        print(f'== {name}', flush=True)
        res = check(name, state, dry)
        print(f'  tekshiriladigan URL: {len(res["urls"])} (manifest {res["from_manifest"]}, indeks orqali '
              f'{len(res["urls"]) - res["from_manifest"]}); Chrome (o\'tkazildi): {len(res["skipped"])}', flush=True)
        if dry:
            continue
        for key in ('added', 'changed', 'removed', 'errors'):
            if res[key]:
                print(f'  {key}: {len(res[key])}')
                for url in res[key][:40]:
                    print(f'    {url}')
        if not any(res[k] for k in ('added', 'changed', 'removed')):
            print('  o\'zgarish yo\'q')
        report['folders'][name] = {k: res[k] for k in ('added', 'changed', 'removed', 'errors', 'skipped')}
        report['folders'][name]['checked'] = len(res['urls'])
        if baseline or not state.get(name):
            state[name] = {u: h for u, h in res['hashes'].items() if not h.startswith('error:')}
    if not dry:
        STATE.write_text(json.dumps(state, indent=1, sort_keys=True))
        (TOOLS / 'last_report.json').write_text(json.dumps(report, indent=1, ensure_ascii=False))
        if not baseline:
            print('Holat yangilanmadi (o\'zgarishlarni o\'qib bo\'lgach: --baseline).')
    check_links()


if __name__ == '__main__':
    main(sys.argv[1:])

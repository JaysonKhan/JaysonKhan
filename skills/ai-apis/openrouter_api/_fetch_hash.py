#!/usr/bin/env python3
"""Fetch OpenRouter doc pages, extract main text, sha256 of whitespace-collapsed text.

Usage: python3 -I _fetch_hash.py URLS_FILE OUT_TEXT_DIR OUT_JSON

deepseek_api/_fetch_hash.py usulining nusxasi. Farqi: OpenRouter `llms.txt` havolalari `.md` (xom markdown) va
`/api/v1/...` (JSON) qaytaradi — bunday javob HTML-parsersiz to'liq «asosiy matn» hisoblanadi; HTML sahifalarda
(`/pricing`, `/docs/faq`) `<main>/<article>` ichi olinadi. Sarlavha: markdown'da birinchi `# ` qatori, HTML'da <title>.
"""
import hashlib, html.parser, json, re, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor

class Main(html.parser.HTMLParser):
    SKIP = {"script", "style", "nav", "footer", "svg", "button"}
    def __init__(self):
        super().__init__(); self.depth = 0; self.skip = 0; self.parts = []; self.title = ""; self._t = False
    def handle_starttag(self, tag, attrs):
        if tag == "title": self._t = True
        if tag in ("article", "main") and self.depth == 0: self.depth = 1; return
        if self.depth:
            if tag in self.SKIP: self.skip += 1
            if tag in ("p", "li", "tr", "h1", "h2", "h3", "h4", "pre", "br", "div"): self.parts.append("\n")
            if tag in ("td", "th"): self.parts.append(" | ")
    def handle_endtag(self, tag):
        if tag == "title": self._t = False
        if self.depth and tag in self.SKIP and self.skip: self.skip -= 1
        if tag in ("article", "main") and self.depth: self.depth = 0
    def handle_data(self, d):
        if self._t: self.title += d
        if self.depth and not self.skip: self.parts.append(d)

def one(url, out_dir):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 uzexam-docs"})
        raw = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
        if raw.lstrip().startswith("<"):
            p = Main(); p.feed(raw)
            text, title = "".join(p.parts), p.title.split("|")[0].strip()
        else:
            text = raw
            m = re.search(r"^#\s+(.+)$", raw, re.M)
            title = m.group(1).strip() if m else ""
        if not text.strip():
            raise ValueError("no main text")
        collapsed = re.sub(r"\s+", " ", text).strip()
        slug = re.sub(r"[^a-z0-9]+", "_", url.split("openrouter.ai")[-1].lower()).strip("_")[:150] or "index"
        open(f"{out_dir}/{slug}.txt", "w").write(re.sub(r"\n\s*\n+", "\n", text))
        return {"url": url, "title": title, "sha256": hashlib.sha256(collapsed.encode()).hexdigest(),
                "chars": len(collapsed), "file": f"{slug}.txt"}
    except Exception as e:  # record, do not hide
        return {"url": url, "title": None, "sha256": None, "reason": str(e)}

def main(urls_file, out_dir, out_json):
    urls = [u.strip() for u in open(urls_file) if u.strip()]
    with ThreadPoolExecutor(max_workers=6) as pool:
        res = list(pool.map(lambda u: one(u, out_dir), urls))
    json.dump(res, open(out_json, "w"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main(*sys.argv[1:4])

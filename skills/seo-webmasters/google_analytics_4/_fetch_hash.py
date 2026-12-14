#!/usr/bin/env python3
"""GA4 bilim bazasi: manba sahifalarni yuklab, asosiy matnning sha256'ini hisoblash (faqat stdlib).

    python3 -I _fetch_hash.py urls.tsv OUT_TEXT_DIR OUT_JSON

urls.tsv: har qator `url<TAB>title<TAB>topic_file[<TAB>kind]`. HTML'dan <article>/<main> (bo'lmasa butun <body>)
matni olinadi, bo'shliqlar siqilib sha256 hisoblanadi; PDF/binar uchun xom baytlar xeshlanadi. Xato (403 va h.k.)
yashirilmaydi — `sha256: null` + `reason`.
"""
import hashlib, html.parser, json, re, sys, urllib.request, datetime

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"


class Main(html.parser.HTMLParser):
    SKIP = {"script", "style", "nav", "footer", "svg", "button", "noscript", "header"}

    def __init__(self):
        super().__init__()
        self.in_main = 0; self.skip = 0; self.parts = []; self.body = []; self.title = ""; self._t = False

    def handle_starttag(self, tag, attrs):
        if tag == "title": self._t = True
        if tag in ("article", "main"): self.in_main += 1
        if tag in self.SKIP: self.skip += 1
        if tag in ("p", "li", "tr", "h1", "h2", "h3", "h4", "pre", "br", "div"):
            (self.parts if self.in_main else self.body).append("\n")

    def handle_endtag(self, tag):
        if tag == "title": self._t = False
        if tag in ("article", "main") and self.in_main: self.in_main -= 1
        if tag in self.SKIP and self.skip: self.skip -= 1

    def handle_data(self, d):
        if self._t: self.title += d
        if self.skip: return
        (self.parts if self.in_main else self.body).append(d)


def main(urls_file, out_dir, out_json):
    res = []
    for line in open(urls_file, encoding="utf-8"):
        if not line.strip() or line.startswith("#"): continue
        cols = line.rstrip("\n").split("\t")
        url, title, topic = cols[0], cols[1], cols[2]
        kind = cols[3] if len(cols) > 3 else "official"
        entry = {"url": url, "title": title, "topic_file": topic, "fetched_at": datetime.date.today().isoformat(),
                 "sha256": None, "kind": kind}
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en"})
            with urllib.request.urlopen(req, timeout=40) as r:
                raw = r.read(); ctype = r.headers.get("Content-Type", ""); final = r.geturl()
            if final.split("#")[0].rstrip("/") != url.split("#")[0].rstrip("/"):
                entry["redirected_to"] = final
            if "html" not in ctype:
                entry["sha256"] = hashlib.sha256(raw).hexdigest(); entry["bytes"] = len(raw); entry["content_type"] = ctype
            else:
                p = Main(); p.feed(raw.decode("utf-8", "replace"))
                text = "".join(p.parts) if "".join(p.parts).strip() else "".join(p.body)
                collapsed = re.sub(r"\s+", " ", text).strip()
                if not collapsed: raise ValueError("bo'sh matn")
                slug = re.sub(r"[^a-z0-9]+", "_", re.sub(r"^https?://", "", url).lower()).strip("_")[:120]
                open(f"{out_dir}/{slug}.txt", "w", encoding="utf-8").write(re.sub(r"\n\s*\n+", "\n", text))
                entry["sha256"] = hashlib.sha256(collapsed.encode()).hexdigest(); entry["chars"] = len(collapsed)
                if not entry["title"]: entry["title"] = p.title.strip()
        except Exception as e:  # qayd qilinadi, yashirilmaydi
            entry["reason"] = str(e)
        res.append(entry)
        print(("OK  " if entry["sha256"] else "ERR "), url, entry.get("chars", entry.get("bytes", "")), entry.get("reason", ""), flush=True)
    json.dump(res, open(out_json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(*sys.argv[1:4])

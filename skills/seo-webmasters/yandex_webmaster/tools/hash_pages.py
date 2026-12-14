import hashlib, json, sys, time, urllib.request, urllib.error, re, html

URLS = [l.strip() for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
out = []
TAG = re.compile(r'<(script|style)[^>]*>.*?</\1>', re.S|re.I)
TAGS = re.compile(r'<[^>]+>')
WS = re.compile(r'\s+')
for u in URLS:
    rec = {"url": u, "http_status": None, "sha256": None, "text_chars": None, "title": None}
    try:
        req = urllib.request.Request(u, headers={"User-Agent": UA, "Accept-Language": "ru,en;q=0.8"})
        with urllib.request.urlopen(req, timeout=25) as r:
            body = r.read()
            rec["http_status"] = r.status
            rec["final_url"] = r.geturl()
        txt = body.decode("utf-8", "replace")
        m = re.search(r'<title[^>]*>(.*?)</title>', txt, re.S|re.I)
        if m: rec["title"] = html.unescape(WS.sub(' ', m.group(1)).strip())[:200]
        clean = WS.sub(' ', TAGS.sub(' ', TAG.sub(' ', txt))).strip()
        rec["text_chars"] = len(clean)
        rec["sha256"] = hashlib.sha256(clean.encode("utf-8")).hexdigest()
    except urllib.error.HTTPError as e:
        rec["http_status"] = e.code
    except Exception as e:
        rec["error"] = str(e)[:120]
    out.append(rec)
    print(rec["http_status"], (rec["title"] or "")[:60], u, flush=True)
    time.sleep(0.7)
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)

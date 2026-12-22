"""On-page SEO audit of Controller Today content pages. Run: python3 seo/audit.py [--md]"""
import glob, html, json, os, re, sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "..", "site")
sys.path.insert(0, ROOT)
from data import ARTICLES

KW = {a["slug"]: a.get("keyword", "") for a in ARTICLES}
STOP = {"the", "a", "an", "of", "for", "to", "and", "in", "vs", "should", "how", "what", "is"}


def norm(t):
    t = html.unescape(t).lower().replace("\u2013", " ").replace("\u2014", " ").replace("-", " ").replace("vs.", "vs")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", t)).strip()


class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.stack = []; s.title = ""; s.h1 = []; s.h2 = []; s.desc = ""; s.canon = ""; s.ld = []
        s.body_text = []; s.body_links = []; s.all_links = []; s.cur = None; s.in_body = 0; s.in_src = 0; s.imgs = []
    def handle_starttag(s, t, a):
        a = dict(a)
        if t == "meta" and a.get("name") == "description": s.desc = a.get("content", "")
        if t == "link" and a.get("rel") == "canonical": s.canon = a.get("href", "")
        if t == "script" and a.get("type") == "application/ld+json": s.cur = "ld"
        if t in ("title", "h1", "h2"): s.cur = t; setattr(s, "_buf", "")
        if t == "div" and "body" in (a.get("class") or "").split(): s.in_body += 1
        elif t == "div" and s.in_body: s.in_body += 1
        if t == "div" and "sources" in (a.get("class") or "").split(): s.in_src = 1
        if t == "a" and a.get("href"):
            s.all_links.append(a["href"])
            if s.in_body or s.in_src: s.body_links.append((a["href"], s.in_src))
        if t == "img": s.imgs.append(a.get("alt"))
    def handle_endtag(s, t):
        if t == "div" and s.in_body: s.in_body -= 1
        if t in ("title", "h1", "h2") and s.cur == t:
            {"title": lambda v: setattr(s, "title", v), "h1": s.h1.append, "h2": s.h2.append}[t](s._buf.strip()); s.cur = None
        if t == "script" and s.cur == "ld": s.cur = None
    def handle_data(s, d):
        if s.cur in ("title", "h1", "h2"): s._buf += d
        if s.cur == "ld": s.ld.append(d)
        if s.in_body: s.body_text.append(d)


pages = {}
for a in ARTICLES:
    p = P(); p.feed(open(os.path.join(SITE, a["slug"] + ".html")).read()); pages[a["slug"]] = (a, p)

inbound = {s: 0 for s in pages}
for s, (a, p) in pages.items():
    for h, src in p.body_links:
        t = h.split("#")[0].replace(".html", "")
        if t in inbound and t != s and not src: inbound[t] += 1

rows = []
for s, (a, p) in pages.items():
    kw = norm(KW.get(s, ""))
    words = " ".join(p.body_text).split()
    first100 = norm(" ".join(words[:100]))
    internal = [h for h, src in p.body_links if not h.startswith("http") and not src]
    external = [h for h, src in p.body_links if h.startswith("http")]
    types = [json.loads(x).get("@type") for x in p.ld]
    slug_tokens = [w for w in kw.split() if w not in STOP]
    checks = {
        "keyword set": bool(kw),
        "kw in title": kw and kw in norm(p.title),
        "kw in H1": kw and any(kw in norm(h) for h in p.h1),
        "kw in URL": kw and all(w in norm(s) for w in slug_tokens),
        "kw in first 100 words": kw and kw in first100,
        "kw in a subhead": (a["kind"] == "news") or (kw and any(kw in norm(h) for h in p.h2)),
        "title 30-60 chars": 30 <= len(html.unescape(p.title)) <= 60,
        "description 70-155 chars": 70 <= len(html.unescape(p.desc)) <= 155,
        "one H1": len(p.h1) == 1,
        "3+ internal links in text (2+ for news)": len(set(internal)) >= (2 if a["kind"] == "news" else 3),
        "2+ inbound links from articles": inbound[s] >= 2,
        "external source link": len(external) >= 1,
        "article schema": ("Article" in types or "NewsArticle" in types),
        "breadcrumb schema": "BreadcrumbList" in types,
        "canonical": bool(p.canon),
    }
    score = sum(bool(v) for v in checks.values())
    rows.append({"slug": s, "kind": a["kind"], "kw": KW.get(s, ""), "score": score, "of": len(checks),
                 "fails": [k for k, v in checks.items() if not v], "title_len": len(html.unescape(p.title)),
                 "desc_len": len(html.unescape(p.desc)), "inbound": inbound[s], "internal": len(set(internal)), "words": len(words)})

# cannibalization: same keyword on 2+ pages, or one page's keyword in another page's title
cann = []
for r in rows:
    if not r["kw"]: continue
    for s, (a, p) in pages.items():
        if s != r["slug"] and norm(r["kw"]) == norm(KW.get(s, "")):
            cann.append((r["slug"], s))
if "--json" in sys.argv:
    print(json.dumps({"rows": rows, "cannibalization": cann}))
else:
    for r in sorted(rows, key=lambda r: r["score"]):
        print(f'{r["score"]:>2}/{r["of"]} {r["slug"]:<48} kw="{r["kw"]}" t={r["title_len"]} d={r["desc_len"]} in={r["inbound"]} out={r["internal"]} w={r["words"]}')
        for f in r["fails"]: print("      -", f)
    print("cannibalization:", cann)

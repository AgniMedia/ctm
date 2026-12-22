import os, re, sys
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site-live")
files = {f for f in os.listdir(OUT) if f.endswith(".html")}
bad = set(); wiki_ids = set(re.findall(r'id="([^"]+)"', open(os.path.join(OUT, "controller-wiki.html")).read())) if "controller-wiki.html" in files else set()
for f in files:
    s = open(os.path.join(OUT, f)).read()
    for h in re.findall(r'href="([^"]+)"', s):
        if h.startswith(("http", "mailto", "#", "//")) or h.endswith((".xml", ".ics")): continue
        pg, _, frag = h.partition("#")
        if not pg.endswith(".html") and os.path.isfile(os.path.join(OUT, pg)): continue  # root files such as favicon.ico
        if pg.startswith("assets/"):
            if not os.path.exists(os.path.join(OUT, pg)): bad.add((f, h))
            continue
        if pg not in files: bad.add((f, h))
        elif frag and pg == "controller-wiki.html" and frag not in wiki_ids: bad.add((f, h))
sm = re.findall(r"<loc>[^<]*/([^/<]*)</loc>", open(os.path.join(OUT, "sitemap.xml")).read())
missing_sm = [x for x in sm if x and x not in files]
feed = re.findall(r"<link>[^<]*/([^/<]*)</link>", open(os.path.join(OUT, "feed.xml")).read())
print(f"pages {len(files)}  broken {len(bad)}  sitemap-missing {len(missing_sm)}  feed-missing {[x for x in feed if x and x not in files]}")
for b in sorted(bad)[:10]: print("  ", b)

import sys; sys.exit("Retired: news now lives in build/content/news/*.md and is edited there or in the CMS. Running this would overwrite edits.")
"""Turn newsgen batch dicts into content/*.md. Event date = date/iso; added = real date written."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import batch1, batch2, batch3, batch4, json
from seo_spec import RENAME, S
OUT = os.path.join(os.path.dirname(__file__), "..", "content")
ADDED = "2026-12-21"
def q(v):
    return f'"{v}"' if ":" in v else v
n = 0
ALL = batch1.NEWS + batch2.NEWS + batch3.NEWS + batch4.NEWS
for d in ALL:
    d["slug"] = RENAME.get(d["slug"], d["slug"])
    for o, nw in RENAME.items():
        d["body"] = d["body"].replace(o + ".html", nw + ".html")
TITLES = {d["slug"]: d["title"] for d in ALL}
def title_of(slug):
    if slug in S: return S[slug][1]
    if slug in TITLES: return TITLES[slug]
    p = os.path.join(OUT, slug + ".md")
    if os.path.exists(p):
        for line in open(p).read().split("\n---\n")[0].splitlines():
            if line.startswith("title:"): return line[6:].strip().strip('"')
    return NEWART.get(slug, slug)
NEWART = {"gaap-accounting": "GAAP accounting explained", "financial-controls": "Financial controls: a guide for controllers",
          "forensic-accounting": "Forensic accounting for controllers", "year-end-audit-preparation": "Year-end audit preparation checklist",
          "revenue-recognition-asc-606": "ASC 606 revenue recognition", "1099-reporting-threshold": "1099 reporting under the $2,000 threshold"}
for d in ALL:
    if d["slug"] in S:
        kw, title, seo, lead, rel = S[d["slug"]]
        d["keyword"], d["title"], d["seo_title"] = kw, title, seo
        if lead: d["body"] = lead + "\n\n" + d["body"].strip()
        rel = [r for r in rel if r + ".html" not in d["body"]]
        if rel:
            d["body"] = d["body"].rstrip() + "\n\n**Related:** " + "; ".join(f"[{title_of(r)}]({r}.html)" for r in rel) + "."
import calendar
bymonth = {}
for d in sorted(ALL, key=lambda x: x["iso"]):
    bymonth.setdefault(d["iso"][:7], []).append(d)
for m, items in bymonth.items():
    if len(items) < 2: continue
    for i, d in enumerate(items):
        others = [items[(i - 1) % len(items)], items[(i + 1) % len(items)]]
        others = [o for j, o in enumerate(others) if o is not d and o not in others[:j]]
        links = [o for o in others if o["slug"] + ".html" not in d["body"]]
        if links:
            mn = calendar.month_name[int(m[5:])]
            d["body"] = d["body"].rstrip() + f"\n\n**Also in {mn} 2026:** " + "; ".join(f"[{o['title']}]({o['slug']}.html)" for o in links) + "."
for d in ALL:
    desc = d.get("description") or d["dek"]
    head = [f"slug: {d['slug']}", f"hub: {d['hub']}", "kind: news", f"dek: {d['dek']}",
            f"date: {d['date']}", f"iso: {d['iso']}", f"added: {ADDED}", f"month: {d['iso'][:7]}",
            f"why: {d['why']}", f"keyword: {d['keyword']}", f"title: {q(d['title'])}",
            f"seo_title: {q(d['seo_title'])}", f"description: {q(desc)}"]
    src = "\n".join(f"- [{t}]({u})" for t, u in d["sources"])
    body = d["body"].strip() + "\n\n## Sources\n\n" + src + "\n"
    open(os.path.join(OUT, d["slug"] + ".md"), "w").write("\n".join(head) + "\n---\n" + body)
    n += 1
print("wrote", n)

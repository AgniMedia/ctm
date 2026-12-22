#!/usr/bin/env python3
"""Builds the Controller Today preview site as plain HTML into ../site.
Run: python3 build.py [stage]   (stage 1 = look + homepage; 5 = everything)"""
import hashlib, html, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import HUBS, STORIES, MOVES, NUMBER, BRIEFING_ISSUE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
STAGE = int(sys.argv[1]) if len(sys.argv) > 1 else 5
e = html.escape
HUB = {h["id"]: h for h in HUBS}

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700'
         '&family=Newsreader:opsz,wght@6..72,500;6..72,600;6..72,700'
         '&family=IBM+Plex+Mono:wght@500;600&display=swap" rel="stylesheet">')

LOGO = ('<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="4" fill="#0f1b2d"/>'
        '<path d="M9 12h22M9 18h22M9 24h14" stroke="#8fdcbc" stroke-width="2"/>'
        '<path d="M9 29.5h22M9 33h22" stroke="#fff" stroke-width="1.6"/></svg>')

MENU = [("close.html", "Close & Operations"), ("reporting.html", "Reporting & Controls"),
        ("systems.html", "Systems & AI"), ("company-news.html", "Company news"),
        ("on-the-move.html", "On the Move"), ("briefing.html", "The Briefing")]


def url(s):
    return f"story-{s['slug']}.html"


def art(seed, label=""):
    """Typographic card art: ledger rules and a small bar chart drawn from the title, no photos."""
    h = hashlib.md5(seed.encode()).digest()
    bars = [18 + h[i] % 52 for i in range(6)]
    tone = ["#0e6b4f", "#0f1b2d", "#2f5d8a"][h[7] % 3]
    rects = "".join(
        f'<rect x="{150 + i * 26}" y="{150 - b}" width="16" height="{b}" fill="{tone}" opacity="{0.45 + i * 0.09:.2f}"/>'
        for i, b in enumerate(bars))
    rules = "".join(f'<path d="M0 {y}h320" stroke="{tone}" stroke-opacity=".12"/>' for y in range(20, 180, 16))
    return (f'<div class="art"><svg viewBox="0 0 320 180" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
            f'<rect width="320" height="180" fill="{tone}" fill-opacity=".08"/>{rules}'
            f'<path d="M140 150h170M140 155h170" stroke="{tone}" stroke-width="1.5"/>{rects}'
            f'<text x="18" y="40" font-family="Newsreader,Georgia,serif" font-size="22" font-weight="700" fill="{tone}">{e(label)}</text>'
            f'</svg></div>')


def kicker(s):
    if s["kind"] == "partner":
        return f'<span class="pill">Partner news</span><span class="tag partner">{e(HUB[s["hub"]]["name"])}</span>'
    k = "Metric of the Month" if s["kind"] == "metric" else "Analysis"
    return f'<span class="tag">{e(HUB[s["hub"]]["name"])} \u00b7 {k}</span>'


def page(fname, title, body, current=None, desc=None, form=False):
    cur = ' aria-current="page"'
    menu = "".join(
        f'<li><a href="{h}"{cur if h == current else ""}>{e(t)}</a></li>' for h, t in MENU)
    search = desc or ("Controller Today is a sample trade news site for the in-house accounting team at US "
                      "companies with $50M to $2B in revenue, with analysis, a weekly email briefing, "
                      "appointments and labeled partner news. It looks like a clean financial newspaper.")
    keep = '<script type="module" src="assets/keep.js"></script>' if form else ""
    doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="{e(search)}">
<meta name="description" content="News and analysis for the in-house accounting team at US companies with $50M to $2B in revenue.">
{FONTS}
<link rel="stylesheet" href="assets/site.css">
</head><body>
<div class="topbar"><div class="wrap"><span>For controllers, chief accounting officers and their teams</span>
<nav><a href="advertise.html">Advertise</a><a href="contribute.html">Contribute</a><a href="about.html">About</a></nav></div></div>
<div class="sample"><div class="wrap">Preview build. Every story, name and company on this site is a sample written for layout, not real reporting.</div></div>
<header class="mast"><div class="wrap">
<a class="logo" href="index.html" aria-label="Controller Today home">{LOGO}<span><b>Controller Today</b><small>News and analysis for the people who run the close</small></span></a>
<a class="btn" href="briefing.html">Get the Wednesday Briefing</a>
</div></header>
<nav class="menu" aria-label="Sections"><ul>{menu}</ul></nav>
<main>
{body}
</main>
{footer()}
<script src="assets/site.js"></script>
{keep}
</body></html>
"""
    with open(os.path.join(OUT, fname), "w") as f:
        f.write(doc)


def footer():
    hubs = "".join(f'<li><a href="{h["id"]}.html">{e(h["name"])}</a></li>' for h in HUBS)
    return f"""<footer><div class="wrap">
<div class="cols">
<div><a class="logo" href="index.html">{LOGO}<span><b style="font-size:26px">Controller Today</b></span></a>
<p class="meta" style="margin-top:12px;max-width:36ch">Independent news and analysis for the in-house accounting team. Paid items are always labeled.</p></div>
<div><h4>Coverage</h4><ul>{hubs}<li><a href="company-news.html">Company news</a></li><li><a href="on-the-move.html">On the Move</a></li></ul></div>
<div><h4>Reach our audience</h4><ul><li><a href="advertise.html">Advertise</a></li><li><a href="advertise.html#partner-news">Partner news, from $1,000</a></li><li><a href="contribute.html">Send company news</a></li><li><a href="contribute.html">Send an appointment</a></li></ul></div>
<div><h4>About</h4><ul><li><a href="about.html">About us</a></li><li><a href="about.html#standards">Editorial standards</a></li><li><a href="contact.html">Contact</a></li><li><a href="privacy.html">Privacy</a></li><li><a href="terms.html">Terms</a></li></ul></div>
</div>
<div class="fine">Preview build, not published. Sample content only. \u00a9 2027 Controller Today.</div>
</div></footer>"""


def signup(title="Get the Wednesday Briefing", intro="Five stories, one number and the week's appointments, every Wednesday at 6 AM ET. Free.", fid="s1"):
    return f"""<form class="signup" data-form="signup" novalidate>
<h3>{e(title)}</h3><p class="meta" style="margin:0">{e(intro)}</p>
<label for="{fid}-email">Work email</label><input id="{fid}-email" name="email" type="email" autocomplete="email" required>
<label for="{fid}-role">Your role</label><select id="{fid}-role" name="role"><option value="">Choose one</option><option>Controller</option><option>Chief accounting officer</option><option>Assistant controller</option><option>Accounting manager</option><option>AP, AR or close lead</option><option>Other finance role</option></select>
<button class="btn" type="submit">Sign up</button>
<p class="msg" role="status"></p>
<p class="note">Sign-up isn't connected yet, so nothing is sent from this preview.</p>
</form>"""


def card(s, show_dek=True):
    cls = "card partner" if s["kind"] == "partner" else "card"
    sponsor = f'<p class="meta">Paid placement from {e(s["sponsor"])}</p>' if s["kind"] == "partner" else ""
    dek = f'<p>{e(s["dek"])}</p>' if show_dek else ""
    return (f'<article class="{cls}"><a href="{url(s)}">{art(s["slug"], "")}</a>'
            f'<div>{kicker(s)}</div><h3><a href="{url(s)}">{e(s["title"])}</a></h3>{dek}{sponsor}'
            f'<p class="meta">{e(s["date"])}</p></article>')


def editorial():
    return [s for s in STORIES if s["kind"] != "partner"]


def partner():
    return [s for s in STORIES if s["kind"] == "partner"]


def moves_table(rows):
    body = "".join(f"<tr><td data-l='Name'><b>{e(n)}</b></td><td data-l='New role'>{e(r)}</td><td data-l='Company'>{e(c)}</td><td data-l='Revenue' class='num'>{e(b)}</td></tr>"
                   for n, r, c, b in rows)
    return (f'<table class="stack"><thead><tr><th>Name</th><th>New role</th><th>Company</th><th>Revenue</th></tr></thead>'
            f'<tbody>{body}</tbody></table>')


def home():
    ed = editorial()
    lead = ed[0]
    top5 = ed[1:6]
    latest = [ed[6], STORIES[9], ed[7], ed[8], STORIES[10], ed[2]]
    t5 = "".join(f'<li><div>{kicker(s)}<h3><a href="{url(s)}">{e(s["title"])}</a></h3></div></li>' for s in top5)
    hubrows = ""
    for h in HUBS:
        items = [s for s in ed if s["hub"] == h["id"]][:3]
        lis = "".join(f'<li><a href="{url(s)}">{e(s["title"])}</a></li>' for s in items)
        hubrows += f'<div class="hub"><h3><a href="{h["id"]}.html">{e(h["name"])}</a></h3><p class="d">{e(h["desc"])}</p><ul>{lis}</ul></div>'
    brief_items = "".join(f'<li><a href="{url(s)}">{e(s["title"])}</a></li>' for s in ed[:5])
    pn = "".join(f'<li><span class="pill">Partner news</span><span class="meta">{e(s["date"])}</span><a href="{url(s)}">{e(s["title"])}</a></li>' for s in partner()[:3])
    body = f"""
<section><div class="wrap lead">
<div>
<a href="{url(lead)}">{art(lead["slug"], "Item 9A")}</a>
<div>{kicker(lead)}</div>
<h1><a href="{url(lead)}">{e(lead["title"])}</a></h1>
<p class="dek">{e(lead["dek"])}</p>
<p class="meta">By the Controller Today desk \u00b7 {e(lead["date"])} \u00b7 {lead["mins"]} min read</p>
</div>
<div class="top5"><div class="head"><h2>Top 5</h2></div><ol>{t5}</ol></div>
</div></section>

<section style="padding-top:0"><div class="wrap">
<div class="head"><h2>Latest</h2><a href="close.html">All coverage</a></div>
<div class="grid">{"".join(card(s) for s in latest)}</div>
</div></section>

<section class="band"><div class="wrap brief">
<div>
<p class="tag">The Briefing \u00b7 Issue {BRIEFING_ISSUE["no"]} \u00b7 {e(BRIEFING_ISSUE["date"])}</p>
<h2>This week's Briefing</h2>
<p>Five stories worth your time, one number, and the week's appointments. A five-minute read every Wednesday.</p>
<ol>{brief_items}</ol>
<div class="numbox"><b>{e(NUMBER["n"])}</b>{e(NUMBER["text"])} <span class="meta">Source: <a href="{NUMBER["url"]}">{e(NUMBER["src"])}</a></span></div>
<p style="margin-top:18px"><a class="tag" href="briefing-issue-1.html">Read the full issue</a></p>
</div>
{signup()}
</div></section>

<section><div class="wrap">
<div class="head"><h2>By topic</h2></div>
<div class="hubs">{hubrows}</div>
</div></section>

<section class="band"><div class="wrap two">
<div><div class="head"><h2>On the Move</h2><a href="on-the-move.html">This week's list</a></div>
<div class="scroll">{moves_table(MOVES[:5])}</div>
<p class="note">New controller, CAO and VP accounting appointments. <a href="contribute.html" class="tag">Send one</a></p></div>
<div><div class="head"><h2>Company news</h2><a href="company-news.html">All company news</a></div>
<p class="meta">Paid announcements from companies that sell to accounting teams, written up by our editors and always labeled.</p>
<ul class="plist">{pn}</ul></div>
</div></section>

<section class="reach"><div class="wrap">
<div><h2>Reach the people who choose the close, AP and ERP tools</h2>
<p>Controllers and their teams at US companies with $50M to $2B in revenue. Put your announcement in front of them as labeled partner news, written by our editors.</p>
<p style="margin-top:18px"><a class="btn" href="advertise.html">See formats and prices</a></p></div>
<div class="price">From $1,000<small>per partner news item, published within 2 working days</small></div>
</div></section>
"""
    page("index.html", "Controller Today", body, form=True)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    home()
    if STAGE >= 2:
        import stages
        stages.build(STAGE)
    print("built stage", STAGE)

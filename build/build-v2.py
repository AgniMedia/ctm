#!/usr/bin/env python3
"""Builds the Controller Today preview site as plain HTML into ../site (design v2.1, trade news style).
Run: python3 build.py"""
import datetime, hashlib, html, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import HUBS, STORIES, MOVES, NUMBER, BRIEFING_ISSUE

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
e = html.escape
HUB = {h["id"]: h for h in HUBS}

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">')

LOGO = ('<svg viewBox="0 0 44 44" aria-hidden="true"><rect width="44" height="44" fill="#0b5394"/>'
        '<text x="22" y="29" text-anchor="middle" font-family="Inter,Arial,sans-serif" font-size="19" font-weight="800" fill="#fff" letter-spacing="-.5">CT</text></svg>')

# What each placeholder photo should show once licensed images are chosen.
HINT = {
    "material-weaknesses-10k": "printed annual report with a highlighter",
    "days-to-close": "month-end calendar on a desk",
    "three-day-close": "calculator on a spreadsheet printout",
    "touchless-ap": "stack of supplier invoices",
    "audit-fees": "audit binders on an office shelf",
    "ai-journal-entries": "laptop showing a general ledger",
    "erp-migrations": "data center aisle",
    "ai-close-claims": "finance dashboard on a monitor",
    "earnings-calls-ai": "conference phone on a boardroom table",
    "briefing-1": "newsletter on a phone screen",
}
TONES = ["#7d8995", "#8c8578", "#74837a", "#6c7a8a", "#867c84", "#7a8791"]


def ph(slug, cls="", caption=False):
    """A flat block where a licensed editorial photo will go."""
    tone = TONES[hashlib.md5(slug.encode()).digest()[0] % len(TONES)]
    hint = HINT.get(slug, "company-supplied product image")
    cap = f"<i>Photo to come: {e(hint)}</i>" if caption else "<i>Photo</i>"
    return f'<span class="ph {cls}" style="background:{tone}" role="img" aria-label="Photo placeholder: {e(hint)}">{cap}</span>'


def url(s):
    return f"story-{s['slug']}.html"


def when(s):
    return datetime.datetime.strptime(s["date"], "%b %d, %Y")


def newest(items):
    return sorted(items, key=when, reverse=True)


def cat(s):
    if s["kind"] == "partner":
        return f'<span class="cat paid">Partner news \u00b7 Paid <span class="k">\u00b7 {e(HUB[s["hub"]]["name"])}</span></span>'
    k = {"metric": "Metric of the Month", "news": "News"}.get(s["kind"], "Analysis")
    return f'<span class="cat">{e(HUB[s["hub"]]["name"])} <span class="k">\u00b7 {k}</span></span>'


def meta(s):
    who = f'Paid placement from <b>{e(s["sponsor"])}</b>' if s["kind"] == "partner" else "<b>Controller Today desk</b>"
    return f'<p class="meta">{who} \u00b7 {e(s["date"])}</p>'


def editorial():
    return newest([s for s in STORIES if s["kind"] in ("analysis", "metric")])


def news():
    return newest([s for s in STORIES if s["kind"] == "news"])


def partner():
    return newest([s for s in STORIES if s["kind"] == "partner"])


def nav(current):
    hubs = "".join(f'<a href="{h["id"]}.html">{e(h["name"])}</a>' for h in HUBS)

    def li(href, label):
        c = ' aria-current="page"' if href == current else ""
        return f'<li><a href="{href}"{c}>{e(label)}</a></li>'
    topics_cur = ' aria-current="page"' if current in [h["id"] + ".html" for h in HUBS] else ""
    return f"""<nav class="nav" aria-label="Main"><div class="wrap">
<button class="menubtn" type="button" aria-expanded="false" aria-controls="navlist">Menu</button>
<ul class="top" id="navlist">
{li("index.html", "Home")}
{li("news.html", "News")}
{li("analysis.html", "Analysis")}
<li><button type="button" aria-haspopup="true"{topics_cur}>Topics<span class="caret"></span></button><div class="drop">{hubs}</div></li>
{li("partner-news.html", "Partner news")}
{li("on-the-move.html", "On the Move")}
{li("briefing.html", "The Briefing")}
<li><button type="button" aria-haspopup="true">Work with us<span class="caret"></span></button><div class="drop"><a href="advertise.html">Advertise</a><a href="advertise.html#partner-news">Partner news, from $1,000</a><a href="contribute.html">Contribute</a><a href="about.html#paid">How we label paid work</a></div></li>
</ul>
<div class="tools">
<div class="search"><label class="vh" for="q">Search stories</label><input id="q" type="search" placeholder="Search stories" autocomplete="off"><div class="results" hidden></div></div>
<a class="subbtn" href="briefing.html">Subscribe free</a>
</div>
</div></nav>"""


def ticker():
    items = "".join(f'<a href="{url(s)}">{e(s["title"])}<span>{e(s["date"])}</span></a>' for s in newest(STORIES)[:8])
    return (f'<div class="ticker" aria-label="Latest headlines"><div class="wrap"><b>LATEST</b>'
            f'<div class="clip"><div class="run">{items}{items}</div></div></div></div>')


HOUSE_LEADER = ('<a class="house leader" href="briefing.html"><b>The Wednesday Briefing</b>'
                '<span>Five stories, one number and the week\'s appointments for accounting leaders. Free.</span>'
                '<em>Sign up</em><small>From Controller Today</small></a>')


def page(fname, title, body, current=None, desc=None, form=True, tick=False):
    search = desc or ("Controller Today is a sample trade news site for the in-house accounting team at US "
                      "companies with $50M to $2B in revenue: analysis, a weekly email briefing, appointments "
                      "and labeled partner news, laid out like a business news site with a ticker, search, sidebar and dark footer.")
    doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="{e(search)}">
<meta name="description" content="News and analysis for the in-house accounting team at US companies with $50M to $2B in revenue.">
{FONTS}
<link rel="stylesheet" href="assets/site.css">
</head><body>
<div class="util"><div class="wrap"><span>News and analysis for controllers, chief accounting officers and their teams</span>
<nav><a href="advertise.html">Advertise</a><a href="contribute.html">Contribute</a><a href="about.html">About</a><a href="contact.html">Contact</a></nav></div></div>
<div class="sample"><div class="wrap">Preview build. Every story, name and company on this site is a sample written for layout, not real reporting.</div></div>
<header class="mast"><div class="wrap">
<a class="logo" href="index.html" aria-label="Controller Today home">{LOGO}<span><b>Controller<span>Today</span></b><small>For the in-house accounting team</small></span></a>
{HOUSE_LEADER}
</div></header>
{nav(current)}
{ticker() if tick else ""}
<main>
{body}
</main>
{footer()}
<script src="assets/stories.js"></script>
<script src="assets/site.js"></script>
{'<script type="module" src="assets/keep.js"></script>' if form else ""}
</body></html>
"""
    with open(os.path.join(OUT, fname), "w") as f:
        f.write(doc)


def footer():
    hubs = "".join(f'<li><a href="{h["id"]}.html">{e(h["name"])}</a></li>' for h in HUBS)
    return f"""<footer><div class="wrap">
<div class="fcols">
<div><a class="logo" href="index.html">{LOGO}<span><b>Controller<span>Today</span></b></span></a>
<p style="margin-top:12px;max-width:38ch">Independent news and analysis for the in-house accounting team at US companies with $50M to $2B in revenue. Paid items are always labeled.</p>
<p class="social">LinkedIn and X pages to come before launch.</p></div>
<div><h4>Coverage</h4><ul><li><a href="news.html">News</a></li><li><a href="analysis.html">All analysis</a></li>{hubs}<li><a href="on-the-move.html">On the Move</a></li><li><a href="briefing.html">The Briefing</a></li></ul></div>
<div><h4>Reach our audience</h4><ul><li><a href="advertise.html">Advertise</a></li><li><a href="partner-news.html">Partner news</a></li><li><a href="contribute.html">Send company news</a></li><li><a href="contribute.html">Send an appointment</a></li></ul></div>
<div><h4>Trust and about</h4><ul><li><a href="about.html">About us</a></li><li><a href="about.html#standards">Editorial standards</a></li><li><a href="about.html#paid">How we label paid work</a></li><li><a href="about.html#corrections">Corrections</a></li><li><a href="contact.html">Contact</a></li><li><a href="privacy.html">Privacy</a></li><li><a href="terms.html">Terms</a></li></ul></div>
</div>
<div class="fine">Preview build, not published. Sample content only. \u00a9 2027 Controller Today. Photos are placeholders until licensed images are chosen.</div>
</div></footer>"""


def signup(title="The Wednesday Briefing", intro="Five stories, one number and the week's appointments. Every Wednesday at 6 AM ET. Free.", fid="s1", dark=True):
    return f"""<div class="box{' newsbox' if dark else ''}"><h3>{e(title)}</h3><p>{e(intro)}</p>
<form data-form="signup" novalidate>
<label for="{fid}-email">Work email</label><input id="{fid}-email" name="email" type="email" autocomplete="email" required>
<label for="{fid}-role">Your role</label><select id="{fid}-role" name="role"><option value="">Choose one</option><option>Controller</option><option>Chief accounting officer</option><option>Assistant controller</option><option>Accounting manager</option><option>AP, AR or close lead</option><option>Other finance role</option></select>
<button class="btn" type="submit">Sign up free</button>
<p class="msg" role="status"></p>
<p class="note">Sign-up isn't connected yet, so nothing is sent from this preview.</p>
</form></div>"""


def inline_signup(fid):
    return f"""<div class="inline-sign"><div><b>Get stories like this every Wednesday</b><span>The Briefing: five stories, one number and the week's appointments. Free.</span></div>
<form data-form="signup" novalidate><label class="vh" for="{fid}-email">Work email</label><input id="{fid}-email" name="email" type="email" autocomplete="email" placeholder="Work email">
<button class="btn" type="submit">Sign up</button><p class="msg" role="status"></p></form></div>"""


def initials(n):
    return "".join(w[0] for w in n.split()[:2])


def moves_box(rows, title="On the Move"):
    lis = "".join(f'<li><span class="av">{e(initials(n))}</span><div><b>{e(n)}</b><span>{e(r)}, {e(c)}</span></div></li>' for n, r, c, b in rows)
    return (f'<div class="box"><h3>{e(title)}</h3><ul class="moves">{lis}</ul>'
            f'<p class="note"><a href="on-the-move.html" style="color:var(--blue);font-weight:700">Full list</a> \u00b7 sample names</p></div>')


def moves_table(rows):
    body = "".join(f"<tr><td data-l='Name'><b>{e(n)}</b></td><td data-l='New role'>{e(r)}</td><td data-l='Company'>{e(c)}</td><td data-l='Revenue' class='num'>{e(b)}</td></tr>"
                   for n, r, c, b in rows)
    return (f'<table class="stack"><thead><tr><th>Name</th><th>New role</th><th>Company</th><th>Revenue</th></tr></thead>'
            f'<tbody>{body}</tbody></table>')


def list_item(s, thumb=True):
    cls = ' class="paid"' if s["kind"] == "partner" else ""
    pic = f'<a href="{url(s)}">{ph(s["slug"])}</a>' if thumb else ""
    return f'<li{cls}>{pic}<div>{cat(s)}<h3><a href="{url(s)}">{e(s["title"])}</a></h3><p>{e(s["dek"])}</p>{meta(s)}</div></li>'


def adbox():
    return ('<a class="house box" href="advertise.html#partner-news"><small>From Controller Today</small>'
            '<b>Put your announcement in front of accounting leaders</b><span>Partner news, written up by our editors</span>'
            '<strong>From $1,000</strong><em>See how it works</em></a>')


def stories_index():
    rows = [{"t": s["title"], "u": url(s), "k": "Partner news" if s["kind"] == "partner" else ("News" if s["kind"] == "news" else HUB[s["hub"]]["name"]), "d": s["date"]}
            for s in newest(STORIES)]
    with open(os.path.join(OUT, "assets", "stories.js"), "w") as f:
        f.write("window.CT_STORIES=" + json.dumps(rows) + ";\n")


def home():
    ed = editorial()                      # 9 pieces, newest first; each appears once on this page
    lead = next(s for s in ed if s.get("flagship"))
    rest = [s for s in ed if s is not lead]
    subs, latest = rest[:3], rest[3:]
    sub_html = "".join(f'<article><a href="{url(s)}">{ph(s["slug"], "wide")}</a>{cat(s)}<h3><a href="{url(s)}">{e(s["title"])}</a></h3><p class="meta">{e(s["date"])}</p></article>' for s in subs)
    band = "".join(f'<article><a href="{url(s)}">{ph(s["slug"])}</a><h3><a href="{url(s)}">{e(s["title"])}</a></h3>{cat(s)}<p class="meta">Paid placement from {e(s["sponsor"])} \u00b7 {e(s["date"])}</p></article>' for s in partner())
    inbrief = "".join(f'<li><span class="meta">{e(s["date"])}</span><a href="{url(s)}">{e(s["title"])}</a></li>' for s in news())
    counts = {h["id"]: sum(1 for s in ed if s["hub"] == h["id"]) for h in HUBS}
    topics = "".join(f'<a class="topiccard" href="{h["id"]}.html"><b>{e(h["name"])}</b><span>{e(h["desc"])}</span><em>{counts[h["id"]]} pieces \u203a</em></a>' for h in HUBS)
    body = f"""<div class="wrap main">

<div class="hometop sec">
<div class="leadwrap">
<div class="leadbox"><a href="{url(lead)}">{ph(lead["slug"], caption=True)}</a>
<div class="txt">{cat(lead)}<h1><a href="{url(lead)}">{e(lead["title"])}</a></h1><p class="dek">{e(lead["dek"])}</p>
<p class="meta"><b>Controller Today desk</b> \u00b7 {e(lead["date"])} \u00b7 {lead["mins"]} min read</p></div></div>
<div class="subleads">{sub_html}</div>
</div>
<aside class="side">{signup(fid="s1")}<div class="box brief-list"><h3>News in brief</h3><ul class="inbrief">{inbrief}</ul><p class="note"><a href="news.html" style="color:var(--blue);font-weight:700">All news</a></p></div></aside>
</div>

<div class="cols sec">
<section class="col"><div class="sh"><h2>Latest analysis</h2><a href="analysis.html">All analysis</a></div>
<ul class="list">{"".join(list_item(s) for s in latest)}</ul></section>
<aside class="side">{moves_box(MOVES[:5])}{adbox()}</aside>
</div>
</div>

<section class="band"><div class="wrap">
<div class="sh"><h2>Partner news</h2><a href="partner-news.html">All partner news</a></div>
<p class="intro">Paid announcements from companies that sell to accounting teams, written up by our editors and kept apart from our own reporting.</p>
<div class="grid4">{band}</div>
</div></section>

<div class="wrap">
<div class="sh"><h2>Browse by topic</h2></div>
<div class="topics sec">{topics}</div>

<section class="brief sec">
<div><span class="cat">Number of the week \u00b7 from The Briefing, issue {BRIEFING_ISSUE["no"]}</span><div class="big">{e(NUMBER["n"])}</div><p>{e(NUMBER["text"])}</p>
<p class="meta">Source: <a href="{NUMBER["url"]}" style="color:var(--blue);text-decoration:underline">{e(NUMBER["src"])}</a> \u00b7 <a href="briefing-issue-1.html" style="color:var(--blue);font-weight:700">Read the full issue</a></p></div>
<div><h2 style="font-size:18px">Get The Briefing every Wednesday</h2>
<form data-form="signup" novalidate><label for="s2-email">Work email</label><input id="s2-email" name="email" type="email" autocomplete="email">
<button class="btn" type="submit">Sign up free</button><p class="msg" role="status"></p><p class="note">Not connected yet, so nothing is sent.</p></form></div>
</section>
</div>
"""
    page("index.html", "Controller Today", body, current="index.html", tick=True)


if __name__ == "__main__":
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    stories_index()
    home()
    import stages
    stages.build()
    print("built")

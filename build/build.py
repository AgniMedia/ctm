#!/usr/bin/env python3
"""Builds the Controller Today preview site as plain HTML into ../site (design v2.1, trade news style).
Run: python3 build.py"""
import datetime, hashlib, html, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from photos import PHOTOS, img_path
from data import HUBS, STORIES, CFO_MOVES, ACCT_MOVES, MOVES_MONTH, JOBS, JOBS_CHECKED, NUMBER, BRIEFING_ISSUE

SITE_URL = os.environ.get("CT_SITE_URL") or "https://controllertoday.example"  # set CT_SITE_URL to the real domain at launch
MOVES = ACCT_MOVES

import launch

_Y = datetime.date.today().year
INDEXNOW_KEY = "df2d6eecafa3b5c51c510a5811252383"  # public by design: served at /<key>.txt for IndexNow
COPY_YEARS = "2026" if _Y <= 2026 else f"2026\u2013{_Y}"  # copyright years, from first year to now
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site-live" if launch.live() else "site")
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
PAGES = []
TONES = ["#7d8995", "#8c8578", "#74837a", "#6c7a8a", "#867c84", "#7a8791"]


def ph(slug, cls="", caption=False):
    """A licensed editorial photo where one exists, otherwise a flat placeholder block."""
    if slug in PHOTOS:
        pid, who, page_url, alt = PHOTOS[slug]
        return f'<span class="ph pic {cls}"><img src="{img_path(slug)}" alt="{e(alt)}" loading="lazy" decoding="async" width="1200" height="675"></span>'
    s = next((x for x in STORIES if x["slug"] == slug), None)
    if s:
        k = {"news": "News", "wiki": "Controller Wiki", "pillar": "Guide"}.get(s["kind"], "Explainer")
        return f'<span class="ph tile {s["hub"]} {cls}" aria-hidden="true">{e(k)} \u00b7 {e(HUB[s["hub"]]["name"])}</span>'
    tone = TONES[hashlib.md5(slug.encode()).digest()[0] % len(TONES)]
    return f'<span class="ph {cls}" style="background:{tone}" aria-hidden="true"></span>'


def photo_credit(slug):
    if slug not in PHOTOS:
        return ""
    pid, who, page_url, alt = PHOTOS[slug]
    if not pid:  # a picture set through the CMS
        return f'Photo: <a href="{page_url}" rel="nofollow">{e(who)}</a>' if page_url else f"Photo: {e(who)}"
    return f'Photo: <a href="{page_url}" rel="nofollow">{e(who)}</a> on Unsplash'


def url(s):
    return f"{s['slug']}.html"


def when(s):
    return datetime.datetime.strptime(s["iso"], "%Y-%m-%d")


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def nice(iso):
    d = datetime.datetime.strptime(iso, "%Y-%m-%d")
    return f"{d.strftime('%b')} {d.day}, {d.year}"


def month_name(m):
    y, mm = m.split("-")
    return f"{MONTHS[int(mm) - 1]} {y}"


def added_note(s):
    """True when the page was written after the date it shows (archive stories)."""
    return s.get("added") and s["kind"] == "news" and s["added"] != s["iso"]


def newest(items):
    return sorted(items, key=when, reverse=True)


def cat(s):
    if s["kind"] == "partner":
        return f'<span class="cat paid">Partner news \u00b7 Paid <span class="k">\u00b7 {e(HUB[s["hub"]]["name"])}</span></span>'
    k = {"metric": "Metric of the Month", "news": "News", "pillar": "Guide", "guide": "Explainer",
         "feature": "Finance in Action", "wiki": "Controller Wiki"}.get(s["kind"], "Analysis")
    return f'<span class="cat">{e(HUB[s["hub"]]["name"])} <span class="k">\u00b7 {k}</span></span>'


def meta(s):
    who = f'Paid placement from <b>{e(s["sponsor"])}</b>' if s["kind"] == "partner" else "<b>Controller Today desk</b>"
    d = f'Event date {e(s["date"])}' if s["kind"] == "news" else e(s["date"])
    return f'<p class="meta">{who} \u00b7 {d}</p>'


def editorial():
    return newest([s for s in STORIES if s["kind"] in ("analysis", "metric", "pillar", "guide", "feature")])


def news():
    return newest([s for s in STORIES if s["kind"] == "news"])


def partner():
    return newest([s for s in STORIES if s["kind"] == "partner"])


def nav(current):
    hubs = "".join(f'<a href="{h["id"]}.html">{e(h["name"])}</a>' for h in HUBS if h["id"] != "careers")
    SOFT = [("software-guide.html", "Software guide: all tools"), ("best-month-end-close-software.html", "Best month-end close software"),
            ("blackline-alternatives.html", "BlackLine alternatives"), ("floqast-alternatives.html", "FloQast alternatives"),
            ("blackline-vs-floqast.html", "BlackLine vs FloQast"), ("account-reconciliation-software.html", "Account reconciliation software"),
            ("ap-automation-software.html", "AP automation software"), ("bill-vs-tipalti.html", "BILL vs Tipalti")]
    CAR = [("careers.html", "Careers &amp; Learning"), ("on-the-move.html", "On the Move"), ("on-the-move.html#cfo", "CFO moves"),
           ("on-the-move.html#accounting", "Controller and CAO moves"), ("role-of-the-controller.html", "Finance in Action")]
    MORE = [("briefing.html", "The Briefing newsletter"), ("about.html", "About us"), ("about.html#standards", "Editorial standards"),
            ("advertise.html", "Advertise"), ("contact.html", "Contact us for PR and advertising"), ("advertise.html#partner-news", "Partner news, from $1,000"),
            ("contribute.html", "Contribute or send news"), ("about.html#paid", "How we label paid work")]

    def li(href, label):
        c = ' aria-current="page"' if href == current else ""
        return f'<li><a href="{href}"{c}>{e(label)}</a></li>'

    def dd(label, items, cur_pages):
        c = ' aria-current="page"' if current in cur_pages else ""
        links = "".join(f'<a href="{h}">{t}</a>' for h, t in items)
        return f'<li><button type="button" aria-haspopup="true"{c}>{label}<span class="caret"></span></button><div class="drop">{links}</div></li>'
    art_pages = [h["id"] + ".html" for h in HUBS if h["id"] != "careers"] + ["analysis.html", "2026.html"]
    art_items = [("analysis.html", "All articles")] + [(f'{h["id"]}.html', e(h["name"])) for h in HUBS if h["id"] != "careers"] + [("2026.html", "2026 archive by month")]
    return f"""<nav class="nav" aria-label="Main"><div class="wrap">
<button class="menubtn" type="button" aria-expanded="false" aria-controls="navlist">Menu</button>
<ul class="top" id="navlist">
{li("news.html", "News")}
{dd("Articles", art_items, art_pages)}
{dd("Software", SOFT, [h for h, _ in SOFT])}
{li("templates.html", "Templates")}
{li("key-dates.html", "Key dates")}
{li("controller-wiki.html", "Controller Wiki")}
{li("jobs.html", "Jobs")}
{dd("Careers", CAR, ["careers.html", "on-the-move.html", "role-of-the-controller.html"])}
{dd("More", MORE, ["briefing.html", "about.html", "advertise.html", "contact.html", "contribute.html"])}
</ul>
<div class="tools">
<button class="searchbtn" type="button" aria-expanded="false" aria-controls="searchbox"><span class="vh">Search stories</span></button>
<div class="search" id="searchbox"><label class="vh" for="q">Search stories</label><input id="q" type="search" placeholder="Search stories" autocomplete="off"><div class="results" hidden></div></div>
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


def page(fname, title, body, current=None, desc=None, form=True, tick=False, ld=None, ogtype="website"):
    search = desc or ("Controller Today is a preview trade news site for the in-house accounting team at US "
                      "companies with $50M to $2B in revenue: sourced news, guides, jobs, appointments, a weekly email briefing "
                      "and labeled partner news, laid out like a business news site with a ticker, search, sidebar and dark footer.")
    meta_desc = desc or "News and analysis for the in-house accounting team at US companies with $50M to $2B in revenue."
    _slug = fname[:-5]
    if not launch.is_live(_slug):
        return
    og_img = (f'<meta property="og:image" content="{SITE_URL}/{img_path(_slug)}">\n'
              f'<meta property="og:image:alt" content="{e(PHOTOS[_slug][3])}">\n') if _slug in PHOTOS else ''
    lds = ld if isinstance(ld, list) else ([ld] if ld else [])
    for x in lds:  # what Google asks of article pages: publisher logo and url, the page the article lives on
        if isinstance(x, dict) and x.get("@type") in ("Article", "NewsArticle"):
            x["publisher"] = {"@type": "Organization", "name": "Controller Today", "url": SITE_URL,
                              "logo": {"@type": "ImageObject", "url": f"{SITE_URL}/assets/icon-512.png", "width": 512, "height": 512}}
            x.setdefault("mainEntityOfPage", {"@type": "WebPage", "@id": f"{SITE_URL}/{fname}"})
            if isinstance(x.get("author"), dict) and x["author"].get("@type") == "Organization":
                x["author"]["url"] = f"{SITE_URL}/about.html"
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in lds)
    PAGES.append(fname)
    doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(meta_desc)}">
<link rel="canonical" href="{SITE_URL}/{'' if fname == 'index.html' else fname}">
<meta property="og:type" content="{ogtype}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(meta_desc)}">
<meta property="og:url" content="{SITE_URL}/{'' if fname == 'index.html' else fname}">
<meta property="og:site_name" content="Controller Today">
{og_img}<meta name="twitter:card" content="summary_large_image">
{ld_html}
{FONTS}
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32.png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="alternate" type="application/rss+xml" title="Controller Today" href="feed.xml">
<link rel="stylesheet" href="assets/site.css">
</head><body>
<div class="util"><div class="wrap"><span>News and analysis for controllers, chief accounting officers and their teams</span>
<nav><a href="advertise.html">Advertise</a><a href="contribute.html">Contribute</a><a href="about.html">About</a><a href="contact.html">Contact</a></nav></div></div>
{"" if launch.live() else '<div class="sample"><div class="wrap">Preview build, not published.</div></div>'}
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
<p class="social">Follow us on <a href="https://www.linkedin.com/company/controller-today/" rel="noopener" target="_blank">LinkedIn</a></p></div>
<div><h4>Coverage</h4><ul><li><a href="news.html">News</a></li><li><a href="analysis.html">All articles</a></li>{hubs}<li><a href="on-the-move.html">On the Move</a></li><li><a href="jobs.html">Jobs</a></li><li><a href="briefing.html">The Briefing</a></li><li><a href="2026.html">2026 archive</a></li><li><a href="controller-wiki.html">Controller Wiki</a></li><li><a href="feed.xml">RSS feed</a></li></ul></div>
<div><h4>Reach our audience</h4><ul><li><a href="advertise.html">Advertise</a></li><li><a href="contact.html">PR and advertising</a></li><li><a href="contribute.html">Send company news</a></li><li><a href="contribute.html">Send an appointment</a></li></ul></div>
<div><h4>Trust and about</h4><ul><li><a href="about.html">About us</a></li><li><a href="about.html#standards">Editorial standards</a></li><li><a href="about.html#paid">How we label paid work</a></li><li><a href="about.html#corrections">Corrections</a></li><li><a href="contact.html">Contact</a></li><li><a href="privacy.html">Privacy</a></li><li><a href="terms.html">Terms</a></li></ul></div>
</div>
<div class="fine">{"" if launch.live() else "Preview build, not published. "}\u00a9 {COPY_YEARS} Controller Today.{"" if launch.live() else " Photos are placeholders until licensed images are chosen."}</div>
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
    lis = "".join(f'<li><span class="av">{e(initials(m["name"]))}</span><div><b>{e(m["name"])}</b><span>{e(m["role"])}, {e(m["company"])}</span></div></li>' for m in rows)
    return (f'<div class="box"><h3>{e(title)}</h3><ul class="moves">{lis}</ul>'
            f'<p class="note"><a href="on-the-move.html" style="color:var(--blue);font-weight:700">Full list</a> \u00b7 from SEC filings</p></div>')


def moves_table(rows):
    body = "".join(f"<tr><td data-l='Name'><b>{e(m['name'])}</b></td><td data-l='New role'>{e(m['role'])}</td><td data-l='Company'>{e(m['company'])}</td>"
                   f"<td data-l='Previously'>{e(m['prev'])}</td><td data-l='Effective'>{e(m['eff'])}</td><td data-l='Source'><a href='{m['src']}'>Filing</a></td></tr>"
                   for m in rows)
    return (f'<table class="stack"><thead><tr><th>Name</th><th>New role</th><th>Company</th><th>Previously</th><th>Effective</th><th>Source</th></tr></thead>'
            f'<tbody>{body}</tbody></table>')


def jobs_box():
    lis = "".join(f'<li><span class="meta">{e(j["where"])}</span><a href="{j["url"]}">{e(j["title"])}, {e(j["company"])}</a></li>' for j in JOBS[:4])
    return (f'<div class="box brief-list"><h3>Jobs</h3><ul class="inbrief">{lis}</ul>'
            f'<p class="note"><a href="jobs.html" style="color:var(--blue);font-weight:700">All jobs</a> \u00b7 checked {e(JOBS_CHECKED)}</p></div>')


def list_item(s, thumb=True):
    cls = ' class="paid"' if s["kind"] == "partner" else ""
    pic = f'<a href="{url(s)}">{ph(s["slug"])}</a>' if thumb else ""
    return f'<li{cls}>{pic}<div>{cat(s)}<h3><a href="{url(s)}">{e(s["title"])}</a></h3><p>{e(s["dek"])}</p>{meta(s)}</div></li>'


def adbox():
    return ('<a class="house box" href="contact.html"><small>From Controller Today</small>'
            '<b>PR and advertising opportunities</b><span>Reach controllers and accounting leaders with partner news, a Briefing slot or a roundtable</span>'
            '<strong>From $1,000</strong><em>Contact us</em></a>')


def prbox(wide=False):
    return (f'<div class="prbox{" wide" if wide else ""}"><div><span class="cat">Work with Controller Today</span>'
            '<h2>Contact us for PR and advertising opportunities</h2>'
            '<p>Put your announcement, research or event in front of controllers, chief accounting officers and their teams. '
            'Partner news items are written up by our editors and always labeled as paid.</p></div>'
            '<div class="prbtns"><a class="btn" href="contact.html">Contact us</a><a class="btn ghost" href="advertise.html">See formats and prices</a></div></div>')


def stories_index():
    rows = [{"t": s["title"], "u": url(s), "k": "Partner news" if s["kind"] == "partner" else ("News" if s["kind"] == "news" else HUB[s["hub"]]["name"]), "d": s["date"]}
            for s in newest(STORIES)]
    with open(os.path.join(OUT, "assets", "stories.js"), "w") as f:
        f.write("window.CT_STORIES=" + json.dumps(rows) + ";\n")


def home():
    ed = editorial()                      # every article, newest first; each appears once on this page
    lead = next((s for s in ed if s.get("flagship")), ed[0])
    rest = [s for s in ed if s is not lead]
    pillars = [s for s in rest if s["kind"] == "pillar"]
    subs = pillars[:3]
    latest = [s for s in rest if s not in subs and not s.get("items")][:8]
    sub_html = "".join(f'<article><a href="{url(s)}">{ph(s["slug"], "wide")}</a>{cat(s)}<h3><a href="{url(s)}">{e(s["title"])}</a></h3><p class="meta">{e(s["date"])}</p></article>' for s in subs)
    inbrief = "".join(f'<li><span class="meta">{e(s["date"])}</span><a href="{url(s)}">{e(s["title"])}</a></li>' for s in news()[:7])
    import tools_data as T
    import wiki as _wiki
    ncomp = sum(1 for x in STORIES if x.get("items"))
    upcoming = [d for d in T.KEY_DATES][:3] if hasattr(T, "KEY_DATES") else []
    counts = {h["id"]: sum(1 for s in ed if s["hub"] == h["id"]) for h in HUBS}
    topics = "".join(f'<a class="topiccard" href="{h["id"]}.html"><b>{e(h["name"])}</b><span>{e(h["desc"])}</span><em>{counts[h["id"]]} articles \u203a</em></a>' for h in HUBS)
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
<section class="col"><div class="sh"><h2>Latest articles</h2><a href="analysis.html">All articles</a></div>
<ul class="list">{"".join(list_item(s) for s in latest)}</ul></section>
<aside class="side">{moves_box(CFO_MOVES[:5], "CFO moves")}{jobs_box()}{moves_box(ACCT_MOVES[:4], "Controller and CAO moves")}{adbox()}</aside>
</div>
</div>

<section class="band"><div class="wrap">
{prbox(wide=True)}
</div></section>

<div class="wrap">
<div class="sh"><h2>Tools for the close</h2><a href="templates.html">All templates</a></div>
<div class="toolband sec">
<a class="toolcard" href="templates.html"><b>Templates</b><span>Free Excel files for the close checklist, reconciliations, accruals and a controller's monthly checklist, plus a Word resume template.</span><em>{len(T.TEMPLATES)} templates ›</em></a>
<a class="toolcard" href="software-guide.html"><b>Software guide</b><span>Close, reconciliation, reporting, lease and AP tools, plus shortlists such as <u>best month-end close software</u>.</span><em>{('Guide and ' + str(ncomp) + ' comparisons') if ncomp else 'All tools by category'} ›</em></a>
<a class="toolcard" href="key-dates.html"><b>Key dates</b><span>SEC filing deadlines, new standards, comment periods and tax dates into 2028, with a calendar file.</span><em>See the calendar ›</em></a>
<a class="toolcard" href="controller-wiki.html"><b>Controller Wiki</b><span>Plain answers to the terms, standards and bodies controllers deal with, from accruals to the PCAOB.</span><em>{len(_wiki.E)} entries ›</em></a>
</div>
<div class="sh"><h2>Browse by topic</h2></div>
<div class="topics sec">{topics}</div>

<section class="brief sec">
<div><span class="cat">Number of the week{"" if launch.live() else " \u00b7 from The Briefing, " + e(BRIEFING_ISSUE["label"].lower())}</span><div class="big">{e(NUMBER["n"])}</div><p>{e(NUMBER["text"])}</p>
<p class="meta">Source: <a href="{NUMBER["url"]}" style="color:var(--blue);text-decoration:underline">{e(NUMBER["src"])}</a> \u00b7 <a href="briefing-issue-1.html" style="color:var(--blue);font-weight:700">Read the full issue</a></p></div>
<div><h2 style="font-size:18px">Get The Briefing every Wednesday</h2>
<form data-form="signup" novalidate><label for="s2-email">Work email</label><input id="s2-email" name="email" type="email" autocomplete="email">
<button class="btn" type="submit">Sign up free</button><p class="msg" role="status"></p><p class="note">Not connected yet, so nothing is sent.</p></form></div>
</section>
</div>
"""
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": "Controller Today", "alternateName": "ControllerToday", "url": f"{SITE_URL}/"},
          {"@context": "https://schema.org", "@type": "Organization", "name": "Controller Today", "url": SITE_URL,
           "logo": f"{SITE_URL}/assets/icon-512.png", "sameAs": ["https://www.linkedin.com/company/controller-today/"],
           "description": "News and analysis for the in-house accounting team at US companies with $50M to $2B in revenue."}]
    page("index.html", "Controller Today: news and guides for controllers", body, current="index.html", tick=True, ld=ld,
         desc="News, guides, jobs and appointments for controllers, chief accounting officers and in-house accounting teams at US companies.")


def sitemaps():
    today = datetime.date.today().isoformat()
    files = sorted(f for f in os.listdir(OUT) if f.endswith(".html") and f != "404.html" and not f.startswith("pn-"))
    urls = "".join(f"<url><loc>{SITE_URL}/{'' if p == 'index.html' else p}</loc><lastmod>{today}</lastmod></url>" for p in files)
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    items = ""
    for s in news():
        items += (f"<url><loc>{SITE_URL}/{url(s)}</loc><news:news><news:publication><news:name>Controller Today</news:name><news:language>en</news:language></news:publication>"
                  f"<news:publication_date>{s.get('added') or s['iso']}</news:publication_date><news:title>{e(s['title'])}</news:title></news:news></url>")
    with open(os.path.join(OUT, "sitemap-news.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                f'xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">{items}</urlset>\n')
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\n{'Disallow: /admin/' + chr(10) if launch.live() else ''}Allow: /\n\nSitemap: {SITE_URL}/sitemap.xml\nSitemap: {SITE_URL}/sitemap-news.xml\n")
    # RSS feed: newest 30 news stories and articles, dated by the day each was added
    import email.utils as eu
    feed = sorted([x for x in STORIES if x["kind"] in ("news", "guide", "pillar", "feature")], key=lambda x: (x.get("added") or x["iso"], x["iso"]), reverse=True)[:30]
    def rfc(d):
        y, m, dd = map(int, d.split("-")); return eu.format_datetime(datetime.datetime(y, m, dd, 12, 0, tzinfo=datetime.timezone.utc))
    its = "".join(f"<item><title>{e(x['title'])}</title><link>{SITE_URL}/{url(x)}</link><guid>{SITE_URL}/{url(x)}</guid>"
                  f"<pubDate>{rfc(x.get('added') or x['iso'])}</pubDate><description>{e(x['dek'])}</description></item>" for x in feed)
    with open(os.path.join(OUT, "feed.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Controller Today</title><link>{SITE_URL}/</link>'
                f'<description>News and guides for controllers and in-house accounting teams.</description><language>en-us</language>{its}</channel></rss>\n')


def prune_links():
    """Live builds: remove every link to a page that isn't live yet, so nothing points at a missing page."""
    import re
    files = {f for f in os.listdir(OUT) if f.endswith(".html")}
    ids = {}
    def dead(h):
        if h.startswith(("http", "mailto", "#", "//", "assets/")) or h.endswith((".xml", ".ics")):
            return False
        page, _, frag = h.partition("#")
        if page not in files:
            return True
        if frag and page == "controller-wiki.html":
            if page not in ids:
                ids[page] = set(re.findall(r'id="([^"]+)"', open(os.path.join(OUT, page)).read()))
            return frag not in ids[page]
        return False
    for f in files:
        p = os.path.join(OUT, f); s = open(p).read(); o = s
        # whole list items and cards that are only a link
        s = re.sub(r'<li>\s*<a\b[^>]*href="([^"]+)"[^>]*>(?:(?!</a>).)*</a>\s*</li>', lambda m: "" if dead(m.group(1)) else m.group(0), s, flags=re.S)
        s = re.sub(r'<a class="(?:toolcard|topiccard)" href="([^"]+)">(?:(?!</a>).)*</a>', lambda m: "" if dead(m.group(1)) else m.group(0), s, flags=re.S)
        # links inside menus
        s = re.sub(r'(<div class="drop">)(.*?)(</div>)', lambda m: m.group(1) + re.sub(r'<a href="([^"]+)">[^<]*</a>', lambda n: "" if dead(n.group(1)) else n.group(0), m.group(2)) + m.group(3), s, flags=re.S)
        s = re.sub(r'<li><button type="button" aria-haspopup="true"[^>]*>[^<]*<span class="caret"></span></button><div class="drop"></div></li>', "", s)
        # any other link: keep the words, drop the link
        s = re.sub(r'<a\b[^>]*href="([^"]+)"[^>]*>((?:(?!</a>).)*)</a>', lambda m: m.group(2) if dead(m.group(1)) else m.group(0), s, flags=re.S)
        if s != o:
            open(p, "w").write(s)


if __name__ == "__main__":
    if launch.live():
        import shutil, glob
        os.makedirs(OUT, exist_ok=True)
        for old in glob.glob(os.path.join(OUT, "*.html")):
            os.remove(old)
        src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site", "assets")
        shutil.copytree(src, os.path.join(OUT, "assets"), dirs_exist_ok=True)
        # the editor (Sveltia CMS) at /admin
        shutil.copytree(os.path.join(os.path.dirname(os.path.abspath(__file__)), "admin"), os.path.join(OUT, "admin"), dirs_exist_ok=True)
        shutil.copy(os.path.join(src, "favicon.ico"), os.path.join(OUT, "favicon.ico"))
        with open(os.path.join(OUT, INDEXNOW_KEY + ".txt"), "w") as kf:  # proves to Bing and others that we own the site
            kf.write(INDEXNOW_KEY)
        print("live build for day", launch.today_day(), "of the launch")
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    stories_index()
    home()
    import stages
    stages.build()
    if launch.live():
        prune_links()
    sitemaps()
    print("built", len([f for f in os.listdir(OUT) if f.endswith(".html")]), "pages")

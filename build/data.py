"""Content for the Controller Today preview. News, articles, appointments and jobs are real and sourced
(see content/*.md and the lists below). Partner news items are labeled samples."""

HUBS = [
    {"id": "close", "name": "Close & Operations",
     "desc": "The month-end close, reconciliations, journal entries, payables, receivables and cash.",
     "later": "Splits into The Close and AP, AR & Cash by month 6."},
    {"id": "reporting", "name": "Reporting & Controls",
     "desc": "SEC and private-company reporting, new standards, audit, SOX, fraud and controls over AI output.",
     "later": "Splits into Reporting & Audit and Controls & Risk by month 6."},
    {"id": "systems", "name": "Systems & AI",
     "desc": "ERP moves, close and AP software, AI agents in accounting, and what the tools really cost.",
     "later": "Splits further by month 6."},
    {"id": "careers", "name": "Careers & Learning",
     "desc": "Career paths, team structure, pay, certifications, and how the controller's job is changing.",
     "later": "Adds a learning and certification section by month 6."},
]

# Partner news: no items until a company pays for one. The page shows a contact box instead.
STORIES = []


# Number of the week: a real, checkable rule, not an invented statistic.
NUMBER = {"n": "60 days",
          "text": "How long a large accelerated filer has to file its 10-K after fiscal year-end. Accelerated filers get 75 days.",
          "src": "SEC release 33-8644",
          "url": "https://www.sec.gov/rules-regulations/2005/12/revisions-accelerated-filer-definition-accelerated-deadlines-filing-periodic-reports"}

BRIEFING_ISSUE = {"no": 1, "date": "Wednesday, December 23, 2026", "label": "Preview issue"}


import glob, math, os, re

CONTENT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "content")


def _load(path):
    import yaml, datetime as _dt
    raw = open(path).read()
    if raw.startswith("---\n"):
        _, head, body = raw.split("---\n", 2)
    else:  # older files: front matter first, then a line with ---
        head, body = raw.split("\n---\n", 1)
    meta = yaml.safe_load(head) or {}
    for k, v in list(meta.items()):
        if isinstance(v, (_dt.date, _dt.datetime)):
            meta[k] = v.isoformat()[:10]
        elif v is None:
            del meta[k]
        elif not isinstance(v, (str, bool, list)):
            meta[k] = str(v)
    meta["flagship"] = bool(meta.get("flagship"))
    if not meta.get("date") and meta.get("iso"):
        y, m, d = meta["iso"].split("-")
        meta["date"] = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][int(m) - 1] + f" {int(d)}, {y}"
    if not meta.get("added") and meta.get("iso"):
        meta["added"] = meta["iso"]
    meta["md"] = body.strip()
    words = len(re.findall(r"\w+", body))
    meta["words"] = words
    meta["mins"] = max(1, math.ceil(words / 230))
    return meta


ARTICLES = [_load(p) for p in sorted(glob.glob(os.path.join(CONTENT, "*.md")) + glob.glob(os.path.join(CONTENT, "news", "*.md")))]

# A picture uploaded in the CMS replaces the stock photo for that story.
from photos import PHOTOS as _PH, PATHS as _PATHS
for _s in ARTICLES:
    if _s.get("image"):
        _PATHS[_s["slug"]] = _s["image"].lstrip("/")
        _PH[_s["slug"]] = ("", _s.get("image_credit") or "Controller Today", _s.get("image_credit_url") or "", _s.get("image_alt") or _s["title"])
STORIES.extend(ARTICLES)

import launch as _launch
if _launch.live():
    STORIES[:] = [x for x in STORIES if _launch.is_live(x["slug"])]
    for x in STORIES:
        g = _launch.golive(x["slug"])
        x["added"] = g
        if x["kind"] != "news":  # articles show the day they went live; news keeps its event date
            x["iso"] = g
            y, m, d = g.split("-"); x["date"] = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][int(m) - 1] + f" {int(d)}, {y}"

# On the Move and Jobs live in build/data/moves.yml and build/data/jobs.yml (the CMS edits them).
from yamldata import load as _yload
_mv = _yload("moves.yml")
CFO_MOVES, ACCT_MOVES, MOVES_MONTH = _mv["cfo"], _mv["accounting"], _mv["month"]
_jb = _yload("jobs.yml")
JOBS_CHECKED, JOBS = _jb["checked"], _jb["jobs"]

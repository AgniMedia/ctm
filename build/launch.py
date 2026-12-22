"""Staggered launch: which page goes live on which day.

Preview build (default): every page is built, as now.
Live build: set CT_START (launch day, YYYY-MM-DD) and CT_LIVE_DATE (the day being built, YYYY-MM-DD).
Only pages whose day has come are written, into ../site-live/, and every link to a page that isn't live
yet is removed. A host runs the live build once a day so new pages appear on their day.
"""
import datetime, os

START = os.environ.get("CT_START")          # launch day, e.g. "2027-01-11"
LIVE_DATE = os.environ.get("CT_LIVE_DATE")  # the day being built

# Go-live days. Articles and news carry live_day in their own front matter (build/content/*.md).
# Everything else (templates, tools pages, wiki groups) is in build/data/launch.yml. Day 1 is launch day;
# a page not listed anywhere goes live on day 1 (home, hubs, About, Contact, legal, News, Articles, Briefing, Jobs, On the Move).
import glob as _glob, yaml as _yaml
_HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(_HERE, "data", "launch.yml")) as _f:
    _cfg = _yaml.safe_load(_f) or {}
EXCLUDE = set(_cfg.get("exclude") or [])
DAY = {x["page"]: int(x["day"]) for x in (_cfg.get("pages") or [])}
for _p in _glob.glob(os.path.join(_HERE, "content", "*.md")) + _glob.glob(os.path.join(_HERE, "content", "news", "*.md")):
    _raw = open(_p).read()
    if _raw.startswith("---\n"):
        _m = _yaml.safe_load(_raw.split("---\n", 2)[1]) or {}
        if _m.get("slug") and _m.get("live_day"):
            DAY[_m["slug"]] = int(_m["live_day"])
SCHEDULE = {}
for _k, _d in DAY.items():
    SCHEDULE.setdefault(_d, []).append(_k)
NEEDS_EDIT = {x["page"]: x["why"] for x in (_cfg.get("needs_edit") or [])}


def live():
    return bool(START and LIVE_DATE)


def _d(s):
    return datetime.date.fromisoformat(s)


def today_day():
    return (_d(LIVE_DATE) - _d(START)).days + 1


def is_live(key):
    if not live():
        return True
    if key in EXCLUDE:
        return False
    return DAY.get(key, 1) <= today_day()


def golive(key):
    """ISO date a page goes live (live builds only)."""
    return (_d(START) + datetime.timedelta(days=DAY.get(key, 1) - 1)).isoformat()

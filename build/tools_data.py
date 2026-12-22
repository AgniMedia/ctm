"""Templates, key dates and software guide. The data lives in build/data/*.yml (the CMS edits it)."""
from yamldata import load as _load

TEMPLATES = [{**{k: v for k, v in t.items() if k not in ("guide_url", "guide_label")}, "guide": (t["guide_url"], t["guide_label"])}
             for t in _load("templates.yml")["templates"]]

_kd = _load("key-dates.yml")
KEY_DATES = [{**{k: v for k, v in r.items() if k not in ("source_name", "source_url")}, "src": (r["source_name"], r["source_url"])}
             for r in _kd["dates"]]
NOW_ITEMS = [(x["text"], x["link"]) for x in _kd.get("now", [])]

SOFTWARE = _load("software.yml")["categories"]

import launch as _launch
if _launch.live():
    TEMPLATES = [t for t in TEMPLATES if _launch.is_live(t["slug"])]

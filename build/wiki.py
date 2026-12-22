"""Controller Wiki: short entries. Each: term, group, answer, controller (what it means for a controller),
optional example, related (terms), link (our page or None), src (label, url) for the defining body."""
GROUPS = ["Close and bookkeeping", "Reporting and standards", "Audit and controls", "Tax and compliance", "Roles and careers", "Authorities"]

from yamldata import load_dir as _load_dir

# Entries live in build/data/wiki/, one file per term (the CMS edits them).
E = [dict(t=x["term"], g=x["group"], a=x["answer"], c=x.get("for_controllers"), ex=x.get("example"),
          rel=x.get("related") or [], link=x.get("link"),
          src=(x["source_name"], x["source_url"]) if x.get("source_url") else None)
     for x in sorted(_load_dir("wiki"), key=lambda x: (x.get("order") or 9999, x["term"].lower()))]

import launch as _launch
if _launch.live():
    E = [x for x in E if _launch.is_live("wiki:" + x["g"])]

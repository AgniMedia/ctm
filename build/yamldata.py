"""Loads the editable data files in build/data (the CMS edits these)."""
import datetime, glob, os
import yaml

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def _clean(v):
    if isinstance(v, (datetime.date, datetime.datetime)):
        return v.isoformat()[:10]
    if isinstance(v, dict):
        return {k: _clean(x) for k, x in v.items()}
    if isinstance(v, list):
        return [_clean(x) for x in v]
    return v


def load(name):
    with open(os.path.join(DATA, name)) as f:
        return _clean(yaml.safe_load(f)) or {}


def load_dir(name):
    out = []
    for p in sorted(glob.glob(os.path.join(DATA, name, "*.yml"))):
        with open(p) as f:
            out.append(_clean(yaml.safe_load(f)))
    return out

"""Tell Bing and the other IndexNow search engines which pages are new today.

Usage: python3 indexnow.py PREVIOUS_LIST TODAY_LIST
Each list holds one page file name per line (the .html files of a build).
Sends the pages in today's list that were not in the previous one, plus the
home page and the news page, which change every day. Never fails the build.
"""
import json
import os
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import INDEXNOW_KEY  # noqa: E402  (reads the key only; building happens under __main__)


def names(path):
    try:
        with open(path) as f:
            return {line.strip() for line in f if line.strip().endswith(".html")}
    except OSError:
        return set()


def main():
    site = (os.environ.get("CT_SITE_URL") or "").rstrip("/")
    if not site.startswith("https://"):
        print("IndexNow: SITE_URL not set, nothing sent")
        return
    prev, today = names(sys.argv[1]), names(sys.argv[2])
    new = sorted(today - prev)
    pages = [p for p in ["index.html", "news.html"] if p in today] + [p for p in new if p not in ("index.html", "news.html", "404.html")]
    urls = [f"{site}/" if p == "index.html" else f"{site}/{p}" for p in pages]
    if not urls:
        print("IndexNow: nothing new")
        return
    host = site.split("://", 1)[1]
    body = json.dumps({"host": host, "key": INDEXNOW_KEY, "keyLocation": f"{site}/{INDEXNOW_KEY}.txt",
                       "urlList": urls[:10000]}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"IndexNow: sent {len(urls)} pages, answer {r.status}")
    except Exception as ex:  # a failed ping must never stop the site
        print(f"IndexNow: not sent ({ex})")
    for u in urls:
        print("  ", u)


if __name__ == "__main__":
    main()

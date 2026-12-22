#!/usr/bin/env python3
"""Rough render of a page to PNG with WeasyPrint for a layout check (not a real browser).
Usage: python3 shot.py page.html width out.png"""
import os, re, subprocess, sys, tempfile
from weasyprint import HTML, CSS

site = os.environ.get("CT_SITE") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
page, width, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
css = open(os.path.join(site, "assets", "site.css")).read()
css = re.sub(r"light-dark\(([^,()]+),[^()]+\)", r"\1", css)
# fold media queries by hand for the chosen width
def fold(m):
    w = int(m.group(1)); body = m.group(2)
    return body if width <= w else ""
css = re.sub(r"@media\(max-width:(\d+)px\)\{((?:[^{}]*\{[^{}]*\})*)\s*\}", fold, css)
css += f"@page{{size:{width}px 6000px;margin:0}} .menu{{position:static}} .nav{{position:static}} .ph{{height:{130 if width>700 else 90}px}} .ph.sq{{height:64px}} .ph.wide{{height:170px}} .leadbox .ph{{height:330px}} .ticker .run{{width:3000px}}"
doc = open(os.path.join(site, page)).read()
doc = re.sub(r'<link rel="stylesheet" href="assets/site.css">', "", doc)
with tempfile.TemporaryDirectory() as d:
    pdf = os.path.join(d, "p.pdf")
    HTML(string=doc, base_url=site + "/").write_pdf(pdf, stylesheets=[CSS(string=css)])
    subprocess.run(["pdftoppm", "-png", "-r", "48", "-f", "1", "-l", "1", "-singlefile", pdf, out[:-4]], check=True)
print("ok", out)

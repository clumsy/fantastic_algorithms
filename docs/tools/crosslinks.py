"""Add links between related posts, from related.py, to the end of each post's Further Reading list.

Idempotent: the links it adds carry class="related" and are replaced on each run, so related.py
is the source. A link is skipped when the post already links to that post anywhere else, except in
the reading-order line under the title, which readpaths.py writes after this runs.
"""
import html
import os
import re
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)
from related import PAIRS   # noqa: E402

index = open(os.path.join(DOCS, "index.html")).read()
titles = dict(re.findall(r'<li><a href="([^"/]+)/index.html">([^<]+)</a>', index))

links = {}                                  # post -> [(target, why)]
for a, b, why_b, why_a in PAIRS:
    for src, dst, why in ((a, b, why_b), (b, a, why_a)):
        if src not in titles or dst not in titles:
            sys.exit(f"related.py: unknown post {src if src not in titles else dst}")
        if why and dst not in [d for d, _ in links.setdefault(src, [])]:
            links[src].append((dst, why))

added = 0
for slug in titles:
    path = os.path.join(DOCS, slug, "index.html")
    h = open(path).read()
    h2 = re.sub(r'\n<li class="related">.*?</li>', "", h)
    m = re.search(r'(<h3 id="further-reading">Further Reading</h3>\s*<ul>.*?)(\n?</ul>)', h2, re.S)
    if not m:
        if links.get(slug):
            sys.exit(f"{slug}: no Further Reading list for its related links")
        continue
    body = re.sub(r"<!-- reading -->.*?<!-- /reading -->", "", h2, flags=re.S)
    items = []
    for dst, why in links.get(slug, []):
        if f'href="../{dst}/index.html' in body:
            continue
        items.append(f'\n<li class="related"><a href="../{dst}/index.html">{titles[dst]}</a> - {html.escape(why, quote=False)}.</li>')
    h2 = h2[:m.end(1)] + "".join(items) + h2[m.end(1):]
    added += len(items)
    if h2 != h:
        open(path, "w").write(h2)
print(f"crosslinks: {added} related links")

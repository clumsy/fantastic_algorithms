#!/usr/bin/env python3
"""Site consistency checks: every relative link and image resolves, the index
lists exactly the post folders, each post has the theme, contents and figure scripts, the favicon, an intuition section, a complexity section with time and memory and
a "// BEGIN core" block (and no prev/next pager), the complexity cheat sheet, the reading paths and the which-algorithm questions list every post, no post links to the repository's code branches, the labels of figures and margin cues are outlines, and the dark themes know every pale colour of the figures."""
import os
import re
import sys
from html import unescape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs") if os.path.isfile(os.path.join(ROOT, "docs", "index.html")) else ROOT
problems = []

index = open(os.path.join(DOCS, "index.html")).read()
listed = re.findall(r'<li><a href="([^"/]+)/index.html"', index)
folders = sorted(d for d in os.listdir(DOCS) if os.path.isfile(os.path.join(DOCS, d, "index.html")) and not d.startswith("_"))
if sorted(listed) != folders:
    problems.append(f"index lists {sorted(set(listed) ^ set(folders))} inconsistently with the post folders")
if len(listed) != len(set(listed)):
    problems.append("index lists a post twice")

for r, _, files in os.walk(DOCS):
    if "/_" in r.replace(DOCS, ""):
        continue
    for f in files:
        if not f.endswith(".html"):
            continue
        p = os.path.join(r, f)
        s = open(p).read()
        for ref in re.findall(r'(?:href|src)="([^"]+)"', s):
            if re.match(r"(https?:|mailto:|#|data:)", ref) or "'" in ref or "+" in ref:
                continue
            target = os.path.normpath(os.path.join(r, unescape(ref).split("#")[0].split("?")[0]))
            if not os.path.exists(target):
                problems.append(f"{os.path.relpath(p, DOCS)}: broken link {ref}")
        if re.search(r"fantastic_algorithms/(blob|tree)/", s):
            problems.append(f"{os.path.relpath(p, DOCS)}: links to a code branch")

for slug in listed:
    s = open(os.path.join(DOCS, slug, "index.html")).read()
    for needle, what in [('<script src="../theme.js"></script>', "theme script"), ('href="../favicon.svg"', "favicon"), ('<script src="../mathjax.js"></script>', "MathJax loader"), ('<script src="../toc.js"></script>', "contents script"), ('<script src="../figures.js"></script>', "figures script"), ('<script src="../formula.js"></script>', "formula script"), ('<script src="../progress.js"></script>', "progress script"), ('<h3 id="where-to-use">', "where-to-use section"), ('<h3 id="recall">', "check-yourself section"), ('<h3 id="intuition">', "intuition section"), ('<h3 id="complexity">', "complexity section"), ('<li><strong>Time:</strong>', "time complexity"), ('<li><strong>Memory:</strong>', "memory complexity"), ("// BEGIN core", "core block")]:
        if needle not in s:
            problems.append(f"{slug}: missing {what}")
    if 'class="pager"' in s or "<!-- pager -->" in s:
        problems.append(f"{slug}: still has a prev/next pager")

sheet = os.path.join(DOCS, "complexity.html")
if not os.path.exists(sheet):
    problems.append("complexity.html is missing (run tools/cheatsheet.py)")
else:
    rows = re.findall(r'<td><a href="([^"/]+)/index.html#complexity">', open(sheet).read())
    if rows != listed:
        problems.append("complexity.html does not list the posts of the index in order (run tools/cheatsheet.py)")
if 'href="complexity.html"' not in index:
    problems.append("the index does not link to complexity.html")
paths = os.path.join(DOCS, "reading-paths.html")
if not os.path.exists(paths):
    problems.append("reading-paths.html is missing (run tools/readpaths.py)")
else:
    drawn = set(re.findall(r'<a href="([^"/]+)/index.html"', open(paths).read()))
    if drawn != set(listed):
        problems.append(f"reading-paths.html does not show every post: {sorted(set(listed) ^ drawn)[:5]}")
for page in ["reading-paths.html", "find.html", "quiz.html", "today.html", "lookalikes.html"]:
    if not os.path.exists(os.path.join(DOCS, page)):
        problems.append(f"{page} is missing (run tools/pages.py)")
    if f'href="{page}"' not in index:
        problems.append(f"the index does not link to {page}")
if 'href="review.html"' not in open(os.path.join(DOCS, "today.html")).read():
    problems.append("today.html does not link to review.html")
if os.path.exists(os.path.join(DOCS, "find.html")):
    named = set(re.findall(r'<a href="([^"/]+)/index.html"', open(os.path.join(DOCS, "find.html")).read()))
    if named != set(listed):
        problems.append(f"find.html does not lead to every post: {sorted(set(listed) ^ named)[:5]}")

# the labels of figures and margin cues are outlines, so that they look the same on every system: see tools/mathlabel.py
for slug in listed:
    imgs = os.path.join(DOCS, slug, "img")
    drawings = [(f, open(os.path.join(imgs, f)).read()) for f in sorted(os.listdir(imgs)) if f.endswith(".svg")] if os.path.isdir(imgs) else []
    cues = re.search(r'<aside class="cues".*?</aside>', open(os.path.join(DOCS, slug, "index.html")).read(), re.S)
    drawings += [("margin cue", svg) for svg in re.findall(r"<svg.*?</svg>", cues.group(0), re.S)] if cues else []
    for name, svg in drawings:
        live = re.search(r"<text[^>]*>(.*?)</text>", svg, re.S)
        if live:
            problems.append(f"{slug}, {name}: the label {unescape(live.group(1))!r} is text, not an outline (see tools/mathlabel.py)")

# the dark themes make the text of a figure light, so they have to know every pale fill, or nobody can read what stands on it
mapped = {c.lower() for c in re.findall(r'\[fill="([^"]+)" i\]', open(os.path.join(DOCS, "style.css")).read())}
for slug in set(listed) - {"discrete-cosine-transform", "l-systems", "mandelbrot"}:            # their shades are the picture itself
    imgs = os.path.join(DOCS, slug, "img")
    for f in sorted(os.listdir(imgs)) if os.path.isdir(imgs) else []:
        for c in sorted(set(re.findall(r'fill="(#[0-9a-fA-F]{6})"', open(os.path.join(imgs, f)).read())) if f.endswith(".svg") else []):
            r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
            if 0.3 * r + 0.59 * g + 0.11 * b > 185 and c.lower() not in mapped:
                problems.append(f"{slug}, {f}: the dark themes don't know the pale colour {c} (see the figure colours in style.css)")

# every page tells search engines and link previews what it is about, in its own words, and is in the sitemap
site, described = "https://clumsy.github.io/fantastic_algorithms/", {}
for page in [f"{s}/index.html" for s in listed] + sorted(f for f in os.listdir(DOCS) if f.endswith(".html")):
    s = open(os.path.join(DOCS, page)).read()
    text, at = re.findall(r'<meta name="description" content="([^"]*)"', s), site + page.removesuffix("index.html")
    if len(text) != 1 or not 40 <= len(unescape(text[0])) <= 201 or re.search(r"[\\\\$]", text[0]):
        problems.append(f"{page}: needs one description of 40 to 200 plain characters (run tools/meta.py)")
    elif described.setdefault(text[0], at) != at:
        problems.append(f"{page}: has the same description as {described[text[0]]}")
    if s.count(f'<link rel="canonical" href="{at}"/>') != 1:
        problems.append(f"{page}: its canonical address is missing or wrong")
    described.setdefault(at, at)
sitemap = re.findall(r"<loc>([^<]+)</loc>", open(os.path.join(DOCS, "sitemap.xml")).read()) if os.path.exists(os.path.join(DOCS, "sitemap.xml")) else []
if len(sitemap) != len(set(sitemap)) or set(sitemap) != {a for a in described.values()}:
    problems.append("sitemap.xml does not list every page once (run tools/meta.py)")

for p in problems:
    print("FAIL", p)
print(f"{len(listed)} posts checked, {len(problems)} problem(s)")
sys.exit(1 if problems else 0)

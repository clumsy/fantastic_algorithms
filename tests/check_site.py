#!/usr/bin/env python3
"""Site consistency checks: every relative link and image resolves, the index
lists exactly the post folders, each post has the theme, contents and figure scripts, the favicon, an intuition section, a complexity section with time and memory and
a "// BEGIN core" block (and no prev/next pager), the complexity cheat sheet, the reading paths and the which-algorithm questions list every post, no post links to the repository's code branches, and the maths in the labels of figures and margin cues is typeset."""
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
    for needle, what in [('<script src="../theme.js"></script>', "theme script"), ('href="../favicon.svg"', "favicon"), ('<script src="../mathjax.js"></script>', "MathJax loader"), ('<script src="../toc.js"></script>', "contents script"), ('<script src="../figures.js"></script>', "figures script"), ('<script src="../formula.js"></script>', "formula script"), ('<script src="../progress.js"></script>', "progress script"), ('<h3 id="recall">', "check-yourself section"), ('<h3 id="intuition">', "intuition section"), ('<h3 id="complexity">', "complexity section"), ('<li><strong>Time:</strong>', "time complexity"), ('<li><strong>Memory:</strong>', "memory complexity"), ("// BEGIN core", "core block")]:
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
for page in ["reading-paths.html", "find.html", "review.html", "lookalikes.html"]:
    if not os.path.exists(os.path.join(DOCS, page)):
        problems.append(f"{page} is missing (run tools/pages.py)")
    if f'href="{page}"' not in index:
        problems.append(f"the index does not link to {page}")
if os.path.exists(os.path.join(DOCS, "find.html")):
    named = set(re.findall(r'<a href="([^"/]+)/index.html"', open(os.path.join(DOCS, "find.html")).read()))
    if named != set(listed):
        problems.append(f"find.html does not lead to every post: {sorted(set(listed) ^ named)[:5]}")

# maths left as plain text in a drawing: log2(n), eps, x^2, x₁, or the $ signs of a Tex label that never reached mathlabel.py
PLAIN = re.compile(r"log2\(|\beps\b|\w\^[\w({]|[₀-₉²³ⁿ√]|\$[A-Za-z\\][^$]*\$")
for slug in listed:
    drawings = [(f, open(os.path.join(DOCS, slug, "img", f)).read()) for f in sorted(os.listdir(os.path.join(DOCS, slug, "img"))) if f.endswith(".svg")] if os.path.isdir(os.path.join(DOCS, slug, "img")) else []
    cues = re.search(r'<aside class="cues".*?</aside>', open(os.path.join(DOCS, slug, "index.html")).read(), re.S)
    drawings += [("margin cue", svg) for svg in re.findall(r"<svg.*?</svg>", cues.group(0), re.S)] if cues else []
    for name, svg in drawings:
        for t in re.findall(r"<text[^>]*>(.*?)</text>", svg, re.S):
            t = unescape(re.sub(r"<[^>]+>", "", t))
            if PLAIN.search(t):
                problems.append(f"{slug}, {name}: maths as plain text in the label {t!r} (see tools/mathlabel.py)")

for p in problems:
    print("FAIL", p)
print(f"{len(listed)} posts checked, {len(problems)} problem(s)")
sys.exit(1 if problems else 0)

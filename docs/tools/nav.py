"""Add the theme, contents, margin-cue, figure and progress scripts and the favicon links to every post listed in index.html.

Idempotent: the script and icon tags are only added where they are missing. Posts no longer have a
previous/next pager (the order of index.html says nothing about which post to read next); any old
pager block is removed.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START, END = "<!-- pager -->", "<!-- /pager -->"

def add_theme(html, script, css):
    link = f'<link rel="stylesheet" href="{css}" />'
    if link not in html:
        sys.exit("stylesheet link not found")
    base = css[: -len("style.css")]
    tags = [
        f'<link rel="icon" href="{base}favicon.svg" type="image/svg+xml" />',
        f'<link rel="icon" href="{base}favicon.png" type="image/png" sizes="64x64" />',
        f'<link rel="apple-touch-icon" href="{base}apple-touch-icon.png" />',
        f'<script src="{script}"></script>',
    ]
    if base:                                # posts only: the index has no sections or figures
        tags.append(f'<script src="{base}toc.js"></script>')
        tags.append(f'<script src="{base}cue.js"></script>')
        tags.append(f'<script src="{base}figures.js"></script>')
        tags.append(f'<script src="{base}formula.js"></script>')
        tags.append(f'<script src="{base}progress.js"></script>')
    prev = link                             # each missing tag goes right after the one before it
    for tag in tags:
        if tag not in html:
            html = html.replace(prev, prev + "\n    " + tag, 1)
        prev = tag
    return html


index = open(os.path.join(ROOT, "index.html")).read()
posts = re.findall(r'<li><a href="([^"/]+)/index.html">([^<]+)</a>', index)
if not posts:
    sys.exit("no posts found in index.html")

for k, (slug, title) in enumerate(posts):
    path = os.path.join(ROOT, slug, "index.html")
    html = open(path).read()
    html = re.sub(r"\n *" + re.escape(START) + r".*?" + re.escape(END), "", html, flags=re.S)
    html = add_theme(html, "../theme.js", "../style.css")
    open(path, "w").write(html)
    print(f"{k + 1:2d}. {slug}")

open(os.path.join(ROOT, "index.html"), "w").write(add_theme(index, "theme.js", "style.css"))

"""Add previous/next links, the theme, contents and figure scripts and the favicon links to every post,
in the order of index.html.

Idempotent: the block between the pager markers is replaced on each run,
and the script and icon tags are only added where they are missing.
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
        tags.append(f'<script src="{base}figures.js"></script>')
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
    prev_link = f'<a href="../{posts[k - 1][0]}/index.html">← {posts[k - 1][1]}</a>' if k > 0 else "<span></span>"
    next_link = f'<a href="../{posts[k + 1][0]}/index.html">{posts[k + 1][1]} →</a>' if k + 1 < len(posts) else "<span></span>"
    block = f'{START}\n      <nav class="pager">{prev_link}{next_link}</nav>\n      {END}'
    if START in html:
        html = re.sub(re.escape(START) + r".*?" + re.escape(END), block, html, flags=re.S)
    else:
        anchor = "      </div>\n    </div>\n    <footer></footer>"
        if anchor not in html:
            sys.exit(f"{slug}: layout anchor not found")
        html = html.replace(anchor, "      " + block + "\n" + anchor, 1)
    html = add_theme(html, "../theme.js", "../style.css")
    open(path, "w").write(html)
    print(f"{k + 1:2d}. {slug}")

open(os.path.join(ROOT, "index.html"), "w").write(add_theme(index, "theme.js", "style.css"))

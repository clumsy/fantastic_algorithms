"""Write complexity.html: one row per post, in the order of index.html, with the
headline time and memory bounds each post's Complexity section carries in its
data-time and data-memory attributes.

Run from anywhere; build.sh runs it, so CI fails when the page is out of date.
"""
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
index = open(os.path.join(ROOT, "index.html")).read()
posts = re.findall(r'<li><a href="([^"/]+)/index.html">([^<]+)</a>', index)
if not posts:
    sys.exit("no posts found in index.html")

rows = []
for slug, title in posts:
    page = open(os.path.join(ROOT, slug, "index.html")).read()
    m = re.search(r'<ul class="complexity" data-time="([^"]*)" data-memory="([^"]*)">', page)
    if not m:
        sys.exit(f"{slug}: no complexity summary")
    time, memory = (html.unescape(x) for x in m.groups())
    esc = lambda s: html.escape(s, quote=False)
    rows.append(f'          <tr><td><a href="{slug}/index.html#complexity">{title}</a></td>'
                f'<td>{esc(time)}</td><td>{esc(memory)}</td></tr>')

out = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8"/>
    <meta name="viewport" content="width=device-width, initial-scale=1"/>
    <title>Complexity Cheat Sheet - Fantastic Algorithms</title>
    <link rel="stylesheet" href="style.css" />
    <link rel="icon" href="favicon.svg" type="image/svg+xml" />
    <link rel="icon" href="favicon.png" type="image/png" sizes="64x64" />
    <link rel="apple-touch-icon" href="apple-touch-icon.png" />
    <script src="theme.js"></script>
<script>
MathJax = {{
  tex: {{
    inlineMath: [['$', '$'], ['\\\\(', '\\\\)']]
  }}
}};
</script>
<script id="MathJax-script" async
  src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js">
</script>
  </head>
  <body>
    <div id="wrapper">
      <nav class="home"><a href="index.html">← All posts</a></nav>
      <div id="content">
        <h1>Complexity Cheat Sheet</h1>
        <p>The headline time and memory bounds of every post, for the code on its page. Each name links to the post's Complexity section, which explains the bound and its variants.</p>
        <div class="cheatsheet-wrap">
        <table class="cheatsheet">
          <thead><tr><th>Algorithm</th><th>Time</th><th>Memory</th></tr></thead>
          <tbody>
{chr(10).join(rows)}
          </tbody>
        </table>
        </div>
      </div>
    </div>
  </body>
</html>
"""
path = os.path.join(ROOT, "complexity.html")
old = open(path).read() if os.path.exists(path) else None
if old != out:
    open(path, "w").write(out)
print(f"complexity.html: {len(rows)} posts" + ("" if old != out else " (unchanged)"))

"""The frame shared by the pages beside the posts that finder.py, lookalikes.py and review.py write."""
import os

DOCS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def write_file(name, text):
    """write docs/<name> if it changed; returns the note the tools print"""
    path = os.path.join(DOCS, name)
    old = open(path).read() if os.path.exists(path) else None
    if old != text:
        open(path, "w").write(text)
    return "" if old != text else " (unchanged)"


def write_page(name, title, body, scripts=(), maths=True):
    tags = "".join(f'\n    <script src="{s}"></script>' for s in (["mathjax.js"] if maths else []) + list(scripts))
    return write_file(name, f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8"/>
    <meta name="viewport" content="width=device-width, initial-scale=1"/>
    <title>{title} - Fantastic Algorithms</title>
    <link rel="stylesheet" href="style.css" />
    <link rel="icon" href="favicon.svg" type="image/svg+xml" />
    <link rel="icon" href="favicon.png" type="image/png" sizes="64x64" />
    <link rel="apple-touch-icon" href="apple-touch-icon.png" />
    <script src="theme.js"></script>{tags}
  </head>
  <body>
    <div id="wrapper">
      <nav class="home"><a href="index.html">← All posts</a></nav>
      <div id="content">
        {body}
      </div>
    </div>
  </body>
</html>
""")

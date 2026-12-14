"""Insert (or refresh) two sections in every post listed in index.html:

- Intuition, right after the Introduction, from intuition.py
- Complexity, time and memory, right before the Demo, from complexity.py,
  with the one-line bounds for the cheat sheet in data attributes

Idempotent: an existing section is replaced, so the texts here are the source.
"""
import html
import os
import re
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)
from intuition import TEXT as INTUITION            # noqa: E402
from complexity import TEXT as COMPLEXITY, SHORT   # noqa: E402

index = open(os.path.join(DOCS, "index.html")).read()
slugs = re.findall(r'<li><a href="([^"/]+)/index.html">', index)
for name, texts in [("intuition.py", INTUITION), ("complexity.py TEXT", COMPLEXITY), ("complexity.py SHORT", SHORT)]:
    if set(slugs) != set(texts):
        sys.exit(f"{name} and index.html disagree on: {sorted(set(slugs) ^ set(texts))}")


def maths(m):
    """`n - k` in intuition.py: a small expression in plain prose, coloured like inline maths, its letters bold
    italic as variables (<var>) and a hyphen turned into a minus sign; log stays upright."""
    inner = re.sub(r"(?<![A-Za-z])(log2|log|C)(?![A-Za-z])|([A-Za-z])", lambda v: v.group(0) if v.group(1) else f"<var>{v.group(2)}</var>", m.group(1))
    return '<span class="maths">' + inner.replace(" - ", " \u2212 ") + "</span>"


def cap(t):
    return t[0].upper() + t[1:] if t[0].isalpha() else t


for slug in slugs:
    path = os.path.join(DOCS, slug, "index.html")
    h = open(path).read()

    text = re.sub(r"`([^`]+)`", maths, html.escape(INTUITION[slug], quote=False))
    block = '<h3 id="intuition">Intuition</h3>\n<p>' + text + '</p>\n\n'
    h = re.sub(r'<h3 id="intuition">Intuition</h3>\n<p[^>]*>.*?</p>\n\n', '', h, flags=re.S)   # the paragraph may carry a margin-cue mark
    i = h.index('<h3 id="introduction">')
    j = h.index('<h3 id=', i + 10)
    h = h[:j] + block + h[j:]

    time, mem = COMPLEXITY[slug]
    if '<' in time + mem or '&' in time + mem:
        sys.exit(f"{slug}: complexity text must not contain HTML")
    st, sm = (html.escape(x, quote=True) for x in SHORT[slug])
    block = ('<h3 id="complexity">Complexity</h3>\n'
             f'<ul class="complexity" data-time="{st}" data-memory="{sm}">\n'
             f'<li><strong>Time:</strong> {cap(time)}</li>\n'
             f'<li><strong>Memory:</strong> {cap(mem)}</li>\n</ul>\n\n')
    h = re.sub(r'<h3 id="complexity">Complexity</h3>\n<ul[^>]*>\n.*?</ul>\n\n', '', h, flags=re.S)
    i = h.index('<h3 id="demo">')
    h = h[:i] + block + h[i:]

    if h != open(path).read():
        open(path, "w").write(h)
print(f"sections: {len(slugs)} posts")

"""Insert (or refresh) these sections in every post listed in index.html:

- Intuition, right after the Introduction, from intuition.py
- Complexity, time and memory, right before the Demo, from complexity.py,
  with the one-line bounds for the cheat sheet in data attributes
- Where to Use It, before Check Yourself, from uses.py
- Check Yourself, right before Further Reading, from recall.py, for the posts it lists, with links to
  the look-alikes page (lookalikes.py) from the posts that are easily mixed up with another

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
from recall import RECALL                          # noqa: E402
from lookalikes import links                       # noqa: E402
from uses import USES                              # noqa: E402

index = open(os.path.join(DOCS, "index.html")).read()
slugs = re.findall(r'<li><a href="([^"/]+)/index.html">', index)
for name, texts in [("intuition.py", INTUITION), ("complexity.py TEXT", COMPLEXITY), ("complexity.py SHORT", SHORT)]:
    if set(slugs) != set(texts):
        sys.exit(f"{name} and index.html disagree on: {sorted(set(slugs) ^ set(texts))}")

if set(RECALL) - set(slugs):
    sys.exit(f"recall.py: unknown posts {sorted(set(RECALL) - set(slugs))}")


def maths(m):
    """`n - k` in intuition.py: a small expression in plain prose, typeset by MathJax like the posts' other inline
    maths ($\\log_2(1/p)$ and not log2(1/p)): the plain-text spellings become TeX."""
    t = m.group(1)
    for a, b in (("−", "-"), ("…", r"\dots"), ("ⁿ", "^n"), ("²", "^2"), ("√k", r"\sqrt k")):
        t = t.replace(a, b)
    t = re.sub(r"C\((\w+),\s*(\w+)\)", r"\\binom{\1}{\2}", t)
    t = re.sub(r"(?<![A-Za-z\\])log2(?![A-Za-z])", r"\\log_2", t)
    t = re.sub(r"(?<![A-Za-z\\])log(?![A-Za-z_])", r"\\log", t)
    return "$" + t + "$"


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

    h = re.sub(r'<h3 id="where-to-use">.*?(?=<h3 id="(?:recall|further-reading)">)', '', h, flags=re.S)
    h = re.sub(r'<h3 id="recall">.*?(?=<h3 id="further-reading">)', '', h, flags=re.S)
    text = lambda t: html.escape(t, quote=False)
    block = '<h3 id="where-to-use">Where to Use It</h3>\n<ul class="uses">\n' + ''.join(
        f'<li><strong>{text(cap(problem))}.</strong> {text(how)}</li>\n' for problem, how, _ in USES[slug]) + '</ul>\n\n'
    i = h.index('<h3 id="further-reading">')
    h = h[:i] + block + h[i:]
    if slug in RECALL:
        line, questions = RECALL[slug]
        block = f'<h3 id="recall">Check Yourself</h3>\n<p class="remember">{html.escape(line, quote=False)}</p>\n' + ''.join(
            f'<details class="recall"><summary>{html.escape(q, quote=False)}</summary>\n<p>{html.escape(a, quote=False)}</p></details>\n' for q, a in questions)
        alike = [f'<a href="../{to}">{html.escape(name, quote=False)}</a>' for name, to in links(slug)]
        if alike:
            block += '<p class="alike">Easily mixed up with ' + (", ".join(alike[:-1]) + " and " if len(alike) > 1 else "") + alike[-1] + ".</p>\n"
        block += '\n'
        i = h.index('<h3 id="further-reading">')
        h = h[:i] + block + h[i:]

    if h != open(path).read():
        open(path, "w").write(h)
print(f"sections: {len(slugs)} posts")

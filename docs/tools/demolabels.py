"""Fill in the maths and the titles that the demos draw, as outlines from mathlabel.py.

A demo's script marks the place with a comment before a string:
  svg += '<g transform="translate(375,252)">' + /*math 11 gray middle \\log N*/'' + '</g>';
is a label of size 11, in gray, with its middle at (375, 252). A title is /*text 11 gray start the bits of $n$*/'': words,
with maths between $ signs. Only text that never changes can be written so; the rest of a demo is live text. The string is written here, so the comment is the source
(in the script in pages/ for a generated post, in the page for the others). Idempotent.
"""
import glob
import os
import re

from mathlabel import Tex, label

DOCS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARK = re.compile(r"(/\*(math|text) ([\d.]+) (\S+) (start|middle|end) (.*?)\*/)'[^']*'")

count = 0
for path in sorted(glob.glob(os.path.join(DOCS, "*", "index.html"))):
    page = open(path).read()
    if not MARK.search(page):
        continue
    new, n = MARK.subn(lambda m: f"{m[1]}'{label(0, 0, Tex(f'${m[6]}$' if m[2] == 'math' else m[6]), float(m[3]), m[4], m[5])}'", page)
    count += n
    if new != page:
        open(path, "w").write(new)
print(f"demo labels: {count} drawn as outlines")

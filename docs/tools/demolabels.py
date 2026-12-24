"""Fill in the maths of the labels that the demos draw, as outlines from mathlabel.py.

A demo's script marks the place with a comment before a string:
  svg += '<g transform="translate(375,252)">' + /*math 11 gray middle \\log N*/'' + '</g>';
is a label of size 11, in gray, with its middle at (375, 252). The string is written here, so the comment is the source
(in the script in pages/ for a generated post, in the page for the others). Idempotent.
"""
import glob
import os
import re

from mathlabel import Tex, label

DOCS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARK = re.compile(r"(/\*math ([\d.]+) (\S+) (start|middle|end) (.*?)\*/)'[^']*'")

count = 0
for path in sorted(glob.glob(os.path.join(DOCS, "*", "index.html"))):
    page = open(path).read()
    if "/*math " not in page:
        continue
    new, n = MARK.subn(lambda m: f"{m[1]}'{label(0, 0, Tex(f'${m[5]}$'), float(m[2]), m[3], m[4])}'", page)
    count += n
    if new != page:
        open(path, "w").write(new)
print(f"demo labels: {count} with maths")

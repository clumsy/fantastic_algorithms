"""venn: three overlapping sets A, B, C; each region is labelled with how many times the alternating sum counts it
at each level (singles, pairs, triple) and the total, which is always 1."""
import sys, math
from math import comb
sys.path.insert(0, "../tools")
from svg import SVG

s = SVG(700, 330)
C = {"A": (150, 130), "B": (250, 130), "C": (200, 215)}
col = {"A": "#d63031", "B": "#2962ff", "C": "#27ae60"}
for k, (x, y) in C.items():
    s.parts.append(f'<circle cx="{x}" cy="{y}" r="88" fill="{col[k]}" fill-opacity="0.12" stroke="{col[k]}" stroke-width="2"/>')
s.text(85, 55, "A", size=16, color=col["A"], italic=True); s.text(315, 55, "B", size=16, color=col["B"], italic=True); s.text(200, 322, "C", size=16, color=col["C"], italic=True)
regions = {1: [(110, 115), (290, 115), (200, 265)], 2: [(200, 100), (148, 195), (252, 195)], 3: [(200, 160)]}
for j, pts in regions.items():
    for (x, y) in pts:
        terms = [comb(j, i) for i in range(1, j + 1)]
        expr = "".join((("+" if i % 2 == 0 else "−") if i else "") + str(t) for i, t in enumerate(terms))
        s.text(x, y, expr, size=13)
        assert sum((-1) ** i * t for i, t in enumerate(terms)) == 1
X = 400
s.text(X, 50, "an element in j of the sets is counted", size=12, color="gray", anchor="start")
rows = [("in one set", "1", "1"), ("in two sets", "2 − 1", "1"), ("in all three", "3 − 3 + 1", "1")]
y = 82
for name, e, tot in rows:
    s.text(X, y, name, size=12, anchor="start"); s.text(X + 110, y, e, size=12, anchor="start"); s.text(X + 200, y, "= " + tot, size=12, color="red", anchor="start"); y += 24
s.text(X, y + 12, "levels: + singles, − pairs, + triples", size=12, color="gray", anchor="start")
s.text(X, y + 40, "with j sets: C(j,1) − C(j,2) + … = 1 − (1 − 1)ʲ = 1", size=12, anchor="start")
s.text(X, y + 64, "and an element in none of them: 0", size=12, color="gray", anchor="start")
s.save("img/venn.svg")
print("ok")

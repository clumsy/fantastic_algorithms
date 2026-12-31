"""step: one round at a larger party. Wish 3 isn't fulfilled, so its three guests are tossed again; only the dashed wishes share one of them."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

WISH = {1: (1, 2, 5), 2: (1, 7, 8), 3: (3, 4, 6), 4: (2, 4, 8), 5: (5, 6, 7), 6: (7, 8, 2)}
bad = 3
near = {i for i, g in WISH.items() if i != bad and set(g) & set(WISH[bad])}
assert near == {4, 5}
s = SVG(560, 262)
GX = lambda g: 36 + (g - 1) * 70
WX = lambda i: 56 + (i - 1) * 90
for i, g in WISH.items():
    for v in g: s.line(WX(i), 208, GX(v), 58, color="darkorange" if i == bad else "#bbbbbb", arrow=False, sw=3 if i == bad else 1.4, dash=i in near)
for v in range(1, 9):
    on = v in WISH[bad]
    s.circle(GX(v), 40, 20, stroke="darkorange" if on else "black", fill="#ffe2d9" if on else "white", sw=2.6 if on else 1.4); s.text(GX(v), 47, Plain("ABCDEFGH"[v - 1]), size=20)
for i in WISH:
    on = i == bad
    s.rect(WX(i) - 36, 208, 72, 38, stroke="darkorange" if on else "black", fill="#ffe2d9" if on else "white", dash=i in near, sw=2.6 if on else 1.4); s.text(WX(i), 233, Plain(f"wish {i}"), size=18)
s.save("img/step.svg")

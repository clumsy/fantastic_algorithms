"""necklaces: all sixteen necklaces with four black or white beads. Those that are the same after turning are in one box."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG

turn = lambda c, r: c[-r:] + c[:-r] if r else c
groups, seen = [], set()
for x in range(16):
    c = tuple(x >> i & 1 for i in range(4))
    if c in seen: continue
    g = list(dict.fromkeys(turn(c, r) for r in range(4))); seen.update(g); groups.append(g)
assert [len(g) for g in groups] == [1, 4, 4, 2, 4, 1] and [sum(turn(c, r) == c for g in groups for c in g) for r in range(4)] == [16, 2, 4, 2]
C, P = 78, 8
s = SVG(4 * C + 3 * 14 + 2 * P, 4 * (C + 12) + 2)
rows = [[0, 3, 5], [1], [2], [4]]
for y, row in enumerate(rows):
    x = P
    for g in row:
        w = C * len(groups[g]); y0 = 4 + y * (C + 12)
        s.rect(x, y0, w, C, stroke="blue", fill="#dde6ff", sw=1.8)
        for j, c in enumerate(groups[g]):
            cx, cy = x + (j + 0.5) * C, y0 + C / 2
            s.circle(cx, cy, 21, stroke="gray", sw=1.4)
            for i, b in enumerate(c):
                a = math.pi / 2 - math.pi * i / 2
                s.circle(cx + 21 * math.cos(a), cy - 21 * math.sin(a), 8, fill="black" if b else "white", sw=1.4)
        x += w + 14
s.save("img/necklaces.svg")

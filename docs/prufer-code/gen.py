"""steps: the map with six towns and what is left of it after each step; the town that is struck out next is orange."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

ROADS = [(1, 4), (2, 4), (3, 5), (4, 5), (5, 6)]
AT = {1: (0, 0), 2: (0, 2), 4: (1, 1), 5: (2, 1), 3: (3, 0), 6: (3, 2)}
s = SVG(560, 248)
said, left = [], ROADS[:]
for k in range(5):
    U, V, r, size, x0, y0 = (40, 40, 15, 17, 24, 24) if k < 3 else (40, 40, 15, 17, 24, 154)
    x0 += (k % 3) * 194 if k < 3 else (k - 3) * 194 + 97
    X = lambda t: (x0 + AT[t][0] * U, y0 + AT[t][1] * V * 0.9)
    ends = [t for t in AT if sum(t in e for e in left) == 1]
    out = min(ends) if len(left) > 1 else None
    for a, b in left: s.line(*X(a), *X(b), color="darkorange" if out in (a, b) else "black", arrow=False, sw=3 if out in (a, b) else 1.6)
    for t in sorted({t for e in left for t in e}):
        on = t == out; s.circle(*X(t), r, stroke="darkorange" if on else "black", fill="#ffe2d9" if on else "white", sw=2 if on else 1.4); s.text(X(t)[0], X(t)[1] + 6, Plain(str(t)), size=size, color="darkorange" if on else "black")
    if out:
        road = next(e for e in left if out in e); to = sum(road) - out; said.append(to); left.remove(road)
assert said == [4, 4, 5, 5] and left == [(5, 6)]
s.text(545, 228, Plain("4, 4, 5, 5"), size=20, color="blue", anchor="end")
s.save("img/steps.svg")

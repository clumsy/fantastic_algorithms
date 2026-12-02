"""Monotone chain on a few points: the lower hull (blue), the upper hull (red), and the points popped."""
import random, sys
sys.path.insert(0, "../tools")
from svg import SVG
rnd = random.Random(3)
P = sorted({(rnd.randint(1, 19), rnd.randint(1, 12)) for _ in range(16)})
cross = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
popped = set()
def half(pts):
    h = []
    for p in pts:
        while len(h) >= 2 and cross(h[-2], h[-1], p) <= 0: popped.add(h.pop())
        h.append(p)
    return h
lo, up = half(P), half(P[::-1])
hull = set(lo) | set(up)
S, X0, Y0 = 26, 20, 20
X = lambda p: X0 + p[0] * S; Y = lambda p: Y0 + (13 - p[1]) * S
s = SVG(X0 + 20 * S + 20, Y0 + 13 * S + 50)
for chain, col in [(lo, "blue"), (up, "red")]:
    for a, b in zip(chain, chain[1:]): s.line(X(a), Y(a), X(b), Y(b), color=col, arrow=False, sw=2)
for p in P:
    on = p in hull
    s.circle(X(p), Y(p), 4 if on else 3.5, stroke="black", fill="black" if on else "white")
s.text(X0, Y0 + 13 * S + 34, "points sorted by x; lower hull built left to right (blue), upper hull right to left (red)", anchor="start", size=12, color="gray")
s.save("img/hull.svg")
print(len(P), "points", len(hull), "on hull")

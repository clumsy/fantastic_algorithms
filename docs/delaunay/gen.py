"""diamond: four rain gauges and the two ways to cut the diamond, each with the circle of one triangle. triangulation: fourteen points
with their net and one empty circle."""
import random, sys
from itertools import combinations
sys.path.insert(0, "../tools")
from svg import SVG, Plain

random.seed(4)
P = [(random.uniform(40, 460), random.uniform(30, 290)) for _ in range(14)]
def cc(a, b, c):
    d = 2 * (a[0] * (b[1] - c[1]) + b[0] * (c[1] - a[1]) + c[0] * (a[1] - b[1]))
    a2, b2, c2 = a[0] ** 2 + a[1] ** 2, b[0] ** 2 + b[1] ** 2, c[0] ** 2 + c[1] ** 2
    x = (a2 * (b[1] - c[1]) + b2 * (c[1] - a[1]) + c2 * (a[1] - b[1])) / d
    y = (a2 * (c[0] - b[0]) + b2 * (a[0] - c[0]) + c2 * (b[0] - a[0])) / d
    return x, y, (a[0] - x) ** 2 + (a[1] - y) ** 2
# for so few points, the definition itself: a triangle is Delaunay when its circumcircle is empty
T = []
for t in combinations(range(len(P)), 3):
    a, b, c = (P[k] for k in t)
    if abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) < 1e-9:
        continue
    x, y, r2 = cc(a, b, c)
    if all((P[k][0] - x) ** 2 + (P[k][1] - y) ** 2 > r2 for k in range(len(P)) if k not in t):
        T.append((t, (x, y, r2)))
by_edge = {(v[a], v[b]) for v, _ in T for a, b in ((0, 1), (1, 2), (0, 2))}
s = SVG(500, 330)
for (a, b) in by_edge: s.line(*P[a], *P[b], color="gray", arrow=False, sw=1.5)
def fat(t):                                       # a well-shaped triangle whose circle fits in the picture
    (i, j, k), (x, y, r2) = t
    a, b, c = P[i], P[j], P[k]
    area = abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) / 2
    r = r2 ** 0.5
    return area / r2 if r < x < 500 - r and r < y < 330 - r else 0
show = max(T, key=fat)
x, y, r2 = show[1]
s.circle(x, y, r2 ** 0.5, stroke="blue", sw=2, dash=True)
for a, b in ((0, 1), (1, 2), (0, 2)): s.line(*P[show[0][a]], *P[show[0][b]], color="blue", arrow=False, sw=2.6)
for k in show[0]:
    s.circle(*P[k], 6, fill="blue", stroke="blue")
for i, p in enumerate(P):
    if i not in show[0]:
        s.circle(*p, 4, fill="black", stroke="black")
s.save("img/triangulation.svg")

Q = {"west": (-3, 0), "east": (3, 0), "north": (0, 1), "south": (0, -1)}
big, small = cc(Q["west"], Q["north"], Q["east"]), cc(Q["north"], Q["south"], Q["east"])
inside = lambda c, p: (p[0] - c[0]) ** 2 + (p[1] - c[1]) ** 2 < c[2] - 1e-9
assert inside(big, Q["south"]) and not inside(small, Q["west"]) and abs(big[2] - 25) < 1e-9 and abs(small[2] - 25 / 9) < 1e-9
U = 25
s = SVG(520, 290)
for x0, c, cut, others in ((132, big, ("west", "east"), "south"), (400, small, ("north", "south"), "west")):
    X = lambda p: x0 + U * p[0]; Y = lambda p: 56 - U * p[1] + (60 if x0 > 200 else 0)
    s.circle(X(c), Y(c), U * c[2] ** 0.5, stroke="blue", sw=2, dash=True)
    ring = ["west", "north", "east", "south"]
    for a, b in zip(ring, ring[1:] + ring[:1]): s.line(X(Q[a]), Y(Q[a]), X(Q[b]), Y(Q[b]), color="black", arrow=False, sw=1.8)
    s.line(X(Q[cut[0]]), Y(Q[cut[0]]), X(Q[cut[1]]), Y(Q[cut[1]]), color="darkorange", arrow=False, sw=3)
    for n, mm in (("west", 2), ("east", 4), ("north", 20), ("south", 18)):
        p = Q[n]; bad = x0 < 200 and n == "south"
        s.circle(X(p), Y(p), 5.5, fill="darkorange" if bad else "black", stroke="darkorange" if bad else "black")
        dx, dy, an = {"west": (-10, 7, "end"), "east": (10, 7, "start"), "north": (0, -11, "middle"), "south": (0, 25, "middle")}[n]
        s.text(X(p) + dx, Y(p) + dy, Plain(str(mm)), size=19, anchor=an)
s.save("img/diamond.svg")

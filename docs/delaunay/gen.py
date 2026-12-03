"""Fourteen points, their Delaunay triangulation, one empty circumcircle, and the Voronoi diagram dashed."""
import random, sys
from itertools import combinations
sys.path.insert(0, "../tools")
from svg import SVG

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
s = SVG(500, 380)
by_edge = {}
for v, c in T:
    for e in ((v[0], v[1]), (v[1], v[2]), (v[0], v[2])):
        by_edge.setdefault(e, []).append(c)
for cs in by_edge.values():
    if len(cs) == 2 and all(-20 < c[0] < 520 and -20 < c[1] < 340 for c in cs):     # far circumcentres would leave the picture
        s.line(cs[0][0], cs[0][1], cs[1][0], cs[1][1], color="#999999", dash=True, arrow=False)
for (a, b) in by_edge:
    s.line(*P[a], *P[b], color="black", arrow=False, sw=1.2)
def fat(t):                                       # a well-shaped triangle whose circle fits in the picture
    (i, j, k), (x, y, r2) = t
    a, b, c = P[i], P[j], P[k]
    area = abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) / 2
    r = r2 ** 0.5
    return area / r2 if r < x < 500 - r and r < y < 330 - r else 0
show = max(T, key=fat)
x, y, r2 = show[1]
s.circle(x, y, r2 ** 0.5, stroke="blue", sw=1.5)
for k in show[0]:
    s.circle(*P[k], 6, fill="blue", stroke="blue")
for i, p in enumerate(P):
    if i not in show[0]:
        s.circle(*p, 4, fill="black", stroke="black")
s.text(14, 350, f"{len(T)} triangles; the blue one's circumcircle holds no other point, nor does any triangle's", anchor="start", size=11, color="gray")
s.text(14, 366, "dashed: inner edges of the Voronoi diagram, between neighbouring circumcentres", anchor="start", size=11, color="gray")
s.save("img/triangulation.svg")
print(len(T))

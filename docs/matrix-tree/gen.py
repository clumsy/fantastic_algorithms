"""The diamond graph (a 4-cycle a, b, c, d with the chord ac), its Laplacian with row and column a struck
out, whose determinant is 8, and its 8 spanning trees."""
import itertools, sys
sys.path.insert(0, "../tools")
from svg import SVG

V = "abcd"
E = [("a", "b"), ("b", "c"), ("c", "d"), ("d", "a"), ("a", "c")]
POS = {"a": (0, 0), "b": (1, 0), "c": (1, 1), "d": (0, 1)}


def connected(es):
    p = {v: v for v in V}
    def f(x):
        while p[x] != x: x = p[x]
        return x
    for u, v in es:
        p[f(u)] = f(v)
    return len({f(v) for v in V}) == 1


trees = [t for t in itertools.combinations(E, 3) if connected(t)]
assert len(trees) == 8
s = SVG(520, 285)


def draw(x0, y0, size, edges, r, labels, hi=()):
    P = {v: (x0 + POS[v][0] * size, y0 + POS[v][1] * size) for v in V}
    for u, v in E:
        on = (u, v) in edges
        if on or not hi:
            s.line(*P[u], *P[v], color="red" if hi and on else "black", arrow=False, sw=2 if hi and on else 1)
        else:
            s.line(*P[u], *P[v], color="#dddddd", arrow=False)
    for v in V:
        s.circle(*P[v], r, stroke="black", fill="white")
        if labels: s.text(P[v][0], P[v][1] + 5, v, size=14, italic=True)


draw(30, 40, 100, E, 14, True)
# the Laplacian
L = [[3, -1, -1, -1], [-1, 2, -1, 0], [-1, -1, 3, -1], [-1, 0, -1, 2]]
x0, y0 = 220, 30
s.text(x0 + 70, y0, "L = D - A", size=13)
for i in range(4):
    s.text(x0 - 12, y0 + 26 + 24 * i, V[i], size=12, color="gray", italic=True)
    s.text(x0 + 18 + 34 * i, y0 + 14, V[i], size=12, color="gray", italic=True)
    for j in range(4):
        struck = i == 0 or j == 0
        s.text(x0 + 18 + 34 * j, y0 + 30 + 24 * i, str(L[i][j]).replace("-", "\u2212"), size=13, color="#bbbbbb" if struck else "black")
s.line(x0, y0 + 25, x0 + 140, y0 + 25, color="red", arrow=False)
s.line(x0 + 18, y0 + 18, x0 + 18, y0 + 110, color="red", arrow=False)
s.text(x0 + 160, y0 + 64, "det = 8", size=13, color="red", anchor="start")
# the 8 trees
for k, t in enumerate(trees):
    draw(30 + k * 62, 200, 34, set(t), 4, False, hi=True)
s.text(260, 270, "its 8 spanning trees (red)", size=12, color="gray")
s.save("img/diamond.svg")

"""rounds: four places and one-way roads, one of which gives something back; the best ways from s in red and what each place
costs in blue. Computed below."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

E = [("a", "c", 2), ("b", "a", -3), ("s", "a", 4), ("s", "b", 5)]
dist, par, seen = {"s": 0}, {}, []
for k in range(4):
    for u, v, w in E:
        if u in dist and dist[u] + w < dist.get(v, math.inf): dist[v] = dist[u] + w; par[v] = u
    seen.append((dist.get("a"), dist.get("b"), dist.get("c")))
assert seen == [(4, 5, None), (2, 5, 6), (2, 5, 4), (2, 5, 4)], seen
P = {"s": (34, 100), "a": (214, 40), "b": (160, 176), "c": (366, 40)}
AT = {"s": (0, -26), "a": (0, -26), "b": (30, 8), "c": (0, -26)}
s = SVG(410, 214)
for u, v, w in E:
    (x1, y1), (x2, y2) = P[u], P[v]; L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; red = par[v] == u
    s.line(x1 + ux * 19, y1 + uy * 19, x2 - ux * 19, y2 - uy * 19, color="red" if red else "#999999", sw=2.4 if red else 1.4)
    k = 15 if (u, v) != ("s", "a") else -15
    s.text((x1 + x2) / 2 - uy * k, (y1 + y2) / 2 + ux * k + 6, Plain(str(w).replace("-", "\u2212")), size=18, color="red" if red else "#666666")
for v, (x, y) in P.items():
    s.circle(x, y, 18, fill="white", stroke="black", sw=1.5); s.text(x, y + 6, v, size=19, italic=True)
    s.text(x + AT[v][0], y + AT[v][1], Plain(str(dist[v])), size=18, color="blue")
s.save("img/rounds.svg")

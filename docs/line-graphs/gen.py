"""pair: a graph G (left) and its line graph L(G) (right): one vertex per edge of G, joined when the edges share an
endpoint. The edges at one vertex of G become a clique in L(G) (the three red edges at the centre become a
red triangle)."""
import sys, math
sys.path.insert(0, "../tools")
from svg import SVG

s = SVG(640, 230)
G = {"a": (60, 60), "b": (60, 180), "c": (160, 120), "d": (260, 60), "e": (260, 180)}
E = [("a", "c"), ("b", "c"), ("c", "d"), ("d", "e"), ("a", "b")]
red = {("a", "c"), ("b", "c"), ("c", "d")}
for u, v in E:
    s.line(*G[u], *G[v], color="red" if (u, v) in red else "black", arrow=False, sw=2.5 if (u, v) in red else 1.5)
for k, (x, y) in G.items():
    s.circle(x, y, 7, fill="black")
# line graph: vertex at each edge's midpoint shifted right
M = {e: ((G[e[0]][0] + G[e[1]][0]) / 2 + 300, (G[e[0]][1] + G[e[1]][1]) / 2) for e in E}
for i, e in enumerate(E):
    for f in E[i + 1:]:
        if set(e) & set(f):
            both = e in red and f in red and set(e) & set(f) == {"c"}
            s.line(*M[e], *M[f], color="red" if both else "black", arrow=False, sw=2.5 if both else 1.5)
for e, (x, y) in M.items():
    s.circle(x, y, 8, stroke="red" if e in red else "black", fill="white", sw=2)
s.text(160, 220, "G", size=18, italic=True)
s.text(460, 220, "L(G)", size=18, italic=True)
s.line(290, 120, 330, 120, color="gray", sw=1.5)
s.save("img/pair.svg")

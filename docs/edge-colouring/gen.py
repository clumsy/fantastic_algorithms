"""petersen: the Petersen graph, every vertex of degree 3, with its edges in 4 colours, one per matching; no colouring
with 3 exists, which a search over all 3-colourings confirms here, so it needs Vizing's Delta + 1."""
import itertools, math, sys
sys.path.insert(0, "../tools")
from svg import SVG
E = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 5), (1, 6), (2, 7), (3, 8), (4, 9), (5, 7), (7, 9), (9, 6), (6, 8), (8, 5)]
def colour(k):                                     # backtracking: a proper colouring of the edges with k colours
    col = [-1] * len(E)
    def ok(i, c): return all(col[j] != c for j in range(len(E)) if j != i and col[j] >= 0 and set(E[j]) & set(E[i]))
    def go(i):
        if i == len(E): return True
        for c in range(k):
            if ok(i, c): col[i] = c; 
            else: continue
            if go(i + 1): return True
            col[i] = -1
        return False
    return col if go(0) else None
assert colour(3) is None
col = colour(4); assert col
pos = {}
for i in range(5):
    a = -math.pi / 2 + 2 * math.pi * i / 5
    pos[i] = (200 + 120 * math.cos(a), 140 + 120 * math.sin(a)); pos[i + 5] = (200 + 55 * math.cos(a), 140 + 55 * math.sin(a))
S = SVG(400, 290)
cols = ["blue", "red", "darkgreen", "darkorange"]
for (u, v), c in zip(E, col): S.line(*pos[u], *pos[v], color=cols[c], arrow=False, sw=3)
for v, (x, y) in pos.items(): S.circle(x, y, 8, fill="white", sw=1.6)
S.text(200, 284, "Delta = 3, four colours needed", size=15)
S.save("img/petersen.svg")
print("colours", col)

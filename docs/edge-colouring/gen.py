"""petersen: ten teams with three matches each. Three rounds are not enough, which a search over all plans confirms here; the numbers
show a plan with four."""
import itertools, math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain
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
S = SVG(480, 460)
B = lambda v: (240 + (pos[v][0] - 200) * 1.78, 240 + (pos[v][1] - 140) * 1.78)
cols = ["blue", "darkorange", "black", "purple"]
for (u, v), c in zip(E, col): S.line(*B(u), *B(v), color=cols[c], arrow=False, sw=3)
for (u, v), c in zip(E, col):
    t = 0.5 if max(u, v) < 5 or v == u + 5 else 0.3
    x, y = B(u)[0] + t * (B(v)[0] - B(u)[0]), B(u)[1] + t * (B(v)[1] - B(u)[1])
    S.circle(x, y, 12, stroke="white", fill="white"); S.text(x, y + 7, Plain(str(c + 1)), size=20, color=cols[c])
for v in range(10): S.circle(*B(v), 11, fill="white", sw=1.8)
S.save("img/petersen.svg")

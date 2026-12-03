"""An eight-vertex weighted graph (the example of Stoer and Wagner's paper) and its minimum cut."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

E = [(1, 2, 2), (1, 5, 3), (2, 3, 3), (2, 5, 2), (2, 6, 2), (3, 4, 4), (3, 7, 2), (4, 7, 2), (4, 8, 2), (5, 6, 3), (6, 7, 1), (7, 8, 3)]
n = 8
W = [[0] * n for _ in range(n)]
for u, v, w in E:
    W[u - 1][v - 1] = W[v - 1][u - 1] = w
w = [r[:] for r in W]
groups = [[i] for i in range(n)]
active = list(range(n))
best, phases = (10 ** 9, []), []
while len(active) > 1:
    conn = {v: 0 for v in active}; added = []; 
    for k in range(len(active)):
        pick = max((v for v in active if v not in added), key=lambda v: (conn[v], -v))
        if k == len(active) - 1:
            cut = conn[pick]
        added.append(pick)
        for v in active:
            if v not in added:
                conn[v] += w[pick][v]
    prev, last = added[-2], added[-1]
    phases.append(cut)
    if cut < best[0]:
        best = (cut, groups[last][:])
    for v in active:
        if v not in (prev, last):
            w[prev][v] += w[last][v]; w[v][prev] = w[prev][v]
    groups[prev] += groups[last]
    active.remove(last)
side = {v + 1 for v in best[1]}
P = {1: (60, 70), 2: (180, 70), 3: (300, 70), 4: (420, 70), 5: (60, 190), 6: (180, 190), 7: (300, 190), 8: (420, 190)}
s = SVG(480, 290)
for u, v, wt in E:
    cut = (u in side) != (v in side)
    s.line(*P[u], *P[v], color="red" if cut else "#999999", dash=cut, arrow=False, sw=2 if cut else 1.5)
    mx, my = (P[u][0] + P[v][0]) / 2, (P[u][1] + P[v][1]) / 2
    s.text(mx + 7, my - 5, wt, size=12, color="red" if cut else "black")
for v, (x, y) in P.items():
    s.circle(x, y, 15, fill="#dde6ff" if v in side else "white", stroke="blue" if v in side else "black", sw=2 if v in side else 1)
    s.text(x, y + 5, v, size=13)
s.text(14, 250, f"the minimum cut separates {{{', '.join(map(str, sorted(side)))}}} (blue) from the rest: weight {best[0]} (red)", anchor="start", size=11, color="gray")
s.text(14, 266, "cuts of the 7 phases: " + ", ".join(map(str, phases)), anchor="start", size=11, color="gray")
s.save("img/graph.svg")
print(best, phases)

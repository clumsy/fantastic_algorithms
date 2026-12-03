"""Left: greedy set cover takes three column blocks where two rows suffice. Right: a vertex cover from a maximal matching."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

s = SVG(760, 315)
# set cover: 2 rows x 7 elements; rows are optimal, blocks of 4, 2 and 1 columns are what greedy picks
CW, X0, Y0 = 34, 30, 70
s.text(X0, 24, "greedy set cover: 3 sets (blue), against 2 rows (dashed)", anchor="start", size=12)
for (a, b, label) in ((0, 4, "1st: 8 new"), (4, 6, "2nd: 4"), (6, 7, "3rd: 2")):
    s.rect(X0 + a * CW - 4, Y0 - 16, (b - a) * CW - 2, 2 * CW + 8, fill="#eef2ff", stroke="blue", sw=1.5)
    s.text(X0 + (a + b) / 2 * CW - 8, Y0 + 2 * CW + 14, label, size=10, color="blue")
for r in range(2):
    s.rect(X0 - 10, Y0 - 12 + r * CW, 7 * CW + 2, 24, fill="none", stroke="red", dash=True, sw=1.5)
    for c in range(7):
        s.circle(X0 + c * CW + 8, Y0 + r * CW, 7, fill="white")
s.text(X0, Y0 + 2 * CW + 46, "each row has 7 elements, so the 8-element block looks better;", anchor="start", size=11, color="gray")
s.text(X0, Y0 + 2 * CW + 62, "with blocks of 2^(k-1), ..., 2, 1 columns, greedy takes k sets against 2", anchor="start", size=11, color="gray")
# vertex cover: a small graph, a maximal matching (red) and the cover it gives (blue)
P = {0: (470, 80), 1: (560, 60), 2: (650, 90), 3: (720, 170), 4: (630, 200), 5: (540, 170), 6: (460, 200), 7: (550, 260)}
E = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (5, 6), (6, 7), (7, 4), (1, 5)]
inC, M = set(), []
for u, v in E:
    if u not in inC and v not in inC:
        inC |= {u, v}; M.append((u, v))
from itertools import combinations
best = min((set(c) for k in range(len(P) + 1) for c in combinations(P, k) if all(a in c or b in c for a, b in E)), key=len)
s.text(440, 24, f"vertex cover: {len(inC)} vertices (blue) from {len(M)} matched edges (red)", anchor="start", size=12)
for u, v in E:
    m = (u, v) in M
    s.line(*P[u], *P[v], color="red" if m else "#999999", arrow=False, sw=3 if m else 1)
for v, (x, y) in P.items():
    s.circle(x, y, 12, fill="#dde6ff" if v in inC else "white", stroke="blue" if v in inC else "black", sw=2 if v in inC else 1)
    s.text(x, y + 4, v, size=12)
s.text(440, 290, f"the smallest cover has {len(best)} vertices;", anchor="start", size=11, color="gray")
s.text(440, 305, "any cover needs one end of each red edge", anchor="start", size=11, color="gray")
s.save("img/covers.svg")
print(len(inC), M, len(best), sorted(best))

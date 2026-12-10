"""rounds: the five-vertex graph of the classic textbook example (s, t, x, y, z with weights including -4, -3, -2),
and the distance of every vertex after each round of relaxing all edges in a fixed order; round 4, the V - 1-th, still changes z; round 5 changes nothing, the final distances are t 2, x 4, y 7, z -2. Computed below."""
import sys, math
sys.path.insert(0, "../tools")
from svg import SVG
import svg as S

names = "s t x y z".split()
E = [("t", "x", 5), ("t", "y", 8), ("t", "z", -4), ("x", "t", -2), ("y", "x", -3), ("y", "z", 9), ("z", "x", 7), ("z", "s", 2), ("s", "t", 6), ("s", "y", 7)]
d = {v: math.inf for v in names}; d["s"] = 0; par = {}
rows = [dict(d)]
for r in range(5):
    for u, v, w in E:
        if d[u] + w < d[v]: d[v] = d[u] + w; par[v] = u
    rows.append(dict(d))
assert rows[4] == {"s": 0, "t": 2, "x": 4, "y": 7, "z": -2} and rows[4] == rows[5] and rows[3] != rows[4]
P = {"s": (40, 130), "t": (150, 50), "x": (300, 50), "y": (150, 210), "z": (300, 210)}
s = SVG(680, 290)
tree = {(par[v], v) for v in par}
for u, v, w in E:
    (x1, y1), (x2, y2) = P[u], P[v]; L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    off = 7 if (v, u) in {(a, b) for a, b, _ in E} else 0           # two-way pairs are drawn side by side
    nx, ny = -uy * off, ux * off
    col = "red" if (u, v) in tree else ("blue" if w < 0 else "black")
    s.line(x1 + ux * 17 + nx, y1 + uy * 17 + ny, x2 - ux * 17 + nx, y2 - uy * 17 + ny, color=col, sw=2 if (u, v) in tree else 1)
    f = 0.28 if (u, v) in (("t", "z"), ("y", "x")) else 0.5       # the two diagonals cross in the middle
    s.text(x1 + (x2 - x1) * f + nx * 2.2 - uy * 8, y1 + (y2 - y1) * f + ny * 2.2 + ux * 8 + 4, w, size=11, color=col)
for v, (x, y) in P.items():
    s.circle(x, y, 16, fill="white"); s.text(x, y + 5, v, size=14, italic=True)
    s.text(x, y - 22 if y < 130 else y + 32, rows[-1][v], size=11, color="red")
X0, Y0 = 380, 40
s.text(X0, Y0 - 12, "round", size=11, color="gray", anchor="start")
for j, v in enumerate(names): s.text(X0 + 70 + j * 48, Y0 - 12, v, size=12, italic=True)
for i, row in enumerate(rows):
    y = Y0 + 8 + i * 30
    s.text(X0, y + 4, i, size=12, color="gray", anchor="start")
    for j, v in enumerate(names):
        val = "∞" if row[v] == math.inf else row[v]
        changed = i > 0 and row[v] != rows[i - 1][v]
        s.text(X0 + 70 + j * 48, y + 4, val, size=12, color="red" if changed else "black")
s.text(X0, Y0 + 8 + 6 * 30 + 4, "red: changed; round 5 changes nothing: no negative cycle", size=11, color="gray", anchor="start")
s.save("img/rounds.svg")
print(rows)

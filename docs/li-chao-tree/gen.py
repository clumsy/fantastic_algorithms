"""Four lines over x = 0..7 (top) and the Li Chao tree after inserting them in order A, B, C,
D (bottom): each node shows its range and the line it keeps, the winner at its midpoint
among the lines that reached it. A query at x = 6 takes the lowest of the lines on its path."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

LINES = {"A": (0.0, 5.0), "B": (-1.0, 8.0), "C": (1.2, 0.5), "D": (-0.4, 5.2)}
COL = {"A": "black", "B": "blue", "C": "red", "D": "#999999"}
at = lambda l, x: l[0] * x + l[1]
nodes = {}                                      # (lo, hi) -> name


def insert(lo, hi, name):
    mid = (lo + hi) // 2
    cur = nodes.get((lo, hi))
    if cur is None:
        nodes[(lo, hi)] = name; return
    win, lose = (name, cur) if at(LINES[name], mid) < at(LINES[cur], mid) else (cur, name)
    nodes[(lo, hi)] = win
    if lo == hi:
        return
    if at(LINES[lose], lo) < at(LINES[win], lo):
        insert(lo, mid, lose)
    elif at(LINES[lose], hi) < at(LINES[win], hi):
        insert(mid + 1, hi, lose)


for n in "ABCD":
    insert(0, 7, n)
s = SVG(480, 262)
L, R, T, B = 60, 420, 15, 125
px = lambda x: L + x / 7 * (R - L)
py = lambda y: B - (y - 0) / 10 * (B - T)
s.line(L, B, R, B, color="gray", arrow=False)
for x in range(8):
    s.text(px(x), B + 13, x, size=10, color="gray")
for n, l in LINES.items():
    y0, y1 = at(l, 0), at(l, 7)
    s.line(px(0), py(y0), px(7), py(y1), color=COL[n], arrow=False, sw=1.8)
    s.text(px(7) + 8, py(y1) + 4, n, size=13, color=COL[n], anchor="start")
env = [min(at(l, x / 10) for l in LINES.values()) for x in range(71)]
s.path("M" + " L".join(f"{px(x / 10):.1f},{py(e):.1f}" for x, e in enumerate(env)), color="black", arrow=False, sw=0.8, dash=True)
qx = 6
s.line(px(qx), T, px(qx), B, color="red", dash=True, arrow=False)
# the tree
levels = {}
for (lo, hi) in nodes:
    levels.setdefault({8: 0, 4: 1, 2: 2, 1: 3}[hi - lo + 1], []).append((lo, hi))
path = [(0, 7), (4, 7), (6, 7), (6, 6)]
for (lo, hi), n in nodes.items():
    d = {8: 0, 4: 1, 2: 2, 1: 3}[hi - lo + 1]
    cx, cy = px((lo + hi) / 2), 165 + d * 42
    if (lo, hi) != (0, 7):
        plo, phi = [(a, b) for (a, b) in nodes if a <= lo and hi <= b and (b - a + 1) == 2 * (hi - lo + 1)][0]
        s.line(px((plo + phi) / 2), 165 + (d - 1) * 42 + 13, cx, cy - 13, color="#999999", arrow=False)
    on = (lo, hi) in path
    s.rect(cx - 30, cy - 13, 60, 26, stroke="red" if on else "black", sw=2 if on else 1, fill="none")
    s.text(cx, cy - 1, f"[{lo}, {hi}]", size=10, color="gray")
    s.text(cx, cy + 10, n, size=12, color=COL[n])
best = min(at(LINES[nodes[p]], qx) for p in path if p in nodes)
s.text(14, 238, f"inserted A, B, C, D in that order: A lost at the root, was pushed down to [4, 7], lost again and was dropped", size=11, color="gray", anchor="start")
s.text(14, 254, Tex(f"a query at $x = {qx}$ (red) checks {', '.join(nodes[p] for p in path if p in nodes)} on its path and returns {best:g}; dashed: the lower envelope"), size=11, color="gray", anchor="start")
s.save("img/tree.svg")
print(nodes, best)

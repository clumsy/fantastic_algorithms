"""Left: the de Bruijn graph for binary words of length 3, vertices the 2-symbol words and an edge u -> v for
each 3-symbol word, from its first two symbols to its last two. Right: the sequence 00010111 read cyclically,
with its eight windows of length 3, one for each word."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG

s = SVG(560, 275)
P = {"00": (80, 130), "01": (170, 50), "10": (170, 210), "11": (260, 130)}
r = 18


def edge(u, v, label, bend=0):
    (x1, y1), (x2, y2) = P[u], P[v]
    if u == v:                                   # a loop on the outside
        dx = -1 if u == "00" else 1
        s.path(f"M{x1 + dx * 12},{y1 - 13} C{x1 + dx * 60},{y1 - 50} {x1 + dx * 60},{y1 + 50} {x1 + dx * 14},{y1 + 12}", color="black")
        s.text(x1 + dx * 58, y1 + 4, label, size=12, color="blue")
        return
    d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
    mx, my = (x1 + x2) / 2 - uy * bend, (y1 + y2) / 2 + ux * bend
    sx, sy, ex, ey = x1 + ux * r, y1 + uy * r, x2 - ux * r, y2 - uy * r
    s.path(f"M{sx},{sy} Q{mx},{my} {ex},{ey}", color="black")
    s.text(mx - uy * 10, my + ux * 10 + 4, label, size=12, color="blue")


for w in ("000", "001", "010", "011", "100", "101", "110", "111"):
    u, v = w[:2], w[1:]
    bend = 16 if {u, v} in ({"01", "10"},) else 0
    edge(u, v, w, bend if u == "01" else (bend if u == "10" else 0))
for v, (x, y) in P.items():
    s.circle(x, y, r, stroke="black", fill="white")
    s.text(x, y + 5, v, size=13)
seq = "00010111"
x0, y0 = 345, 40
s.text(x0, y0 - 14, "B(2, 3) = 00010111, read cyclically", size=12, color="gray", anchor="start")
for i, c in enumerate(seq):
    s.text(x0 + 10 + i * 22, y0 + 10, c, size=16)
for i in range(8):
    w = "".join(seq[(i + j) % 8] for j in range(3))
    y = y0 + 34 + i * 23
    for j in range(3):
        k = (i + j) % 8
        s.rect(x0 + k * 22, y - 13, 20, 18, stroke="blue" if k >= i else "red", fill="none")
    s.text(x0 + 8 * 22 + 12, y + 1, w, size=12, color="blue", anchor="start")
s.text(x0, 266, "red: the window wraps around", size=11, color="gray", anchor="start")
s.save("img/graph.svg")

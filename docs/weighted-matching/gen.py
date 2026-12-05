"""Two figures for maximum weight matching. Left: on the path a-b-c-d with weights 2, 3, 2, greedy
takes the heaviest edge (3) and the optimum takes the two outer ones (4). Right: a triangle with
weight 1 on every edge, where 1/2 on each edge meets every vertex constraint and is worth 3/2, more
than any matching; the odd-set constraint on the three vertices rules it out."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG

s = SVG(480, 200)


def node(x, y, label):
    s.circle(x, y, 14, stroke="black", fill="white")
    s.text(x, y + 5, label, size=14, italic=True)


def edge(p, q, w, color="gray", sw=1, off=(0, -10)):
    s.line(*p, *q, color=color, arrow=False, sw=sw)
    s.text((p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1], w, size=13, color="black" if color == "gray" else color)


# left: the path twice, greedy above and optimum below
P = [(30 + 62 * i, 0) for i in range(4)]
for k, (name, pick, total) in enumerate((("greedy", {1}, 3), ("optimum", {0, 2}, 4))):
    y = 50 + 80 * k
    pts = [(x, y) for x, _ in P]
    for i, w in enumerate((2, 3, 2)):
        on = i in pick
        edge(pts[i], pts[i + 1], w, "red" if on else "gray", 3 if on else 1)
    for (x, _), lab in zip(pts, "abcd"):
        node(x, y, lab)
    s.text(P[0][0] - 14, y + 34, f"{name}: {total}", size=12, anchor="start")

# right: the triangle with a half on each edge
cx, cy, R = 370, 95, 62
T = [(cx + R * math.cos(math.pi / 2 + 2 * math.pi * i / 3), cy - R * math.sin(math.pi / 2 + 2 * math.pi * i / 3)) for i in range(3)]
for i in range(3):
    p, q = T[i], T[(i + 1) % 3]
    mx, my = (p[0] + q[0]) / 2 - cx, (p[1] + q[1]) / 2 - cy
    d = math.hypot(mx, my)
    edge(p, q, "1/2", "blue", 2, (mx / d * 16, my / d * 16 + 4))
for (x, y), lab in zip(T, "uvw"):
    node(x, y, lab)
s.text(cx, 186, "1/2 + 1/2 + 1/2 = 3/2 > 1", size=12, color="blue")
s.save("img/weighted.svg")

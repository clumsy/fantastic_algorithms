"""rotate: the points at Manhattan distance 1 from a centre form a diamond; the map (x, y) -> (x + y, x - y)
turns it into an axis-parallel square, the Chebyshev unit ball, so Manhattan questions become box questions.
octants: around a point, the plane split into eight octants by the axes and the diagonals; the nearest point in
each octant (red edges) is enough: the Manhattan MST uses only such edges."""
import sys, random
sys.path.insert(0, "../tools")
from svg import SVG

s = SVG(560, 230)
def diamond(cx, cy, r, rot):
    pts = [(cx + r, cy), (cx, cy - r), (cx - r, cy), (cx, cy + r)] if not rot else [(cx - r, cy - r), (cx + r, cy - r), (cx + r, cy + r), (cx - r, cy + r)]
    s.parts.append('<polygon points="' + " ".join(f"{x},{y}" for x, y in pts) + '" fill="#dde6ff" stroke="blue" stroke-width="2"/>')
    s.circle(cx, cy, 3.5, fill="black")
for cx, rot in ((120, False), (420, True)):
    s.line(cx - 100, 105, cx + 100, 105, color="gray", arrow=False); s.line(cx, 15, cx, 195, color="gray", arrow=False)
    diamond(cx, 105, 80, rot)
s.line(250, 105, 300, 105, sw=2)
s.text(275, 92, "x + y, x − y", size=16, color="gray")
s.text(120, 222, "|dx| + |dy| = 1", size=18)
s.text(420, 222, "max(|dx|, |dy|) = 1", size=18)
s.save("img/rotate.svg")

rnd = random.Random(7)
s = SVG(420, 330)
O = (210, 165)
P = [(O[0] + rnd.randint(-190, 190), O[1] + rnd.randint(-150, 150)) for _ in range(34)]
P = [p for p in P if abs(p[0] - O[0]) + abs(p[1] - O[1]) > 30]
for dx, dy in ((1, 0), (0, 1), (1, 1), (1, -1)):
    s.line(O[0] - dx * 200, O[1] - dy * 200, O[0] + dx * 200, O[1] + dy * 200, color="#bbbbbb", dash=True, arrow=False)
def octant(p):
    dx, dy = p[0] - O[0], O[1] - p[1]           # maths orientation
    import math
    a = math.atan2(dy, dx) % (2 * math.pi)
    return int(a // (math.pi / 4)) % 8
best = {}
for p in P:
    k = octant(p); d = abs(p[0] - O[0]) + abs(p[1] - O[1])
    if k not in best or d < best[k][0]: best[k] = (d, p)
for d, p in best.values():
    s.line(O[0], O[1], p[0], p[1], color="red", arrow=False, sw=2)
for p in P:
    s.circle(p[0], p[1], 4, fill="black")
s.circle(O[0], O[1], 6, stroke="blue", fill="blue")
s.save("img/octants.svg")
print(len(best))

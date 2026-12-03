"""Twenty laptops by battery life and speed: the Pareto front (red) and the region one of them dominates."""
import random
import sys
sys.path.insert(0, "../tools")
from svg import SVG

random.seed(7)
P = [(round(random.uniform(1, 9.5), 1), round(random.uniform(1, 9.5), 1)) for _ in range(20)]
front = []
best = -1
for x, y in sorted(P, key=lambda p: (-p[0], -p[1])):
    if y > best:
        front.append((x, y)); best = y
front.sort()
S, X0, Y0 = 34, 50, 20
X = lambda v: X0 + v * S
Y = lambda v: Y0 + (10 - v) * S
s = SVG(X0 + 10 * S + 30, Y0 + 10 * S + 76)
fx, fy = front[len(front) // 2]
s.rect(X(0), Y(fy), X(fx) - X(0), Y(0) - Y(fy), fill="#eef2ff", stroke="none")
s.line(X(0), Y(0), X(10), Y(0), arrow=True)
s.line(X(0), Y(0), X(0), Y(10), arrow=True)
s.text(X(10), Y(0) + 22, "speed", anchor="end", size=12, color="gray")
s.text(X(0) - 8, Y(10) + 4, "battery", anchor="end", size=12, color="gray")
d = f"M{X(0)},{Y(front[0][1])}"
for (x1, y1), (x2, y2) in zip(front, front[1:] + [(front[-1][0], 0)]):
    d += f" L{X(x1)},{Y(y1)} L{X(x1)},{Y(y2)}"
s.path(d, color="red", arrow=False, dash=True)
on = set(front)
for p in P:
    s.circle(X(p[0]), Y(p[1]), 5, fill="red" if p in on else "white", stroke="red" if p in on else "black")
s.text(X(fx) - 10, Y(fy) + 18, "this laptop dominates the shaded region", anchor="end", size=11, color="blue")
s.text(14, Y0 + 10 * S + 46, f"{len(front)} of {len(P)} laptops are on the Pareto front (red): each is faster or lasts longer than every other one;", anchor="start", size=11, color="gray")
s.text(14, Y0 + 10 * S + 62, "every other laptop is beaten on both counts by one on the front", anchor="start", size=11, color="gray")
s.save("img/front.svg")
print(len(front), front)

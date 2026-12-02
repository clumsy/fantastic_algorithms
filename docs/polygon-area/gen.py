"""A lattice polygon: interior points (blue), boundary points (red), and its area by the shoelace formula."""
import sys
from math import gcd
sys.path.insert(0, "../tools")
from svg import SVG
POLY = [(1, 1), (8, 2), (9, 6), (5, 5), (3, 8), (0, 5)]
A2 = sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(POLY, POLY[1:] + POLY[:1]))
B = sum(gcd(abs(x2 - x1), abs(y2 - y1)) for (x1, y1), (x2, y2) in zip(POLY, POLY[1:] + POLY[:1]))
def inside(p):
    res = False
    for (ax, ay), (bx, by) in zip(POLY, POLY[1:] + POLY[:1]):
        if (bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax) == 0 and min(ax, bx) <= p[0] <= max(ax, bx) and min(ay, by) <= p[1] <= max(ay, by): return 0
        if (ay > p[1]) != (by > p[1]):
            x = ax + (p[1] - ay) * (bx - ax) / (by - ay)
            if x > p[0]: res = not res
    return 1 if res else -1
S, X0, Y0 = 34, 30, 20
X = lambda x: X0 + x * S; Y = lambda y: Y0 + (9 - y) * S
s = SVG(X0 + 10 * S + 20, Y0 + 10 * S + 50)
for x in range(0, 11):
    for y in range(0, 10):
        s.circle(X(x), Y(y), 1.5, stroke="#cccccc", fill="#cccccc")
d = "M" + " L".join(f"{X(x)},{Y(y)}" for x, y in POLY) + " Z"
s.parts.append(f'<path d="{d}" fill="#eef2ff" stroke="black" stroke-width="1.5"/>')
I = 0
for x in range(0, 11):
    for y in range(0, 10):
        r = inside((x, y))
        if r == 1: I += 1; s.circle(X(x), Y(y), 3.5, stroke="blue", fill="blue")
        elif r == 0: s.circle(X(x), Y(y), 3.5, stroke="red", fill="red")
s.text(X0, Y0 + 10 * S + 20, f"shoelace area {A2 / 2:g}; interior points I = {I} (blue), boundary points B = {B} (red)", anchor="start", size=12, color="gray")
s.text(X0, Y0 + 10 * S + 38, f"Pick's theorem: I + B/2 - 1 = {I + B / 2 - 1:g}", anchor="start", size=12, color="gray")
s.save("img/lattice.svg")
print("area", A2 / 2, "I", I, "B", B)

"""A convex polygon cut into a fan of triangles from corner P0. A query point falls in one
wedge, found by binary search on the angle from P0 (the wedges tried shaded lighter), then
one cross product with the far edge decides."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG

cx, cy, R = 200, 130, 105
n = 11
P = [(cx + R * math.cos(2 * math.pi * k / n + 0.3) * (1 + 0.12 * math.sin(3 * k)), cy - R * math.sin(2 * math.pi * k / n + 0.3) * (1 + 0.12 * math.sin(3 * k))) for k in range(n)]
q = (cx + 25, cy + 60)
# screen y points down: compute in maths coordinates by flipping y
cr = lambda o, a, b: (a[0] - o[0]) * (-(b[1] - o[1])) - (-(a[1] - o[1])) * (b[0] - o[0])
o = P[0]; lo, hi, tried = 1, n - 1, []
while hi - lo > 1:
    mid = (lo + hi) // 2; tried.append(mid)
    if cr(o, P[mid], q) >= 0:
        lo = mid
    else:
        hi = mid
s = SVG(480, 270)
for i in range(1, n - 1):
    tri = [o, P[i], P[i + 1]]
    hit = i == lo
    s.parts.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in tri) + f'" fill="{"#dde6ff" if hit else "none"}" stroke="#bbbbbb" stroke-width="0.8"/>')
for k, m in enumerate(tried):
    s.line(o[0], o[1], P[m][0], P[m][1], color="red", arrow=False, sw=1.5, dash=True)
    s.text(P[m][0] + (P[m][0] - cx) * 0.12, P[m][1] + (P[m][1] - cy) * 0.12 + 4, f"{k + 1}", size=11, color="red")
s.parts.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in P) + '" fill="none" stroke="black" stroke-width="2"/>')
s.line(P[lo][0], P[lo][1], P[lo + 1][0], P[lo + 1][1], color="blue", arrow=False, sw=3)
s.circle(o[0], o[1], 5, stroke="black", fill="black")
s.text(o[0] + 10, o[1] + 4, "P0", size=12, anchor="start")
s.circle(q[0], q[1], 5, stroke="blue", fill="blue")
s.text(q[0] - 9, q[1] + 4, "q", size=13, color="blue", anchor="end", italic=True)
s.text(340, 60, f"{n} corners: the binary search", size=11, color="gray", anchor="start")
s.text(340, 76, f"tries {len(tried)} rays (red, in order)", size=11, color="gray", anchor="start")
s.text(340, 92, "and lands in the blue wedge;", size=11, color="gray", anchor="start")
s.text(340, 108, "q is inside if it is on the", size=11, color="gray", anchor="start")
s.text(340, 124, "inner side of the blue edge", size=11, color="gray", anchor="start")
s.save("img/fan.svg")
print(lo, tried)

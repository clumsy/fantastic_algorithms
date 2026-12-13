"""chains: a convex polygon and a line. The two vertices farthest from the line on either side (filled, found by binary
search on the polygon) split its boundary into two chains, each crossing the line once; a binary search along each chain
finds the crossed edge (thick), and the chord between the crossings is the part of the line inside."""
import sys, math
sys.path.insert(0, "../tools")
from svg import SVG

n = 14
P = [(220 + 170 * math.cos(2 * math.pi * k / n + 0.2) * (1 + 0.08 * math.sin(5 * k)), 150 + 110 * math.sin(2 * math.pi * k / n + 0.2)) for k in range(n)]
a, b = (40, 60), (420, 230)
side = lambda p: (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
s = SVG(460, 290)
s.parts.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in P) + '" fill="#f2f5ff" stroke="#999999" stroke-width="1.5"/>')
hiA = max(range(n), key=lambda i: side(P[i])); hiB = min(range(n), key=lambda i: side(P[i]))
cross = []
for k in range(n):
    p, q = P[k], P[(k + 1) % n]
    if side(p) * side(q) < 0:
        t = side(p) / (side(p) - side(q)); cross.append((k, (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)))
        s.line(p[0], p[1], q[0], q[1], color="#2962ff", arrow=False, sw=4)
s.line(a[0], a[1], b[0], b[1], color="gray", dash=True, arrow=False)
(_, c1), (_, c2) = cross
s.line(c1[0], c1[1], c2[0], c2[1], color="#d63031", arrow=False, sw=3)
for i in (hiA, hiB): s.circle(P[i][0], P[i][1], 6, stroke="darkgreen", fill="darkgreen")
for p in P: s.circle(p[0], p[1], 2.5, stroke="black", fill="black")
s.text(P[hiA][0], P[hiA][1] + 22, "farthest on one side", size=13, color="darkgreen")
s.text(P[hiB][0], P[hiB][1] - 12, "farthest on the other", size=13, color="darkgreen")
s.save("img/chains.svg")

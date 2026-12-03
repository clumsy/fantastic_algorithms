"""The feasible polygon of max 3x + 5y s.t. x <= 4, 2y <= 12, 3x + 2y <= 18, x, y >= 0, with the
path of the simplex method under Bland's rule and under the largest coefficient rule.
The paths are the ones tests/simplex.test.js checks the core produces."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

poly = [(0, 0), (4, 0), (4, 3), (2, 6), (0, 6)]
bland = [(0, 0), (4, 0), (4, 3), (2, 6)]
largest = [(0, 0), (0, 6), (2, 6)]
S, OX, OY = 34, 50, 270
P = lambda x, y: (OX + S * x, OY - S * y)
s = SVG(480, 320)
s.line(*P(0, 0), *P(7.5, 0), color="gray", arrow=True)
s.line(*P(0, 0), *P(0, 7.4), color="gray", arrow=True)
s.text(P(7.5, 0)[0], P(7.5, 0)[1] + 16, "x", italic=True, color="gray")
s.text(P(0, 7.4)[0] - 12, P(0, 7.4)[1] + 4, "y", italic=True, color="gray")
for k in range(1, 7):
    s.text(P(k, 0)[0], OY + 16, k, size=10, color="gray")
for k in range(1, 7):
    s.text(OX - 18, P(0, k)[1] + 4, k, size=10, color="gray")
s.path("M" + " L".join("%g,%g" % P(*v) for v in poly) + " Z", color="black", arrow=False, sw=1.2)
# the constraint lines, faint, and the optimal level line 3x + 5y = 36 dashed
s.line(*P(4, -0.3), *P(4, 7.2), color="#cccccc", arrow=False)
s.line(*P(-0.3, 6), *P(7.4, 6), color="#cccccc", arrow=False)
s.line(*P(6.2, -0.3), *P(1.2, 7.2), color="#cccccc", arrow=False)
s.line(*P(7, 3), *P(0, 7.2), color="gray", dash=True, arrow=False)
s.text(*P(5.9, 4.0), "3x + 5y = 36", size=11, color="gray", anchor="start", italic=True)
for path, c, dx in ((bland, "blue", 6), (largest, "red", -6)):
    for (a, b) in zip(path, path[1:]):
        (x1, y1), (x2, y2) = P(*a), P(*b)
        ox, oy = (dx, 0) if y1 != y2 else (0, -dx)
        s.line(x1 + ox, y1 + oy, x2 + ox, y2 + oy, color=c, arrow=True, sw=1.8)
for v in poly:
    s.circle(*P(*v), 4, stroke="black", fill="white", sw=1.2)
s.circle(*P(2, 6), 5, stroke="black", fill="black")
s.text(P(2, 6)[0] + 10, P(2, 6)[1] - 12, "(2, 6): 36", size=12, anchor="start")
s.text(*P(4.25, 3.1), "(4, 3): 27", size=11, anchor="start")
s.text(*P(4.25, 0.25), "(4, 0): 12", size=11, anchor="start")
s.text(P(0, 6)[0] + 8, P(0, 6)[1] + 16, "(0, 6): 30", size=11, anchor="start")
s.text(14, 300, "Bland's rule (blue) takes 3 pivots to the optimum; the largest coefficient rule (red) takes 2", anchor="start", size=11, color="gray")
s.save("img/polygon.svg")

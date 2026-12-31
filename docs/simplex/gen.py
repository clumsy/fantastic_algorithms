"""The plans a carpenter can carry out with 4 frames, 12 panes and 18 hours, doors to the right and windows up, with what
the corners bring, and the walk of the simplex method: red takes what brings most first, blue the first in the list.
The paths are the ones tests/simplex.test.js checks the core produces."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

poly = [(0, 0), (4, 0), (4, 3), (2, 6), (0, 6)]
bland = [(0, 0), (4, 0), (4, 3), (2, 6)]
largest = [(0, 0), (0, 6), (2, 6)]
S, OX, OY = 44, 40, 296
P = lambda x, y: (OX + S * x, OY - S * y)
s = SVG(500, 322)
s.line(*P(0, 0), *P(6.4, 0), color="gray", arrow=True)
s.line(*P(0, 0), *P(0, 6.6), color="gray", arrow=True)
s.text(P(6.4, 0)[0] + 8, P(6.4, 0)[1] + 6, Plain("doors"), size=18, color="gray", anchor="start")
s.text(P(0, 6.6)[0] + 10, P(0, 6.6)[1] + 12, Plain("windows"), size=18, color="gray", anchor="start")
for k in range(1, 6):
    s.text(P(k, 0)[0], OY + 20, k, size=15, color="gray")
for k in range(1, 7):
    s.text(OX - 18, P(0, k)[1] + 5, k, size=15, color="gray")
s.path("M" + " L".join("%g,%g" % P(*v) for v in poly) + " Z", color="black", arrow=False, sw=1.2)
for path, c, dx in ((bland, "blue", 6), (largest, "red", -6)):
    for (a, b) in zip(path, path[1:]):
        (x1, y1), (x2, y2) = P(*a), P(*b)
        ox, oy = (dx, 0) if y1 != y2 else (0, -dx)
        s.line(x1 + ox, y1 + oy, x2 + ox, y2 + oy, color=c, arrow=True, sw=1.8)
for v in poly:
    s.circle(*P(*v), 4, stroke="black", fill="white", sw=1.2)
s.circle(*P(2, 6), 5, stroke="black", fill="black")
s.text(P(2, 6)[0] + 10, P(2, 6)[1] - 12, Plain("2 doors, 6 windows: 36"), size=18, anchor="start")
s.text(*P(4.3, 3.0), Plain("27"), size=18, anchor="start")
s.text(*P(4.3, 0.3), Plain("12"), size=18, anchor="start")
s.text(P(0, 6)[0] + 8, P(0, 6)[1] + 24, Plain("30"), size=18, anchor="start")
s.save("img/polygon.svg")

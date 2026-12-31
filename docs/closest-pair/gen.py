"""strip: eight ships, the closest pairs on both sides of the line (blue), the strip and the closest pair across it (orange). The
same picture as the live one."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

P = {"A": (1, 7), "B": (3, 2), "C": (6, 6), "D": (8, 2), "E": (10, 4), "F": (13, 8), "G": (15, 3), "H": (17, 6)}
d = lambda p: math.dist(P[p[0]], P[p[1]])
best = lambda names: min((a + b for a in names for b in names if a < b), key=d)
left, right, both = best("ABCD"), best("EFGH"), best("ABCDEFGH")
w = min(d(left), d(right)); strip = [v for v in P if abs(P[v][0] - 9) < w]
assert (left, right, both) == ("CD", "GH", "DE") and [round(d(p), 1) for p in (left, right, both, "CE")] == [4.5, 3.6, 2.8, 4.5] and strip == ["C", "D", "E"]
s = SVG(520, 310)
X = lambda v: 10 + 28 * P[v][0]; Y = lambda v: 296 - 28 * P[v][1]
s.rect(10 + 28 * (9 - w), 4, 56 * w, 302, stroke="none", fill="#dde6ff")
s.line(262, 4, 262, 306, color="gray", dash=True, arrow=False, sw=1.6)
for p, col in ((left, "blue"), (right, "blue"), (both, "darkorange")): s.line(X(p[0]), Y(p[0]), X(p[1]), Y(p[1]), color=col, arrow=False, sw=2.6)
for v in P:
    s.circle(X(v), Y(v), 6, fill="blue" if v in strip else "black", stroke="blue" if v in strip else "black")
    s.text(X(v) + (-16 if v in "CDBG" else 16), Y(v) + (20 if v in "DG" else -4), Plain(v), size=20)
s.save("img/strip.svg")

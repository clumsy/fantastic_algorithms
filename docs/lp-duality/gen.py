"""lp: maximise 3x + 2y subject to x + y <= 4, x + 3y <= 7, x <= 3, x, y >= 0. The feasible polygon, the
objective's level line through the optimal corner (3, 1) with value 11, and the dual certificate: 2 times the
first constraint plus 1 times the third gives 3x + 2y <= 11, so no feasible point does better."""
import sys
from fractions import Fraction as F
sys.path.insert(0, "../tools")
from svg import SVG

cons = [((1, 1), 4, "x + y ≤ 4"), ((1, 3), 7, "x + 3y ≤ 7"), ((1, 0), 3, "x ≤ 3")]
# vertices by brute force over pairs of tight constraints (including the axes)
lines = [(a, b) for a, b, _ in cons] + [((-1, 0), 0), ((0, -1), 0)]
pts = set()
for i in range(len(lines)):
    for j in range(i + 1, len(lines)):
        (a1, b1), r1 = lines[i]; (a2, b2), r2 = lines[j]
        det = a1 * b2 - a2 * b1
        if det == 0: continue
        x = F(r1 * b2 - r2 * b1, det); y = F(a1 * r2 - a2 * r1, det)
        if all(a * x + b * y <= r for (a, b), r in lines): pts.add((x, y))
best = max(pts, key=lambda p: 3 * p[0] + 2 * p[1])
assert best == (3, 1) and 3 * best[0] + 2 * best[1] == 11
y_dual = (2, 0, 1)
assert sum(y * a for y, ((a, b), _, _) in zip(y_dual, cons)) == 3 and sum(y * b for y, ((a, b), _, _) in zip(y_dual, cons)) == 2
assert sum(y * r for y, (_, r, _) in zip(y_dual, cons)) == 11
import math
cx, cy = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
poly = sorted(pts, key=lambda p: math.atan2(float(p[1] - cy), float(p[0] - cx)))
S, X0, Y0 = 60, 50, 250
P = lambda x, y: (X0 + S * float(x), Y0 - S * float(y))
s = SVG(640, 290)
s.line(X0, Y0, X0 + 5 * S, Y0, color="gray", arrow=True); s.line(X0, Y0, X0, Y0 - 3.6 * S, color="gray", arrow=True)
s.text(X0 + 5 * S + 8, Y0 + 4, "x", size=12, color="gray", anchor="start", italic=True); s.text(X0 - 4, Y0 - 3.6 * S - 6, "y", size=12, color="gray", italic=True)
for k in range(1, 5): s.text(P(k, 0)[0], Y0 + 15, k, size=10, color="gray")
for k in range(1, 4): s.text(X0 - 8, P(0, k)[1] + 4, k, size=10, color="gray", anchor="end")
s.path("M" + " L".join("%.1f,%.1f" % P(*p) for p in poly) + " Z", color="blue", arrow=False)
s.parts.insert(0, '<path d="M' + " L".join("%.1f,%.1f" % P(*p) for p in poly) + ' Z" fill="#dde6ff" stroke="none"/>')
# constraint lines
for (a, b), r, lab in cons:
    if b == 0: (x1, y1), (x2, y2) = (r, 0), (r, 3.4)
    else:
        x1 = max(0, (r - b * 3.4) / a); y1 = (r - a * x1) / b          # clip to the top of the plot
        x2 = min(4.8, r / a); y2 = (r - a * x2) / b
    s.line(*P(x1, y1), *P(x2, y2), color="gray", dash=True, arrow=False)
s.text(*P(1.1, 3.15), "x + y ≤ 4", size=11, color="gray", anchor="start")
s.text(*P(4.05, 0.6), "x + 3y ≤ 7", size=11, color="gray", anchor="start")
s.text(*P(3.08, 3.25), "x ≤ 3", size=11, color="gray", anchor="start")
# objective level line 3x + 2y = 11 and direction
s.line(*P(2.0, 2.5), *P(3.6, 0.1), color="red", arrow=False, sw=2)
s.circle(*P(3, 1), 5, stroke="red", fill="red")
s.text(P(3, 1)[0] + 12, P(3, 1)[1] - 22, "(3, 1): 3x + 2y = 11", size=12, color="red", anchor="start")
# the dual on the right
tx = 400
s.text(tx, 50, "maximise 3x + 2y", size=13, anchor="start")
s.text(tx, 80, "2 × (x + y ≤ 4)", size=13, color="blue", anchor="start")
s.text(tx, 102, "0 × (x + 3y ≤ 7)", size=13, color="gray", anchor="start")
s.text(tx, 124, "1 × (x ≤ 3)", size=13, color="blue", anchor="start")
s.line(tx, 134, tx + 190, 134, color="gray", arrow=False)
s.text(tx, 156, "= 3x + 2y ≤ 11", size=13, color="red", anchor="start")
s.text(tx, 196, "multipliers y = (2, 0, 1) ≥ 0:", size=12, color="gray", anchor="start")
s.text(tx, 214, "the dual solution, value 11", size=12, color="gray", anchor="start")
s.text(tx, 232, "equal values prove both optimal;", size=12, color="gray", anchor="start")
s.text(tx, 250, "x + 3y ≤ 7 has slack, so its price is 0", size=12, color="gray", anchor="start")
s.save("img/certificate.svg")
print(sorted(pts), best)

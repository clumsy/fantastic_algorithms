"""sweep: the five sticks, with the ruler where D begins. B and D are neighbours then, and they cross."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

STICKS = {"A": ((5, 20), (80, 30)), "B": ((10, 80), (90, 60)), "C": ((20, 50), (45, 55)), "D": ((55, 90), (85, 40)), "E": ((60, 5), (95, 12))}
RULER = 55
s = SVG(556, 290)
X = lambda v: 6 + v * 5.6
Y = lambda v: 284 - v * 2.9
s.line(X(RULER), 4, X(RULER), 286, color="blue", dash=True, arrow=False, sw=2)
for n, ((a, b), (c, d)) in STICKS.items():
    hot = n in "BD"
    s.line(X(a), Y(b), X(c), Y(d), color="darkorange" if hot else "black" if a <= RULER <= c else "#999999", arrow=False, sw=5 if hot else 3.4)
    dx, dy = (0, -12) if n != "D" else (-18, 10)
    s.text(X(a) + 6 + dx, Y(b) + dy, Plain(n), size=21, color="darkorange" if hot else "black" if a <= RULER else "gray")
(a, b), (c, d) = STICKS["B"]; (p, q), (r, t) = STICKS["D"]
k = ((b - q) + (d - b) / (c - a) * (p - a)) / ((t - q) - (d - b) / (c - a) * (r - p)); s.circle(X(p + k * (r - p)), Y(q + k * (t - q)), 11, stroke="darkorange", sw=2.6)
s.save("img/sweep.svg")

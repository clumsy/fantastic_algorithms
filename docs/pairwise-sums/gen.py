"""turnpike: points on a line and the arcs for their pairwise distances. The largest distance left always joins a
new point to one of the two ends: the backtracking places the point at that distance from the left end or from
the right, and checks the distances it would add."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

p = [0, 2, 7, 10]
s = SVG(600, 230)
X = lambda v: 40 + v * 52
y = 190
s.line(20, y, 580, y, color="gray", arrow=False)
for v in range(11):
    s.line(X(v), y - 4, X(v), y + 4, color="#bbbbbb", arrow=False)
k = 0
for i in range(len(p)):
    for j in range(i + 1, len(p)):
        a, b = X(p[i]), X(p[j]); h = (b - a) * 0.42
        col = "red" if p[j] - p[i] == 8 else "#999999"
        s.path(f"M{a},{y} C{a},{y - h} {b},{y - h} {b},{y}", color=col, arrow=False, sw=2 if col == "red" else 1.2)
        s.text((a + b) / 2, y - h * 0.75 - 4, str(p[j] - p[i]), size=15, color=col)
for v in p:
    s.circle(X(v), y, 6, stroke="black" if v != 2 else "red", fill="black" if v != 2 else "red")
    s.text(X(v), y + 26, str(v), size=16)
s.save("img/turnpike.svg")

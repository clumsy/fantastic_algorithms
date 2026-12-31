"""circle: twenty callers on a line, half a circle over it in five equal pieces, and the lines straight down; the six piles of the post obey it."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

N, PARTS = 20, 5
PILES = [1, 4, 6, 5, 3, 1]
k = lambda q: PARTS / math.pi * math.asin(2 * q - 1)
at = 0
for c in PILES: assert k((at + c) / N) - k(at / N) <= 1 + 1e-9; at += c
R0, X, Y = 200, 230, 222
s = SVG(460, 280)
cuts = [math.pi * i / PARTS for i in range(PARTS + 1)]; p = lambda a: (X - R0 * math.cos(a), Y - R0 * math.sin(a))
for i in range(PARTS):
    (x1, y1), (x2, y2) = p(cuts[i]), p(cuts[i + 1])
    s.path(f"M{x1:.1f},{y1:.1f} A{R0},{R0} 0 0 1 {x2:.1f},{y2:.1f}", color="blue" if i % 2 == 0 else "darkorange", arrow=False, sw=4)
    s.rect(x1, Y + 4, x2 - x1, 28, stroke="none", fill="#dde6ff" if i % 2 == 0 else "#ffe2d9")
for a in cuts[1:-1]: x, y = p(a); s.line(x, y, x, Y + 32, color="#777777", dash=True, arrow=False, sw=1.5)
for j in range(N): s.circle(X - R0 + (j + 0.5) * 2 * R0 / N, Y + 18, 6, fill="white", sw=1.5)
s.text(X - R0, Y + 54, Plain("short"), size=17, color="gray", anchor="start"); s.text(X + R0, Y + 54, Plain("long"), size=17, color="gray", anchor="end")
s.save("img/circle.svg")

"""orders: the yeast of the post, y' = y from 1, after one hour: the error against the number of steps, on log scales, for
Euler, the midpoint method and RK4. Doubling the steps divides the error by about 2, 4 and 16."""
import sys, math
sys.path.insert(0, "../tools")
from svg import SVG, Plain

def euler(y, h): return y + h * y
def mid(y, h): return y + h * (y + h / 2 * y)
def rk4(y, h):
    k1 = y; k2 = y + h / 2 * k1; k3 = y + h / 2 * k2; k4 = y + h * k3
    return y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
def err(step, n):
    y = 1.0
    for _ in range(n): y = step(y, 1 / n)
    return math.e - y
Ns = [2 ** k for k in range(9)]
s = SVG(470, 320)
X = lambda n: 78 + math.log2(n) / 8 * 372
Y = lambda e: 24 - math.log10(e) / 12 * 236
s.line(78, 266, 456, 266, color="gray", arrow=False); s.line(78, 14, 78, 266, color="gray", arrow=False)
for n in (1, 4, 16, 64, 256): s.text(X(n), 287, Plain(str(n)), size=15, color="gray")
for e, name in ((0, "1"), (3, "0.001"), (6, "1e\u22126"), (9, "1e\u22129"), (12, "1e\u221212")): s.text(70, Y(10 ** -e) + 5, Plain(name), size=15, color="gray", anchor="end")
s.text(264, 311, "steps in the hour", size=16, color="gray")
for step, col, name, at, dy in ((euler, "#d63031", "Euler", 6, -14), (mid, "#e67e22", "midpoint", 6, -14), (rk4, "#2962ff", "RK4", 4, -14)):
    pts = [(X(n), Y(err(step, n))) for n in Ns]
    s.parts.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="none" stroke="{col}" stroke-width="2.2"/>')
    for x, y in pts: s.circle(x, y, 3.5, stroke=col, fill=col)
    s.text(pts[at][0] + 10, pts[at][1] + dy, Plain(name), size=17, color=col, anchor="start")
s.save("img/orders.svg")

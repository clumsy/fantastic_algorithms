"""orders: the error at t = 3 of y' = y cos t, y(0) = 1, against the number of steps, on log scales, for Euler, the
midpoint method and RK4. The slopes are -1, -2 and -4: doubling the steps divides the error by 2, 4 and 16."""
import sys, math
sys.path.insert(0, "../tools")
from svg import SVG

f = lambda t, y: y * math.cos(t); exact = math.exp(math.sin(3))
def euler(t, y, h): return y + h * f(t, y)
def mid(t, y, h): return y + h * f(t + h / 2, y + h / 2 * f(t, y))
def rk4(t, y, h):
    k1 = f(t, y); k2 = f(t + h / 2, y + h / 2 * k1); k3 = f(t + h / 2, y + h / 2 * k2); k4 = f(t + h, y + h * k3)
    return y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
def err(step, n):
    y, h = 1.0, 3 / n
    for k in range(n): y = step(k * h, y, h)
    return abs(y - exact)
Ns = [10, 20, 40, 80, 160, 320, 640, 1280]
s = SVG(560, 315)
X = lambda n: 60 + (math.log10(n) - 1) / (math.log10(1280) - 1) * 460
Y = lambda e: 20 + (0 - math.log10(e)) / 14 * 250
s.line(60, 270, 530, 270, color="gray", arrow=False); s.line(60, 15, 60, 270, color="gray", arrow=False)
for n in (10, 100, 1000): s.text(X(n), 290, str(n), size=13, color="gray")
for e in range(0, 15, 4): s.text(54, Y(10 ** -e) + 5, f"1e-{e}" if e else "1", size=12, color="gray", anchor="end")
s.text(300, 310, "steps", size=13, color="gray")
for step, col, name in ((euler, "#d63031", "Euler, slope −1"), (mid, "#e67e22", "midpoint, −2"), (rk4, "#2962ff", "RK4, −4")):
    pts = [(X(n), Y(err(step, n))) for n in Ns]
    s.parts.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="none" stroke="{col}" stroke-width="2.2"/>')
    for x, y in pts: s.circle(x, y, 3.5, stroke=col, fill=col)
    s.text(pts[-3][0], pts[-3][1] - 14, name, size=14, color=col, anchor="end")
s.save("img/orders.svg")

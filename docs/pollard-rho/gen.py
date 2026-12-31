"""rho: the hops for 8383 on the clock with 83 hours: a tail of four places and a ring of five."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

at, x = [], 2
while x % 83 not in at: at.append(x % 83); x = (x * x + 1) % 8383
tail = at.index(x % 83)
assert (tail, len(at) - tail) == (4, 5)
P = [(36 + 66 * k, 150 - 8 * k) for k in range(tail)]
P += [(410 + 92 * math.cos(a), 112 - 84 * math.sin(a)) for a in (math.pi - 2 * math.pi * k / 5 for k in range(5))]
s = SVG(530, 226)
for k in range(len(at)):
    (x1, y1), (x2, y2) = P[k], P[k + 1] if k + 1 < len(at) else P[tail]
    n = math.hypot(x2 - x1, y2 - y1); u, v = (x2 - x1) / n * 24, (y2 - y1) / n * 24; last = k == len(at) - 1
    s.line(x1 + u, y1 + v, x2 - u, y2 - v, color="darkorange" if last else "black", sw=2.6 if last else 1.8)
for k, (x, y) in enumerate(P):
    ring = k >= tail; s.circle(x, y, 23, stroke="blue" if ring else "black", fill="#dde6ff" if ring else "white", sw=2); s.text(x, y + 7, Plain(str(at[k])), size=20)
s.save("img/rho.svg")

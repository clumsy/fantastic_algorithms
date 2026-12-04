"""Josephus with n = 10, k = 3: the circle with each person labelled by the round in which
they are removed, the survivor ringed in blue; and the table of survivors J(n) for k = 2,
where the survivor climbs by 2 and resets at every power of two."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG

n, k = 10, 3
a, order, i = list(range(n)), [], 0
while a:
    i = (i + k - 1) % len(a); order.append(a.pop(i))
when = {p: r + 1 for r, p in enumerate(order)}
s = SVG(480, 268)
cx, cy, R = 125, 125, 82
for p in range(n):
    ang = math.pi / 2 - 2 * math.pi * p / n
    x, y = cx + R * math.cos(ang), cy - R * math.sin(ang)
    last = when[p] == n
    s.circle(x, y, 15, stroke="blue" if last else "black", fill="#dde6ff" if last else "white", sw=2.5 if last else 1)
    s.text(x, y + 5, p, size=13)
    s.text(cx + (R + 28) * math.cos(ang), cy - (R + 28) * math.sin(ang) + 4, f"#{when[p]}" if not last else "lives", size=10, color="blue" if last else "red")
s.text(cx, cy + 4, f"n = {n}, k = {k}", size=12, color="gray")
s.text(cx, 262, f"removed in the order {', '.join(map(str, order[:-1]))}; {order[-1]} survives", size=10, color="gray")
# right: J(n) for k = 2
X0, Y0 = 270, 30
s.text(X0 + 90, 16, "k = 2: who survives among n", size=12, color="gray")
for m in range(1, 17):
    j = 2 * (m - 2 ** int(math.log2(m)))
    col, row = (m - 1) // 8, (m - 1) % 8
    x, y = X0 + col * 105, Y0 + row * 24
    pw = m & (m - 1) == 0
    s.text(x, y + 14, f"n = {m}", size=11, color="blue" if pw else "black", anchor="start")
    s.text(x + 60, y + 14, j, size=12, color="blue" if pw else "black", anchor="start")
s.text(X0 + 90, 236, "at every power of two the survivor is 0;", size=10, color="gray")
s.text(X0 + 90, 250, "between them it climbs by 2", size=10, color="gray")
s.save("img/circle.svg")
print(order)

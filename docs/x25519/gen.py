"""Left: adding two points of a smooth curve, y^2 = x^3 - 1.6 x^2 + x: the line through P and Q meets it once more, and the
mirror image of that point is P + Q. Right: the same rule on y^2 = x^3 + 6 x^2 + x modulo 43, where the multiples of
(4, 11) visit ten places before they come back to the point at infinity; the numbers are the multiples."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

s = SVG(660, 330)
f = lambda x: x ** 3 - 1.6 * x * x + x
X = lambda x: 30 + x * 105
Y = lambda y: 165 - y * 58
xs = [i / 200 for i in range(0, 481)]
for sign in (1, -1): s.path("M" + " L".join(f"{X(x):.1f},{Y(sign * math.sqrt(max(0, f(x)))):.1f}" for x in xs), color="black", sw=2, arrow=False)
P, Q = (0.2, -math.sqrt(f(0.2))), (1.0, math.sqrt(f(1.0)))
m = (Q[1] - P[1]) / (Q[0] - P[0]); x3 = m * m + 1.6 - P[0] - Q[0]; y3 = P[1] + m * (x3 - P[0])
assert abs(y3 * y3 - f(x3)) < 1e-9
s.line(X(-0.1), Y(P[1] + m * (-0.1 - P[0])), X(2.25), Y(P[1] + m * (2.25 - P[0])), color="blue", arrow=False, sw=1.8)
s.line(X(x3), Y(y3), X(x3), Y(-y3), color="gray", dash=True, arrow=False)
for (x, y), t, dx, dy, c in ((P, "P", 4, 26, "black"), (Q, "Q", -6, -14, "black"), ((x3, y3), "", 0, 0, "gray"), ((x3, -y3), "P + Q", -40, 20, "red")):
    s.circle(X(x), Y(y), 5, stroke=c, fill=c)
    if t: s.text(X(x) + dx, Y(y) + dy, Plain(t), size=20, color=c)

p, A = 43, 6


def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and (y1 + y2) % p == 0: return None
    l = (3 * x1 * x1 + 2 * A * x1 + 1) * pow(2 * y1, -1, p) % p if P == Q else (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (l * l - A - x1 - x2) % p
    return (x3, (l * (x1 - x3) - y1) % p)


seq = [(4, 11)]
while (n := add(seq[-1], seq[0])): seq.append(n)
assert len(seq) == 10 and seq[4] == (41, 10) and seq[2] == (16, 31) and seq[3] == (15, 28)
X = lambda x: 345 + x * 6.4
Y = lambda y: 300 - y * 6.4
s.rect(X(0) - 8, Y(43), 43 * 6.4 + 34, 43 * 6.4, stroke="#bbbbbb")
for k, (x, y) in enumerate(seq, 1):
    s.circle(X(x), Y(y), 5, stroke="red", fill="red")
    s.text(X(x) + (-15 if x in (15, 40) else 19 if k == 10 else 15), Y(y) + 7, Plain(str(k)), size=19, color="red")
s.save("img/curve.svg")

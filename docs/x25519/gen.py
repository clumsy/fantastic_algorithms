"""A toy curve of Curve25519's shape, y^2 = x^3 + 5 x^2 + x over the field of 101 elements: all its points (gray),
and the multiples P, 2P, 3P, ... of one point P, in order (red), which cycle through a subgroup and back to the
point at infinity. Over the 2^255 - 19 element field the same addition law gives Curve25519."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

p, A = 101, 5
pts = [(x, y) for x in range(p) for y in range(p) if (y * y - (x ** 3 + A * x * x + x)) % p == 0]
O = None


def add(P, Q):                                   # Montgomery curve B y^2 = x^3 + A x^2 + x with B = 1
    if P is None: return Q
    if Q is None: return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and (y1 + y2) % p == 0: return None
    if P == Q: l = (3 * x1 * x1 + 2 * A * x1 + 1) * pow(2 * y1, -1, p) % p
    else: l = (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (l * l - A - x1 - x2) % p
    return (x3, (l * (x1 - x3) - y1) % p)


best = None
for P in pts:
    k, Q, seq = 1, P, [P]
    while True:
        Q = add(Q, P); k += 1
        if Q is None: break
        seq.append(Q)
    if best is None or len(seq) > len(best): best = seq
N = len(pts) + 1
s = SVG(560, 300)
X = lambda x: 20 + x * 2.6
Y = lambda y: 280 - y * 2.6
for x, y in pts: s.circle(X(x), Y(y), 1.6, stroke="#bbbbbb", fill="#bbbbbb")
for k, (a, b) in enumerate(zip(best, best[1:])):
    if k < 24: s.line(X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), color="red", arrow=False, sw=0.6)
for k, (x, y) in enumerate(best[:25]):
    s.circle(X(x), Y(y), 2.6, stroke="red", fill="red")
    if k < 4: s.text(X(x) + 6, Y(y) - 4, Tex(["$P$", "$2P$", "$3P$", "$4P$"][k]), size=11, color="red", anchor="start")
s.text(300, 24, Tex(r"$y^2 = x^3 + 5x^2 + x$ over $\mathbb{F}_{101}$"), size=13, anchor="start")
s.text(300, 44, f"{N} points, counting the point at infinity", size=12, color="gray", anchor="start")
s.text(300, 62, Tex(f"$P$ has order {len(best) + 1}: the first 25 multiples"), size=12, color="red", anchor="start")
s.text(300, 80, "are joined in order (red)", size=12, color="red", anchor="start")
s.save("img/curve.svg")
print(N, len(best) + 1)

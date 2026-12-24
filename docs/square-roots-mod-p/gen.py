"""squares: the residues 1..12 modulo 13 on a circle, each square joined to its two roots x and 13 - x, with Euler's
criterion a^6 beside it. steps: Tonelli-Shanks for a = 5 modulo 41, the guess x and its error t = x^2 / a, whose
order falls from 4 to 2 to 1."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

p = 13
sq = {}
for x in range(1, p):
    sq.setdefault(x * x % p, []).append(x)
squares = sorted(sq)
assert squares == [1, 3, 4, 9, 10, 12] and all(len(v) == 2 for v in sq.values())
assert all(pow(a, (p - 1) // 2, p) == (1 if a in sq else p - 1) for a in range(1, p))
s = SVG(640, 300)
X = lambda k: 40 + (k - 1) * 51
s.text(8, 54, "x", size=17, color="gray", anchor="start", italic=True)
s.text(4, 214, "x²", size=17, color="gray", anchor="start", italic=True)
for x in range(1, p):
    s.line(X(x), 66, X(x * x % p), 186, color="blue", sw=1.2)
for k in range(1, p):
    s.circle(X(k), 48, 16, stroke="black", fill="white", sw=1.5)
    s.text(X(k), 54, k, size=17)
    isq = k in sq
    s.circle(X(k), 208, 16, stroke="blue" if isq else "#999999", fill="#dde6ff" if isq else "white", sw=2 if isq else 1)
    s.text(X(k), 214, k, size=17, color="black" if isq else "gray")
    v = pow(k, 6, p)
    s.text(X(k), 252, "+1" if v == 1 else "−1", size=16, color="blue" if v == 1 else "gray")
s.text(8, 252, "a⁶", size=16, color="gray", anchor="start", italic=True)
s.text(320, 290, "modulo 13: x and 13 − x have the same square; six squares, six non-squares", size=16, color="gray")
s.save("img/squares.svg")

# Tonelli-Shanks for a = 5 modulo 41: 40 = 5 * 2^3, non-square z = 3, c = z^5 = 38
p, a = 41, 5
q, e = 5, 3
z = next(z for z in range(2, p) if pow(z, (p - 1) // 2, p) == p - 1)
order = lambda t: next(i for i in range(10) if pow(t, 2 ** i, p) == 1)
m, c, t, x = e, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
rows = [(x, t, None)]
while t != 1:
    i = order(t)
    b = pow(c, 2 ** (m - i - 1), p)
    x, c, t, m = x * b % p, b * b % p, t * b * b % p, i
    rows.append((x, t, b))
assert z == 3 and [r[0] for r in rows] == [2, 35, 28] and [r[1] for r in rows] == [9, 40, 1] and 28 * 28 % p == a
s = SVG(640, 270)
hdr = [(80, Tex("$x$")), (180, "x² mod 41"), (320, "error t = x² / 5"), (500, "order of t")]
for x_, h in hdr:
    s.text(x_, 34, h, size=17, color="gray", anchor="start")
for k, (x, t, b) in enumerate(rows):
    y = 80 + k * 52
    s.text(80, y, x, size=20, color="red" if t == 1 else "black", anchor="start")
    s.text(180, y, f"{x * x % p}", size=20, anchor="start")
    s.text(320, y, Tex(f"${t} = -1$") if t == p - 1 else t, size=20, color="red" if t == 1 else "blue", anchor="start")
    s.text(500, y, f"{2 ** order(t)}", size=20, color="red" if t == 1 else "blue", anchor="start")
    if b is not None:
        s.text(70, y - 26, f"× {b}", size=16, color="darkorange", anchor="end")
s.text(320, 250, "40 = 5 · 2³; each step multiplies x by a power of 3⁵ = 38", size=16, color="gray")
s.save("img/steps.svg")
print("squares", squares, "steps", rows)

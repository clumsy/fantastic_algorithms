"""Montgomery's trick for four numbers mod 11: prefix products forward (top), one inversion
of the full product, and the walk back (bottom) that peels off one inverse per step."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

p = 11
a = [3, 5, 4, 7]
c = []
for i, x in enumerate(a):
    c.append(x % p if i == 0 else c[-1] * x % p)
inv_c = pow(c[-1], p - 2, p)
out, cur = [0] * len(a), inv_c
backs = []
for i in range(len(a) - 1, 0, -1):
    out[i] = cur * c[i - 1] % p
    backs.append((i, cur))
    cur = cur * a[i] % p
out[0] = cur
backs.append((0, cur))
assert all(x * y % p == 1 for x, y in zip(a, out))

s = SVG(480, 300)
X = lambda i: 60 + i * 100
for i, x in enumerate(a):
    s.text(X(i), 22, f"a{i + 1} = {x}", size=13)
    s.rect(X(i) - 34, 40, 68, 30, stroke="black")
    s.text(X(i), 60, f"c{i + 1} = {c[i]}", size=13)
    if i:
        s.line(X(i - 1) + 34, 55, X(i) - 36, 55, color="black", arrow=True)
        s.text((X(i - 1) + X(i)) / 2, 49, f"\u00d7 {x}", size=10, color="gray")
    s.line(X(i), 28, X(i), 38, color="#999999", arrow=True)
# the single inversion
xi = X(len(a) - 1)
s.line(xi, 72, xi, 128, color="red", arrow=True, sw=1.5)
s.text(xi + 8, 104, f"invert once: {c[-1]}\u207b\u00b9 = {inv_c}", size=12, color="red", anchor="start")
# the walk back: running inverse of the prefix, and each a_i^-1 = c_(i-1) * that
for i, cur_i in backs:
    s.rect(X(i) - 34, 130, 68, 30, stroke="blue")
    s.text(X(i), 150, f"c{i + 1}\u207b\u00b9 = {cur_i}", size=12, color="blue")
    s.rect(X(i) - 34, 200, 68, 30, stroke="black", fill="#dde6ff")
    s.text(X(i), 220, f"a{i + 1}\u207b\u00b9 = {out[i]}", size=13)
    s.line(X(i), 162, X(i), 198, color="blue", arrow=True)
    s.text(X(i) + 4, 186, f"\u00d7 c{i}" if i else "itself", size=10, color="gray", anchor="start")
    if i:
        s.line(X(i) - 36, 145, X(i - 1) + 36, 145, color="blue", arrow=True)
        s.text((X(i - 1) + X(i)) / 2, 139, f"\u00d7 {a[i]}", size=10, color="gray")
s.text(14, 262, f"four inverses modulo {p} for the price of one inversion and 3 \u00d7 3 = 9 multiplications;", size=11, color="gray", anchor="start")
s.text(14, 278, "each a\u1d62\u207b\u00b9 = c\u1d62\u208b\u2081 \u00d7 c\u1d62\u207b\u00b9, and c\u1d62\u208b\u2081\u207b\u00b9 = c\u1d62\u207b\u00b9 \u00d7 a\u1d62 carries the walk one step left", size=11, color="gray", anchor="start")
s.save("img/batch.svg")
print(c, inv_c, out)

# wilson: the residues 1 to 10 modulo 11 on a circle, each joined to its inverse. Every chord multiplies to 1;
# only 1 and 10 are their own inverses, so 10! = 1 * 10 = -1 (mod 11).
import math
p = 11
pairs = sorted({tuple(sorted((x, pow(x, p - 2, p)))) for x in range(1, p)})
selfs = [x for x in range(1, p) if x * x % p == 1]
assert selfs == [1, p - 1] and math.factorial(p - 1) % p == p - 1
s = SVG(560, 320)
cx, cy, R = 170, 160, 120
pos = {x: (cx + R * math.sin(2 * math.pi * (x - 1) / (p - 1)), cy - R * math.cos(2 * math.pi * (x - 1) / (p - 1))) for x in range(1, p)}
for a_, b_ in pairs:
    if a_ != b_:
        s.line(*pos[a_], *pos[b_], color="blue", arrow=False, sw=1.5)
for x, (x_, y_) in pos.items():
    s.circle(x_, y_, 15, stroke="red" if x in selfs else "blue", fill="white", sw=2)
    s.text(x_, y_ + 5, x, size=14, color="red" if x in selfs else "black")
X = 340
s.text(X, 50, "pairs that multiply to 1 (mod 11):", size=13, color="gray", anchor="start")
for k, (a_, b_) in enumerate([q for q in pairs if q[0] != q[1]]):
    s.text(X, 76 + k * 22, f"{a_} · {b_} = {a_ * b_} = {a_ * b_ // p} · 11 + 1", size=13, color="blue", anchor="start")
s.text(X, 76 + 4 * 22 + 14, "their own inverses: 1 and 10", size=13, color="red", anchor="start")
s.text(X, 76 + 4 * 22 + 44, "10! ≡ 1 · 10 ≡ −1 (mod 11)", size=15, anchor="start")
s.text(X, 76 + 4 * 22 + 66, f"10! = {math.factorial(10):,} = {math.factorial(10) // 11:,} · 11 + 10", size=12, color="gray", anchor="start")
s.save("img/wilson.svg")
print("wilson", pairs)

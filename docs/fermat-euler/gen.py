"""powers: the nonzero residues 1 to 6 modulo 7 on a circle, with arrows x -> g x. For g = 3 the arrows visit all six
(3 is a primitive root, order 6); for g = 2 they cycle through 1, 2, 4 only (order 3). Either way g^6 = 1, since
every order divides p - 1 = 6: Fermat's little theorem."""
import sys, math
sys.path.insert(0, "../tools")
import svg
from svg import SVG, Tex
svg.COLORS["green"] = "#2a8a2a"

p = 7
def cyc(g):
    c, x = [], 1
    while True:
        c.append(x); x = x * g % p
        if x == 1: return c
assert cyc(3) == [1, 3, 2, 6, 4, 5] and cyc(2) == [1, 2, 4]
s = SVG(640, 290)
for panel, (g, col) in enumerate(((3, "red"), (2, "blue"))):
    cx, cy, R = 160 + panel * 320, 145, 95
    pos = {r: (cx + R * math.sin(2 * math.pi * (r - 1) / 6), cy - R * math.cos(2 * math.pi * (r - 1) / 6)) for r in range(1, 7)}
    c = cyc(g); on = set(c)
    for i, x in enumerate(c):
        y = c[(i + 1) % len(c)]; (x1, y1), (x2, y2) = pos[x], pos[y]
        d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
        s.line(x1 + ux * 17, y1 + uy * 17, x2 - ux * 17, y2 - uy * 17, color=col, sw=1.5)
    for r, (x, y) in pos.items():
        s.circle(x, y, 15, stroke=col if r in on else "#999999", fill="white", sw=2 if r in on else 1)
        s.text(x, y + 5, r, size=14, color="black" if r in on else "gray")
    s.text(cx, 26, f"x → {g}x mod 7", size=13)
    s.text(cx, 278, f"order {len(c)}: " + ", ".join(map(str, c)) + (" (every residue)" if len(c) == 6 else " (a subgroup)"), size=12, color=col)
s.save("img/powers.svg")
print(cyc(3), cyc(2))

# necklaces: strings of p beads in 2 colours, grouped by rotation. For p = 3 the 2^3 - 2 = 6 two-colour strings
# fall into 2 groups of exactly 3, so 3 divides 2^3 - 2. For 4 beads (not prime) the alternating string has only
# 2 rotations, the groups are 4, 4, 2, 4, and 4 does not divide 2^4 - 2 = 14.
def groups(n):
    rot = lambda c: c[-1:] + c[:-1]
    seen, out = set(), []
    for x in range(1, 2 ** n - 1):
        c = tuple((x >> (n - 1 - i)) & 1 for i in range(n))
        if c in seen:
            continue
        orb = [c]
        while rot(orb[-1]) != c:
            orb.append(rot(orb[-1]))
        seen.update(orb); out.append(orb)
    return sorted(out, key=lambda o: (sum(o[0]), -len(o)))
g3, g4 = groups(3), groups(4)
assert [len(o) for o in g3] == [3, 3] and sorted(len(o) for o in g4) == [2, 4, 4, 4] and sum(map(len, g4)) == 14
s = SVG(640, 300)


def bead_ring(x, y, c, col="black", r=12):
    s.circle(x, y, r, stroke="#999999")
    for i, b in enumerate(c):
        t = math.pi / 2 - 2 * math.pi * i / len(c)
        s.circle(x + r * math.cos(t), y - r * math.sin(t), 4.5, stroke=col, fill=col if b else "white", sw=1.2)


def row(x0, y, orb, col="black", step=58):
    for j, c in enumerate(orb):
        bead_ring(x0 + j * step, y, c, col)
        if j:
            s.line(x0 + (j - 1) * step + 19, y, x0 + j * step - 18, y, color="gray", sw=1.2)
    s.text(x0 + len(orb) * step - 10, y + 6, len(orb), size=18, color=col, anchor="start")


s.text(150, 26, "3 beads (prime)", size=18)
s.text(150, 50, "2³ − 2 = 6 strings", size=17, color="gray")
for k, orb in enumerate(g3):
    row(60, 90 + k * 46, orb, "blue")
s.text(20, 212, "set aside:", size=17, color="gray", anchor="start")
for j, c in enumerate([(0, 0, 0), (1, 1, 1)]):
    bead_ring(130 + j * 40, 206, c, "#999999")
s.text(150, 262, "groups of 3: 3 + 3 = 6", size=17, color="blue")

s.text(470, 26, "4 beads (not prime)", size=18)
s.text(470, 50, "2⁴ − 2 = 14 strings", size=17, color="gray")
for k, orb in enumerate(sorted(g4, key=len, reverse=True)):
    row(350, 90 + k * 46, orb, "red" if len(orb) == 2 else "black")
s.text(470, 262, "14 is not a multiple of 4", size=17, color="red")
s.text(320, 292, "arrows: rotate one step", size=16, color="gray")
s.save("img/necklaces.svg")
print([len(o) for o in g3], [len(o) for o in g4])

# fractions: k/12 for k = 1..12 reduced to lowest terms and sorted by denominator. Denominator d collects exactly the
# phi(d) numerators coprime to d, so phi(1) + phi(2) + phi(3) + phi(4) + phi(6) + phi(12) = 12.
from math import gcd
N = 12
phi = lambda m: sum(1 for k in range(1, m + 1) if gcd(k, m) == 1)
divs = [d for d in range(1, N + 1) if N % d == 0]
groups = {d: [k // gcd(k, N) for k in range(1, N + 1) if N // gcd(k, N) == d] for d in divs}
assert all(len(groups[d]) == phi(d) for d in divs) and sum(phi(d) for d in divs) == N
s = SVG(640, 370)
for k in range(1, N + 1):
    x = 12 + (k - 1) * 52; g_ = gcd(k, N)
    s.text(x + 14, 40, f"{k}/{N}", size=16, color="gray")
    s.text(x + 14, 70, f"{k // g_}/{N // g_}", size=17, color="black" if g_ == 1 else "blue")
    s.line(x + 14, 47, x + 14, 53, color="gray", arrow=False)
s.text(320, 102, "reduce, then sort by denominator", size=16, color="gray")
for r, d in enumerate(divs):
    y = 140 + r * 32
    s.text(170, y, f"denominator {d}:", size=17, color="gray", anchor="end")
    s.text(186, y, ", ".join(f"{a_}/{d}" for a_ in groups[d]), size=17, color="blue", anchor="start")
    s.text(480, y, f"φ({d}) = {phi(d)}", size=17, anchor="start")
s.text(480, 140 + len(divs) * 32 + 4, f"sum = {N}", size=17, color="red", anchor="start")
s.save("img/fractions.svg")
print("fractions", {d: phi(d) for d in divs})

# reciprocity: for p = 7, q = 11 the rectangle 0 < x < p/2, 0 < y < q/2 holds 3 * 5 = 15 lattice points, and the
# diagonal y = (q/p) x splits them 8 below and 7 above. Eisenstein: (q|p) = (-1)^below = +1, (p|q) = (-1)^above = -1.
def leg(a, p): return 1 if pow(a, (p - 1) // 2, p) == 1 else -1
def is_sq(a, p): return any(x * x % p == a % p for x in range(1, p))
primes = [x for x in range(3, 200) if all(x % d for d in range(2, int(x ** 0.5) + 1))]
for P_ in primes:
    for a_ in range(1, P_):
        assert (leg(a_, P_) == 1) == is_sq(a_, P_)                                   # Euler's criterion
for P_ in primes:
    for Q_ in primes:
        if P_ < Q_:
            below = sum(Q_ * x // P_ for x in range(1, (P_ - 1) // 2 + 1)); above = sum(P_ * y // Q_ for y in range(1, (Q_ - 1) // 2 + 1))
            assert below + above == (P_ - 1) // 2 * ((Q_ - 1) // 2)
            assert leg(Q_, P_) == (-1) ** below and leg(P_, Q_) == (-1) ** above   # Eisenstein's lemma, both ways
p_, q_ = 7, 11
below = [(x, y) for x in range(1, 4) for y in range(1, 6) if y < q_ * x / p_]
above = [(x, y) for x in range(1, 4) for y in range(1, 6) if y > q_ * x / p_]
assert (len(below), len(above)) == (8, 7) and leg(11, 7) == 1 and leg(7, 11) == -1
s = SVG(560, 370)
U, X0, Y0 = 52, 50, 330
Xg = lambda x: X0 + x * U; Yg = lambda y: Y0 - y * U
s.rect(Xg(0), Yg(q_ / 2), p_ / 2 * U, q_ / 2 * U, stroke="#999999", fill="none", dash=True)
s.line(Xg(0), Yg(0), Xg(p_ / 2), Yg(q_ / 2), color="black", arrow=False, sw=1.5)
s.line(Xg(0), Yg(0), Xg(4), Yg(0), color="gray", arrow=False); s.line(Xg(0), Yg(0), Xg(0), Yg(5.8), color="gray", arrow=False)
for k in range(1, 4): s.text(Xg(k), Y0 + 22, k, size=16, color="gray")
for k in range(1, 6): s.text(X0 - 12, Yg(k) + 5, k, size=16, color="gray")
s.text(Xg(3.5) + 6, Y0 + 22, "7/2", size=16, color="gray"); s.text(X0 - 6, Yg(5.5) - 6, "11/2", size=16, color="gray", anchor="end")
for (x, y) in below: s.circle(Xg(x), Yg(y), 6, stroke="blue", fill="blue")
for (x, y) in above: s.circle(Xg(x), Yg(y), 6, stroke="red", fill="red")
s.text(Xg(2.0), Yg(5.75), "y = 11x / 7", size=16, anchor="start")
Xt = 270
s.text(Xt, 60, "15 points in the box", size=17, anchor="start")
s.text(Xt, 100, Tex(r"8 below: $(11 \mid 7) = +1$"), size=17, color="blue", anchor="start")
s.text(Xt, 124, "11 ≡ 4 = 2² (mod 7)", size=16, color="gray", anchor="start")
s.text(Xt, 164, Tex(r"7 above: $(7 \mid 11) = -1$"), size=17, color="red", anchor="start")
s.text(Xt, 188, "squares mod 11: 1, 3, 4, 5, 9", size=16, color="gray", anchor="start")
s.text(Xt, 232, "the product: (−1)¹⁵ = −1,", size=17, anchor="start")
s.text(Xt, 256, "as 7 and 11 are both 3 mod 4", size=17, anchor="start")
s.save("img/reciprocity.svg")
print("reciprocity", len(below), len(above))

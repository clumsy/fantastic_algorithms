"""powers: the nonzero residues 1 to 6 modulo 7 on a circle, with arrows x -> g x. For g = 3 the arrows visit all six
(3 is a primitive root, order 6); for g = 2 they cycle through 1, 2, 4 only (order 3). Either way g^6 = 1, since
every order divides p - 1 = 6: Fermat's little theorem."""
import sys, math
sys.path.insert(0, "../tools")
import svg
from svg import SVG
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
    s.text(x0 + len(orb) * step - 10, y + 5, len(orb), size=14, color=col, anchor="start")


s.text(150, 28, "3 beads (prime)", size=14)
s.text(150, 48, "2³ − 2 = 6 two-colour strings", size=12, color="gray")
for k, orb in enumerate(g3):
    row(60, 90 + k * 46, orb, "blue")
s.text(40, 210, "set aside:", size=12, color="gray", anchor="start")
for j, c in enumerate([(0, 0, 0), (1, 1, 1)]):
    bead_ring(130 + j * 40, 206, c, "#999999")
s.text(150, 262, "groups of exactly 3: 3 + 3 = 6", size=13, color="blue")

s.text(470, 28, "4 beads (not prime)", size=14)
s.text(470, 48, "2⁴ − 2 = 14 two-colour strings", size=12, color="gray")
for k, orb in enumerate(sorted(g4, key=len, reverse=True)):
    row(350, 90 + k * 46, orb, "red" if len(orb) == 2 else "black")
s.text(470, 262, "4 + 4 + 4 + 2 = 14, not a multiple of 4", size=13, color="red")
s.text(320, 290, "arrows: rotate one step; the number after each row is the size of its group", size=11, color="gray")
s.save("img/necklaces.svg")
print([len(o) for o in g3], [len(o) for o in g4])

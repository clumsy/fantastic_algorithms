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

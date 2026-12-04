"""All 16 black-and-white colourings of a 4-bead necklace, grouped into the 6 classes that
rotation makes equal, and Burnside's count: rotations by 0, 1, 2, 3 steps fix 16, 2, 4, 2
colourings, and (16 + 2 + 4 + 2) / 4 = 6."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG

n = 4
cols = [tuple((x >> i) & 1 for i in range(n)) for x in range(2 ** n)]
rot = lambda c, r: tuple(c[(i - r) % n] for i in range(n))
classes, seen = [], set()
for c in cols:
    if c in seen:
        continue
    orb = []
    for r in range(n):
        d = rot(c, r)
        if d not in orb:
            orb.append(d)
    seen.update(orb); classes.append(orb)
s = SVG(480, 290)


def necklace(x, y, c, r=11):
    s.circle(x, y, r, stroke="#999999")
    for i, b in enumerate(c):
        a = math.pi / 2 - 2 * math.pi * i / n
        s.circle(x + r * math.cos(a), y - r * math.sin(a), 4.5, stroke="black", fill="black" if b else "white")


y = 30
for k, orb in enumerate(classes):
    yy = 26 + k * 40
    s.text(20, yy + 4, f"{k + 1}", size=12, color="gray")
    for j, c in enumerate(orb):
        necklace(60 + j * 42, yy, c)
fixed = [sum(1 for c in cols if rot(c, r) == c) for r in range(n)]
X0 = 260
s.text(X0, 32, "rotation", size=12, color="gray", anchor="start")
s.text(X0 + 150, 32, "colourings it fixes", size=12, color="gray", anchor="middle")
for r in range(n):
    yy = 60 + r * 30
    s.text(X0, yy, f"by {r} step{'s' if r != 1 else ''}", size=13, anchor="start")
    s.text(X0 + 150, yy, fixed[r], size=13)
s.line(X0, 165, X0 + 200, 165, color="black", arrow=False)
s.text(X0, 188, f"average: ({' + '.join(map(str, fixed))}) / {n} = {sum(fixed) // n}", size=13, anchor="start", color="blue")
s.text(14, 268, f"left: the {2 ** n} colourings sorted into the {len(classes)} classes that rotation makes equal; right: Burnside's lemma", size=11, color="gray", anchor="start")
s.text(14, 284, "counts them without listing them: each rotation fixes exactly the colourings constant on its cycles", size=11, color="gray", anchor="start")
s.save("img/necklaces.svg")
print(len(classes), fixed)

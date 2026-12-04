"""256 points in the unit square three ways: uniform random, the Halton sequence (bases 2 and 3)
and Roberts' R2 sequence."""
import random, sys
sys.path.insert(0, "../tools")
from svg import SVG

random.seed(2)


def radical_inverse(i, b):
    x, f = 0.0, 1.0 / b
    while i:
        x += (i % b) * f; i //= b; f /= b
    return x


PL = 1.324717957244746
N = 256
sets = [("random", [(random.random(), random.random()) for _ in range(N)]),
        ("Halton (2, 3)", [(radical_inverse(i, 2), radical_inverse(i, 3)) for i in range(1, N + 1)]),
        ("R2", [((0.5 + i / PL) % 1, (0.5 + i / PL ** 2) % 1) for i in range(N)])]
S, G = 140, 16
s = SVG(480, 200)
for k, (name, P) in enumerate(sets):
    x0 = 12 + k * (S + G)
    s.rect(x0, 24, S, S, stroke="#999999")
    for x, y in P:
        s.circle(x0 + x * S, 24 + (1 - y) * S, 1.8, stroke="black", fill="black")
    s.text(x0 + S / 2, 16, name, size=13)
s.text(14, 190, f"{N} points each: random points clump and leave gaps; the sequences fill the square evenly", size=11, color="gray", anchor="start")
s.save("img/points.svg")

"""points: 256 places in a square, at random and with numbers read backwards, in twos across and in threes up."""
import random, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

random.seed(2)


def backwards(i, b):
    place, step = 0.0, 1.0 / b
    while i: place += (i % b) * step; i //= b; step /= b
    return place


assert [backwards(i, 2) for i in range(1, 8)] == [1 / 2, 1 / 4, 3 / 4, 1 / 8, 5 / 8, 3 / 8, 7 / 8]
assert [round(9 * backwards(i, 3)) for i in range(1, 6)] == [3, 6, 1, 4, 7]
N, A = 256, 258
s = SVG(560, 304)
for x0, name, P in ((6, "at random", [(random.random(), random.random()) for _ in range(N)]), (296, "read backwards", [(backwards(i, 2), backwards(i, 3)) for i in range(1, N + 1)])):
    s.rect(x0, 6, A, A, stroke="#999999")
    for x, y in P: s.circle(x0 + x * A, 6 + (1 - y) * A, 2.6, stroke="blue", fill="blue")
    s.text(x0 + A / 2, 292, Plain(name), size=19)
s.save("img/points.svg")

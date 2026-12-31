"""compare: as many trees at random as with the rule that no two may be too close."""
import math, random, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

random.seed(5)
A, r = 258, 21


def wood():
    P = [(random.uniform(0, A), random.uniform(0, A))]; left = [0]
    while left:
        x, y = P[random.choice(left)]; k = P.index((x, y))
        for _ in range(30):
            d, t = random.uniform(r, 2 * r), random.uniform(0, 2 * math.pi); q = (x + d * math.cos(t), y + d * math.sin(t))
            if 0 <= q[0] <= A and 0 <= q[1] <= A and all(math.dist(q, p) >= r for p in P): P.append(q); left.append(len(P) - 1); break
        else: left.remove(k)
    return P


W = wood()
S = [(random.uniform(0, A), random.uniform(0, A)) for _ in W]
near = lambda P: min(math.dist(p, q) for i, p in enumerate(P) for q in P[:i])
assert near(W) >= r and near(S) < 4 and [round(math.dist(p, (5, 5)), 1) for p in ((8, 6), (7, 8), (4, 9), (2, 4))] == [3.2, 3.6, 4.1, 3.2]
s = SVG(560, 304)
for x0, P, name in ((6, S, "at random"), (296, W, "never too close")):
    s.rect(x0, 6, A, A, stroke="#999999")
    for x, y in P: s.circle(x0 + x, 6 + y, 4, stroke="blue", fill="blue")
    s.text(x0 + A / 2, 292, Plain(name), size=19)
s.save("img/compare.svg")

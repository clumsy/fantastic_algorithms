"""run: a map with three lighthouses and three hundred toy ships, at the start, after one measurement and after eight."""
import math, random, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

random.seed(3)
A, N, OFF = 170, 300, 9
HOUSES = [(20, 24), (150, 30), (84, 150)]
ship = lambda t: (52 + 7.5 * t, 104 - 5 * t)
toys = [(random.uniform(0, A), random.uniform(0, A)) for _ in range(N)]
maps = [(toys, ship(0), "at the start")]
for t in range(1, 9):
    x, y = ship(t)
    far = [math.hypot(x - a, y - b) + random.gauss(0, OFF) for a, b in HOUSES]
    toys = [(a + 7.5 + random.gauss(0, 4), b - 5 + random.gauss(0, 4)) for a, b in toys]
    fit = [math.exp(-sum(((math.hypot(a - p, b - q) - d) / OFF) ** 2 for (p, q), d in zip(HOUSES, far)) / 2) for a, b in toys]
    total, u, c, i, new = sum(fit), random.random() / N, fit[0], 0, []
    for k in range(N):
        while (u + k / N) * total > c and i < N - 1: i += 1; c += fit[i]
        new.append(toys[i])
    toys = new
    if t in (1, 8): maps.append((toys, ship(t), "after one" if t == 1 else "after eight"))
mean = [sum(p[k] for p in toys) / N for k in (0, 1)]
assert math.hypot(mean[0] - ship(8)[0], mean[1] - ship(8)[1]) < 10
s = SVG(556, 210)
for k, (pts, (x, y), title) in enumerate(maps):
    x0 = 6 + k * 187
    s.rect(x0, 6, A, A, stroke="#999999")
    for a, b in pts:
        if 2 < a < A - 2 and 2 < b < A - 2: s.circle(x0 + a, 6 + b, 1.6, stroke="none", fill="#8899dd")
    for a, b in HOUSES: s.rect(x0 + a - 6, b, 12, 12, stroke="darkorange", fill="#ffe2d9", sw=2)
    s.circle(x0 + x, 6 + y, 6, stroke="black", fill="black")
    s.text(x0 + A / 2, 200, Plain(title), size=18, color="gray")
s.save("img/run.svg")

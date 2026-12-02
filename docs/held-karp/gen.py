"""The optimal tour of ten random cities, found by Held-Karp."""
import math, random, sys
sys.path.insert(0, "../tools")
from svg import SVG
rnd = random.Random(4)
P = [(rnd.uniform(0.05, 0.95), rnd.uniform(0.05, 0.95)) for _ in range(10)]
n = len(P); D = [[math.dist(a, b) for b in P] for a in P]
best = {(1, 0): (0, -1)}
for S in range(1, 1 << n, 2):
    for v in range(n):
        if (S, v) not in best: continue
        c, _ = best[(S, v)]
        for w in range(1, n):
            if S >> w & 1: continue
            T = S | 1 << w
            if (T, w) not in best or c + D[v][w] < best[(T, w)][0]: best[(T, w)] = (c + D[v][w], v)
FULL = (1 << n) - 1
L, last = min((best[(FULL, v)][0] + D[v][0], v) for v in range(1, n))
tour, S, v = [0], FULL, last
while v > 0:
    tour.append(v); u = best[(S, v)][1]; S ^= 1 << v; v = u
tour.append(0)
W = 320
s = SVG(W + 40, W + 50)
X = lambda p: 20 + W * p[0]; Y = lambda p: 20 + W * (1 - p[1])
for a, b in zip(tour, tour[1:]): s.line(X(P[a]), Y(P[a]), X(P[b]), Y(P[b]), color="blue", arrow=False, sw=1.5)
for i, p in enumerate(P):
    s.circle(X(p), Y(p), 4, stroke="red" if i == 0 else "black", fill="red" if i == 0 else "black")
s.text(20 + W / 2, W + 44, f"shortest tour of 10 cities, length {L:.3f}, out of 9!/2 = 181,440 tours", size=12, color="gray")
s.save("img/tour.svg")
print("length", L, "tour", tour)

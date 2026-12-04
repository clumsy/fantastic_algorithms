"""40 random range queries as points (l, r), visited in the given order (left) and in Mo's
order (right): sorted by the block of l, and by r within a block, alternating up and down.
The path length is how far the window [L, R] moves in total."""
import math, random, sys
sys.path.insert(0, "../tools")
from svg import SVG

random.seed(5)
n, q = 100, 40
Q = []
for _ in range(q):
    l = random.randrange(n); Q.append((l, random.randrange(l, n)))
B = round(n / math.sqrt(q))
mo = sorted(range(q), key=lambda i: (Q[i][0] // B, Q[i][1] if (Q[i][0] // B) % 2 == 0 else -Q[i][1]))
cost = lambda order: sum(abs(Q[a][0] - Q[b][0]) + abs(Q[a][1] - Q[b][1]) for a, b in zip(order, order[1:]))
s = SVG(480, 270)
S = 200
for k, (order, name) in enumerate(((list(range(q)), "given order"), (mo, "Mo's order"))):
    x0, y0 = 20 + k * 240, 20
    X = lambda l: x0 + l / n * S
    Y = lambda r: y0 + (1 - r / n) * S
    s.rect(x0, y0, S, S, stroke="#999999")
    if k:
        for b in range(1, math.ceil(n / B)):
            s.line(X(b * B), y0, X(b * B), y0 + S, color="#cccccc", arrow=False, dash=True)
    s.path("M" + " L".join(f"{X(Q[i][0]):.1f},{Y(Q[i][1]):.1f}" for i in order), color="red" if not k else "blue", arrow=False, sw=1.2)
    for l, r in Q:
        s.circle(X(l), Y(r), 2.5, stroke="black", fill="black")
    s.text(x0 + S / 2, y0 + S + 18, f"{name}: the window moves {cost(order)}", size=12)
s.text(14, 262, f"each dot is a query [l, r] (l across, r up); dashed: blocks of l, {B} wide", size=11, color="gray", anchor="start")
s.save("img/order.svg")
print(cost(list(range(q))), cost(mo))

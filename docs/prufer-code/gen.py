"""Encoding an 8-vertex labelled tree as its Prufer code: each step removes the smallest leaf
(numbered by the step, red) and writes down its neighbour; the sequence of neighbours is the
code. The last two vertices are left joined."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

E = [(5, 1), (0, 1), (7, 6), (1, 6), (6, 3), (3, 2), (3, 4)]
n = 8
P0 = {5: (40, 60), 0: (40, 160), 1: (120, 110), 6: (210, 110), 7: (210, 30), 3: (300, 110), 2: (380, 60), 4: (380, 160)}
P = {v: (x, y + 14) for v, (x, y) in P0.items()}
adj = {v: set() for v in range(n)}
for a, b in E:
    adj[a].add(b); adj[b].add(a)
order, seq = {}, []
for step in range(n - 2):
    leaf = min(v for v in adj if len(adj[v]) == 1)
    (nb,) = adj[leaf]
    seq.append(nb); order[leaf] = step + 1
    adj[nb].discard(leaf); del adj[leaf]
s = SVG(480, 240)
OFF = 14
for a, b in E:
    s.line(*P[a], *P[b], color="black", arrow=False, sw=1.5)
for v, (x, y) in P.items():
    gone = v in order
    s.circle(x, y, 14, stroke="red" if gone else "blue", fill="white", sw=2 if gone else 2.5)
    s.text(x, y + 5, v, size=13)
    if gone:
        s.text(x, y - 19, f"#{order[v]}", size=10, color="red")
s.text(14, 210, f"removed in the order {', '.join(str(v) for v, _ in sorted(order.items(), key=lambda t: t[1]))}, each time the smallest leaf; the two blue vertices stay", size=11, color="gray", anchor="start")
s.text(14, 228, f"their neighbours, in that order, are the Prufer code ({', '.join(map(str, seq))}): {n - 2} numbers for {n} vertices", size=11, color="gray", anchor="start")
s.save("img/steps.svg")
print(seq, order)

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

# joyal: a function f on 8 vertices, drawn as arrows v -> f(v), becomes a tree with a start and an end vertex. The
# vertices on cycles, sorted (1, 3, 4, 6), map to f(1), f(3), f(4), f(6) = 4, 3, 6, 1, which is laid out as a path
# from start 4 to end 1; every other vertex keeps its arrow as a tree edge. So n^n functions = n^2 * (trees).
f = {0: 1, 1: 4, 2: 3, 3: 3, 4: 6, 5: 4, 6: 1, 7: 5}
def on_cycle(v):
    x = v
    for _ in range(n): x = f[x]
    seen = x; cyc = set()
    while True:
        cyc.add(x); x = f[x]
        if x == seen: break
    return v in cyc
M = sorted(v for v in f if on_cycle(v))
spine = [f[m] for m in M]
tree = [(spine[i], spine[i + 1]) for i in range(len(spine) - 1)] + [(v, f[v]) for v in f if v not in M]
assert M == [1, 3, 4, 6] and spine == [4, 3, 6, 1] and len(tree) == n - 1
par = {v: v for v in range(n)}
def root(v):
    while par[v] != v: v = par[v]
    return v
for a, b in tree: par[root(a)] = root(b)
assert len({root(v) for v in range(n)}) == 1
j = SVG(640, 280)
L = {1: (80, 70), 4: (180, 70), 6: (130, 150), 3: (240, 170), 0: (30, 140), 5: (240, 40), 7: (300, 90), 2: (300, 230)}
import math
for v, w in f.items():
    (x1, y1), (x2, y2) = L[v], L[w]
    if v == w:
        j.path(f"M{x1 - 8},{y1 + 12} C{x1 - 30},{y1 + 50} {x1 + 30},{y1 + 50} {x1 + 8},{y1 + 13}", color="red" if v in M else "black", sw=1.5)
        continue
    d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
    j.line(x1 + ux * 15, y1 + uy * 15, x2 - ux * 15, y2 - uy * 15, color="red" if v in M else "black", sw=1.5)
for v, (x, y) in L.items():
    j.circle(x, y, 14, stroke="red" if v in M else "black", fill="white", sw=2 if v in M else 1.5)
    j.text(x, y + 5, v, size=14)
j.text(170, 268, "f as arrows v → f(v); cycles in red", size=12, color="gray")
SX = {4: 380, 3: 450, 6: 520, 1: 590}
T = {v: (x, 80) for v, x in SX.items()}
T.update({5: (380, 150), 7: (380, 220), 2: (450, 150), 0: (590, 150)})
for a, b in tree:
    on = a in SX and b in SX
    j.line(*T[a], *T[b], color="red" if on else "black", arrow=False, sw=2.5 if on else 1.5)
for v, (x, y) in T.items():
    j.circle(x, y, 14, stroke="red" if v in SX else "black", fill="white", sw=2 if v in SX else 1.5)
    j.text(x, y + 5, v, size=14)
j.text(380, 50, "start", size=12, color="blue"); j.text(590, 50, "end", size=12, color="blue")
j.text(485, 268, "a tree with a start and an end", size=12, color="gray")
j.text(485, 24, "sorted cycle vertices 1, 3, 4, 6 ↦ path 4, 3, 6, 1", size=12, color="red")
j.save("img/joyal.svg")
print("joyal", spine, tree)

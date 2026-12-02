"""The Petersen graph, whose shortest cycle has length 5, with one such cycle from a BFS."""
import math
from collections import deque
E = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 5), (1, 6), (2, 7), (3, 8), (4, 9), (5, 7), (7, 9), (9, 6), (6, 8), (8, 5)]
n = 10
adj = {v: [] for v in range(n)}
for u, v in E: adj[u].append(v); adj[v].append(u)
s = 0
dist, par = {s: 0}, {s: None}
q = deque([s]); cyc = None
while q and cyc is None:
    u = q.popleft()
    for v in adj[u]:
        if v == par[u]: continue
        if v not in dist: dist[v] = dist[u] + 1; par[v] = u; q.append(v)
        else:
            a, b = [u], [v]
            while par[a[-1]] is not None: a.append(par[a[-1]])
            while par[b[-1]] is not None: b.append(par[b[-1]])
            cyc = (u, v, a, b); break
u, v, a, b = cyc
on = set(zip(a, a[1:])) | set(zip(b, b[1:])) | {(u, v)}
on |= {(y, x) for x, y in on}
POS = {}
for i in range(5):
    t = math.pi / 2 + 2 * math.pi * i / 5
    POS[i] = (2 * math.cos(t), 2 * math.sin(t)); POS[i + 5] = (1 * math.cos(t), 1 * math.sin(t))
with open("dot/petersen.dot", "w") as f:
    f.write('graph p {\n  layout=neato;\n  node [fontname="Times", shape=circle, width=0.4, fixedsize=true];\n')
    for x in range(n):
        f.write(f'  {x} [pos="{POS[x][0]:.2f},{POS[x][1]:.2f}!"{", color=red, fontcolor=red, penwidth=2" if x == s else ""}, xlabel=<<font point-size="9" color="gray">{dist.get(x, "")}</font>>];\n')
    for x, y in E:
        if (x, y) == (u, v) or (y, x) == (u, v): f.write(f'  {x} -- {y} [color=red, penwidth=2.5, style=dashed];\n')
        elif (x, y) in on: f.write(f'  {x} -- {y} [color=red, penwidth=2.5];\n')
        else: f.write(f'  {x} -- {y} [color=gray];\n')
    f.write("}\n")
print("closing edge", (u, v), "dists", dist)

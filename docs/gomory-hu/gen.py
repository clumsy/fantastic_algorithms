"""Gusfield's Gomory-Hu construction on the example graph; draws the graph and the tree."""
from collections import deque

N = 6
E = [(0, 1, 3), (0, 2, 2), (1, 2, 5), (1, 3, 2), (1, 4, 8), (2, 4, 8), (3, 4, 8), (3, 5, 7), (4, 5, 4)]
Q = (2, 3)                                        # the pair highlighted in both figures


def max_flow(s, t):
    cap = [[0] * N for _ in range(N)]
    for u, v, c in E: cap[u][v] += c; cap[v][u] += c
    flow = 0
    while True:
        prev = [-1] * N; prev[s] = s; q = deque([s])
        while q:
            u = q.popleft()
            for v in range(N):
                if cap[u][v] > 0 and prev[v] < 0: prev[v] = u; q.append(v)
        if prev[t] < 0:
            return flow, {v for v in range(N) if prev[v] >= 0}
        f, v = float("inf"), t
        while v != s: f = min(f, cap[prev[v]][v]); v = prev[v]
        v = t
        while v != s: cap[prev[v]][v] -= f; cap[v][prev[v]] += f; v = prev[v]
        flow += f


parent, weight, steps = [0] * N, [0] * N, []
for s in range(1, N):
    t = parent[s]
    weight[s], side = max_flow(s, t)
    steps.append((s, t, weight[s], sorted(side)))
    for v in range(N):
        if v != s and v in side and parent[v] == t: parent[v] = s
    if t != 0 and parent[t] in side:              # s takes t's place in the tree
        parent[s], parent[t] = parent[t], s
        weight[s], weight[t] = weight[t], weight[s]

# tree path between the query pair
adj = {v: [] for v in range(N)}
for s in range(1, N): adj[s].append(parent[s]); adj[parent[s]].append(s)
prev = {Q[0]: None}; q = deque([Q[0]])
while q:
    u = q.popleft()
    for v in adj[u]:
        if v not in prev: prev[v] = u; q.append(v)
path, v = set(), Q[1]
while prev[v] is not None: path.add(frozenset((v, prev[v]))); v = prev[v]
wt = {frozenset((s, parent[s])): weight[s] for s in range(1, N)}
best = min(wt[e] for e in path)
cut = max_flow(*Q)[1]

with open("dot/graph.dot", "w") as f:
    f.write('graph g {\n  layout=neato; overlap=false; sep="+12";\n  node [fontname="Times", shape=circle, width=0.4, fixedsize=true];\n  edge [fontname="Times", fontsize=12];\n')
    POS = {0: (0, 1), 1: (1.4, 1.6), 2: (1.4, 0.2), 3: (2.9, 1.6), 4: (2.9, 0.2), 5: (4.3, 0.9)}
    for v in range(N):
        hl = ", color=red, fontcolor=red, penwidth=2" if v in Q else ""
        f.write(f'  {v} [pos="{POS[v][0]},{POS[v][1]}!", style=filled, fillcolor="{"#dde8ff" if v in cut else "white"}"{hl}];\n')
    for u, v, c in E:
        crossing = (u in cut) != (v in cut)
        f.write(f'  {u} -- {v} [label="{c}"' + (", color=blue, fontcolor=blue, style=dashed" if crossing else "") + "];\n")
    f.write("}\n")
with open("dot/tree.dot", "w") as f:
    f.write('graph t {\n  node [fontname="Times", shape=circle, width=0.4, fixedsize=true];\n  edge [fontname="Times", fontsize=12];\n')
    for v in range(N):
        f.write(f"  {v}" + (" [color=red, fontcolor=red, penwidth=2]" if v in Q else "") + ";\n")
    for s in range(1, N):
        e = frozenset((s, parent[s]))
        attrs = f'label="{weight[s]}"'
        if e in path: attrs += ", color=red, fontcolor=red, penwidth=2"
        f.write(f"  {parent[s]} -- {s} [{attrs}];\n")
    f.write("}\n")
print("steps", steps, "parent", parent, "weight", weight, "query", Q, "min", best, "cut side", sorted(cut))

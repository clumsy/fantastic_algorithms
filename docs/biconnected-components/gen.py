"""A graph split into biconnected components; bridges in red, cut vertices in bold."""
EDGES = [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4), (4, 5), (5, 3), (5, 6), (4, 7), (7, 8), (8, 4), (1, 9)]
N = 10
adj = {v: [] for v in range(N)}
for i, (u, v) in enumerate(EDGES): adj[u].append((v, i)); adj[v].append((u, i))
disc, low, comps, stack, cut, bridges, t = [-1] * N, [0] * N, [], [], set(), [], [0]


def dfs(v, pe):
    disc[v] = low[v] = t[0]; t[0] += 1
    kids = 0
    for w, i in adj[v]:
        if i == pe: continue
        if disc[w] < 0:
            stack.append(i); kids += 1; dfs(w, i)
            low[v] = min(low[v], low[w])
            if low[w] >= disc[v]:
                if pe != -1 or kids > 1: cut.add(v)
                c = []
                while True:
                    e = stack.pop(); c.append(e)
                    if e == i: break
                comps.append(c)
                if low[w] > disc[v]: bridges.append(i)
        elif disc[w] < disc[v]:
            stack.append(i); low[v] = min(low[v], disc[w])
    if pe == -1 and kids > 1: cut.add(v)


dfs(0, -1)
COL = ["blue", "darkgreen", "darkorange", "purple", "red", "red", "red"]
cid = {}
k = 0
for c in comps:
    if len(c) == 1: continue
    for e in c: cid[e] = COL[k]
    k += 1
with open("dot/graph.dot", "w") as f:
    f.write('graph g {\n  layout=neato; overlap=false; sep="+10";\n  node [fontname="Times", shape=circle, width=0.4, fixedsize=true];\n')
    POS = {0: (0, 1), 1: (1, 1.7), 2: (1, 0.3), 3: (2.2, 0.3), 4: (3.4, 0.3), 5: (2.8, -0.7), 6: (2.0, -1.4), 7: (4.6, 0.9), 8: (4.6, -0.3), 9: (2.0, 2.3)}
    for v in range(N):
        bold = ", penwidth=2.5, style=filled, fillcolor=\"#eeeeee\"" if v in cut else ""
        f.write(f'  {v} [pos="{POS[v][0]},{POS[v][1]}!"{bold}];\n')
    for i, (u, v) in enumerate(EDGES):
        if i in bridges: f.write(f'  {u} -- {v} [color=red, penwidth=2, style=dashed];\n')
        else: f.write(f'  {u} -- {v} [color={cid[i]}, penwidth=2];\n')
    f.write("}\n")
print("cut", sorted(cut), "bridges", [EDGES[i] for i in bridges], "comps", [[EDGES[e] for e in c] for c in comps])

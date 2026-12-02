"""An Eulerian circuit found by Hierholzer: the first loop, and the edges numbered in tour order."""
EDGES = [(0, 1), (1, 2), (2, 0), (1, 3), (3, 4), (4, 1), (2, 4), (4, 5), (5, 2)]
N = 6
adj = {v: [] for v in range(N)}
for i, (u, v) in enumerate(EDGES): adj[u].append((v, i)); adj[v].append((u, i))
used, ptr, stack, path, first = [False] * len(EDGES), [0] * N, [0], [], []
while stack:
    v = stack[-1]
    while ptr[v] < len(adj[v]) and used[adj[v][ptr[v]][1]]: ptr[v] += 1
    if ptr[v] == len(adj[v]):
        path.append(stack.pop()); continue
    w, i = adj[v][ptr[v]]; ptr[v] += 1; used[i] = True; stack.append(w)
    if not path: first.append(i)                 # edges of the first walk, before the first dead end
path.reverse()
order = {}
for k in range(len(path) - 1):
    u, v = path[k], path[k + 1]
    for i, (a, b) in enumerate(EDGES):
        if i not in order and {a, b} == {u, v}: order[i] = k + 1; break
POS = {0: (0, 0), 1: (1.2, 1.2), 2: (1.2, -1.2), 3: (2.6, 2.0), 4: (2.6, 0), 5: (2.6, -2.0)}
with open("dot/tour.dot", "w") as f:
    f.write('graph g {\n  layout=neato;\n  node [fontname="Times", shape=circle, width=0.4, fixedsize=true];\n  edge [fontname="Times", fontsize=12];\n')
    for v in range(N): f.write(f'  {v} [pos="{POS[v][0]},{POS[v][1]}!"];\n')
    for i, (u, v) in enumerate(EDGES):
        col = "blue" if i in first else "red"
        f.write(f'  {u} -- {v} [label="{order[i]}", color={col}, fontcolor={col}, penwidth=2];\n')
    f.write("}\n")
print("tour", path, "first walk", [EDGES[i] for i in first])

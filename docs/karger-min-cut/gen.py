"""Writes the contraction figures as Graphviz files (rendered by build.sh)."""
EDGES = [(0, 1), (0, 2), (1, 2), (1, 3), (3, 4), (3, 5), (4, 5), (2, 4), (0, 1)]  # (0,1) twice: a multigraph
N = 6
# contraction order chosen for the figures: a successful run
ORDER = [(3, 5), (0, 2), (4, 5), (0, 1)]
# fixed positions (inches) so every step uses the same layout; groups sit at their centroid
POS = {0: (0, 0), 1: (0, 1.6), 2: (1.3, 0.8), 3: (3.1, 1.6), 4: (3.1, 0), 5: (4.4, 0.8)}


def stage(merged):
    """merged: list of edges contracted so far. Returns groups and the multigraph between them."""
    parent = list(range(N))

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    for u, v in merged:
        a, b = find(u), find(v)
        if a != b:
            parent[b] = a
    groups = {}
    for v in range(N):
        groups.setdefault(find(v), []).append(v)
    edges = [(find(u), find(v)) for u, v in EDGES if find(u) != find(v)]
    return groups, edges, find


def write(fname, merged, next_edge=None, final=False):
    groups, edges, find = stage(merged)
    label = lambda g: ",".join(map(str, sorted(groups[g])))
    with open(fname, "w") as f:
        f.write('graph g {\n  layout=neato;\n')
        f.write('  node [shape=ellipse, fontname="Times", style=filled, fillcolor=white];\n  edge [fontname="Times"];\n')
        for g in groups:
            big = len(groups[g]) > 1
            x = sum(POS[v][0] for v in groups[g]) / len(groups[g])
            y = sum(POS[v][1] for v in groups[g]) / len(groups[g])
            f.write(f'  g{g} [label="{label(g)}", pos="{x:.2f},{y:.2f}!"{", penwidth=2" if big else ""}];\n')
        nxt = (find(next_edge[0]), find(next_edge[1])) if next_edge else None
        used = False
        for a, b in edges:
            hl = nxt is not None and not used and {a, b} == set(nxt)
            if hl:
                used = True
            attrs = ' [color=red, penwidth=2.5]' if hl else ' [color=blue, penwidth=2]' if final else ''
            f.write(f"  g{a} -- g{b}{attrs};\n")
        f.write("}\n")
    return len(edges)


write("dot/step0.dot", [], ORDER[0])
write("dot/step1.dot", ORDER[:1], ORDER[1])
write("dot/step2.dot", ORDER[:2], ORDER[2])
write("dot/step3.dot", ORDER[:3], ORDER[3])
cut = write("dot/step4.dot", ORDER, final=True)
print("final cut", cut)

"""A small weighted digraph; the cycle with the smallest average weight is highlighted."""
EDGES = [(0, 1, 2), (1, 2, 3), (2, 0, 1), (1, 3, 1), (3, 4, -1), (4, 1, 4), (2, 4, 5), (4, 2, 0), (3, 0, 6)]
N = 5
best, cyc = None, None


def go(s, v, w, path):
    global best, cyc
    for a, b, c in EDGES:
        if a != v: continue
        if b == s:
            m = (w + c) / len(path)
            if best is None or m < best: best, cyc = m, path[:]
        elif b > s and b not in path: go(s, b, w + c, path + [b])


for s in range(N): go(s, s, 0, [s])
on = {(cyc[i], cyc[(i + 1) % len(cyc)]) for i in range(len(cyc))}
with open("dot/graph.dot", "w") as f:
    f.write('digraph g {\n  rankdir=LR;\n  node [fontname="Times", shape=circle, width=0.4, fixedsize=true];\n  edge [fontname="Times", fontsize=12, arrowsize=0.7];\n')
    for a, b, c in EDGES:
        hl = ", color=red, fontcolor=red, penwidth=2" if (a, b) in on else ""
        f.write(f'  {a} -> {b} [label="{c}"{hl}];\n')
    f.write("}\n")
print("best mean", best, "cycle", cyc)

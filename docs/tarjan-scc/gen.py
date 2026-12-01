"""Runs Tarjan's algorithm on the example graph and writes the two Graphviz figures."""
E = "ab bc ca cd de ef fd eg gh hg fh".split()
V = sorted({c for e in E for c in e})
adj = {v: [e[1] for e in E if e[0] == v] for v in V}

index, low, stack, comps, tree = {}, {}, [], [], set()


def dfs(v):
    index[v] = low[v] = len(index)
    stack.append(v)
    for w in adj[v]:
        if w not in index:
            tree.add(v + w); dfs(w); low[v] = min(low[v], low[w])
        elif w in stack:
            low[v] = min(low[v], index[w])
    if low[v] == index[v]:
        c = []
        while True:
            w = stack.pop(); c.append(w)
            if w == v: break
        comps.append(c)


for v in V:
    if v not in index: dfs(v)
COL = ["red", "blue", "darkgreen"]
cid = {v: i for i, c in enumerate(comps) for v in c}
with open("dot/graph.dot", "w") as f:
    f.write('digraph g {\n  rankdir=LR; node [fontname="Times", shape=circle, width=0.6, fixedsize=true];\n  edge [arrowsize=0.7];\n  newrank=true;\n')
    for i, c in reversed(list(enumerate(comps))):
        f.write(f'  subgraph cluster_{i} {{ style=dashed; color={COL[i]}; label=""; ' + " ".join(c) + "; }\n")
    for v in V:
        f.write(f'  {v} [color={COL[cid[v]]}, fontcolor={COL[cid[v]]}, label=<{v}<br/><font point-size="10" color="gray">{index[v]}/{low[v]}</font>>];\n')
    for e in E:
        f.write(f"  {e[0]} -> {e[1]}" + ("" if e in tree else " [style=dashed]") + ";\n")
    f.write("}\n")
with open("dot/condensation.dot", "w") as f:
    f.write('digraph c {\n  rankdir=LR; node [fontname="Times", shape=box, style=rounded, height=0.4];\n  edge [arrowsize=0.7];\n')
    for i, c in enumerate(comps):
        f.write(f'  c{i} [label="{{{", ".join(sorted(c))}}}", color={COL[i]}, fontcolor={COL[i]}, xlabel=<<font point-size="10" color="gray">found {i + 1}{"st" if i == 0 else "nd" if i == 1 else "rd"}</font>>];\n')
    edges = {(cid[e[0]], cid[e[1]]) for e in E if cid[e[0]] != cid[e[1]]}
    for a, b in sorted(edges):
        f.write(f"  c{a} -> c{b};\n")
    f.write("}\n")
print("index", index, "low", low, "comps", comps)

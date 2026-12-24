"""Implication graph of (a or b)(not a or c)(not b or not c)(not c or d)(b or not d) with its components."""
CL = [("a", "b"), ("-a", "c"), ("-b", "-c"), ("-c", "d"), ("b", "-d")]
neg = lambda x: x[1:] if x.startswith("-") else "-" + x
lab = lambda x: ("¬" + x[1:]) if x.startswith("-") else x
nodes = sorted({y for c in CL for x in c for y in (x, neg(x))}, key=lambda s: (s.lstrip("-"), s.startswith("-")))
edges = []
for a, b in CL: edges += [(neg(a), b), (neg(b), a)]
adj = {v: [] for v in nodes}
for u, v in edges: adj[u].append(v)
idx, low, on, st, comp, c = {}, {}, set(), [], {}, [0]
def dfs(v):
    idx[v] = low[v] = len(idx); st.append(v); on.add(v)
    for w in adj[v]:
        if w not in idx: dfs(w); low[v] = min(low[v], low[w])
        elif w in on: low[v] = min(low[v], idx[w])
    if low[v] == idx[v]:
        while True:
            w = st.pop(); on.discard(w); comp[w] = c[0]
            if w == v: break
        c[0] += 1
for v in nodes:
    if v not in idx: dfs(v)
val = {x: comp[x] < comp[neg(x)] for x in nodes if not x.startswith("-")}
sizes = {}
for v, k in comp.items(): sizes.setdefault(k, []).append(v)
COL = ["blue", "darkgreen", "darkorange", "purple", "teal", "brown", "magenta", "navy"]
with open("dot/implications.dot", "w") as f:
    f.write('digraph g {\n  rankdir=LR; nodesep=0.3;\n  node [fontname="Times", shape=circle, width=0.45, fixedsize=true];\n  edge [arrowsize=0.6];\n')
    for v in nodes:
        true = val[v] if not v.startswith("-") else not val[v[1:]]
        col = COL[comp[v] % len(COL)] if len(sizes[comp[v]]) > 1 else "black"
        f.write(f'  "{v}" [label="${lab(v)}$", color={col}, fontcolor={col}, penwidth={2.5 if true else 1}, style="{"filled" if true else ""}", fillcolor="#eeeeee"];\n')
    for u, v in edges:
        f.write(f'  "{u}" -> "{v}";\n')
    f.write("}\n")
print("components", sizes, "assignment", val)

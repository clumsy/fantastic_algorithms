"""Two figures. bfs: an undirected graph laid out by BFS layer from s, tree edges solid, the rest dashed, with
distances. dfs: a directed graph after a depth-first search from a then e, each vertex labelled discovery/finish
time and each edge drawn by its type (tree, back, forward, cross)."""
from collections import deque

# breadth-first search
names = "s a b c d e f g h".split()
E = [("s", "a"), ("s", "b"), ("a", "c"), ("b", "c"), ("b", "d"), ("c", "e"), ("d", "e"), ("d", "f"), ("e", "g"), ("f", "g"), ("g", "h"), ("a", "b")]
adj = {v: [] for v in names}
for u, v in E: adj[u].append(v); adj[v].append(u)
dist, par, q = {"s": 0}, {"s": None}, deque(["s"])
while q:
    u = q.popleft()
    for v in adj[u]:
        if v not in dist: dist[v] = dist[u] + 1; par[v] = u; q.append(v)
layers = {}
for v in names: layers.setdefault(dist[v], []).append(v)
with open("dot/bfs.dot", "w") as f:
    f.write('graph g {\n  rankdir=LR; nodesep=0.35; ranksep=0.75;\n  node [fontname="Times", shape=circle, width=0.45, fixedsize=true];\n')
    for k, vs in layers.items():
        f.write(f'  {{ rank=same; {" ".join(vs)}; }}\n')
    for v in names:
        f.write(f'  {v} [xlabel=<<font point-size="10" color="gray">{dist[v]}</font>>{", color=red, fontcolor=red, penwidth=2" if v == "s" else ""}];\n')
    for u, v in E:
        tree = par.get(v) == u or par.get(u) == v
        f.write(f'  {u} -- {v}{"" if tree else " [style=dashed, color=gray]"};\n')
    f.write("}\n")
print("bfs layers", layers)

# depth-first search, directed, recursive in adjacency order
dadj = {"a": ["b", "d"], "b": ["c", "d"], "c": ["a"], "d": ["c"], "e": ["d", "f"], "f": ["e"]}
disc, fin, typ, t = {}, {}, {}, [0]
def visit(u):
    disc[u] = t[0]; t[0] += 1
    for v in dadj[u]:
        if v not in disc: typ[u, v] = "tree"; visit(v)
        else: typ[u, v] = "back" if v not in fin else "forward" if disc[v] > disc[u] else "cross"
    fin[u] = t[0]; t[0] += 1
root = {}
for s in dadj:
    if s not in disc:
        visit(s)
        for v in disc: root.setdefault(v, s)
assert sorted(set(typ.values())) == ["back", "cross", "forward", "tree"]
style = {"tree": "penwidth=1.5", "back": "color=red, fontcolor=red", "forward": "color=blue, fontcolor=blue", "cross": "color=gray, fontcolor=gray, style=dashed"}
with open("dot/dfs.dot", "w") as f:
    f.write('digraph g {\n  rankdir=TB; nodesep=0.5; ranksep=0.45;\n  node [fontname="Times", shape=circle, width=0.6, fixedsize=true];\n  edge [arrowsize=0.7, fontname="Times", fontsize=10];\n')
    for v in dadj:
        f.write(f'  {v} [label=<{v}<br/><font point-size="10" color="gray">{disc[v]}/{fin[v]}</font>>];\n')
    for (u, v), ty in typ.items():
        f.write(f'  {u} -> {v} [{style[ty]}{"" if ty == "tree" else ", label=" + chr(34) + ty + chr(34)}{", constraint=false" if ty == "back" or (ty == "cross" and root[u] == root[v]) else ""}];\n')
    f.write("}\n")
print("dfs", disc, fin, typ)

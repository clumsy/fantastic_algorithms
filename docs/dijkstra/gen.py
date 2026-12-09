"""A weighted undirected graph of 7 vertices after Dijkstra's algorithm from s: each vertex labelled with its
distance and, in gray, the order it was settled; the shortest-path tree in red. The direct edge s - c of weight 9
loses to the route s - a - b - c of weight 2 + 1 + 3 = 6."""
import heapq
names = "s a b c d e t".split()
E = [("s", "a", 2), ("s", "b", 5), ("s", "c", 9), ("a", "b", 1), ("a", "d", 7), ("b", "c", 3), ("b", "d", 2), ("c", "e", 2), ("d", "e", 2), ("d", "t", 5), ("e", "t", 6)]
adj = {v: [] for v in names}
for u, v, w in E: adj[u].append((v, w)); adj[v].append((u, w))
dist, par, order, h = {"s": 0}, {"s": None}, [], [(0, "s")]
while h:
    d, u = heapq.heappop(h)
    if u in order: continue
    order.append(u)
    for v, w in adj[u]:
        if d + w < dist.get(v, 1e9): dist[v] = d + w; par[v] = u; heapq.heappush(h, (d + w, v))
assert dist["c"] == 6 and par["c"] == "b" and dist["t"] == 10, (dist, par)
POS = {"s": (0, 1), "a": (1.3, 2), "b": (1.6, 0.6), "c": (2.6, -0.4), "d": (3.1, 1.6), "e": (4.0, 0.3), "t": (5.0, 1.4)}
with open("dot/dijkstra.dot", "w") as f:
    f.write('graph g {\n  layout=neato;\n  node [fontname="Times", shape=circle, width=0.5, fixedsize=true];\n  edge [fontname="Times", fontsize=11];\n')
    for v in names:
        x, y = POS[v]
        f.write(f'  {v} [pos="{x * 1.3:.2f},{y * 1.1:.2f}!", label=<{v}<br/><font point-size="10">{dist[v]}</font>>, xlabel=<<font point-size="9" color="gray">{order.index(v) + 1}</font>>{", color=red, fontcolor=red, penwidth=2" if v == "s" else ""}];\n')
    for u, v, w in E:
        tree = par.get(v) == u or par.get(u) == v
        f.write(f'  {u} -- {v} [label="{w}"{", color=red, fontcolor=red, penwidth=2" if tree else ", color=gray"}];\n')
    f.write("}\n")
print("order", order, "dist", dist)

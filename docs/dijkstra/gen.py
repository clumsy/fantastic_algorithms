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

# balls and strings: the same graph built from beads and strings cut to the edge weights, lifted by s. Each bead
# hangs at its distance below s; the taut strings (red) are the shortest-path tree, the others (gray) sag.
import sys
sys.path.insert(0, "../tools")
from svg import SVG
HX = {"s": 250, "a": 130, "b": 330, "c": 120, "d": 450, "e": 300, "t": 520}
Y = lambda v: 46 + dist[v] * 24
taut = [(u, v, w) for u, v, w in E if abs(dist[u] - dist[v]) == w]
assert sorted((min(u, v), max(u, v)) for u, v, w in taut) == sorted((min(v, par[v]), max(v, par[v])) for v in names if par[v])
g = SVG(600, 316)
g.line(40, Y("s"), 40, Y("t"), color="gray", arrow=False)
for k in range(0, 11, 2):
    g.line(36, 46 + k * 24, 44, 46 + k * 24, color="gray", arrow=False)
    g.text(30, 51 + k * 24, k, size=16, color="gray", anchor="end")
g.text(8, 306, "distance below s", size=16, color="gray", anchor="start")
g.line(HX["s"], Y("s") - 15, HX["s"], 8, color="black", sw=1.5)
g.text(HX["s"] + 8, 18, "hold s up", size=17, anchor="start")
for u, v, w in E:
    x1, y1, x2, y2 = HX[u], Y(u), HX[v], Y(v)
    if (u, v, w) in taut:
        g.line(x1, y1, x2, y2, color="red", arrow=False, sw=2)
        import math as _m
        L = _m.hypot(x2 - x1, y2 - y1); nx, ny = -(y2 - y1) / L, (x2 - x1) / L
        if ny > 0: nx, ny = -nx, -ny
        g.text((x1 + x2) / 2 + nx * 13, (y1 + y2) / 2 + ny * 13 + 6, w, size=17, color="red")
    else:
        sag = min((w - abs(dist[u] - dist[v])) * 7, 34)
        cx, cy = (x1 + x2) / 2, (y1 + y2) / 2 + sag
        g.path(f"M{x1},{y1} Q{cx},{cy} {x2},{y2}", color="gray", arrow=False, dash=True)
        g.text(cx, (y1 + y2) / 4 + cy / 2 + 17, w, size=17, color="gray")
for v in names:
    g.circle(HX[v], Y(v), 16, stroke="red" if v == "s" else "black", fill="white", sw=1.5)
    g.text(HX[v], Y(v) + 6, v, size=18, italic=True)
    g.text(HX[v] + (20 if v == "s" else 18), Y(v) - (9 if v == "s" else 11), dist[v], size=17, color="blue", anchor="start")
g.save("img/strings.svg")

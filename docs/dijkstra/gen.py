"""A net of seven knots and the shortest ways from s: the net as fuses, four minutes after s was lit (fire.svg), the tree of the
shortest ways (dijkstra.svg), and the same net hanging from s (strings.svg). The distances are computed below."""
import heapq, math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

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
assert dist == dict(s=0, a=2, b=3, c=6, d=5, e=7, t=10) and par["c"] == "b", (dist, par)

POS = {"s": (30, 128), "a": (142, 34), "b": (164, 156), "c": (262, 232), "d": (304, 62), "e": (374, 178), "t": (446, 88)}
SIDE = {("s", "b"): -1, ("a", "b"): -1, ("s", "c"): 1, ("c", "e"): 1, ("e", "t"): 1, ("d", "e"): -1}       # on which side of the line its number stands


def net(at):
    """at: the minute to draw, with what has burnt in red; None for the tree of the shortest ways"""
    s = SVG(476, 262)
    for u, v, w in E:
        (x1, y1), (x2, y2) = POS[u], POS[v]; L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
        x1, y1, x2, y2 = x1 + ux * 17, y1 + uy * 17, x2 - ux * 17, y2 - uy * 17
        p = lambda t: (x1 + (x2 - x1) * t, y1 + (y2 - y1) * t)
        if at is None: red = [(0, 1)] if par[v] == u or par[u] == v else []
        else:
            a, b = (min(max(at - dist[k], 0), w) / w for k in (u, v))                 # what has burnt from each end
            red = [(0, 1)] if a + b >= 1 else [(0, a), (1 - b, 1)]
        s.line(x1, y1, x2, y2, color="#999999", arrow=False, sw=1.3)
        for a, b in red:
            if b > a: s.line(*p(a), *p(b), color="red", arrow=False, sw=3.5)
        k = SIDE.get((u, v), -1) * 14
        s.text((x1 + x2) / 2 - uy * k, (y1 + y2) / 2 + ux * k + 6, Plain(str(w)), size=17, color="red" if red == [(0, 1)] else "#666666")
    for v, (x, y) in POS.items():
        burns = at is not None and dist[v] <= at
        s.circle(x, y, 17, fill="#ffdede" if burns else "white", stroke="red" if burns or v == "s" else "black", sw=2 if burns else 1.4)
        s.text(x, y + 6, v, size=18, italic=True)
        if at is None: s.text(x + (29 if v == "b" else 0), y + (36 if v == "s" else 6 if v == "b" else -24), Plain(str(dist[v])), size=17, color="blue")
    return s


net(4).save("img/fire.svg")
net(None).save("img/dijkstra.svg")

# balls and strings: the same graph built from beads and strings cut to the edge weights, lifted by s. Each bead
# hangs at its distance below s; the taut strings (red) are the shortest-path tree, the others (gray) sag.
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
        L = math.hypot(x2 - x1, y2 - y1); nx, ny = -(y2 - y1) / L, (x2 - x1) / L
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

"""A small network: send 4 units from s to t at least cost; edges labelled flow/capacity and cost per unit."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

N = ["s", "a", "b", "c", "t"]
E = [(0, 1, 3, 1), (0, 2, 2, 4), (1, 2, 2, 1), (1, 3, 2, 5), (2, 3, 3, 1), (2, 4, 1, 6), (3, 4, 4, 2)]   # u, v, cap, cost
WANT = 4
to, cap, cost, adj = [], [], [], [[] for _ in N]
for u, v, c, w in E:
    for a, b, cc, ww in ((u, v, c, w), (v, u, 0, -w)):
        adj[a].append(len(to)); to.append(b); cap.append(cc); cost.append(ww)
flow = total = 0
paths = []
while flow < WANT:                                # Bellman-Ford shortest paths in the residual graph
    d = [10 ** 9] * len(N); via = [-1] * len(N); d[0] = 0
    for _ in N:
        for e in range(len(to)):
            u = to[e ^ 1]
            if cap[e] > 0 and d[u] + cost[e] < d[to[e]]:
                d[to[e]] = d[u] + cost[e]; via[to[e]] = e
    if d[4] >= 10 ** 9: break
    push, v = WANT - flow, 4
    while v: push = min(push, cap[via[v]]); v = to[via[v] ^ 1]
    v, p = 4, []
    while v:
        e = via[v]; cap[e] -= push; cap[e ^ 1] += push; p.append(N[v]); v = to[e ^ 1]
    flow += push; total += push * d[4]; paths.append(("s" + "".join(reversed(p)), push, d[4]))
P = {0: (50, 130), 1: (200, 50), 2: (200, 210), 3: (360, 130), 4: (500, 130)}
s = SVG(560, 300)
for k, (u, v, c, w) in enumerate(E):
    f = cap[2 * k + 1]
    (x1, y1), (x2, y2) = P[u], P[v]
    L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5; ux, uy = (x2 - x1) / L, (y2 - y1) / L
    s.line(x1 + 18 * ux, y1 + 18 * uy, x2 - 19 * ux, y2 - 19 * uy, color="red" if f else "#999999", sw=1 + f)
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    nx, ny = -uy, ux                                    # label beside the edge, on its upper side
    if ny > 0 or (ny == 0 and nx > 0): nx, ny = -nx, -ny
    s.text(mx + 16 * nx, my + 16 * ny + 4, f"{f}/{c}, ${w}", size=11, color="red" if f else "gray")
for v, (x, y) in P.items():
    s.circle(x, y, 17, fill="white"); s.text(x, y + 5, N[v], size=14, italic=True)
s.text(14, 262, f"sending {WANT} units costs {total}: flow/capacity on each edge, $ per unit; the red edges carry flow", anchor="start", size=11, color="gray")
s.text(14, 278, "the cheapest paths, in order: " + ", ".join(f"{p} ({q} at ${c})" for p, q, c in paths), anchor="start", size=11, color="gray")
s.save("img/network.svg")
print(flow, total, paths)

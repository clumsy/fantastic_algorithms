"""The same grid searched by Dijkstra (h = 0) and by A* with the Manhattan distance."""
import heapq
import sys
sys.path.insert(0, "../tools")
from svg import SVG

H, W = 13, 21
wall = {(r, 12) for r in range(2, 11)} | {(2, c) for c in range(8, 13)}
S, G = (6, 3), (6, 18)
def search(use_h):
    h = (lambda r, c: abs(r - G[0]) + abs(c - G[1])) if use_h else (lambda r, c: 0)
    g, frm, closed = {S: 0}, {}, []
    seen = set()
    q = [(h(*S), h(*S), S)]
    while q:
        _, _, u = heapq.heappop(q)
        if u in seen:
            continue
        seen.add(u); closed.append(u)
        if u == G:
            break
        for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            v = (u[0] + dr, u[1] + dc)
            if 0 <= v[0] < H and 0 <= v[1] < W and v not in wall and g[u] + 1 < g.get(v, 1e9):
                g[v] = g[u] + 1; frm[v] = u
                heapq.heappush(q, (g[v] + h(*v), h(*v), v))
    path, v = [], G
    while v in frm:
        path.append(v); v = frm[v]
    return closed, set(path), g[G]
CS, GAP, X0, Y0 = 16, 36, 10, 24
s = SVG(X0 * 2 + 2 * W * CS + GAP, Y0 + H * CS + 50)
for k, (name, use_h) in enumerate((("Dijkstra", False), ("A*", True))):
    closed, path, d = search(use_h)
    x0 = X0 + k * (W * CS + GAP)
    s.text(x0, 14, f"{name}: {len(closed)} cells expanded", anchor="start", size=12)
    cl = set(closed)
    for r in range(H):
        for c in range(W):
            p = (r, c)
            fill = "#555" if p in wall else "red" if p in path or p in (S, G) else "#dde6ff" if p in cl else "white"
            s.rect(x0 + c * CS, Y0 + r * CS, CS, CS, fill=fill, stroke="#cccccc")
            if p in (S, G):
                s.text(x0 + c * CS + CS / 2, Y0 + r * CS + CS - 4, "S" if p == S else "G", size=11, color="white")
s.text(X0, Y0 + H * CS + 22, f"both find a shortest path of {d} steps (red) around the wall; expanded cells are blue", anchor="start", size=11, color="gray")
s.text(X0, Y0 + H * CS + 38, "A* stops looking behind the start, because those cells are farther from the goal", anchor="start", size=11, color="gray")
s.save("img/compare.svg")
print(search(False)[2], len(search(False)[0]), len(search(True)[0]))

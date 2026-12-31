"""compare: the same room with a wall, searched without a hint (above) and with it (below)."""
import heapq
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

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
CS, X0, Y0, STEP = 20, 4, 30, 316
s = SVG(2 * X0 + W * CS, 2 * STEP - 12)
for k, (name, use_h) in enumerate((("without a hint", False), ("with a hint", True))):
    closed, path, d = search(use_h); y0 = Y0 + k * STEP
    assert (len(closed), d) == ((105, 25) if use_h else (254, 25))
    s.text(X0, y0 - 9, Plain(f"{name}: {len(closed)} squares"), anchor="start", size=20)
    for r in range(H):
        for c in range(W):
            p = (r, c)
            s.rect(X0 + c * CS, y0 + r * CS, CS, CS, fill="#555" if p in wall else "blue" if p in path or p == S else "#dde6ff" if p in closed else "white", stroke="#cccccc")
            if p in (S, G): s.circle(X0 + (c + 0.5) * CS, y0 + (r + 0.5) * CS, 5, stroke="white", fill="white")
s.save("img/compare.svg")

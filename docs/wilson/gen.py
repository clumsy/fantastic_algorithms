"""Left: one step of Wilson's algorithm on a 7 x 7 grid - the tree so far (black), a random
walk from a new vertex (grey, dashed) that loops before it hits the tree, and its loop-erased
path (red), which joins the tree. Right: a whole uniform spanning tree of a 14 x 14 grid,
drawn as a maze."""
import random, sys
sys.path.insert(0, "../tools")
from svg import SVG


def grid(w, h):
    return [[v for v in ((y * w + x - 1) if x > 0 else None, (y * w + x + 1) if x + 1 < w else None,
                         ((y - 1) * w + x) if y > 0 else None, ((y + 1) * w + x) if y + 1 < h else None) if v is not None]
            for y in range(h) for x in range(w)]


def wilson(adj, root, rand, first=None, record=None):
    n = len(adj); inT = [False] * n; nxt = [-1] * n; inT[root] = True
    order = ([first] if first is not None else []) + list(range(n))
    for s in order:
        if inT[s]:
            continue
        walk, u = [s], s
        while not inT[u]:
            nxt[u] = rand.choice(adj[u]); u = nxt[u]; walk.append(u)
        path, u = [s], s
        while not inT[u]:
            inT[u] = True; u = nxt[u]; path.append(u)
        if record is not None:
            record.append((walk, path))
    return nxt


s = SVG(480, 290)
# left panel: find a seed whose second walk has a visible loop
W = 7; adj = grid(W, W)
for seed in range(500):
    rec = []
    rand = random.Random(seed)
    # build part of a tree: walks from a few vertices, then show the next one
    n = W * W; inT = [False] * n; nxt = [-1] * n; root = 24; inT[root] = True
    tree_edges = []
    for s0 in (0, 6, 48):
        u = s0
        while not inT[u]:
            nxt[u] = rand.choice(adj[u]); u = nxt[u]
        u = s0
        while not inT[u]:
            inT[u] = True; tree_edges.append((u, nxt[u])); u = nxt[u]
    start = 42
    if inT[start]:
        continue
    walk, u = [start], start
    while not inT[u]:
        nxt[u] = rand.choice(adj[u]); u = nxt[u]; walk.append(u)
    path, u = [start], start
    while not inT[u]:
        u = nxt[u]; path.append(u)
    if 14 <= len(walk) <= 26 and len(walk) - len(path) >= 6 and len(tree_edges) <= 20:
        break
S, L, T = 28, 20, 30
P = lambda v: (L + (v % W) * S, T + (v // W) * S)
for v in range(W * W):
    x, y = P(v); s.circle(x, y, 2, stroke="#999999", fill="#999999")
for a, b in tree_edges:
    s.line(*P(a), *P(b), color="black", arrow=False, sw=3)
s.path("M" + " L".join("%g,%g" % (P(v)[0] + 6, P(v)[1] + 6) for v in walk), color="#999999", dash=True, arrow=False, sw=1.2)
s.path("M" + " L".join("%g,%g" % P(v) for v in path), color="red", arrow=False, sw=3)
s.circle(*P(start), 5, stroke="red", fill="white", sw=2)
s.circle(*P(root), 5, stroke="black", fill="black")
s.text(L - 6, T + W * S + 6, f"a walk of {len(walk) - 1} steps; loops erased, {len(path) - 1} join the tree", size=11, color="gray", anchor="start")
# right panel: a maze
M = 14; adj = grid(M, M); nxt = wilson(adj, 0, random.Random(5))
C, X0, Y0 = 15, 250, 20
s.rect(X0, Y0, M * C, M * C, stroke="black", sw=2)
for v in range(M * M):
    x, y = v % M, v // M
    for u in (v + 1 if x + 1 < M else None, v + M if y + 1 < M else None):
        if u is None:
            continue
        if nxt[v] == u or nxt[u] == v:
            continue
        if u == v + 1:
            s.line(X0 + (x + 1) * C, Y0 + y * C, X0 + (x + 1) * C, Y0 + (y + 1) * C, color="black", arrow=False, sw=1.5)
        else:
            s.line(X0 + x * C, Y0 + (y + 1) * C, X0 + (x + 1) * C, Y0 + (y + 1) * C, color="black", arrow=False, sw=1.5)
s.text(X0 + M * C / 2, Y0 + M * C + 22, "a uniform spanning tree as a maze", size=11, color="gray")
s.text(14, 284, "black: the tree so far; dashed: the random walk from the red circle; red: what is left after erasing loops", size=11, color="gray", anchor="start")
s.save("img/walk.svg")
print(seed, len(walk), len(path), len(tree_edges))

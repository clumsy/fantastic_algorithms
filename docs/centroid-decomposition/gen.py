"""Left: a 19-vertex tree, each vertex shaded by the level at which it becomes a centroid
(the first centroid is the darkest, ringed in red). Right: the centroid tree, whose depth is
at most log2 n."""
import random, sys
sys.path.insert(0, "../tools")
from svg import SVG

random.seed(12)
n = 19
par = [-1] + [random.randrange(max(0, v - 6), v) for v in range(1, n)]
adj = [[] for _ in range(n)]
for v in range(1, n):
    adj[par[v]].append(v); adj[v].append(par[v])
removed = [False] * n
cpar, level = [-1] * n, [0] * n


def piece(s):
    out, seen = [s], {s}
    for x in out:
        for w in adj[x]:
            if not removed[w] and w not in seen:
                seen.add(w); out.append(w)
    return out


def sub_size(v, p):
    return 1 + sum(sub_size(w, v) for w in adj[v] if w != p and not removed[w])


stack = [(0, -1, 0)]
while stack:
    s, up, lev = stack.pop()
    P = piece(s); tot = len(P)
    c = min(P, key=lambda v: max([sub_size(w, v) for w in adj[v] if not removed[w]] + [0]))
    cpar[c], level[c] = up, lev
    removed[c] = True
    for w in adj[c]:
        if not removed[w]:
            stack.append((w, c, lev + 1))
# layout of the original tree
kids = [[] for _ in range(n)]
for v in range(1, n):
    kids[par[v]].append(v)
X, cnt = [0.0] * n, [0]


def place(v, K, X):
    if not K[v]:
        X[v] = cnt[0]; cnt[0] += 1; return
    for w in K[v]:
        place(w, K, X)
    X[v] = (X[K[v][0]] + X[K[v][-1]]) / 2


place(0, kids, X); W1 = cnt[0]
depth = [0] * n
for v in range(1, n):
    depth[v] = depth[par[v]] + 1
SH = ["#555555", "#888888", "#b0b0b0", "#d6d6d6", "#efefef", "white"]
s = SVG(480, 300)
px = lambda v: 20 + X[v] * (210 / max(1, W1 - 1))
py = lambda v: 25 + depth[v] * (240 / max(depth))
for v in range(1, n):
    s.line(px(par[v]), py(par[v]), px(v), py(v), color="black", arrow=False)
for v in range(n):
    s.circle(px(v), py(v), 10, stroke="red" if level[v] == 0 else "black", fill=SH[min(level[v], 5)], sw=2.5 if level[v] == 0 else 1)
    s.text(px(v), py(v) + 4, v, size=10, color="white" if level[v] <= 1 else "black")
s.text(125, 290, "the tree, shaded by centroid level", size=11, color="gray")
# the centroid tree
ck = [[] for _ in range(n)]
root = next(v for v in range(n) if cpar[v] < 0)
for v in range(n):
    if cpar[v] >= 0:
        ck[cpar[v]].append(v)
X2 = [0.0] * n; cnt[0] = 0
place(root, ck, X2); W2 = cnt[0]
qx = lambda v: 260 + X2[v] * (205 / max(1, W2 - 1))
qy = lambda v: 25 + level[v] * 50
for v in range(n):
    if cpar[v] >= 0:
        s.line(qx(cpar[v]), qy(cpar[v]), qx(v), qy(v), color="#999999", arrow=False)
for v in range(n):
    s.circle(qx(v), qy(v), 10, stroke="red" if level[v] == 0 else "black", fill=SH[min(level[v], 5)], sw=2.5 if level[v] == 0 else 1)
    s.text(qx(v), qy(v) + 4, v, size=10, color="white" if level[v] <= 1 else "black")
import math
s.text(362, 290, f"the centroid tree: depth {max(level)}, log\u2082 {n} = {math.log2(n):.1f}", size=11, color="gray")
s.save("img/decomposition.svg")
print(max(depth), max(level), root)

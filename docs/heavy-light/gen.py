"""A 22-vertex tree cut into heavy chains (one colour each; light edges dashed), each vertex
labelled with its position in the array, and below, the array with the chains laid out one
after another and the ranges a path between two vertices (red rings) turns into."""
import random, sys
SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 2
sys.path.insert(0, "../tools")
from svg import SVG

random.seed(SEED)
n = 22
par = [-1] + [random.randrange(v) for v in range(1, n)]
kids = [[] for _ in range(n)]
for v in range(1, n):
    kids[par[v]].append(v)
size = [1] * n
for v in range(n - 1, 0, -1):
    size[par[v]] += size[v]
depth = [0] * n
for v in range(1, n):
    depth[v] = depth[par[v]] + 1
heavy = [max(kids[v], key=lambda w: size[w]) if kids[v] else -1 for v in range(n)]
head, pos, nxt, stack = [0] * n, [0] * n, 0, [0]
while stack:
    top = stack.pop(); v = top
    while v >= 0:
        head[v] = top; pos[v] = nxt; nxt += 1
        for w in reversed(kids[v]):
            if w != heavy[v]:
                stack.append(w)
        v = heavy[v]
# layout: leaves left to right in dfs order, parents centred above their children
X, cnt = [0.0] * n, [0]


def place(v):
    if not kids[v]:
        X[v] = cnt[0]; cnt[0] += 1; return
    for w in kids[v]:
        place(w)
    X[v] = (X[kids[v][0]] + X[kids[v][-1]]) / 2


place(0)
W = cnt[0]
heads = sorted(set(head), key=lambda h: pos[h])
COL = ["blue", "#2a9d3a", "#d07a00", "#7b3fb5", "#00838f", "#8d5524", "#c2185b", "#455a64", "#999999"]
col = {h: COL[i % len(COL)] for i, h in enumerate(heads)}


def path(a, b):
    A = []
    x = a
    while x >= 0:
        A.append(x); x = par[x]
    anc = set(A); B = []
    while b not in anc:
        B.append(b); b = par[b]
    return A[:A.index(b) + 1] + B[::-1]


def ranges_of(a, b):
    out = []
    while head[a] != head[b]:
        if depth[head[a]] < depth[head[b]]:
            a, b = b, a
        out.append((pos[head[a]], pos[a])); a = par[head[a]]
    if depth[a] > depth[b]:
        a, b = b, a
    out.append((pos[a], pos[b]))
    return out


u, v = max(((a, b) for a in range(n) for b in range(a + 1, n)), key=lambda ab: (len(ranges_of(*ab)), len(path(*ab))))
P = set(path(u, v))
ranges = ranges_of(u, v)
s = SVG(480, 360)
px = lambda v: 25 + X[v] * (430 / max(1, W - 1))
py = lambda v: 22 + depth[v] * 40
for w in range(1, n):
    hv = heavy[par[w]] == w
    s.line(px(par[w]), py(par[w]), px(w), py(w), color=col[head[w]] if hv else "#999999", arrow=False, sw=3 if hv else 1, dash=not hv)
for w in range(n):
    s.circle(px(w), py(w), 10, stroke=col[head[w]], fill="white", sw=1.5)
    if w in P:
        s.circle(px(w), py(w), 14, stroke="red", sw=2)
    s.text(px(w), py(w) + 4, pos[w], size=10)
Y = 300
CW = 430 / n
for w in range(n):
    x0 = 25 + pos[w] * CW
    s.rect(x0, Y, CW, 18, stroke=col[head[w]], fill="#dde6ff" if any(l <= pos[w] <= r for l, r in ranges) else "none")
    s.text(x0 + CW / 2, Y + 13, pos[w], size=9)
for l, r in ranges:
    s.line(25 + l * CW + 1, Y + 24, 25 + (r + 1) * CW - 1, Y + 24, color="red", arrow=False, sw=2.5)
s.text(14, 288, "the array: chains one after another; vertex labels above are positions in it", size=11, color="gray", anchor="start")
s.text(14, 352, f"the path between the red rings is {len(ranges)} ranges of the array (red bars), one per chain it crosses", size=11, color="gray", anchor="start")
s.save("img/chains.svg")
print(len(heads), ranges, max(depth))

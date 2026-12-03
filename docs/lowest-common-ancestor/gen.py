"""Figures for the LCA post: binary lifting on a tree, and the Euler tour with its range minimum."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

# a rooted tree: parent of each vertex (0 is the root)
P = [-1, 0, 0, 1, 1, 2, 2, 3, 3, 4, 6, 6, 7, 10, 12, 13]
n = len(P)
kids = [[] for _ in range(n)]
for v, p in enumerate(P):
    if p >= 0:
        kids[p].append(v)
depth = [0] * n
for v in range(1, n):
    depth[v] = depth[P[v]] + 1

# x by the order of leaves, parents centred over their children
xs, nxt = [0.0] * n, [0]
def place(v):
    if not kids[v]:
        xs[v] = nxt[0]; nxt[0] += 1
    else:
        for c in kids[v]:
            place(c)
        xs[v] = (xs[kids[v][0]] + xs[kids[v][-1]]) / 2
place(0)
DX, DY, X0, Y0, R = 58, 62, 80, 34, 15
X = lambda v: X0 + xs[v] * DX
Y = lambda v: Y0 + depth[v] * DY

def tree(s, hl=(), red=()):
    for v in range(1, n):
        s.line(X(v), Y(v), X(P[v]), Y(P[v]), color="#cccccc", arrow=False)
    for v in range(n):
        s.circle(X(v), Y(v), R, fill="white", stroke="red" if v in red else "blue" if v in hl else "black", sw=2.5 if v in hl or v in red else 1)
        s.text(X(v), Y(v) + 5, v, size=14)

# figure 1: lca(U, V) by binary lifting, the steps computed as the demo's code does
U, V = 14, 9
LOG = 4
def lift_steps(u, v):
    steps = []
    if depth[u] < depth[v]:
        u, v = v, u
    for k in range(LOG, -1, -1):
        a = anc(u, 2 ** k)
        if a >= 0 and depth[a] >= depth[v]:
            steps.append((u, a, k)); u = a
    both = []
    if u != v:
        for k in range(LOG, -1, -1):
            a, b = anc(u, 2 ** k), anc(v, 2 ** k)
            if a != b:
                both.append((u, a, v, b, k)); u, v = a, b
        u = P[u]
    return steps, both, u
def anc(v, k):
    for _ in range(k):
        v = P[v] if v >= 0 else -1
    return v
steps, both, w = lift_steps(U, V)
W = X0 * 2 + (nxt[0] - 1) * DX
s = SVG(W, Y0 + max(depth) * DY + 72)
tree(s, hl=(U, V), red=(w,))
def jump(a, b, col, side, label):
    bend = side * 40
    s.path(f"M{X(a) + side * 13},{Y(a) - 8} C{X(a) + bend},{Y(a) - 30} {X(b) + bend},{Y(b) + 30} {X(b) + side * 13},{Y(b) + 8}", color=col)
    s.text(X(a) + side * 44, (Y(a) + Y(b)) / 2 + 4, label, size=11, color=col, anchor="start" if side > 0 else "end")
for a, b, k in steps:
    jump(a, b, "blue", 1, f"up {2 ** k}")
for a, b, c, d, k in both:
    jump(a, b, "#999999", -1, f"up {2 ** k}")
    jump(c, d, "#999999", 1, f"up {2 ** k}")
line1 = f"lca({U}, {V}): lift {U} to the depth of {V} with jumps of " + " and ".join(str(2 ** k) for _, _, k in steps) + " (blue)"
line2 = ("then lift both by " + " and ".join(str(2 ** k) for *_, k in both) + " (grey); " if both else "") + f"the parent of where they stop is the answer, {w} (red)"
s.text(14, Y0 + max(depth) * DY + 44, line1, anchor="start", size=11, color="gray")
s.text(14, Y0 + max(depth) * DY + 60, line2, anchor="start", size=11, color="gray")
s.save("img/lifting.svg")

# figure 2: the Euler tour and its depths; the query range for lca(14, 11)
tour, first = [], {}
def walk(v):
    first.setdefault(v, len(tour)); tour.append(v)
    for c in kids[v]:
        walk(c); tour.append(v)
walk(0)
CW = 24
s = SVG(70 + len(tour) * CW + 10, 120)
a, b = sorted((first[U], first[V]))
lo = min(range(a, b + 1), key=lambda i: depth[tour[i]])
s.text(8, 40, "tour", size=12, color="gray", anchor="start")
s.text(8, 72, "depth", size=12, color="gray", anchor="start")
for i, x in enumerate(tour):
    inr = a <= i <= b
    s.rect(60 + i * CW, 22, CW, 26, fill="#eef2ff" if inr else "white", stroke="red" if i == lo else "black", sw=2 if i == lo else 1)
    s.text(60 + i * CW + CW / 2, 40, x, size=12)
    s.rect(60 + i * CW, 54, CW, 26, fill="#eef2ff" if inr else "white", stroke="red" if i == lo else "#999999", sw=2 if i == lo else 1)
    s.text(60 + i * CW + CW / 2, 72, depth[x], size=12, color="red" if i == lo else "black")
s.text(8, 108, f"first visits of {U} and {V} at positions {a} and {b}; the shallowest vertex between them (red, depth {depth[tour[lo]]}) is the LCA, {tour[lo]}", anchor="start", size=11, color="gray")
s.save("img/euler.svg")
print(len(tour), tour[lo], b)

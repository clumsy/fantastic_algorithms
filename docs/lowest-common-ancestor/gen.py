"""Figures for the LCA post: binary lifting on a tree, and the Euler tour with its range minimum."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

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
DX, DY, X0, Y0, R = 64, 64, 82, 24, 17
X = lambda v: X0 + xs[v] * DX
Y = lambda v: Y0 + depth[v] * DY

def tree(s, hl=(), red=()):
    for v in range(1, n):
        s.line(X(v), Y(v), X(P[v]), Y(P[v]), color="#cccccc", arrow=False)
    for v in range(n):
        s.circle(X(v), Y(v), R, fill="white", stroke="red" if v in red else "blue" if v in hl else "black", sw=2.5 if v in hl or v in red else 1)
        s.text(X(v), Y(v) + 6, v, size=18)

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
s = SVG(W, Y0 + max(depth) * DY + 24)
tree(s, hl=(U, V), red=(w,))
def jump(a, b, col, side, label):
    bend = side * 40
    s.path(f"M{X(a) + side * 13},{Y(a) - 8} C{X(a) + bend},{Y(a) - 30} {X(b) + bend},{Y(b) + 30} {X(b) + side * 13},{Y(b) + 8}", color=col)
    s.text(X(a) + side * 44, (Y(a) + Y(b)) / 2 + 4, Plain(label), size=17, color=col, anchor="start" if side > 0 else "end")
for a, b, k in steps:
    jump(a, b, "blue", 1, f"{2 ** k} up")
for a, b, c, d, k in both:
    jump(a, b, "gray", -1, f"{2 ** k} up")
    jump(c, d, "gray", 1, f"{2 ** k} up")
assert w == 1 and [k for *_, k in steps] == [1] and [k for *_, k in both] == [0]
s.save("img/lifting.svg")

# figure 2: the Euler tour and its depths; the query range for lca(14, 11)
tour, first = [], {}
def walk(v):
    first.setdefault(v, len(tour)); tour.append(v)
    for c in kids[v]:
        walk(c); tour.append(v)
walk(0)
a, b = sorted((first[U], first[V])); lo = min(range(a, b + 1), key=lambda i: depth[tour[i]])
part = range(a - 1, b + 2); CW = 46
assert [tour[i] for i in part] == [12, 14, 12, 7, 3, 8, 3, 1, 4, 9, 4] and tour[lo] == w
s = SVG(104 + len(part) * CW, 104)
s.text(92, 34, Plain("who"), size=18, color="gray", anchor="end"); s.text(92, 84, Plain("generation"), size=18, color="gray", anchor="end")
for k, i in enumerate(part):
    x, hot = 100 + k * CW, i == lo
    for y, v in ((6, tour[i]), (56, depth[tour[i]])):
        s.rect(x, y, CW - 4, 42, fill="#ffe5e5" if hot else "#eef2ff" if a <= i <= b else "white", stroke="red" if hot else "#999999", sw=2.4 if hot else 1)
        s.text(x + CW / 2 - 2, y + 28, Plain(str(v)), size=20, color="red" if hot else "black" if a <= i <= b else "gray")
s.save("img/euler.svg")

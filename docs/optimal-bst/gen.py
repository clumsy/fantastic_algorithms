"""The optimal search tree for eight words and example search counts, against a balanced tree."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

K = ["a", "and", "in", "is", "it", "of", "the", "to"]
W = [10, 12, 8, 6, 4, 14, 22, 9]
n = len(K)
pre = [0]
for x in W:
    pre.append(pre[-1] + x)
cost = [[0] * (n + 1) for _ in range(n + 1)]
root = [[-1] * (n + 1) for _ in range(n + 1)]
for L in range(1, n + 1):
    for i in range(n - L + 1):
        j = i + L
        best = min(range(i, j), key=lambda r: cost[i][r] + cost[r + 1][j])
        root[i][j] = best
        cost[i][j] = cost[i][best] + cost[best + 1][j] + pre[j] - pre[i]
def build(i, j):
    return None if i >= j else (root[i][j], build(i, root[i][j]), build(root[i][j] + 1, j))
def balanced(i, j):
    if i >= j:
        return None
    m = (i + j) // 2
    return (m, balanced(i, m), balanced(m + 1, j))
def tcost(t, d=1):
    return 0 if t is None else W[t[0]] * d + tcost(t[1], d + 1) + tcost(t[2], d + 1)
opt, bal = build(0, n), balanced(0, n)
pos = {}
def place(t, d):
    if t is None:
        return
    place(t[1], d + 1); pos[t[0]] = (t[0], d); place(t[2], d + 1)
place(opt, 0)
DX, DY, X0, Y0 = 62, 66, 40, 30
X = lambda k: X0 + pos[k][0] * DX
Y = lambda k: Y0 + pos[k][1] * DY
depth = max(d for _, d in pos.values())
s = SVG(X0 * 2 + (n - 1) * DX, Y0 + depth * DY + 74)
def edges(t):
    if t is None:
        return
    for c in (t[1], t[2]):
        if c is not None:
            s.line(X(t[0]), Y(t[0]), X(c[0]), Y(c[0]), color="#999999", arrow=False)
    edges(t[1]); edges(t[2])
edges(opt)
for k in range(n):
    s.circle(X(k), Y(k), 19, fill="white", stroke="blue" if pos[k][1] == 0 else "black", sw=2 if pos[k][1] == 0 else 1)
    s.text(X(k), Y(k) + 2, K[k], size=13)
    s.text(X(k), Y(k) + 13, W[k], size=9, color="gray")
s.text(14, Y0 + depth * DY + 46, f"the optimal tree for these search counts (grey): total cost {tcost(opt)}, where each search costs the depth of its word;", anchor="start", size=11, color="gray")
s.text(14, Y0 + depth * DY + 62, f'the balanced tree, with the rare "{K[bal[0]]}" at the root, costs {tcost(bal)}; here the frequent "{K[opt[0]]}" is the root and "{K[bal[0]]}" sinks to the bottom', anchor="start", size=11, color="gray")
s.save("img/tree.svg")
print(tcost(opt), tcost(bal), K[opt[0]])

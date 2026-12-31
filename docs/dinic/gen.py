"""Dinic's first phase on a small network: BFS levels, and the blocking flow it pushes."""
from collections import deque
N = 6
E = [(0, 1, 10), (0, 2, 10), (1, 2, 2), (1, 3, 4), (1, 4, 8), (2, 4, 9), (3, 5, 10), (4, 3, 6), (4, 5, 10)]
NAME = {0: "s", 1: "A", 2: "B", 3: "C", 4: "D", 5: "t"}
cap = {}
for u, v, c in E: cap[(u, v)] = cap.get((u, v), 0) + c; cap.setdefault((v, u), 0)
def levels():
    lv = {0: 0}; q = deque([0])
    while q:
        u = q.popleft()
        for (a, b), c in cap.items():
            if a == u and c > 0 and b not in lv: lv[b] = lv[u] + 1; q.append(b)
    return lv
flow = {k: 0 for k in cap}
def blocking(lv):
    total = 0
    while True:
        # DFS for one level-increasing path
        def dfs(u, f, seen):
            if u == 5: return f, [u]
            for (a, b), c in sorted(cap.items()):
                if a == u and c > 0 and lv.get(b) == lv[u] + 1 and b not in seen:
                    r = dfs(b, min(f, c), seen | {b})
                    if r: return r[0], [u] + r[1]
            return None
        r = dfs(0, 10 ** 9, {0})
        if not r: return total
        f, path = r
        for a, b in zip(path, path[1:]): cap[(a, b)] -= f; cap[(b, a)] += f; flow[(a, b)] += f
        total += f
lv = levels()
f1 = blocking(lv)
with open("dot/phase1.dot", "w") as out:
    out.write('digraph g {\n  rankdir=LR; nodesep=0.35; ranksep=1.0;\n  node [fontname="Times", shape=circle, width=0.55, fixedsize=true, fontsize=20];\n  edge [fontname="Times", fontsize=17, arrowsize=0.7];\n')
    for L in sorted(set(lv.values())):
        out.write("  { rank=same; " + " ".join(f"n{v}" for v in lv if lv[v] == L) + " }\n")
    for v in range(N):
        out.write(f'  n{v} [label="{NAME[v]}"];\n')
    for u, v, c in E:
        f = flow[(u, v)]
        inlevel = lv.get(v) == lv.get(u, -9) + 1
        col = "blue" if f else ("black" if inlevel else "gray")
        style = "" if inlevel else ", style=dashed"
        out.write(f'  n{u} -> n{v} [label=" {f} of {c} ", color={col}, fontcolor={col}{style}{", penwidth=2" if f else ""}];\n')
    out.write("}\n")
lv2 = levels(); f2 = blocking(lv2)
lv3 = levels()
assert (f1, f2) == (14, 5) and set(lv3) == {0, 2}      # 19 arrive, and only s and B can still be reached

import sys
sys.path.insert(0, "../tools")
from svg import SVG

# workers x jobs
C = [[9, 2, 7, 8], [6, 4, 3, 7], [5, 8, 1, 8], [7, 6, 9, 4]]
N = 4


def hungarian(cost):
    n, m = len(cost), len(cost[0])
    INF = float("inf")
    u, v, p, way = [0] * (n + 1), [0] * (m + 1), [0] * (m + 1), [0] * (m + 1)
    for i in range(1, n + 1):
        p[0], j0 = i, 0
        minv, used = [INF] * (m + 1), [False] * (m + 1)
        while True:
            used[j0] = True
            i0, delta, j1 = p[j0], INF, 0
            for j in range(1, m + 1):
                if not used[j]:
                    cur = cost[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < minv[j]: minv[j], way[j] = cur, j0
                    if minv[j] < delta: delta, j1 = minv[j], j
            for j in range(m + 1):
                if used[j]: u[p[j]] += delta; v[j] -= delta
                else: minv[j] -= delta
            j0 = j1
            if p[j0] == 0: break
        while True:
            j1 = way[j0]; p[j0] = p[j1]; j0 = j1
            if j0 == 0: break
    assign = [0] * n
    for j in range(1, m + 1):
        if p[j]: assign[p[j] - 1] = j - 1
    return assign, u[1:], v[1:]


assign, u, v = hungarian(C)
total = sum(C[i][assign[i]] for i in range(N))
CW = 46
X0, Y0 = 110, 50


def matrix(fname, M, title_rows, hl=None, zeros=False, potentials=None):
    s = SVG(X0 + N * CW + (90 if potentials else 30), Y0 + N * CW + (50 if potentials else 20))
    for j in range(N):
        s.text(X0 + j * CW + CW / 2, Y0 - 12, f"job {j + 1}", size=12, italic=True)
    for i in range(N):
        s.text(X0 - 10, Y0 + i * CW + CW / 2 + 5, title_rows[i], anchor="end", size=13, italic=True)
        for j in range(N):
            on = hl is not None and hl[i] == j
            z = zeros and M[i][j] == 0
            col = "red" if on else "blue" if z else "black"
            s.rect(X0 + j * CW, Y0 + i * CW, CW, CW, stroke=col, sw=2 if col != "black" else 1)
            s.text(X0 + j * CW + CW / 2, Y0 + i * CW + CW / 2 + 5, M[i][j], color=col)
    if potentials:
        uu, vv = potentials
        for i in range(N):
            s.text(X0 + N * CW + 14, Y0 + i * CW + CW / 2 + 5, f"u = {uu[i]}", anchor="start", size=12, color="gray")
        for j in range(N):
            s.text(X0 + j * CW + CW / 2, Y0 + N * CW + 18, f"v = {vv[j]}", size=12, color="gray")
    s.save(fname)


workers = ["Ann", "Bob", "Cy", "Di"]
matrix("img/cost.svg", C, workers)
reduced = [[C[i][j] - u[i] - v[j] for j in range(N)] for i in range(N)]
matrix("img/reduced.svg", reduced, workers, hl=assign, zeros=True, potentials=(u, v))
matrix("img/answer.svg", C, workers, hl=assign)

# brute force confirm
import itertools
best = min(sum(C[i][p[i]] for i in range(N)) for p in itertools.permutations(range(N)))
greedy, used = 0, set()
for i in range(N):
    j = min((j for j in range(N) if j not in used), key=lambda j: C[i][j]); used.add(j); greedy += C[i][j]
print("assign", assign, "total", total, "brute", best, "greedy row-by-row", greedy, "u", u, "v", v, "dual sum", sum(u) + sum(v))

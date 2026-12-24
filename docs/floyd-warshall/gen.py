"""matrices: a four-vertex graph and its distance matrix D_k after allowing the first k vertices as stops on the
way, for k = 0 .. 4; entries that improve at step k are red, and the row and column of vertex k (whose entries
D[i][k] + D[k][j] are combined) are shaded. Computed below."""
import sys, math
sys.path.insert(0, "../tools")
from svg import SVG, Tex

V = "abcd"
E = [("a", "b", 3), ("a", "d", 7), ("b", "a", 8), ("b", "c", 2), ("c", "a", 5), ("c", "d", 1), ("d", "a", 2)]
n = 4; I = {v: i for i, v in enumerate(V)}
D = [[0 if i == j else math.inf for j in range(n)] for i in range(n)]
for u, v, w in E: D[I[u]][I[v]] = w
mats = [[r[:] for r in D]]
for k in range(n):
    for i in range(n):
        for j in range(n):
            if D[i][k] + D[k][j] < D[i][j]: D[i][j] = D[i][k] + D[k][j]
    mats.append([r[:] for r in D])
assert mats[-1] == [[0, 3, 5, 6], [5, 0, 2, 3], [3, 6, 0, 1], [2, 5, 7, 0]], mats[-1]
s = SVG(700, 310)
P = {"a": (40, 40), "b": (130, 40), "c": (130, 130), "d": (40, 130)}
import itertools
for u, v, w in E:
    (x1, y1), (x2, y2) = P[u], P[v]; L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    off = 6 if any(a == v and b == u for a, b, _ in E) else 0; nx, ny = -uy * off, ux * off
    s.line(x1 + ux * 15 + nx, y1 + uy * 15 + ny, x2 - ux * 15 + nx, y2 - uy * 15 + ny)
    s.text((x1 + x2) / 2 + nx * 2.4 - uy * 6, (y1 + y2) / 2 + ny * 2.4 + ux * 6 + 4, w, size=11, color="gray")
for v, (x, y) in P.items(): s.circle(x, y, 14, fill="white"); s.text(x, y + 5, v, size=13, italic=True)
C = 22
for m, M in enumerate(mats):
    X0 = 200 + (m % 3) * 170; Y0 = 20 + (m // 3) * 140
    s.text(X0 + 2 * C, Y0 + 6, "D₀: direct edges" if m == 0 else Tex(rf"$D_{m}$: stops among {', '.join(f'${v}$' for v in V[:m])}"), size=11, color="gray")
    k = m - 1
    for t in range(n):
        s.text(X0 + t * C + C / 2 - 1, Y0 + 16 + n * C + 12, V[t], size=10, color="gray", italic=True)
        s.text(X0 - 8, Y0 + 16 + t * C + 15, V[t], size=10, color="gray", italic=True)
    for i in range(n):
        for j in range(n):
            x, y = X0 + j * C, Y0 + 16 + i * C
            shade = m > 0 and (i == k or j == k)
            if shade: s.rect(x, y, C - 2, C - 2, stroke="none", fill="#dde6ff")
            ch = m > 0 and M[i][j] != mats[m - 1][i][j]
            val = "∞" if M[i][j] == math.inf else M[i][j]
            s.text(x + C / 2 - 1, y + 15, val, size=12, color="red" if ch else "black")
s.save("img/matrices.svg")
print(mats[-1])

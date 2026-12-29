"""Four towns with one-way roads, and the table of all distances without a stop and after each of them was allowed as one.
What gets better is red, and the row and the column of the new stop are blue. Computed below."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

V = "abcd"
E = [("a", "b", 3), ("a", "d", 7), ("b", "a", 8), ("b", "c", 2), ("c", "a", 5), ("c", "d", 1), ("d", "a", 2)]
n = 4; I = {v: i for i, v in enumerate(V)}
D = [[0 if i == j else math.inf for j in range(n)] for i in range(n)]
for u, v, w in E: D[I[u]][I[v]] = w
mats = [[r[:] for r in D]]
for k in range(n):
    for i in range(n):
        for j in range(n): D[i][j] = min(D[i][j], D[i][k] + D[k][j])
    mats.append([r[:] for r in D])
assert mats[-1] == [[0, 3, 5, 6], [5, 0, 2, 3], [3, 6, 0, 1], [2, 5, 7, 0]] and [M[1][0] for M in mats] == [8, 8, 8, 7, 5]
C, BW, BH = 32, 188, 196
s = SVG(3 * BW - 14, 2 * BH - 12)
P = {"a": (28, 48), "b": (134, 48), "c": (134, 150), "d": (28, 150)}
for u, v, w in E:
    (x1, y1), (x2, y2) = P[u], P[v]; L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    off = 7 if any(a == v and b == u for a, b, _ in E) else 0; nx, ny = -uy * off, ux * off
    s.line(x1 + ux * 18 + nx, y1 + uy * 18 + ny, x2 - ux * 18 + nx, y2 - uy * 18 + ny)
    t = 0.5 if (u, v) != ("c", "a") else 0.42                            # beside the arrow, on its own side
    k = 13 if off else 12
    s.text(x1 + (x2 - x1) * t + nx - uy * k, y1 + (y2 - y1) * t + ny + ux * k + 6, Plain(str(w)), size=16, color="gray")
for v, (x, y) in P.items(): s.circle(x, y, 17, fill="white"); s.text(x, y + 6, v, size=18, italic=True)
for m, M in enumerate(mats):
    X0 = (m + 1) % 3 * BW + 26; Y0 = (m + 1) // 3 * BH; k = m - 1
    title = "without a stop" if m == 0 else "all of them" if m == n else "stops: " + ", ".join(V[:m])
    s.text(X0 + 2 * C, Y0 + 15, Plain(title), size=16, color="gray")
    for t in range(n):
        col = "blue" if t == k else "gray"
        s.text(X0 + t * C + C / 2 - 1, Y0 + 37, V[t], size=16, color=col, italic=True)
        s.text(X0 - 11, Y0 + 44 + t * C + 21, V[t], size=16, color=col, italic=True)
    for i in range(n):
        for j in range(n):
            x, y = X0 + j * C, Y0 + 44 + i * C
            s.rect(x, y, C - 3, C - 3, stroke="#cccccc", fill="#dde6ff" if m and k in (i, j) else "none", sw=1)
            val = "∞" if M[i][j] == math.inf else Plain(str(M[i][j]))
            s.text(x + C / 2 - 1.5, y + 21, val, size=18, color="red" if m and M[i][j] != mats[m - 1][i][j] else "black")
s.save("img/matrices.svg")

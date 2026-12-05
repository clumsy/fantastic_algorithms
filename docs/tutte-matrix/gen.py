"""A four-vertex graph and its Tutte matrix: an x for each edge above the diagonal, -x below,
0 elsewhere; its determinant is the square of a sum with one term per perfect matching."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

E = [(0, 1), (1, 2), (2, 3), (3, 0), (1, 3)]
n = 4
P = {0: (60, 60), 1: (170, 60), 2: (170, 170), 3: (60, 170)}
s = SVG(480, 250)
for u, v in E:
    s.line(*P[u], *P[v], color="black", arrow=False, sw=1.5)
    mx, my = (P[u][0] + P[v][0]) / 2, (P[u][1] + P[v][1]) / 2
    a, b = min(u, v), max(u, v)
    off = {(0, 1): (0, -8), (1, 2): (16, 4), (2, 3): (0, -8), (0, 3): (-18, 4), (1, 3): (14, 14)}[(a, b)]
    s.text(mx + off[0], my + off[1], f"x{a}{b}", size=11, color="blue", italic=True)
for v, (x, y) in P.items():
    s.circle(x, y, 13, stroke="black", fill="white"); s.text(x, y + 5, v, size=13)
C, X0, Y0 = 44, 250, 30
for i in range(n):
    s.text(X0 - 14, Y0 + i * C + C / 2 + 4, i, size=11, color="gray")
    s.text(X0 + i * C + C / 2, Y0 - 8, i, size=11, color="gray")
    for j in range(n):
        e = (i, j) in E or (j, i) in E
        txt = "0" if not e else (f"x{min(i, j)}{max(i, j)}" if i < j else f"-x{min(i, j)}{max(i, j)}")
        s.rect(X0 + j * C, Y0 + i * C, C, C, stroke="#bbbbbb")
        s.text(X0 + j * C + C / 2, Y0 + i * C + C / 2 + 5, txt, size=11 if e else 12, color="blue" if e and i < j else ("red" if e else "#bbbbbb"), italic=e)
s.text(14, 228, "det = (x01 x23 + x03 x12)^2 - its square root is the Pfaffian, one term per perfect matching:", size=11, color="gray", anchor="start")
s.text(14, 244, "{01, 23} and {03, 12}. Random numbers for the x's leave it nonzero with high probability", size=11, color="gray", anchor="start")
s.save("img/matrix.svg")

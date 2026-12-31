"""Four guests in a ring, each knowing the next, with a random number on every line, and their table: the number above
the diagonal, minus the number below it, 0 for those who don't know each other."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

E = {(0, 1): 2, (1, 2): 3, (2, 3): 5, (0, 3): 7}
P = {0: (60, 70), 1: (200, 70), 2: (200, 210), 3: (60, 210)}
assert (E[0, 1] * E[2, 3] + E[0, 3] * E[1, 2]) == 31      # one term for each way to pair them up
s = SVG(600, 270)
for (u, v), x in E.items():
    s.line(*P[u], *P[v], color="black", arrow=False, sw=1.8)
    dx, dy = {(0, 1): (0, -10), (1, 2): (16, 6), (2, 3): (0, 26), (0, 3): (-16, 6)}[u, v]
    s.text((P[u][0] + P[v][0]) / 2 + dx, (P[u][1] + P[v][1]) / 2 + dy, x, size=20, color="blue")
for v, (x, y) in P.items():
    s.circle(x, y, 20, stroke="black", fill="white"); s.text(x, y + 7, Plain("ABCD"[v]), size=20)
C, X0, Y0 = 54, 340, 40
for i in range(4):
    s.text(X0 - 20, Y0 + i * C + C / 2 + 7, Plain("ABCD"[i]), size=19, color="gray")
    s.text(X0 + i * C + C / 2, Y0 - 12, Plain("ABCD"[i]), size=19, color="gray")
    for j in range(4):
        x = E.get((min(i, j), max(i, j)), 0)
        s.rect(X0 + j * C, Y0 + i * C, C, C, stroke="#bbbbbb")
        s.text(X0 + j * C + C / 2, Y0 + i * C + C / 2 + 7, Plain("0" if not x else str(x) if i < j else f"\u2212{x}"), size=20, color="#999999" if not x else "blue" if i < j else "red")
s.save("img/matrix.svg")

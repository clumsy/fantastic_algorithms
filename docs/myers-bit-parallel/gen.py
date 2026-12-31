"""table: the changes between KITTEN and SITTING, and the steps down the column after SITT."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

A, B = "KITTEN", "SITTING"
D = [[i + j if i * j == 0 else 0 for j in range(len(B) + 1)] for i in range(len(A) + 1)]
for i, x in enumerate(A, 1):
    for j, y in enumerate(B, 1): D[i][j] = min(D[i - 1][j] + 1, D[i][j - 1] + 1, D[i - 1][j - 1] + (x != y))
COL = 4
assert [r[COL] for r in D] == [4, 4, 3, 2, 1, 2, 3] and D[-1][-1] == 3
C, X0, Y0 = 46, 40, 34
s = SVG(X0 + 8 * C + 118, Y0 + 7 * C + 8)
for j, y in enumerate(B, 1): s.text(X0 + j * C + C / 2, 24, Plain(y), size=20)
for i, x in enumerate(A, 1): s.text(20, Y0 + i * C + C / 2 + 7, Plain(x), size=20)
for i in range(7):
    for j in range(8):
        on = j == COL; end = i == 6 and j == 7
        s.rect(X0 + j * C, Y0 + i * C, C, C, stroke="#bbbbbb", fill="#dde6ff" if on else "#ffe2d9" if end else "white")
        s.text(X0 + j * C + C / 2, Y0 + i * C + C / 2 + 7, Plain(str(D[i][j])), size=20, color="blue" if on else "darkorange" if end else "black")
s.rect(X0 + COL * C, Y0, C, 7 * C, stroke="blue", sw=2.6)
x = X0 + 8 * C + 26
for i in range(1, 7):
    d = D[i][COL] - D[i - 1][COL]; y = Y0 + i * C
    s.text(x, y + 7, Plain({1: "+1", 0: "0", -1: "\u22121"}[d]), size=19, color={1: "darkorange", 0: "gray", -1: "blue"}[d])
    s.text(x + 26, y + 7, Plain({1: "up", 0: "level", -1: "down"}[d]), size=18, color={1: "darkorange", 0: "gray", -1: "blue"}[d], anchor="start")
s.save("img/table.svg")

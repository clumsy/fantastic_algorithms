"""A 3x3 example of Freivalds' check: A(Bx) against Cx for one random 0/1 vector."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

A = [[2, 1, 0], [1, 3, 1], [0, 2, 4]]
B = [[1, 0, 2], [3, 1, 0], [0, 2, 1]]
AB = [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
C = [r[:] for r in AB]
C[1][2] += 1                                  # one wrong entry
X = [1, 0, 1]
mv = lambda M, x: [sum(M[i][j] * x[j] for j in range(len(x))) for i in range(len(M))]
BX = mv(B, X); ABX = mv(A, BX); CX = mv(C, X)
CW = 28


def matrix(s, x, y, M, label, hl=None, col="black"):
    rows, cols = len(M), len(M[0])
    s.text(x + cols * CW / 2, y - 10, label, italic=True)
    s.path(f"M{x + 5},{y} L{x},{y} L{x},{y + rows * CW} L{x + 5},{y + rows * CW}", arrow=False)
    s.path(f"M{x + cols * CW - 5},{y} L{x + cols * CW},{y} L{x + cols * CW},{y + rows * CW} L{x + cols * CW - 5},{y + rows * CW}", arrow=False)
    for i in range(rows):
        for j in range(cols):
            on = hl is not None and hl(i, j)
            s.text(x + j * CW + CW / 2, y + i * CW + CW / 2 + 5, M[i][j], color="red" if on else col)
    return x + cols * CW


s = SVG(720, 290)
y = 40
x = matrix(s, 20, y, A, "A")
x = matrix(s, x + 14, y, B, "B")
s.text(x + 18, y + 47, "≟", size=20)
x = matrix(s, x + 36, y, C, "C", hl=lambda i, j: (i, j) == (1, 2))
s.text(x - 42, y + 106, "one wrong entry", size=12, color="red")
x0 = x + 140
x = matrix(s, x0, y, [[v] for v in X], "x", col="blue")
s.text(x0 + 14, y + 106, "random 0/1 vector", size=12, color="blue")

y2 = 215
x = matrix(s, 20, y2 - 30, [[v] for v in BX], Tex("$Bx$"))
s.text(x + 14, y2 + 15, "→", size=16)
x = matrix(s, x + 30, y2 - 30, [[v] for v in ABX], Tex("$A(Bx)$"), hl=lambda i, j: i == 1)
s.text(x + 18, y2 + 15, "≠", size=20, color="red")
x = matrix(s, x + 36, y2 - 30, [[v] for v in CX], "Cx", hl=lambda i, j: i == 1)
s.text(x + 16, y2 + 15, "three matrix-vector products: 3n² multiplications instead of n³", anchor="start", size=12, color="gray")
s.save("img/check.svg")
print("AB", AB, "Bx", BX, "ABx", ABX, "Cx", CX)

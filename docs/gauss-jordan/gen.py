"""Gauss-Jordan on a 3 x 3 system: the augmented matrix after each pivot column."""
import sys
from fractions import Fraction as F
sys.path.insert(0, "../tools")
from svg import SVG
M = [[F(2), F(1), F(-1), F(8)], [F(-3), F(-1), F(2), F(-11)], [F(-2), F(1), F(2), F(-3)]]
states = [("start", [r[:] for r in M], None)]
row = 0
for col in range(3):
    best = max(range(row, 3), key=lambda i: abs(M[i][col]))
    M[row], M[best] = M[best], M[row]
    p = M[row][col]; M[row] = [v / p for v in M[row]]
    for i in range(3):
        if i != row: f = M[i][col]; M[i] = [a - f * b for a, b in zip(M[i], M[row])]
    states.append((f"column {col + 1}", [r[:] for r in M], (row, col)))
    row += 1
fmt = lambda v: str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"
CW, RH = 46, 24
W = len(states) * (4 * CW + 40) + 20
s = SVG(W, 3 * RH + 60)
for k, (title, Mk, piv) in enumerate(states):
    x0 = 20 + k * (4 * CW + 40)
    s.text(x0 + 2 * CW, 18, title, size=12, color="gray")
    s.line(x0 + 3 * CW + 2, 26, x0 + 3 * CW + 2, 26 + 3 * RH, color="gray", arrow=False)
    for i in range(3):
        for j in range(4):
            hl = piv is not None and (i, j) == piv
            s.text(x0 + j * CW + CW / 2, 26 + i * RH + 17, fmt(Mk[i][j]), size=13, color="red" if hl else ("blue" if piv is not None and j == piv[1] else "black"))
s.text(20, 3 * RH + 50, "after each column: pivot (red) scaled to 1, the rest of its column (blue) eliminated; the last column is the solution", anchor="start", size=12, color="gray")
s.save("img/steps.svg")
print([fmt(r[3]) for r in M])

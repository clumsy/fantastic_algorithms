"""Three receipts from a café, coffee, cake, juice and the price, and the same lines after each of the three is cleared from
all lines but one (its number there in red)."""
import sys
from fractions import Fraction as F
sys.path.insert(0, "../tools")
from svg import SVG
M = [[F(1), F(1), F(1), F(9)], [F(2), F(1), F(0), F(10)], [F(1), F(3), F(2), F(19)]]      # coffee, cake, juice, price
states = [("receipts", [r[:] for r in M], None)]
row = 0
for col in range(3):
    best = row                                    # the numbers stay whole here, so there is no need to swap
    M[row], M[best] = M[best], M[row]
    p = M[row][col]; M[row] = [v / p for v in M[row]]
    for i in range(3):
        if i != row: f = M[i][col]; M[i] = [a - f * b for a, b in zip(M[i], M[row])]
    states.append((("coffee", "cake", "juice")[col], [r[:] for r in M], (row, col)))
    row += 1
fmt = lambda v: str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"
CW, RH = 34, 30
W = len(states) * (4 * CW + 26) - 6
s = SVG(W, 3 * RH + 40)
for k, (title, Mk, piv) in enumerate(states):
    x0 = 6 + k * (4 * CW + 26)
    s.text(x0 + 2 * CW, 20, title, size=19, color="gray")
    s.line(x0 + 3 * CW + 2, 32, x0 + 3 * CW + 2, 32 + 3 * RH, color="gray", arrow=False)
    for i in range(3):
        for j in range(4):
            hl = piv is not None and (i, j) == piv
            s.text(x0 + j * CW + CW / 2, 32 + i * RH + 21, fmt(Mk[i][j]).replace("-", "\u2212"), size=19, color="red" if hl else ("blue" if piv is not None and j == piv[1] else "black"))
s.save("img/steps.svg")
assert [r[3] for r in M] == [3, 4, 2]

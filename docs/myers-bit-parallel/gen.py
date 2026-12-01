import sys
sys.path.insert(0, "../tools")
from svg import SVG

P, T = "kitten", "sitting"
m, n = len(P), len(T)
D = [[0] * (n + 1) for _ in range(m + 1)]
for i in range(m + 1): D[i][0] = i
for j in range(n + 1): D[0][j] = j
for i in range(1, m + 1):
    for j in range(1, n + 1):
        D[i][j] = min(D[i - 1][j] + 1, D[i][j - 1] + 1, D[i - 1][j - 1] + (P[i - 1] != T[j - 1]))

CW = 34
X0, Y0 = 60, 50
s = SVG(X0 + (n + 1) * CW + 170, Y0 + (m + 1) * CW + 30)
for j, ch in enumerate("ε" + T):
    s.text(X0 + j * CW + CW / 2, Y0 - 12, ch, italic=True)
COL = 4
for i, ch in enumerate("ε" + P):
    s.text(X0 - 12, Y0 + i * CW + CW / 2 + 5, ch, italic=True, anchor="end")
    for j in range(n + 1):
        on = j == COL
        s.rect(X0 + j * CW, Y0 + i * CW, CW, CW, stroke="blue" if on else "black", sw=2 if on else 1)
        s.text(X0 + j * CW + CW / 2, Y0 + i * CW + CW / 2 + 5, D[i][j], color="blue" if on else "black")
# vertical deltas of column COL
xd = X0 + (n + 1) * CW + 30
s.text(xd + 40, Y0 - 12, f"deltas of column {COL}", size=12, italic=True)
for i in range(1, m + 1):
    d = D[i][COL] - D[i - 1][COL]
    sym = "+1" if d == 1 else "−1" if d == -1 else "0"
    col = "red" if d == 1 else "blue" if d == -1 else "gray"
    s.text(xd + 20, Y0 + i * CW + 5, sym, color=col, size=14)
pv = "".join("1" if D[i][COL] - D[i - 1][COL] == 1 else "0" for i in range(m, 0, -1))
mv = "".join("1" if D[i][COL] - D[i - 1][COL] == -1 else "0" for i in range(m, 0, -1))
s.text(xd, Y0 + (m + 1) * CW + 6, f"Pv = {pv}", anchor="start", size=13, color="red")
s.text(xd, Y0 + (m + 1) * CW + 24, f"Mv = {mv}", anchor="start", size=13, color="blue")
s.save("img/table.svg")
print("distance", D[m][n], "col", [D[i][COL] for i in range(m + 1)], pv, mv)

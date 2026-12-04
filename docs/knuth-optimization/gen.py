"""The DP table for merging 8 piles: each cell (i, j) shows opt(i, j), the best split; the windows
[opt(i, j-1), opt(i+1, j)] searched along one diagonal (outlined) overlap only at their ends."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

w = [7, 2, 9, 4, 3, 8, 1, 6]
n = len(w)
S = [0]
for x in w:
    S.append(S[-1] + x)
dp = [[0] * (n + 1) for _ in range(n + 1)]
opt = [[0] * (n + 1) for _ in range(n + 1)]
for i in range(n):
    opt[i][i + 1] = i + 1
win = {}
for L in range(2, n + 1):
    for i in range(0, n - L + 1):
        j = i + L
        lo, hi = max(i + 1, opt[i][j - 1]), min(j - 1, opt[i + 1][j])
        best, arg = None, lo
        for k in range(lo, hi + 1):
            v = dp[i][k] + dp[k][j]
            if best is None or v < best:
                best, arg = v, k
        dp[i][j] = best + S[j] - S[i]; opt[i][j] = arg; win[(i, j)] = (lo, hi)
C, X0, Y0 = 40, -20, 30
s = SVG(480, 364)
DIAG = 4
for i in range(n - 1):
    s.text(X0 + 2 * C - 14 + i * C, Y0 + i * C + C / 2 + 4, f"i={i}", size=10, color="gray", anchor="end")
for j in range(2, n + 1):
    s.text(X0 + j * C + C / 2, Y0 - 8, f"j={j}", size=10, color="gray")
for i in range(n):
    for j in range(i + 2, n + 1):
        x, y = X0 + j * C, Y0 + i * C
        on = j - i == DIAG
        s.rect(x, y, C, C, stroke="blue" if on else "#bbbbbb", fill="#dde6ff" if on else "none", sw=2 if on else 0.8)
        if j - i >= 2:
            s.text(x + C / 2, y + 17, opt[i][j], size=13, color="black")
            lo, hi = win[(i, j)]
            s.text(x + C / 2, y + 32, f"{lo}..{hi}", size=9, color="red" if on else "#999999")
tries_diag = sum(win[(i, i + DIAG)][1] - win[(i, i + DIAG)][0] + 1 for i in range(n - DIAG + 1))
s.text(14, 340, "each cell: the best split for piles i..j-1 (black) and the window searched (red)", size=11, color="gray", anchor="start")
s.text(14, 356, f"on the blue diagonal the windows overlap only at their ends: {tries_diag} tries, against {(n - DIAG + 1) * (DIAG - 1)} without them", size=11, color="gray", anchor="start")
s.save("img/table.svg")
print(dp[0][n], tries_diag)

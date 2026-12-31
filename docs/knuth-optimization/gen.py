"""table: all rows of eight piles. Each square shows the best cut and the cuts that were tried; along the blue diagonal they follow each other."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

w = [7, 2, 9, 4, 3, 8, 1, 6]
n = len(w)
S = [0]
for x in w: S.append(S[-1] + x)
cost, cut, tried = {}, {}, {}
for i in range(1, n + 1): cost[i, i] = 0; cut[i, i] = i
for length in range(2, n + 1):
    for i in range(1, n - length + 2):
        j = i + length - 1
        lo, hi = cut[i, j - 1], min(cut[i + 1, j], j - 1)
        k = min(range(lo, hi + 1), key=lambda k: cost[i, k] + cost[k + 1, j])
        assert cost[i, k] + cost[k + 1, j] == min(cost[i, q] + cost[q + 1, j] for q in range(i, j))
        cost[i, j] = cost[i, k] + cost[k + 1, j] + S[j] - S[i - 1]; cut[i, j] = k; tried[i, j] = (lo, hi)
assert [tried[i, i + 3] for i in range(1, 6)] == [(2, 3), (3, 3), (3, 5), (5, 5), (5, 6)]
C, X0, Y0 = 62, 84, 58
s = SVG(X0 + 7 * C + 12, Y0 + 7 * C + 10)
s.text(X0 + 3.5 * C, 20, Plain("up to pile"), size=19, color="gray"); s.text(X0 - 34, 42, Plain("from pile"), size=19, color="gray")
for j in range(2, n + 1): s.text(X0 + (j - 2) * C + C / 2, Y0 - 10, Plain(str(j)), size=20, color="gray")
for i in range(1, n):
    s.text(X0 + (i - 1) * C - 16, Y0 + (i - 1) * C + C / 2 + 7, Plain(str(i)), size=20, color="gray")
    for j in range(i + 1, n + 1):
        x, y = X0 + (j - 2) * C, Y0 + (i - 1) * C; on = j - i == 3; lo, hi = tried[i, j]
        s.rect(x, y, C, C, stroke="blue" if on else "#bbbbbb", fill="#dde6ff" if on else "none", sw=2 if on else 1)
        s.text(x + C / 2, y + 28, Plain(str(cut[i, j])), size=22)
        s.text(x + C / 2, y + 51, Plain(str(lo) if lo == hi else f"{lo} to {hi}"), size=16, color="darkorange" if on else "gray")
s.save("img/table.svg")

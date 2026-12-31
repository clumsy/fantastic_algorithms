"""steps: the hours of four friends for four jobs, after taking away the smallest number of each row, and then of each
column; the four chosen zeros in red."""
import itertools, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

C = [[9, 2, 7, 8], [6, 4, 3, 7], [5, 8, 1, 8], [7, 6, 9, 4]]
rows = [min(r) for r in C]
A = [[v - m for v in r] for r, m in zip(C, rows)]
cols = [min(r[j] for r in A) for j in range(4)]
B = [[v - m for v, m in zip(r, cols)] for r in A]
best = min(itertools.permutations(range(4)), key=lambda p: sum(C[i][p[i]] for i in range(4)))
assert rows == [2, 3, 1, 4] and cols == [3, 0, 0, 0] and all(B[i][best[i]] == 0 for i in range(4)) and sum(rows) + sum(cols) == 13
W, X0 = 38, 58
s = SVG(660, 232)
def table(k, M, title, takes=None, chosen=False):
    x0 = X0 + k * 206
    s.text(x0 + 2 * W, 18, Plain(title), size=18, color="gray")
    for i in range(4):
        if k == 0: s.text(x0 - 8, 34 + i * W + W / 2 + 6, Plain(["Ann", "Bob", "Cleo", "Dan"][i]), size=18, anchor="end")
        if takes == "rows": s.text(x0 - 8, 34 + i * W + W / 2 + 6, Plain(f"\u2212{rows[i]}"), size=18, color="blue", anchor="end")
        for j in range(4):
            hot = chosen and best[i] == j
            s.rect(x0 + j * W, 34 + i * W, W, W, stroke="#bbbbbb", fill="#ffe5e5" if hot else "white")
            s.text(x0 + j * W + W / 2, 34 + i * W + W / 2 + 7, Plain(str(M[i][j])), size=19, color="red" if hot else "black")
    if takes == "cols": s.text(x0 + W / 2, 34 + 4 * W + 24, Plain(f"\u2212{cols[0]}"), size=18, color="blue")
table(0, C, "hours")
table(1, A, "rows", "rows")
table(2, B, "columns", "cols", True)
s.save("img/steps.svg")

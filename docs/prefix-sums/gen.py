"""sums: an array a, its prefix sums P underneath (one longer, starting at 0), and the range a[2..6) whose sum is
P[6] - P[2]. diff: adding 5 to a[1..4) and 2 to a[3..7) as four entries of a difference array, then one running sum."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

a = [3, -1, 4, 1, -5, 9, 2, 6]
P = [0]
for x in a: P.append(P[-1] + x)
l, r = 2, 6
assert P[r] - P[l] == sum(a[l:r]) == 9
C = 46
s = SVG(560, 330)
def row(y, vals, x0, label, hi=lambda i: None):
    s.text(x0 - 12, y + 19, label, size=13, color="gray", anchor="end")
    for i, v in enumerate(vals):
        col = hi(i)
        s.rect(x0 + i * C, y, C - 4, 28, stroke=col or "#bbbbbb", fill={"red": "#ffdede", "blue": "#dde6ff"}.get(col, "none"), sw=2 if col else 1)
        s.text(x0 + i * C + C / 2 - 2, y + 19, v, size=13)
        s.text(x0 + i * C + C / 2 - 2, y - 4, i, size=9, color="gray")
row(30, a, 100, "a", lambda i: "red" if l <= i < r else None)
row(86, P, 100 - C / 2, "P", lambda i: "blue" if i in (l, r) else None)
s.text(300, 140, f"a[2] + a[3] + a[4] + a[5] = P[6] − P[2] = {P[r]} − {P[l]} = {P[r] - P[l]}", size=13, color="gray")
# difference array
n, ups = 8, [(1, 4, 5), (3, 7, 2)]
D = [0] * (n + 1)
for L, R_, v in ups: D[L] += v; D[R_] -= v
out, run = [], 0
for i in range(n): run += D[i]; out.append(run)
direct = [0] * n
for L, R_, v in ups:
    for i in range(L, R_): direct[i] += v
assert out == direct == [0, 5, 5, 7, 2, 2, 2, 0]
row(196, D, 100, "D", lambda i: "red" if D[i] else None)
row(252, out, 100, "a", lambda i: None)
s.text(300, 190 - 12, "add 5 to a[1..4) and 2 to a[3..7): D[1] += 5, D[4] −= 5, D[3] += 2, D[7] −= 2", size=12, color="gray")
s.text(300, 306, "then a[i] = D[0] + … + D[i], one running sum", size=12, color="gray")
s.save("img/sums.svg")
print(P, D, out)

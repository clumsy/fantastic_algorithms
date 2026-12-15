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

# mile markers: the markers along a road are the prefix sums of the lengths between towns, and any trip's length
# is the marker where it ends minus the marker where it starts.
legs = [3, 5, 2, 6, 4, 7]
names = "ABCDEFG"
P = [0]
for v in legs: P.append(P[-1] + v)
assert P[5] - P[1] == sum(legs[1:5]) == 17
s = SVG(640, 200)
sc, X0, Y = 22, 30, 100
s.line(X0 - 10, Y, X0 + P[-1] * sc + 10, Y, color="black", arrow=False, sw=3)
s.rect(X0 + P[1] * sc, Y - 6, (P[5] - P[1]) * sc, 12, stroke="none", fill="#dde6ff")
s.line(X0 + P[1] * sc, Y, X0 + P[5] * sc, Y, color="blue", arrow=False, sw=3)
for i, p in enumerate(P):
    x = X0 + p * sc
    s.rect(x - 14, Y - 50, 28, 22, stroke="darkgreen", fill="white", sw=1.5)
    s.text(x, Y - 34, p, size=13, color="darkgreen")
    s.line(x, Y - 28, x, Y, color="darkgreen", arrow=False)
    s.circle(x, Y, 4, stroke="black", fill="white", sw=1.5)
    s.text(x, Y + 24, names[i], size=14, italic=True)
    if i: s.text(X0 + (P[i - 1] + legs[i - 1] / 2) * sc, Y + 44, legs[i - 1], size=12, color="gray")
s.text(X0 + (P[1] + P[5]) / 2 * sc, Y - 64, f"B to F: {P[5]} − {P[1]} = {P[5] - P[1]}, one subtraction", size=13, color="blue")
s.text(320, 186, "green signs: the distance from A, the prefix sums of the gray lengths", size=12, color="gray")
s.save("img/markers.svg")

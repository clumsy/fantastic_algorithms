"""grid: the sum of a square of a table from four totals that all start in the top left corner. markers: a road whose signs
are the prefix sums of the lengths between towns."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex, Plain

g = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
total = lambda r, c: sum(g[i][j] for i in range(r) for j in range(c))
want = sum(g[i][j] for i in (1, 2) for j in (1, 2))
assert (total(3, 3), total(1, 3), total(3, 1), total(1, 1)) == (45, 6, 12, 1) and want == 45 - 6 - 12 + 1 == 28
s = SVG(640, 168)
C, W = 32, 132
parts = [("", want, lambda i, j: i and j, "red"), ("=", total(3, 3), lambda i, j: True, "blue"), ("−", total(1, 3), lambda i, j: i == 0, "blue"),
         ("−", total(3, 1), lambda i, j: j == 0, "blue"), ("+", total(1, 1), lambda i, j: i == j == 0, "blue")]
for k, (sign, v, on, col) in enumerate(parts):
    X0 = 8 + k * W
    if sign: s.text(X0 - 17, 66, Plain(sign), size=24)
    for i in range(3):
        for j in range(3):
            hot = on(i, j)
            s.rect(X0 + j * C, 10 + i * C, C - 2, C - 2, stroke=col if hot else "#cccccc", fill=({"red": "#ffdede", "blue": "#dde6ff"}[col]) if hot else "none", sw=1.4 if hot else 1)
            s.text(X0 + j * C + C / 2 - 1, 10 + i * C + 21, Plain(str(g[i][j])), size=17, color="black" if hot else "#999999")
    s.text(X0 + 1.5 * C - 1, 144, Plain(str(v)), size=22, color=col)
s.save("img/grid.svg")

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
    s.rect(x - 16, Y - 52, 32, 24, stroke="darkgreen", fill="white", sw=1.5)
    s.text(x, Y - 34, p, size=16, color="darkgreen")
    s.line(x, Y - 28, x, Y, color="darkgreen", arrow=False)
    s.circle(x, Y, 4, stroke="black", fill="white", sw=1.5)
    s.text(x, Y + 26, names[i], size=18, italic=True)
    if i: s.text(X0 + (P[i - 1] + legs[i - 1] / 2) * sc, Y + 50, legs[i - 1], size=16, color="gray")
s.text(X0 + (P[1] + P[5]) / 2 * sc, Y - 66, f"B to F: {P[5]} − {P[1]} = {P[5] - P[1]}", size=18, color="blue")
s.text(320, 186, Tex("green signs: distance from $A$"), size=16, color="gray")
s.save("img/markers.svg")

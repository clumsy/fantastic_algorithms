"""The coefficients of (1 - x)(1 - x^2)(1 - x^3)... up to x^60, multiplied out: all zero except +1 or -1 at the
generalised pentagonal numbers 0, 1, 2, 5, 7, 12, 15, 22, 26, 35, 40, 51, 57, in signs + - - + + - - ..."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

N = 60
c = [1] + [0] * N
for k in range(1, N + 1):                      # multiply by (1 - x^k), truncated at x^N
    for n in range(N, k - 1, -1):
        c[n] -= c[n - k]
s = SVG(520, 222)
X = lambda n: 30 + n * 7.6
Y0 = 100
s.line(X(0) - 6, Y0, X(N) + 6, Y0, color="gray", arrow=False)
for n in range(0, N + 1, 10):
    s.text(X(n), Y0 + 92, n, size=10, color="#aaaaaa")
    s.line(X(n), Y0 + 76, X(n), Y0 + 81, color="#aaaaaa", arrow=False)
for n, v in enumerate(c):
    if v:
        col = "blue" if v > 0 else "red"
        s.line(X(n), Y0, X(n), Y0 - 50 * v, color=col, arrow=False, sw=3)
        s.text(X(n), Y0 - 50 * v - (6 if v > 0 else -16), n, size=11, color=col)
s.line(X(0), Y0 + 76, X(N), Y0 + 76, color="#aaaaaa", arrow=False)
s.text(X(N / 2), 216, "coefficient of xⁿ in (1 − x)(1 − x²)(1 − x³)…: blue +1, red −1", size=12, color="gray")
assert [n for n, v in enumerate(c) if v] == [0, 1, 2, 5, 7, 12, 15, 22, 26, 35, 40, 51, 57]
s.save("img/pentagonal.svg")

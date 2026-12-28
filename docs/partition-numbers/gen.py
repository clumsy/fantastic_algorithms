"""The coefficients of (1 - x)(1 - x^2)(1 - x^3)... up to x^40, multiplied out: all zero except +1 or -1 at the
generalised pentagonal numbers 0, 1, 2, 5, 7, 12, 15, 22, 26, 35, 40, in signs + - - + + - - ..."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

N = 40
c = [1] + [0] * N
for k in range(1, N + 1):                      # multiply by (1 - x^k), truncated at x^N
    for n in range(N, k - 1, -1):
        c[n] -= c[n - k]
assert [n for n, v in enumerate(c) if v] == [0, 1, 2, 5, 7, 12, 15, 22, 26, 35, 40]
s = SVG(470, 176)
X = lambda n: 18 + n * 10.8
Y0 = 78
s.line(X(0) - 8, Y0, X(N) + 8, Y0, color="gray", arrow=False)
for n, v in enumerate(c):
    if v:
        col = "blue" if v > 0 else "red"
        s.line(X(n), Y0, X(n), Y0 - 44 * v, color=col, arrow=False, sw=3.5)
        s.text(X(n), Y0 - 44 * v - (8 if v > 0 else -18), Plain(str(n)), size=16, color=col)
s.text(X(N / 2), 168, Plain("blue: plus, red: minus, nothing elsewhere"), size=16, color="gray")
s.save("img/pentagonal.svg")

# The five sets of different piles with 7 stones in all, as rows of stones. Franklin's move pairs 7 with 6 + 1 and
# 5 + 2 with 4 + 2 + 1: the red stone goes from the end of the first row to a new last row, or back. 4 + 3 stays alone.
def move(a):
    s, t = a[-1], 1
    while t < len(a) and a[t] == a[t - 1] - 1:
        t += 1
    if s <= t:
        b = a[:-1]
        return [v + (i < s) for i, v in enumerate(b)] if len(b) >= s else None
    b = [v - (i < t) for i, v in enumerate(a)]
    return b + [t] if b[-1] > t else None


assert move([7]) == [6, 1] and move([6, 1]) == [7] and move([5, 2]) == [4, 2, 1] and move([4, 2, 1]) == [5, 2] and move([4, 3]) is None
s = SVG(470, 250)
D, r = 20, 8


def stones(x, y, rows, red=None):
    for i, n in enumerate(rows):
        for j in range(n):
            c = "red" if (i, j) == red else "blue"
            s.circle(x + j * D, y + i * D, r, stroke=c, fill="#ffd6d6" if c == "red" else "#dfe6ff")


def pair(y, a, b, ta, tb):
    stones(24, y, a, (0, a[0] - 1))
    stones(262, y, b, (len(b) - 1, 0))
    h = max(len(a), len(b))
    s.text(14, y + (h - 1) * D + 30, Plain(ta), size=16, anchor="start")
    s.text(252, y + (h - 1) * D + 30, Plain(tb), size=16, anchor="start")
    s.line(196, y, 236, y, color="gray", arrow=True)
    s.line(236, y + 8, 196, y + 8, color="gray", arrow=True)


pair(18, [7], [6, 1], "7, add", "6 + 1, subtract")
pair(98, [5, 2], [4, 2, 1], "5 + 2, subtract", "4 + 2 + 1, add")
stones(24, 202, [4, 3])
s.text(120, 217, Plain("4 + 3, subtract: no partner"), size=16, color="red", anchor="start")
s.save("img/pairs.svg")

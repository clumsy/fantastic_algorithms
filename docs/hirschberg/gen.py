"""grid: TEAM and STREAM. The way crosses the middle line at the orange point; the two rectangles that are left are light blue."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

A, B = "TEAM", "STREAM"


def last_row(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1): new.append(min(row[j] + 1, new[-1] + 1, row[j - 1] + (x != y)))
        row = new
    return row


F, K = last_row(A[:2], B), last_row(A[2:][::-1], B[::-1])[::-1]
assert F == [2, 2, 2, 2, 2, 3, 4] and K == [4, 3, 2, 1, 0, 1, 2] and min(range(7), key=lambda k: F[k] + K[k]) == 4
WAY = [(0, 0), (0, 1), (1, 2), (1, 3), (2, 4), (3, 5), (4, 6)]                       # rows and columns done
assert sum(not (r1 > r0 and c1 > c0 and A[r0] == B[c0]) for (r0, c0), (r1, c1) in zip(WAY, WAY[1:])) == 2
C, X0, Y0 = 56, 44, 36
s = SVG(X0 + 6 * C + 14, Y0 + 4 * C + 10)
X = lambda c: X0 + c * C; Y = lambda r: Y0 + r * C
s.rect(X(0), Y(0), 4 * C, 2 * C, stroke="none", fill="#dde6ff"); s.rect(X(4), Y(2), 2 * C, 2 * C, stroke="none", fill="#dde6ff")
for r in range(5): s.line(X(0), Y(r), X(6), Y(r), color="darkorange" if r == 2 else "#bbbbbb", dash=r == 2, arrow=False, sw=2.4 if r == 2 else 1)
for c in range(7): s.line(X(c), Y(0), X(c), Y(4), color="#bbbbbb", arrow=False)
for c, x in enumerate(B): s.text(X(c) + C / 2, 24, Plain(x), size=22)
for r, x in enumerate(A): s.text(22, Y(r) + C / 2 + 8, Plain(x), size=22)
s.path("M" + " L".join(f"{X(c)},{Y(r)}" for r, c in WAY), color="blue", arrow=False, sw=4)
s.circle(X(4), Y(2), 8, stroke="darkorange", fill="darkorange")
s.save("img/grid.svg")

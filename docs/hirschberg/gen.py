"""Hirschberg on DYNAMIC against DRAMATIC: the edit distance grid, the rectangles of the
subproblems (shaded by depth), the split points in red and the alignment path in blue."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

A, B = "DYNAMIC", "DRAMATIC"


def last_row(a, b):
    prev = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        cur = [i] + [0] * len(b)
        for j in range(1, len(b) + 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] != b[j - 1]))
        prev = cur
    return prev


splits, rects = [], []


def hb(a, b, r0, c0, depth):
    rects.append((r0, r0 + len(a), c0, c0 + len(b), depth))
    if not a:
        return [("-", y) for y in b]
    if not b:
        return [(x, "-") for x in a]
    if len(a) == 1:
        at = b.find(a) if a in b else 0
        return [(a, y) if j == at else ("-", y) for j, y in enumerate(b)]
    mid = len(a) // 2
    F, Bk = last_row(a[:mid], b), last_row(a[mid:][::-1], b[::-1])
    k = min(range(len(b) + 1), key=lambda j: (F[j] + Bk[len(b) - j], j))
    splits.append((r0 + mid, c0 + k, depth))
    return hb(a[:mid], b[:k], r0, c0, depth + 1) + hb(a[mid:], b[k:], r0 + mid, c0 + k, depth + 1)


P = hb(A, B, 0, 0, 0)
# the path through the grid: (row, column) after each column of the alignment
path, i, j = [(0, 0)], 0, 0
for x, y in P:
    i += x != "-"; j += y != "-"
    path.append((i, j))
cost = sum(x != y for x, y in P)

S, L, T = 30, 60, 40
gx = lambda j: L + j * S
gy = lambda i: T + i * S
s = SVG(480, T + len(A) * S + 80)
shades = ["#f3f3f3", "#e6e6e6", "#d9d9d9", "#cccccc"]
for r0, r1, c0, c1, d in rects:
    if r1 > r0 and c1 > c0:
        s.rect(gx(c0), gy(r0), (c1 - c0) * S, (r1 - r0) * S, stroke="#999999", fill=shades[min(d, 3)], sw=1)
for i in range(len(A) + 1):
    s.line(gx(0), gy(i), gx(len(B)), gy(i), color="#dddddd", arrow=False, sw=0.5)
for j in range(len(B) + 1):
    s.line(gx(j), gy(0), gx(j), gy(len(A)), color="#dddddd", arrow=False, sw=0.5)
for j, ch in enumerate(B):
    s.text(gx(j) + S / 2, T - 10, ch, size=14)
for i, ch in enumerate(A):
    s.text(L - 14, gy(i) + S / 2 + 5, ch, size=14)
s.path("M" + " L".join(f"{gx(j)},{gy(i)}" for i, j in path), color="blue", arrow=False, sw=2.5)
for r, c, d in splits:
    s.circle(gx(c), gy(r), 5 if d == 0 else 3.5, stroke="red", fill="red")
s.text(14, T + len(A) * S + 24, f"edit distance {cost}; the first split (large dot) crosses the middle row at column {splits[0][1]}", anchor="start", size=11, color="gray")
s.text(14, T + len(A) * S + 40, "each shaded box is a subproblem, darker when deeper in the recursion", anchor="start", size=11, color="gray")
for r, row in enumerate((P and [x for x, _ in P], [y for _, y in P])):
    for k, ch in enumerate(row):
        s.text(L + 30 + k * 18, T + len(A) * S + 60 + 16 * r, ch, size=13, color="black" if P[k][0] == P[k][1] else "red")
s.save("img/grid.svg")
print(cost, splits[0], P)

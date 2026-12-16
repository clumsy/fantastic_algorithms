"""A binary min-heap of 10 keys drawn as a tree and as the array it is stored in, with the sift-up path of a new
key 3 marked: it starts at index 10, compares with its parents at 4, 1 and 0, and stops below the root."""
import sys
sys.path.insert(0, "../tools")
import svg
from svg import SVG
svg.COLORS["green"] = "#2a8a2a"

a = [1, 4, 2, 7, 5, 6, 9, 8, 10, 12]
x = 3
b = a + [x]
path, i = [], len(b) - 1
while i > 0 and b[(i - 1) // 2] > b[i]:
    p = (i - 1) // 2; path.append((i, p)); b[i], b[p] = b[p], b[i]; i = p
assert b[0] == 1 and i == 1, (b, i)
assert all(b[j] >= b[(j - 1) // 2] for j in range(1, len(b)))
n = len(a) + 1
def pos(j):
    d = (j + 1).bit_length() - 1; k = j + 1 - (1 << d)
    return 30 + (k + 0.5) * 520 / (1 << d), 30 + d * 62
s = SVG(600, 330)
moved = {len(a)} | {p for _, p in path}
for j in range(1, n):
    (x1, y1), (x2, y2) = pos((j - 1) // 2), pos(j)
    on = any(j == c for c, _ in path)
    s.line(x1, y1 + 16, x2, y2 - 16, color="red" if on else "black", arrow=False, sw=2 if on else 1)
for j in range(n):
    cx, cy = pos(j)
    new = j == len(a)
    s.circle(cx, cy, 16, stroke="red" if j in moved else "black", sw=2 if j in moved else 1, dash=new)
    s.text(cx, cy + 5, a[j] if j < len(a) else x, size=14, color="red" if new else "black")
    s.text(cx + 20, cy - 12, j, size=10, color="gray", anchor="start")
# the array
C = 40
for j in range(n):
    X = 80 + j * C
    s.rect(X, 270, C - 2, 28, stroke="red" if j in moved else "#bbbbbb", fill="none", sw=2 if j in moved else 1, dash=j == len(a))
    s.text(X + C / 2 - 1, 289, a[j] if j < len(a) else x, size=13, color="red" if j == len(a) else "black")
    s.text(X + C / 2 - 1, 314, j, size=10, color="gray")
for c, p in path:
    s.path(f"M{80 + c * C + C / 2 - 1},268 C{80 + c * C + C / 2},245 {80 + p * C + C / 2},245 {80 + p * C + C / 2 - 1},268", color="red")
s.text(60, 289, "a:", size=13, color="gray", anchor="end")
print(path, b)
s.save("img/siftup.svg")

# promotions: the heap as an organisation in which every boss outranks (is smaller than) their staff. When the top
# leaves, the better of the two deputies steps up, then the better of that deputy's staff, down to the bottom; the
# last-hired person (the last array item) fills the one desk left empty.
h = a[:]                                   # the heap of the figure above, before the insert
hole, moves = 0, []
while 2 * hole + 1 < len(h):
    c = 2 * hole + 1
    if c + 1 < len(h) and h[c + 1] < h[c]: c += 1
    moves.append((c, hole)); h[hole] = h[c]; hole = c
last = len(a) - 1
if hole != last:
    h[hole] = h[last]
h = h[:last]
# the result is a heap holding the original keys but the minimum
assert all(h[(i - 1) // 2] <= h[i] for i in range(1, len(h))) and sorted(h) == sorted(a)[1:]
assert [a[c] for c, _ in moves] == [2, 6]
import math
p = SVG(640, 270)
def tp(i, n=len(a)):
    d = int(math.log2(i + 1)); j = i - (2 ** d - 1); w = 600 / 2 ** d
    return 20 + w * (j + 0.5), 36 + d * 62
for i in range(1, len(a)):
    p.line(*tp((i - 1) // 2), *tp(i), color="gray", arrow=False)
on = {c for c, _ in moves}
for i, v in enumerate(a):
    x, y = tp(i)
    col = "red" if i == 0 else "blue" if i in on else "darkorange" if i == last else "black"
    p.circle(x, y, 17, stroke=col, fill="white", sw=2.2 if col != "black" else 1.5)
    p.text(x, y + 6, v, size=17, color=col)
for c, par in moves:
    (x1, y1), (x2, y2) = tp(c), tp(par)
    p.path(f"M{x1 + 20},{y1 - 6} Q{(x1 + x2) / 2 + 40},{(y1 + y2) / 2} {x2 + 20},{y2 + 8}", color="blue", sw=1.8)
p.text(320, 256, "1 leaves: 2 steps up, then 6; the last hire, 12, takes the empty desk", size=16, color="gray")
p.save("img/promotion.svg")
print("promotion", moves, h)

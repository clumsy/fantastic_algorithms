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

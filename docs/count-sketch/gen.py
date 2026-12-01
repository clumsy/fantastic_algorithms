"""A Count Sketch of a small stream: 3 rows of 8 signed counters, and one query."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG
from hashes import hash32

W, D, SEED = 8, 3, 1
ITEMS = [("apple", 6), ("kiwi", 4), ("fig", 3), ("plum", 2), ("lime", 1), ("pear", 1), ("date", 1)]
Q = "kiwi"


def cell(i, item):
    h = hash32(item, SEED * 1000 + i)
    return h % W, (1 if h >> 31 else -1)


rows = [[0] * W for _ in range(D)]
for x, c in ITEMS:
    for i in range(D):
        b, sg = cell(i, x); rows[i][b] += sg * c
CW, CH, X0, Y0 = 40, 34, 70, 40
s = SVG(X0 + W * CW + 260, Y0 + D * CH + 70)
for c in range(W): s.text(X0 + c * CW + CW / 2, Y0 - 8, c, size=11, color="gray")
ests = []
for i in range(D):
    b, sg = cell(i, Q)
    s.text(X0 - 12, Y0 + i * CH + CH / 2 + 5, f"row {i + 1}", anchor="end", size=12, italic=True)
    for c in range(W):
        on = c == b
        s.rect(X0 + c * CW, Y0 + i * CH, CW, CH, stroke="red" if on else "black", sw=2 if on else 1)
        v = rows[i][c]
        s.text(X0 + c * CW + CW / 2, Y0 + i * CH + CH / 2 + 5, f"{v:+d}" if v else "0", color="red" if on else ("black" if v else "gray"))
    ests.append(sg * rows[i][b])
    s.text(X0 + W * CW + 16, Y0 + i * CH + CH / 2 + 5, f"sign {'+1' if sg > 0 else '−1'} × {rows[i][b]:+d} = {sg * rows[i][b]:+d}", anchor="start", size=13, color="red")
med = sorted(ests)[1]
s.text(X0, Y0 + D * CH + 30, f"estimate({Q}) = median({', '.join(f'{e:+d}' for e in ests)}) = {med}; true count {dict(ITEMS)[Q]}", anchor="start", size=13, color="red")
s.text(X0, Y0 + D * CH + 52, "stream: " + ", ".join(f"{x} ×{c}" for x, c in ITEMS), anchor="start", size=12, color="gray")
s.save("img/sketch.svg")
print(rows, ests, med)

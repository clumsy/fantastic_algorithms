"""The first 7 in a sorted list of 12 numbers, one row per test: what is still open (outlined), the place that is tested
(red if its number is at least 7, blue if not), and what is known already: less than 7 (blue) or at least 7 (red)."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

a = [1, 2, 4, 4, 6, 7, 7, 7, 9, 11, 12, 15]
rows, lo, hi = [], 0, len(a)
while lo < hi:
    mid = lo + (hi - lo) // 2; p = a[mid] >= 7
    rows.append((lo, hi, mid, p))
    if p: hi = mid
    else: lo = mid + 1
rows.append((lo, hi, None, None))
assert [m for _, _, m, _ in rows] == [6, 3, 5, 4, None] and lo == 5
C, X0 = 37.5, 10
s = SVG(470, 26 + 47 * len(rows))
for i in range(len(a)):
    s.text(X0 + i * C + C / 2 - 1.5, 15, Plain(str(i)), size=14, color="gray")
for r, (l, h, m, p) in enumerate(rows):
    y = 27 + r * 47
    for i, v in enumerate(a):
        fill = "#dde6ff" if i < l else "#ffdede" if i >= h else "none"
        s.rect(X0 + i * C, y, C - 3, 31, stroke="#bbbbbb", fill=fill)
        col = "red" if i == m and p else "blue" if i == m else "black" if l <= i < h else "#777777"
        s.text(X0 + i * C + C / 2 - 1.5, y + 22, Plain(str(v)), size=18, color=col)
        if i == m: s.rect(X0 + i * C - 1, y - 1, C - 1, 33, stroke=col, sw=2.5)
    if h > l: s.rect(X0 + l * C - 4, y - 5, (h - l) * C + 5, 41, stroke="black", dash=True)
s.save("img/steps.svg")

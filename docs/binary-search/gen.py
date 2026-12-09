"""lower_bound for x = 7 in a sorted array of 12 values, one row per step: the half-open range [lo, hi) still
unknown (outlined), the probe mid (red if a[mid] >= 7, blue if not), and the cells already known to be < 7
(blue fill) or >= 7 (red fill). It ends with lo = hi = 5, the first 7."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

a = [1, 2, 4, 4, 6, 7, 7, 7, 9, 11, 12, 15]
x = 7
rows, lo, hi = [], 0, len(a)
while lo < hi:
    mid = lo + (hi - lo) // 2; p = a[mid] >= x
    rows.append((lo, hi, mid, p))
    if p: hi = mid
    else: lo = mid + 1
rows.append((lo, hi, None, None))
assert lo == 5
C = 34
s = SVG(640, 30 + 44 * len(rows))
for r, (l, h, m, p) in enumerate(rows):
    y = 20 + r * 44
    for i, v in enumerate(a):
        known = "blue" if i < l else "red" if i >= h else None
        fill = {"blue": "#dde6ff", "red": "#ffdede"}.get(known, "none")
        s.rect(40 + i * C, y, C - 3, 28, stroke="#bbbbbb", fill=fill)
        col = "red" if i == m and p else "blue" if i == m else "black" if l <= i < h else "gray"
        s.text(40 + i * C + C / 2 - 1.5, y + 19, v, size=13, color=col)
        if i == m: s.rect(40 + i * C - 1, y - 1, C - 1, 30, stroke=col, sw=2)
    if h > l: s.rect(40 + l * C - 3, y - 4, (h - l) * C + 3, 36, stroke="black", dash=True)
    label = f"[{l}, {h})" + (f": a[{m}] = {a[m]} {'≥' if p else '<'} 7" if m is not None else f": empty, answer {l}")
    s.text(40 + 12 * C + 10, y + 19, label, size=12, color="gray", anchor="start")
s.save("img/steps.svg")
print(rows)

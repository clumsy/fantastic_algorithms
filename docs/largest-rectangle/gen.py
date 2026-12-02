"""A histogram and its largest rectangle."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG
H = [2, 1, 5, 6, 2, 3, 1, 3]
best = (0, 0, 0, 0)
for i in range(len(H)):
    m = 10 ** 9
    for j in range(i, len(H)):
        m = min(m, H[j]); best = max(best, (m * (j - i + 1), i, j + 1, m))
area, l, r, h = best
BW, S, X0, Y0 = 40, 30, 30, 20
s = SVG(X0 + len(H) * BW + 20, Y0 + 7 * S + 50)
for i, v in enumerate(H):
    s.rect(X0 + i * BW, Y0 + (7 - v) * S, BW, v * S, stroke="black", fill="#e8e8e8")
    s.text(X0 + i * BW + BW / 2, Y0 + 7 * S + 18, v, size=12, color="gray")
s.rect(X0 + l * BW, Y0 + (7 - h) * S, (r - l) * BW, h * S, stroke="red", fill="none", sw=2.5)
s.text(X0, Y0 + 7 * S + 40, f"largest rectangle: height {h} over bars {l} to {r - 1}, area {area}", anchor="start", size=12, color="red")
s.save("img/histogram.svg")
print(best)

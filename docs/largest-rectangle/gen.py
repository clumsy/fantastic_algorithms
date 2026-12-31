"""histogram: six houses and the largest banner that fits on their fronts."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

H = [3, 5, 6, 1, 4, 2]
area, l, r, h = max((min(H[i:j]) * (j - i), i, j, min(H[i:j])) for i in range(6) for j in range(i + 1, 7))
assert (area, l, r, h) == (10, 1, 3, 5)
BW, F, X0, Y0 = 72, 34, 14, 12
s = SVG(2 * X0 + 6 * BW, Y0 + 6 * F + 36)
top = lambda v: Y0 + (6 - v) * F
for i, v in enumerate(H):
    s.rect(X0 + i * BW, top(v), BW, v * F, fill="#eeeeee", sw=1.4)
    s.text(X0 + (i + 0.5) * BW, Y0 + 6 * F + 26, Plain(str(v)), size=20, color="gray")
s.rect(X0 + l * BW + 3, top(h) + 3, (r - l) * BW - 6, h * F - 6, stroke="blue", fill="#dde6ff", sw=3)
s.text(X0 + (l + r) / 2 * BW, top(h) + h * F / 2 + 8, Plain("5 × 2 = 10"), size=22, color="blue")
s.save("img/histogram.svg")

"""Main-Lorentz on 'abcababcabab': the split into halves u and v, and the squares that cross
the middle (found at this level, red) against those inside one half (found by the recursion)."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

s = "abcababcabab"
n, m = len(s), len(s) // 2
sq = [(i, l) for i in range(n) for l in range(1, (n - i) // 2 + 1) if s[i:i + l] == s[i + l:i + 2 * l]]
cross = [(i, l) for i, l in sq if i < m < i + 2 * l]
inside = [(i, l) for i, l in sq if not (i < m < i + 2 * l)]
C, X0 = 34, 30
sv = SVG(480, 178)
for k, ch in enumerate(s):
    sv.rect(X0 + k * C, 20, C, 30, stroke="black", fill="#dde6ff" if k < m else "#eeeeee")
    sv.text(X0 + k * C + C / 2, 41, ch, size=15)
    sv.text(X0 + k * C + C / 2, 64, k, size=9, color="gray")
sv.line(X0 + m * C, 10, X0 + m * C, 158, color="black", dash=True, arrow=False, sw=1.5)
sv.text(X0 + m * C / 2, 14, "u", size=13, color="blue", italic=True)
sv.text(X0 + m * C + (n - m) * C / 2, 14, "v", size=13, color="gray", italic=True)
y = 80
for i, l in sorted(cross, key=lambda t: (t[1], t[0])) + sorted(inside, key=lambda t: (t[1], t[0])):
    red = (i, l) in cross
    col = "red" if red else "#999999"
    sv.rect(X0 + i * C + 2, y, l * C - 4, 12, stroke=col, fill=col if red else "none")
    sv.rect(X0 + (i + l) * C + 2, y, l * C - 4, 12, stroke=col, fill=col if red else "none")
    y += 17
    if y > 262:
        break
sv.text(14, 174, f"{len(sq)} squares: {len(cross)} cross the middle (red, found by this level), {len(inside)} lie inside u or v (grey, found by recursion)", size=10, color="gray", anchor="start")
sv.save("img/split.svg")
print(len(sq), len(cross), len(inside))

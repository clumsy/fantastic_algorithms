"""split: MISSISSIPPI, cut after the fifth letter, and its five echoes. The two across the cut are orange."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

s = "MISSISSIPPI"
n, m = len(s), len(s) // 2
echoes = [(i, l) for i in range(n) for l in range(1, (n - i) // 2 + 1) if s[i:i + l] == s[i + l:i + 2 * l]]
across = [(i, l) for i, l in echoes if i < m < i + 2 * l]
assert across == [(1, 3), (2, 3)] and len(echoes) == 5
C, X0 = 48, 8
v = SVG(2 * X0 + n * C, 158)
for k, ch in enumerate(s):
    v.rect(X0 + k * C, 14, C, 44, stroke="#999999", fill="#dde6ff" if k < m else "none")
    v.text(X0 + k * C + C / 2, 45, Plain(ch), size=24)
for i, l in echoes:
    on = (i, l) in across; y = 70 + (30 * across.index((i, l)) if on else 60)
    for a in (i, i + l): v.rect(X0 + a * C + 4, y, l * C - 8, 18, stroke="darkorange" if on else "#999999", fill="#ffe2d9" if on else "#eeeeee", sw=2 if on else 1.4)
v.line(X0 + m * C, 4, X0 + m * C, 154, color="blue", dash=True, arrow=False, sw=2.4)
v.save("img/split.svg")

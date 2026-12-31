"""radix: the first five places of the strange clock, each with a 2, and what each is worth of the one before it."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

v = 2.0
for i in range(4, 0, -1): v = 2 + i / (2 * i + 1) * v
assert round(v, 3) == 3.098
C, GAP, X0 = 62, 48, 6
s = SVG(X0 * 2 + 5 * C + 4 * GAP + 28, 116)
for k in range(5):
    x = X0 + k * (C + GAP)
    s.rect(x, 30, C, 66, stroke="blue", fill="#dde6ff", sw=2); s.text(x + C / 2, 75, Plain("2"), size=34, color="blue")
    if k:
        m = x - GAP / 2
        s.text(m, 58, Plain(str(k)), size=20, color="darkorange"); s.line(m - 13, 65, m + 13, 65, color="darkorange", arrow=False, sw=1.8); s.text(m, 85, Plain(str(2 * k + 1)), size=20, color="darkorange")
s.text(X0 + 5 * C + 4 * GAP + 16, 72, Plain("…"), size=24, color="gray")
s.save("img/radix.svg")

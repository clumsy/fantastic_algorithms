"""slots: five slips on a shelf. Each group has a colour, and an arrow leads from the place where it belongs to where it lies."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

NUMBERS = [12, 17, 31, 14, 45]
at, free = {}, 0
for n in sorted(NUMBERS): p = max(n // 10, free); at[p] = n; free = p + 1
assert at == {1: 12, 2: 14, 3: 17, 4: 31, 5: 45}
COL = {1: ("blue", "#dde6ff"), 3: ("darkorange", "#ffe2d9"), 4: ("purple", "#f3e3f5")}
C, X0, Y0 = 74, 10, 66
s = SVG(X0 * 2 + 7 * C, 172)
for p in range(7):
    x = X0 + p * C; n = at.get(p); col, fill = COL[n // 10] if n else ("#aaaaaa", "white")
    s.rect(x + 3, Y0, C - 6, 58, stroke=col, fill=fill, sw=2 if n else 1.2)
    if n: s.text(x + C / 2, Y0 + 39, Plain(str(n % 10)), size=28, color=col)
    s.text(x + C / 2, Y0 + 86, Plain(str(p)), size=19, color="gray")
for home, start in ((3, 4), (4, 5)):
    a, b = X0 + home * C + C / 2 + 4, X0 + start * C + C / 2 - 4
    s.path(f"M{a},{Y0 - 6} C{a + 6},{Y0 - 48} {b - 6},{Y0 - 48} {b},{Y0 - 6}", color=COL[home][0], sw=2.4)
s.save("img/slots.svg")

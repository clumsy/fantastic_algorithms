"""line: seven squares to the right and three up, with what is left in the money box in each coloured square."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

DX, DY = 7, 3
row = box = 0
pts = [(0, 0, 0)]
for x in range(1, DX + 1):
    box += DY
    if 2 * box > DX: row += 1; box -= DX
    pts.append((x, row, box))
assert pts == [(0, 0, 0), (1, 0, 3), (2, 1, -1), (3, 1, 2), (4, 2, -2), (5, 2, 1), (6, 3, -3), (7, 3, 0)]
C, X0, Y0 = 64, 6, 6
s = SVG(2 * X0 + (DX + 1) * C, Y0 + (DY + 1) * C + 34)
Y = lambda y: Y0 + (DY - y) * C
on = {(x, y): b for x, y, b in pts}
for x in range(DX + 1):
    for y in range(DY + 1): s.rect(X0 + x * C, Y(y), C, C, stroke="#bbbbbb", fill="#dde6ff" if (x, y) in on else "white")
    s.text(X0 + (x + 0.5) * C, Y0 + (DY + 1) * C + 24, Plain(str(x)), size=18, color="gray")
s.line(X0 + C / 2, Y(0) + C / 2, X0 + (DX + 0.5) * C, Y(DY) + C / 2, color="darkorange", arrow=False, sw=3)
for (x, y), b in on.items():
    s.text(X0 + x * C + 15, Y(y) + (54 if b > 0 else 23), Plain(str(b).replace("-", "\u2212")), size=20, color="blue")
s.save("img/line.svg")

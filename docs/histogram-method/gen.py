"""grid: the room with three pillars. The towers go up from the last row, and the largest carpet is orange."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

ROOM = ["11011", "11110", "01111", "11111"]
up = [0] * 5
for row in ROOM: up = [u + 1 if x == "1" else 0 for u, x in zip(up, row)]
assert up == [1, 4, 3, 4, 2]
C, X0, Y0 = 62, 8, 8
s = SVG(X0 * 2 + 5 * C, Y0 + 4 * C + 38)
for r, row in enumerate(ROOM):
    for c, x in enumerate(row): s.rect(X0 + c * C, Y0 + r * C, C, C, stroke="#bbbbbb", fill="none" if x == "1" else "#888888")
for c, u in enumerate(up):
    s.rect(X0 + c * C + 10, Y0 + (4 - u) * C + 6, C - 20, u * C - 6, stroke="blue", fill="#dde6ff", sw=2)
    s.text(X0 + c * C + C / 2, Y0 + 4 * C + 28, u, size=22, color="blue")
s.rect(X0 + C + 2, Y0 + C + 2, 3 * C - 4, 3 * C - 4, stroke="darkorange", sw=4)
s.line(X0, Y0 + 4 * C, X0 + 5 * C, Y0 + 4 * C, arrow=False, sw=2)
s.save("img/grid.svg")

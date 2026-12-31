"""columns: the four shares of the post as bars, and the same pieces in four columns of equal height."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

SHARE = {"A": 10, "B": 40, "C": 30, "D": 20}
COL = {"A": ("#eeeeee", "black"), "B": ("#dde6ff", "blue"), "C": ("#ffe2d9", "darkorange"), "D": ("#f3e0ff", "purple")}
have, low, high, cols = dict(SHARE), ["A", "D"], ["B", "C"], {}
while low and high:                                      # in the order of the demo
    a, b = low.pop(), high.pop()
    cols[a] = [(a, have[a]), (b, 25 - have[a])]; have[b] -= 25 - have[a]
    (low if have[b] < 25 else high).append(b)
for x in low + high: cols[x] = [(x, have[x])]
assert cols == {"D": [("D", 20), ("C", 5)], "A": [("A", 10), ("C", 15)], "C": [("C", 10), ("B", 15)], "B": [("B", 25)]}
U, W, Y = 5.6, 52, 236
s = SVG(600, 270)
def piece(x, y, who, n):
    s.rect(x, y - n * U, W, n * U, stroke=COL[who][1], fill=COL[who][0], sw=1.6)
    s.text(x + W / 2, y - n * U / 2 + 7, Plain(str(n)), size=19, color=COL[who][1])
for i, x in enumerate("ABCD"):
    piece(16 + i * 62, Y, x, SHARE[x]); s.text(16 + i * 62 + W / 2, Y + 25, Plain(x), size=20, color=COL[x][1])
    y = Y
    for who, n in cols[x]: piece(342 + i * 62, y, who, n); y -= n * U
    s.text(342 + i * 62 + W / 2, Y + 25, Plain(x), size=20, color=COL[x][1])
s.line(6, Y - 25 * U, 268, Y - 25 * U, color="gray", dash=True, arrow=False, sw=1.8)
s.line(332, Y - 25 * U, 594, Y - 25 * U, color="gray", dash=True, arrow=False, sw=1.8)
s.line(280, Y - 70, 322, Y - 70, color="gray", sw=2)
s.save("img/columns.svg")

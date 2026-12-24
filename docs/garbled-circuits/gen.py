"""gate: an AND gate garbled. Left, its truth table on wire values; right, the same gate after garbling: every wire
value is replaced by a random label (A0, A1, ...), each row encrypts the output label under the two input labels,
and the rows are shuffled by the labels' pointer bits, so a row's position says nothing about the values."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

s = SVG(640, 220)
def table(x0, title, head, rows, colw, col="black"):
    s.text(x0 + sum(colw) / 2, 22, title, size=16, color="gray")
    y = 44
    x = x0
    for h, w in zip(head, colw):
        s.text(x + w / 2, y, h, size=15, color="gray"); x += w
    for r, row in enumerate(rows):
        y = 74 + r * 34; x = x0
        s.rect(x0, y - 22, sum(colw), 30, stroke="#bbbbbb", fill="white", sw=0.8)
        for v, w in zip(row, colw):
            s.text(x + w / 2, y, v, size=16, color=col); x += w
table(20, "truth table", [Tex("$a$"), Tex("$b$"), Tex("$a$ AND $b$")], [["0", "0", "0"], ["0", "1", "0"], ["1", "0", "0"], ["1", "1", "1"]], [50, 50, 80])
s.line(225, 120, 285, 120, color="gray", sw=1.5)
s.text(255, 108, "garble", size=14, color="gray")
table(300, "garbled table, rows shuffled", ["row"], [["E(A1, B0; C0)"], ["E(A0, B1; C0)"], ["E(A1, B1; C1)"], ["E(A0, B0; C0)"]], [320], col="#2962ff")
s.text(460, 210, "E(x, y; z): label z encrypted under labels x and y", size=13, color="gray")
s.save("img/gate.svg")

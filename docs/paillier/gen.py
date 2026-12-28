"""flow: Ann locks 3 as 53 and Bob locks 4 as 223, with the key 15; the server multiplies them on the clock with 225 hours
and gets 119, which Carol opens to find 7."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

n = 15
lock = lambda m, r: (1 + m * n) * pow(r, n, n * n) % (n * n)
assert (lock(3, 2), lock(4, 7)) == (53, 223) and 53 * 223 % 225 == 119
s = SVG(470, 220)
def box(x, y, w, h, lines, col, fill):
    s.rect(x, y, w, h, stroke=col, fill=fill, sw=1.5)
    for k, t in enumerate(lines):
        s.text(x + w / 2, y + h / 2 + 6 + (k - (len(lines) - 1) / 2) * 22, Plain(t), size=17, color=col)
box(6, 14, 116, 62, ["Ann has 3", "sends 53"], "blue", "#e8eeff")
box(6, 144, 116, 62, ["Bob has 4", "sends 223"], "blue", "#e8eeff")
box(172, 79, 132, 62, ["server", "multiplies"], "#555555", "#f2f2f2")
box(360, 79, 104, 62, ["Carol", "finds 7"], "darkgreen", "#e6f4e6")
s.line(122, 52, 172, 92, color="gray", sw=1.5)
s.line(122, 168, 172, 128, color="gray", sw=1.5)
s.line(304, 110, 360, 110, color="gray", sw=1.5)
s.text(331, 101, Plain("119"), size=16, color="gray")
s.save("img/flow.svg")

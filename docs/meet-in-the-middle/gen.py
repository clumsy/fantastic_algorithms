"""halves: all sums of the left and of the right pile, and the pair that makes 59."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

LEFT, RIGHT, AMOUNT = [14, 9, 21], [6, 17, 30], 59


def sums(pile):
    out = [0]
    for x in pile: out += [s + x for s in out]
    return sorted(out)


L, R = sums(LEFT), sums(RIGHT)
hits = [(a, b) for a in L for b in R if a + b == AMOUNT]
assert hits == [(23, 36)] and L == [0, 9, 14, 21, 23, 30, 35, 44] and R == [0, 6, 17, 23, 30, 36, 47, 53]
C, X0 = 58, 70
s = SVG(X0 + 8 * C + 8, 214)
a, b = L.index(23), R.index(36)
s.line(X0 + a * C + C / 2, 60, X0 + b * C + C / 2, 152, color="blue", arrow=False, sw=3)
for row, y, on, name in ((L, 14, a, "left"), (R, 150, b, "right")):
    s.text(X0 - 12, y + 30, Plain(name), size=20, color="gray", anchor="end")
    for k, v in enumerate(row):
        s.rect(X0 + k * C, y, C, 46, stroke="blue" if k == on else "#999999", fill="#dde6ff" if k == on else "white", sw=2.4 if k == on else 1.2)
        s.text(X0 + k * C + C / 2, y + 30, Plain(str(v)), size=21, color="blue" if k == on else "black")
s.text(X0 + (a + b + 1) * C / 2 + 20, 112, Plain("23 + 36 = 59"), size=20, color="blue", anchor="start")
s.save("img/halves.svg")

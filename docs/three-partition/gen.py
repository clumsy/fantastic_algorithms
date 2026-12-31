"""table: what the first and the second may carry, and after how many bags; the way to 4 and 4 is orange."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

BAGS = [4, 3, 2, 2, 1]
G = sum(BAGS) // 3
when = {(0, 0): 0}
for k, x in enumerate(BAGS, 1):
    for a, b in list(when):
        for q in ((a + x, b), (a, b + x)):
            if max(q) <= G: when.setdefault(q, k)
assert when[(4, 4)] == 4 and len(when) == 24
WAY = [(0, 0), (4, 0), (4, 2), (4, 4)]
CW, CH, X0, Y0 = 62, 44, 104, 44
s = SVG(X0 + 5 * CW + 8, Y0 + 5 * CH + 10)
X = lambda a: X0 + a * CW + CW / 2; Y = lambda b: Y0 + b * CH + CH / 2
for a in range(5):
    s.text(X(a), Y0 - 9, Plain(str(a)), size=17, color="gray")
    for b in range(5):
        on = (a, b) in WAY; w = when.get((a, b))
        s.rect(X0 + a * CW, Y0 + b * CH, CW, CH, stroke="#777777", fill="#ffe2d9" if on else "white" if w is not None else "#dddddd", sw=1.2)
        if w is not None: s.text(X(a) + 18, Y(b) + 16, Plain(str(w)), size=17, color="darkorange" if on else "black")
for b in range(5): s.text(X0 - 12, Y(b) + 6, Plain(str(b)), size=17, color="gray", anchor="end")
s.text(X0 + 2.5 * CW, 16, Plain("the first has"), size=16, color="gray"); s.text(X0 - 30, Y(2) + 6, Plain("second"), size=16, color="gray", anchor="end")
for (a, b), (c, d) in zip(WAY, WAY[1:]): s.line(X(a) - 6 + (8 if d == b else 0), Y(b) - 7 + (8 if c == a else 0), X(c) - 6 - (6 if d == b else 0), Y(d) - 7 - (6 if c == a else 0), color="darkorange", sw=3)
s.save("img/table.svg")

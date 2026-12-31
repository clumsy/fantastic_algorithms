"""boards: three rows of ten hooks at time 47, with slips for 49, 53, 75 and 283."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

NOW, SLIPS = 47, {"A": 49, "B": 53, "C": 75, "D": 283}


def place(t):                                     # the finest board on which all the digits before are right already
    b = next(b for b in range(3) if t // 10 ** (b + 1) == NOW // 10 ** (b + 1))
    return b, t // 10 ** b % 10


on = {place(t): n for n, t in SLIPS.items()}
assert on == {(0, 9): "A", (1, 5): "B", (1, 7): "C", (2, 2): "D"}
CW, X0, RH = 43, 94, 78
s = SVG(X0 + 10 * CW + 8, 3 * RH + 4)
for row, b in enumerate((2, 1, 0)):
    y = 8 + row * RH
    s.text(X0 - 12, y + 24, Plain(["ones", "tens", "hundreds"][b]), size=17, anchor="end")
    s.rect(X0, y, 10 * CW, 34, stroke="#777777", fill="#fafafa", sw=1.2)
    for k in range(10):
        x = X0 + k * CW + CW / 2; hot = NOW // 10 ** b % 10 == k
        if hot: s.rect(x - CW / 2, y, CW, 34, stroke="darkorange", fill="#ffe2d9", sw=2.2)
        s.text(x, y + 23, Plain(str(k)), size=18, color="darkorange" if hot else "gray")
        if (b, k) in on: s.line(x, y + 34, x, y + 42, color="blue", arrow=False, sw=1.8); s.rect(x - 14, y + 42, 28, 25, stroke="blue", fill="#dde6ff", sw=1.8); s.text(x, y + 61, Plain(on[(b, k)]), size=18, color="blue")
s.save("img/boards.svg")

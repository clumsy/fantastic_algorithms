"""solution: how 952 is made from 25, 50, 75, 100, 3 and 6. The given numbers are blue, the results in between stand under the signs."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

T = ("+", 25, ("×", ("÷", ("×", 75, 6), 50), ("+", 100, 3)))
val = lambda t: t if isinstance(t, int) else {"+": lambda a, b: a + b, "×": lambda a, b: a * b, "÷": lambda a, b: a // b}[t[0]](val(t[1]), val(t[2]))
assert val(T) == 952 and val(T[2]) == 927 and val(T[2][1]) == 9 and val(T[2][2]) == 103
pos, nxt = {}, [0]


def place(t, d, path):
    if isinstance(t, int): pos[path] = (nxt[0], d, t); nxt[0] += 1; return
    place(t[1], d + 1, path + "l"); place(t[2], d + 1, path + "r")
    pos[path] = ((pos[path + "l"][0] + pos[path + "r"][0]) / 2, d, t)


place(T, 0, "")
s = SVG(560, 372)
X = lambda p: 46 + 92 * pos[p][0]; Y = lambda p: 30 + 78 * pos[p][1]
for p in pos:
    if p: s.line(X(p[:-1]), Y(p[:-1]), X(p), Y(p), color="gray", arrow=False, sw=1.6)
for p, (_, _, t) in pos.items():
    x, y = X(p), Y(p)
    if isinstance(t, int): s.circle(x, y, 26, stroke="blue", fill="#dde6ff", sw=1.8); s.text(x, y + 7, Plain(str(t)), size=20, color="blue")
    else:
        sign = f"{val(t[1])} {t[0]} {val(t[2])}"
        s.rect(x - 52, y - 27, 104, 54, fill="white", sw=1.4)
        s.text(x, y - 6, Plain(sign), size=16, color="gray"); s.text(x, y + 19, Plain(str(val(t))), size=21)
s.save("img/solution.svg")

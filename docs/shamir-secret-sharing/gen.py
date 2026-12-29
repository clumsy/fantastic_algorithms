"""Three of five, drawn with ordinary numbers: the parabola 5 + x + x^2 starts at the secret 5 and gives five shares. Right:
with only the shares at places 1 and 2, a parabola fits for every secret."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

s = SVG(470, 262)


def panel(x0, wide, places, top, curves, shares, title):
    X = lambda x: x0 + x * wide / places
    Y = lambda y: 205 - y * 180 / top
    s.line(X(0), Y(0), X(places) + 8, Y(0), color="#bbbbbb", arrow=False)
    s.line(X(0), Y(0), X(0), Y(top) - 6, color="#bbbbbb", arrow=False)
    for f, col, sw in curves:
        pts = [(places * t / 60, f(places * t / 60)) for t in range(61)]
        s.path("M" + " L".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in pts if 0 <= y <= top), color=col, arrow=False, sw=sw)
    for x, y in shares:
        s.circle(X(x), Y(y), 5, stroke="blue", fill="blue")
        s.text(X(x) + (-9 if x > 2 else 9), Y(y) + (-7 if x > 2 else 17), Plain(str(y)), size=16, color="blue", anchor="end" if x > 2 else "start")
    for x in range(1, places + 1):
        s.text(X(x), Y(0) + 19, Plain(str(x)), size=14, color="gray")
    s.text(x0 + wide / 2, 252, Plain(title), size=16)
    return X, Y


f = lambda x: 5 + x + x * x
shares = [(x, f(x)) for x in range(1, 6)]
assert [y for _, y in shares] == [7, 11, 17, 25, 35]
X, Y = panel(36, 180, 5, 36, [(f, "blue", 2)], shares, "three points fix it")
s.circle(X(0), Y(5), 5, stroke="red", fill="red")
s.text(X(0) - 10, Y(5) + 5, Plain("5"), size=16, color="red", anchor="end")


def through(start):
    """the parabola from this start through the first two shares"""
    b = (start - 3) / 2
    a = 7 - start - b
    assert start + a + b == 7 and start + 2 * a + 4 * b == 11
    return lambda x: start + a * x + b * x * x


starts = (1, 5, 9, 13)
X, Y = panel(286, 170, 3, 18, [(through(v), "red" if v == 5 else "#999999", 1.6) for v in starts], shares[:2], "two fit every secret")
for v in starts:
    s.circle(X(0), Y(v), 4.5, stroke="red", fill="red" if v == 5 else "white")
    s.text(X(0) - 10, Y(v) + 5, Plain(str(v)), size=16, color="red" if v == 5 else "gray", anchor="end")
s.save("img/shares.svg")

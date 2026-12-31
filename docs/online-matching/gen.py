"""triangle: four guests who get choosier and four rooms. Left: always the last free room. Right: the order 2, 4, 1, 3."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

LIKES = {g: list(range(g, 5)) for g in range(1, 5)}


def day(order):
    got = {}
    for g, rooms in LIKES.items():
        free = [r for r in order if r in rooms and r not in got.values()]
        if free: got[g] = free[0]
    return got


A, B = day([4, 3, 2, 1]), day([2, 4, 1, 3])
assert A == {1: 4, 2: 3} and B == {1: 2, 2: 4, 3: 3}
s = SVG(560, 268)
for x0, got, title in ((24, A, "always the last free one"), (316, B, "in the order 2, 4, 1, 3")):
    Y = lambda k: 26 + (k - 1) * 58
    for g, rooms in LIKES.items():
        for r in rooms: s.line(x0 + 18, Y(g), x0 + 182, Y(r), color="blue" if got.get(g) == r else "#cccccc", arrow=False, sw=4 if got.get(g) == r else 1.2)
    for k in range(1, 5):
        on = k in got; s.circle(x0 + 18, Y(k), 18, stroke="blue" if on else "black", fill="#dde6ff" if on else "white", sw=2 if on else 1.4); s.text(x0 + 18, Y(k) + 7, Plain("ABCD"[k - 1]), size=19)
        on = k in got.values(); s.rect(x0 + 182, Y(k) - 18, 38, 36, stroke="blue" if on else "black", fill="#dde6ff" if on else "white", sw=2 if on else 1.4); s.text(x0 + 201, Y(k) + 7, Plain(str(k)), size=19)
    s.text(x0 + 110, 256, Plain(title), size=17, color="gray")
s.save("img/triangle.svg")

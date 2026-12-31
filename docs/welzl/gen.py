"""step: houses 1 to 5, the circle before house 4 came and the one after. circle: only the last circle, shown until the player has loaded."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

HOUSES = [(2, 5), (8, 5), (5, 3.5), (4, 9), (6, 6)]      # in hundreds of metres


def through(a, b, c):
    d = 2 * (a[0] * (b[1] - c[1]) + b[0] * (c[1] - a[1]) + c[0] * (a[1] - b[1])); q = [p[0] ** 2 + p[1] ** 2 for p in (a, b, c)]
    x = (q[0] * (b[1] - c[1]) + q[1] * (c[1] - a[1]) + q[2] * (a[1] - b[1])) / d; y = (q[0] * (c[0] - b[0]) + q[1] * (a[0] - c[0]) + q[2] * (b[0] - a[0])) / d
    return x, y, math.hypot(a[0] - x, a[1] - y)


old, new = (5, 5, 3), through(HOUSES[0], HOUSES[1], HOUSES[3])
far = lambda c, p: math.hypot(p[0] - c[0], p[1] - c[1])
assert [round(100 * far(old, p)) for p in HOUSES] == [300, 300, 150, 412, 141] and new[:2] == (5, 6) and round(100 * new[2]) == 316 and round(100 * far(new, HOUSES[4])) == 100 and all(far(new, p) <= new[2] + 1e-9 for p in HOUSES)
U = 38


def draw(name, both):
    w, ox = (420, 210 - 5 * U) if both else (300, 150 - 5 * U); X = lambda x: ox + x * U; Y = lambda y: 14 + (9.3 - y) * U
    s = SVG(w, 14 + 7.5 * U + 14)
    if both: s.circle(X(old[0]), Y(old[1]), old[2] * U, stroke="gray", dash=True, sw=1.6)
    s.circle(X(new[0]), Y(new[1]), new[2] * U, stroke="blue", sw=2.2)
    if both:
        s.line(X(new[0]), Y(new[1]), X(8), Y(5), color="darkorange", arrow=False, sw=2); s.text(X(6.35), Y(4.95), Plain("316"), size=17, color="darkorange")
        s.circle(X(old[0]), Y(old[1]), 4, stroke="gray", fill="gray"); s.circle(X(new[0]), Y(new[1]), 5, stroke="darkorange", fill="darkorange")
    for k, (x, y) in enumerate(HOUSES):
        edge = abs(far(new, (x, y)) - new[2]) < 1e-9; s.rect(X(x) - 7, Y(y) - 7, 14, 14, stroke="blue" if edge else "black", fill="blue" if edge else "white", sw=1.6)
        s.text(X(x) + (-17 if x < 4 else 17), Y(y) + (-8 if k != 2 else 6), Plain(str(k + 1)), size=18)
    s.save(f"img/{name}.svg")


draw("step", True)
draw("circle", False)

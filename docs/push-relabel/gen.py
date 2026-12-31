"""heights: one basin between spring and sea, at three moments: full at the bottom, one step up, and above the spring."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

U, B = 44, 218
s = SVG(560, 262)
Y = lambda h: B - h * U
for k, (h, water, run, title) in enumerate(((0, 5, "SA", "5 let in"), (1, 5, "AT", "3 to the sea"), (4, 2, "AS", "2 run back"))):
    x0 = 30 + k * 180; P = {"S": (x0 + 22, Y(3)), "A": (x0 + 78, Y(h)), "T": (x0 + 134, Y(0))}
    for i in range(5):
        s.line(x0, Y(i), x0 + 156, Y(i), color="#dddddd", arrow=False)
        if k == 0: s.text(12, Y(i) + 6, Plain(str(i)), size=16, color="gray")
    for a, b in (("S", "A"), ("A", "T")):
        (x1, y1), (x2, y2) = P[a], P[b]; hot = run in (a + b, b + a); back = run == b + a
        if back: x1, y1, x2, y2 = x2, y2, x1, y1
        n = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5; u, v = (x2 - x1) / n * 19, (y2 - y1) / n * 19
        s.line(x1 + u, y1 + v, x2 - u, y2 - v, color="blue" if hot else "#aaaaaa", arrow=hot, sw=3 if hot else 1.6)
    for n_, (x, y) in P.items():
        s.circle(x, y, 18, stroke="blue" if n_ == "A" else "black", fill="#dde6ff" if n_ == "A" else "white", sw=2); s.text(x, y + 7, Plain(n_), size=19)
    s.text(P["A"][0] + 26, P["A"][1] - 10, Plain(str(water)), size=20, color="blue"); s.text(x0 + 78, 254, Plain(title), size=17, color="gray")
s.save("img/heights.svg")

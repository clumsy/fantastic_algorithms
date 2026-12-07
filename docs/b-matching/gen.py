"""Tutte's gadget for one edge uv of weight w, with b(u) = 2 and b(v) = 1: copies u1, u2 and v1, and two
new vertices x and y. Left: uv not chosen, x matched to y (worth 4w), the copies stay free for other
edges. Right: uv chosen, x matched to a copy of u and y to a copy of v (worth 3w + 3w = 6w), using
one unit of each capacity."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

s = SVG(500, 210)


def node(x, y, label, dash=False, color="black"):
    s.circle(x, y, 15, stroke=color, fill="white", dash=dash)
    s.text(x, y + 5, label, size=13, italic=True, color=color, raw=True)


def sub(a, i): return f'{a}<tspan font-size="9" dy="3">{i}</tspan>'


for k, (title, chosen) in enumerate((("uv not chosen: 4w", False), ("uv chosen: 3w + 3w = 6w", True))):
    x0 = 20 + k * 250
    U = [(x0 + 30, 50), (x0 + 30, 130)]
    V = [(x0 + 200, 90)]
    X, Y = (x0 + 90, 90), (x0 + 145, 90)
    on = {("x", 0), ("y", 0)} if chosen else {("xy",)}
    for i, p in enumerate(U):
        m = chosen and i == 0
        s.line(*p, *X, color="red" if m else "gray", arrow=False, sw=3 if m else 1)
        s.text((p[0] + X[0]) / 2 - 12, (p[1] + X[1]) / 2 + (16 if i == 0 else -6), "3w", size=11, color="gray")
    s.line(*V[0], *Y, color="red" if chosen else "gray", arrow=False, sw=3 if chosen else 1)
    s.text((V[0][0] + Y[0]) / 2, V[0][1] - 8, "3w", size=11, color="gray")
    s.line(*X, *Y, color="gray" if chosen else "red", arrow=False, sw=1 if chosen else 3)
    s.text((X[0] + Y[0]) / 2, X[1] - 8, "4w", size=11, color="gray")
    for i, p in enumerate(U):
        node(*p, sub("u", i + 1), dash=not (chosen and i == 0), color="blue")
    node(*V[0], sub("v", 1), dash=not chosen, color="blue")
    node(*X, "x"); node(*Y, "y")
    s.text(x0 + 115, 180, title, size=13, color="red" if chosen else "black")
s.text(250, 204, "blue: copies of u (b(u) = 2) and of v (b(v) = 1); dashed: free for the other edges' gadgets", size=11, color="gray")
s.save("img/gadget.svg")

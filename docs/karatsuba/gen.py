"""Karatsuba on 1234 x 5678: three half-size products instead of four."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG
x, y = 1234, 5678
a, b, c, d = 12, 34, 56, 78
ac, bd, mid = a * c, b * d, (a + b) * (c + d)
s = SVG(640, 220)
rows = [
    ("x = 1234 = 12 · 100 + 34", "a = 12, b = 34", "black"),
    ("y = 5678 = 56 · 100 + 78", "c = 56, d = 78", "black"),
    (f"ac = 12 · 56 = {ac}", "product 1", "blue"),
    (f"bd = 34 · 78 = {bd}", "product 2", "blue"),
    (f"(a + b)(c + d) = 46 · 134 = {mid}", "product 3", "blue"),
    (f"ad + bc = {mid} − {ac} − {bd} = {mid - ac - bd}", "no new product", "gray"),
    (f"xy = {ac} · 10000 + {mid - ac - bd} · 100 + {bd} = {x * y}", "", "red"),
]
for i, (left, right, col) in enumerate(rows):
    s.text(30, 30 + i * 27, left, anchor="start", size=15, color=col)
    if right: s.text(470, 30 + i * 27, right, anchor="start", size=12, color="gray")
s.save("img/steps.svg")
print(ac, bd, mid, mid - ac - bd, x * y)

# the product as a rectangle: x = a | b and y = c | d cut the rectangle (a + b)(c + d) into four tiles. The corners
# ac and bd are needed anyway; the whole minus them is the two middle tiles together, ad + bc, without either one.
r = SVG(640, 300)
sx, sy, X0, Y0 = 4.4, 1.6, 60, 30
W1, W2, H1, H2 = a * sx, b * sx, c * sy, d * sy
tiles = [(0, 0, W1, H1, f"ac = {ac}", "blue", "#dde6ff"), (W1, 0, W2, H1, f"bc = {b * c}", "gray", "#eeeeee"),
         (0, H1, W1, H2, f"ad = {a * d}", "gray", "#eeeeee"), (W1, H1, W2, H2, f"bd = {bd}", "blue", "#dde6ff")]
for x_, y_, w_, h_, t, col, fill in tiles:
    r.rect(X0 + x_, Y0 + y_, w_, h_, stroke="black", fill=fill, sw=1.5)
    r.text(X0 + x_ + w_ / 2, Y0 + y_ + h_ / 2 + 5, t, size=13, color=col)
r.text(X0 + W1 / 2, Y0 - 8, "a = 12", size=12, color="gray"); r.text(X0 + W1 + W2 / 2, Y0 - 8, "b = 34", size=12, color="gray")
r.text(X0 - 8, Y0 + H1 / 2 + 4, "c = 56", size=12, color="gray", anchor="end"); r.text(X0 - 8, Y0 + H1 + H2 / 2 + 4, "d = 78", size=12, color="gray", anchor="end")
Xt = X0 + W1 + W2 + 30
r.text(Xt, 70, f"whole: (a + b)(c + d) = 46 · 134 = {mid}", size=13, anchor="start")
r.text(Xt, 100, f"minus the blue corners {ac} and {bd}", size=13, color="blue", anchor="start")
r.text(Xt, 130, f"leaves the gray tiles: ad + bc = {mid - ac - bd}", size=13, color="gray", anchor="start")
r.text(Xt, 170, "three products, ac, bd and the whole,", size=13, color="red", anchor="start")
r.text(Xt, 190, "instead of four", size=13, color="red", anchor="start")
assert a * d + b * c == mid - ac - bd
r.save("img/tiles.svg")

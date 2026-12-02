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

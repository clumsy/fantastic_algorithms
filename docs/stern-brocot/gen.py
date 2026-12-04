"""The top four levels of the Stern-Brocot tree, each fraction the mediant of its nearest
ancestors on either side, with the path to 3/5 (L R L) in red; 3/5 = [0; 1, 1, 2]."""
import sys
from fractions import Fraction
sys.path.insert(0, "../tools")
from svg import SVG

s = SVG(480, 290)
nodes = {}


def build(a, b, c, d, depth, x0, x1, path):
    m, n = a + c, b + d
    x, y = (x0 + x1) / 2, 25 + depth * 48
    nodes[path] = (m, n, x, y)
    if depth < 4:
        build(a, b, m, n, depth + 1, x0, x, path + "L")
        build(m, n, c, d, depth + 1, x, x1, path + "R")


build(0, 1, 1, 0, 0, 10, 470, "")
target = "LRL"
on = {target[:k] for k in range(len(target) + 1)}
for p, (m, n, x, y) in nodes.items():
    for ch in "LR":
        if p + ch in nodes:
            _, _, x2, y2 = nodes[p + ch]
            red = p in on and p + ch in on
            s.line(x, y + 11, x2, y2 - 11, color="red" if red else "#999999", arrow=False, sw=2 if red else 1)
            s.text((x + x2) / 2 + (-8 if ch == "L" else 8), (y + y2) / 2, ch, size=10, color="red" if red else "#bbbbbb")
for p, (m, n, x, y) in nodes.items():
    hit = p in on
    s.text(x, y + 5, f"{m}/{n}", size=13 if len(p) < 3 else 11, color="red" if p == target else ("black" if hit else "#555555"))
s.text(14, 268, "every positive fraction appears once, in lowest terms; the path to 3/5 is L R L, and 3/5 = [0; 1, 1, 2]:", size=11, color="gray", anchor="start")
s.text(14, 284, "runs of 0 R's, 1 L, 1 R, then 2 - 1 L's: the continued fraction with its last term reduced by one", size=11, color="gray", anchor="start")
s.save("img/tree.svg")

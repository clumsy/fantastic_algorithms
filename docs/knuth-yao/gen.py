"""The Knuth-Yao tree for the distribution a 3/8, b 2/8, c 2/8, d 1/8, in binary 0.011, 0.010, 0.010, 0.001.
Each random bit goes one level down. Level d has a leaf for every outcome whose d-th binary digit is 1, taken
from the left; the remaining nodes branch on. Here: no leaves at level 1, leaves a, b, c at level 2 and a, d
at level 3, so the expected number of bits is 2 * 3/4 + 3 * 1/4 = 2.25, against an entropy of 1.906."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

w, names, S = [3, 2, 2, 1], "abcd", 8
s = SVG(520, 250)
levels, internal = [], 1
r = w[:]
for d in range(1, 4):
    nodes = 2 * internal
    leaves = []
    for i in range(4):
        r[i] *= 2
        if r[i] >= S:
            r[i] -= S
            leaves.append(names[i])
    levels.append((nodes, leaves))
    internal = nodes - len(leaves)
assert levels == [(2, []), (4, ["a", "b", "c"]), (2, ["a", "d"])]
Y = lambda d: 30 + d * 65
root = (200, Y(0))
s.circle(*root, 6, stroke="black", fill="black")
pos = {(0, 0): root}
prev_internal = [root]
for d, (nodes, leaves) in enumerate(levels, start=1):
    xs = []
    for j, par in enumerate(prev_internal):
        spread = 120 / d
        xs += [(par[0] - spread / 2, Y(d)), (par[0] + spread / 2, Y(d))]
    nxt = []
    for j, (x, y) in enumerate(xs):
        par = prev_internal[j // 2]
        s.line(par[0], par[1] + 6, x, y - 12 if j < len(leaves) else y - 6, color="gray", arrow=False)
        s.text((par[0] + x) / 2 + (-8 if j % 2 == 0 else 8), (par[1] + y) / 2, j % 2, size=11, color="gray")
        if j < len(leaves):
            s.circle(x, y, 12, stroke="blue", fill="white")
            s.text(x, y + 5, leaves[j], size=14, italic=True, color="blue")
        else:
            s.circle(x, y, 6, stroke="black", fill="black")
            nxt.append((x, y))
    prev_internal = nxt
    s.text(20, Y(d) + 4, f"level {d}", size=11, color="gray", anchor="start")
x0 = 330
s.text(x0, 50, Tex("$a$  $3/8 = 0.011$"), size=13, anchor="start")
s.text(x0, 72, Tex("$b$  $2/8 = 0.010$"), size=13, anchor="start")
s.text(x0, 94, Tex("$c$  $2/8 = 0.010$"), size=13, anchor="start")
s.text(x0, 116, Tex("$d$  $1/8 = 0.001$"), size=13, anchor="start")
s.text(x0, 150, "level d has a leaf for each", size=12, color="gray", anchor="start")
s.text(x0, 168, "1 in the d-th binary digit", size=12, color="gray", anchor="start")
E = sum(d * len(lv) / 2 ** d for d, (_, lv) in enumerate(levels, start=1))
assert abs(E - 2.25) < 1e-12
s.text(x0, 200, f"average {E} random bits;", size=12, color="gray", anchor="start")
s.text(x0, 218, "entropy 1.906", size=12, color="gray", anchor="start")
H = -sum(x / S * math.log2(x / S) for x in w)
assert abs(H - 1.906) < 0.001
s.save("img/ddg.svg")

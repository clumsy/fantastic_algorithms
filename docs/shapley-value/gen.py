"""The Council of the European Economic Community in 1958: France, Germany and Italy 4 votes each, Belgium and the
Netherlands 2, Luxembourg 1, and 12 of the 17 votes needed. Gray bars: share of the votes; blue bars: the
Shapley-Shubik power index, the share of the 720 orders in which the member's vote turns a losing coalition
into a winning one. Luxembourg's vote never does."""
import itertools, sys
sys.path.insert(0, "../tools")
from svg import SVG

names = ["France", "Germany", "Italy", "Belgium", "Netherlands", "Luxembourg"]
w, q = [4, 4, 4, 2, 2, 1], 12
piv = [0] * 6
for order in itertools.permutations(range(6)):
    s = 0
    for i in order:
        if s < q <= s + w[i]: piv[i] += 1
        s += w[i]
power = [p / 720 for p in piv]
assert piv == [168, 168, 168, 108, 108, 0]
s = SVG(520, 230)
X0, BW = 40, 72
for k, (nm, wi, p) in enumerate(zip(names, w, power)):
    x = X0 + k * BW
    for j, (val, col) in enumerate(((wi / 17, "#999999"), (p, "blue"))):
        h = val * 520
        s.rect(x + j * 24, 180 - h, 22, h, stroke=col, fill=col)
        s.text(x + j * 24 + 11, 174 - h, f"{100 * val:.0f}%", size=10, color=col)
    s.text(x + 23, 198, nm, size=11)
s.text(X0, 224, "gray: share of the votes; blue: Shapley-Shubik power (quota 12 of 17)", size=11, color="gray", anchor="start")
s.save("img/eec.svg")

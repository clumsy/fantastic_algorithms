"""The Council of the European Economic Community in 1958: France, Germany and Italy 4 votes each, Belgium and the
Netherlands 2, Luxembourg 1, and 12 of the 17 votes needed. Grey bars: share of the votes; blue bars: the
Shapley-Shubik power index, the share of the 720 orders in which the member's vote turns a losing coalition
into a winning one. Luxembourg's vote never does."""
import itertools, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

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
s = SVG(470, 246)
X0, BW = 12, 76
for k, (nm, wi, p) in enumerate(zip(names, w, power)):
    x = X0 + k * BW
    for j, (val, col) in enumerate(((wi / 17, "#888888"), (p, "blue"))):
        h = val * 620
        s.rect(x + j * 33, 182 - h, 31, h, stroke=col, fill=col)
        s.text(x + j * 33 + 15.5, 176 - h, Plain(f"{100 * val:.0f}%"), size=14, color=col)
    s.text(x + 32, 202, Plain(nm), size=14)
s.text(120, 236, Plain("grey: votes"), size=16, color="#666666")
s.text(340, 236, Plain("blue: power"), size=16, color="blue")
s.save("img/eec.svg")

# The taxi: the road in three pieces of 6, 6 and 30 euros, each shared by those who are still in the car.
pieces = [(6, ["Ann", "Bob", "Carol"]), (6, ["Bob", "Carol"]), (30, ["Carol"])]
pays = {}
for cost, riders in pieces:
    for r in riders:
        pays[r] = pays.get(r, 0) + cost // len(riders)
assert pays == {"Ann": 2, "Bob": 5, "Carol": 35}
s = SVG(470, 226)
xs = [70, 160, 250, 400]                       # not to scale: the last piece would be five times as long
for (cost, riders), a, b in zip(pieces, xs, xs[1:]):
    s.text((a + b) / 2, 22, Plain(str(cost)), size=17)
    s.line(a, 34, b, 34, color="black", arrow=False, sw=2)
    for r, col in (("Ann", "darkgreen"), ("Bob", "darkorange"), ("Carol", "blue")):
        if r in riders:
            y = 62 + 46 * ("Ann", "Bob", "Carol").index(r)
            s.rect(a + 2, y, b - a - 4, 34, stroke=col, fill={"darkgreen": "#e3f3e3", "darkorange": "#ffeeda", "blue": "#dfe6ff"}[col], sw=1.2)
            s.text((a + b) / 2, y + 23, Plain(str(cost // len(riders))), size=17, color=col)
for x in xs:
    s.line(x, 28, x, 40, color="black", arrow=False, sw=2)
for k, (r, col) in enumerate((("Ann", "darkgreen"), ("Bob", "darkorange"), ("Carol", "blue"))):
    s.text(60, 62 + 46 * k + 23, Plain(r), size=17, color=col, anchor="end")
    s.text(xs[k + 1] + 10, 62 + 46 * k + 23, Plain(f"= {pays[r]}"), size=17, color=col, anchor="start")
s.save("img/taxi.svg")

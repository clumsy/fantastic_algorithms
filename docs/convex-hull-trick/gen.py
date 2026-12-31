"""envelope: seven taxi firms as lines, price against kilometres. The five that are cheapest somewhere form the lower envelope
(blue), two never are (dashed), and at 5 kilometres one point of it is asked for."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

F = [(3, 0), (2, 2), (1.2, 5), (0.7, 8), (0.2, 12), (2.2, 4), (1.3, 8)]      # for a kilometre, to get in
XM, YM = 11, 18
px = lambda x: 36 + x * 46
py = lambda y: 262 - y * 14
f = lambda l, x: l[0] * x + l[1]
xs = [XM * k / 440 for k in range(441)]
low = [min(range(len(F)), key=lambda i: f(F[i], x)) for x in xs]
assert sorted(set(low)) == [0, 1, 2, 3, 4]
s = SVG(570, 304)
s.line(px(0), py(0), px(XM) + 14, py(0), color="gray"); s.line(px(0), py(0), px(0), py(YM) - 4, color="gray")
for i, l in enumerate(F):
    x = min(XM, (YM - l[1]) / l[0])
    s.line(px(0), py(l[1]), px(x), py(f(l, x)), color="#999999", dash=i not in low, arrow=False, sw=1.4)
s.path("M" + " L".join(f"{px(x):.1f},{py(f(F[i], x)):.1f}" for x, i in zip(xs, low)), color="blue", arrow=False, sw=3)
q = 5; y = min(f(l, q) for l in F)
s.line(px(q), py(0), px(q), py(YM), color="red", dash=True, arrow=False); s.circle(px(q), py(y), 6, stroke="red", fill="red")
s.text(px(q), py(0) + 24, Plain("5"), size=18, color="red"); s.text(px(XM), py(0) + 24, Plain("kilometres"), size=18, color="gray", anchor="end")
s.text(px(0) + 10, py(YM) + 10, Plain("price"), size=18, color="gray", anchor="start")
s.save("img/envelope.svg")

"""The ziggurat for the right half of the normal curve, with 8 layers so they are visible."""
import math
import sys
sys.path.insert(0, "../tools")
from svg import SVG

f = lambda x: math.exp(-x * x / 2)
tail = lambda r: math.sqrt(math.pi / 2) * math.erfc(r / math.sqrt(2))
N = 8


def build(r):                                   # layers of equal area v, from the base up
    v = r * f(r) + tail(r)
    xs = [r]
    for _ in range(N - 1):
        y = f(xs[-1]) + v / xs[-1]
        if y >= 1: return v, xs, y
        xs.append(math.sqrt(-2 * math.log(y)))
    return v, xs, f(xs[-1]) + v / xs[-1]


lo, hi = 1.0, 4.0                               # find r so the top layer ends exactly at height 1
for _ in range(200):
    mid = (lo + hi) / 2
    v, xs, top = build(mid)
    if len(xs) < N or top > 1: lo = mid
    else: hi = mid
v, xs, top = build(hi)
X0, Y0, SX, SY = 50, 20, 150, 260
px = lambda x: X0 + SX * x
py = lambda y: Y0 + SY * (1 - y)
s = SVG(px(4.2) + 20, py(0) + 40)
pts = " ".join(f"L{px(t / 100):.1f},{py(f(t / 100)):.1f}" for t in range(0, 421))
s.path("M" + pts[1:], color="black", arrow=False, sw=1.5)
s.line(px(0), py(0), px(4.2), py(0), color="gray", arrow=False)
ys = [f(x) for x in xs] + [1.0]
for i, x in enumerate(xs):                      # layer i spans heights ys[i]..ys[i+1], width x (base: to r plus the tail)
    yb, yt = (0.0 if i == 0 else ys[i]), ys[i + 1]
    s.rect(px(0), py(yt), px(x) - px(0), py(yb) - py(yt), stroke="blue", fill="none")
    inner = xs[i + 1] if i + 1 < len(xs) else 0
    if i > 0:                                   # the part surely under the curve
        s.rect(px(0), py(yt), px(inner) - px(0), py(yb) - py(yt), stroke="none", fill="#dde8ff")
s.rect(px(0), py(ys[1]), px(xs[0]) - px(0), py(0) - py(ys[1]), stroke="none", fill="#dde8ff")   # base: the rectangle up to r is all under the curve
for i, x in enumerate(xs):                      # redraw outlines on top of the fills
    yb, yt = (0.0 if i == 0 else ys[i]), ys[i + 1]
    s.rect(px(0), py(yt), px(x) - px(0), py(yb) - py(yt), stroke="blue")
s.path("M" + pts[1:], color="black", arrow=False, sw=1.5)
s.line(px(xs[0]), py(0) + 4, px(xs[0]), py(0) + 10, color="red", arrow=False)
s.text(px(xs[0]), py(0) + 24, f"r = {xs[0]:.3f}", color="red", size=12)
s.text(px(xs[0]) + 50, py(0.05), "tail: rare, handled exactly", anchor="start", size=12, color="red")
s.text(px(1.6), py(0.86), "shaded: accept at once", anchor="start", size=12, color="blue")
s.text(px(1.6), py(0.78), "white slivers: compare with the curve", anchor="start", size=12, color="gray")
s.save("img/layers.svg")
print("r", xs[0], "v", v, "xs", [round(x, 3) for x in xs], "top", top)

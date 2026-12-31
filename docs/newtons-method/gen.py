"""tangents: f(x) = x^2 - 2 on [0.8, 3.2]; from x0 = 3 each tangent line is drawn down to the axis, where the next
guess starts."""
import sys, math
sys.path.insert(0, "../tools")
from svg import SVG, Plain

f = lambda x: x * x - 2
xs = [3.0]
for _ in range(5): xs.append(xs[-1] - f(xs[-1]) / (2 * xs[-1]))
errs = [abs(x - math.sqrt(2)) for x in xs]
assert all(errs[k] < errs[k - 1] ** 2 for k in range(2, 5))
X0, X1, Y0, Y1 = 0.8, 3.2, -1.5, 8.8
L, T, W, H = 20, 10, 470, 280
px = lambda x: L + (x - X0) / (X1 - X0) * W
py = lambda y: T + (Y1 - y) / (Y1 - Y0) * H
s = SVG(510, 304)
s.line(px(X0), py(0), px(X1), py(0), color="gray", arrow=False)
pts = " ".join(f"{px(X0 + (X1 - X0) * i / 120):.1f},{py(f(X0 + (X1 - X0) * i / 120)):.1f}" for i in range(121))
s.parts.append(f'<polyline points="{pts}" fill="none" stroke="black" stroke-width="2"/>')
s.text(px(2.35), py(f(2.35)) - 14, Plain("how much you miss"), size=19, anchor="end")
for k in range(3):
    x = xs[k]; y = f(x); nx = xs[k + 1]
    s.line(px(x), py(0), px(x), py(y), color="gray", dash=True, arrow=False)
    s.line(px(x), py(y), px(nx), py(0), color="red", arrow=True, sw=1.5)
    s.circle(px(x), py(y), 3, fill="red", stroke="red")
    s.text(px(x), py(0) + 22, Plain(["3", "1.83", "1.46"][k]), size=18, color="red")
s.circle(px(math.sqrt(2)), py(0), 3, fill="blue", stroke="blue")
s.save("img/tangents.svg")

# heron's rectangles: a rectangle of area 2 with sides x and 2 / x. Replacing x by the average of the two sides
# gives another rectangle of area 2, closer to a square, whose side is sqrt 2.
hs = [1.0]
for _ in range(2): hs.append((hs[-1] + 2 / hs[-1]) / 2)
r = SVG(560, 232)
U, X0, Y0 = 108, 10, 224
for x, col in zip(hs, ("#999999", "blue", "red")):
    h = 2 / x
    r.rect(X0, Y0 - h * U, x * U, h * U, stroke=col, fill="none", sw=2.5 if col == "red" else 1.8)
r.text(250, 40, Plain("each has the area 2"), size=19, color="gray", anchor="start")
for k, (x, col) in enumerate(zip(hs, ("gray", "blue", "red"))):
    r.text(250, 82 + k * 32, Plain(["1 by 2", "1.5 by 1.3333", "1.4167 by 1.4118"][k]), size=20, color=col, anchor="start")
assert [f"{x:.4f}" for x in hs] == ["1.0000", "1.5000", "1.4167"] and f"{2 / hs[2]:.4f}" == "1.4118"
r.save("img/heron.svg")

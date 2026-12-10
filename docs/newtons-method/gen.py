"""tangents: f(x) = x^2 - 2 on [0.8, 3.2]; from x0 = 3 each tangent line is drawn down to the axis, where the next
guess starts; the table on the right lists the guesses and their errors, whose exponents double."""
import sys, math
sys.path.insert(0, "../tools")
from svg import SVG

f = lambda x: x * x - 2
xs = [3.0]
for _ in range(5): xs.append(xs[-1] - f(xs[-1]) / (2 * xs[-1]))
errs = [abs(x - math.sqrt(2)) for x in xs]
assert all(errs[k] < errs[k - 1] ** 2 for k in range(2, 5))
X0, X1, Y0, Y1 = 0.8, 3.2, -1.5, 8.8
L, T, W, H = 40, 20, 400, 300
px = lambda x: L + (x - X0) / (X1 - X0) * W
py = lambda y: T + (Y1 - y) / (Y1 - Y0) * H
s = SVG(720, 350)
s.line(px(X0), py(0), px(X1), py(0), color="gray", arrow=False)
s.text(px(X1) - 4, py(0) - 8, "x", size=12, color="gray", italic=True)
pts = " ".join(f"{px(X0 + (X1 - X0) * i / 120):.1f},{py(f(X0 + (X1 - X0) * i / 120)):.1f}" for i in range(121))
s.parts.append(f'<polyline points="{pts}" fill="none" stroke="black" stroke-width="2"/>')
s.text(px(2.2), py(f(2.2)) - 14, "f(x) = x² − 2", size=12, anchor="end")
for k in range(3):
    x = xs[k]; y = f(x); nx = xs[k + 1]
    s.line(px(x), py(0), px(x), py(y), color="gray", dash=True, arrow=False)
    s.line(px(x), py(y), px(nx), py(0), color="red", arrow=True, sw=1.5)
    s.circle(px(x), py(y), 3, fill="red", stroke="red")
    s.text(px(x), py(0) + 16, f"x{chr(0x2080 + k)}", size=12, color="red", italic=True)
s.text(px(math.sqrt(2)) - 8, py(0) + 30, "√2", size=12, color="blue")
s.circle(px(math.sqrt(2)), py(0), 3, fill="blue", stroke="blue")
X = 480
s.text(X, 40, "guess", size=12, color="gray", anchor="start"); s.text(X + 150, 40, "error", size=12, color="gray", anchor="start")
for k, (x, e) in enumerate(zip(xs, errs)):
    s.text(X, 66 + 24 * k, f"x{chr(0x2080 + k)} = {x:.12f}"[:20], size=12, anchor="start")
    s.text(X + 150, 66 + 24 * k, f"{e:.1e}" if e > 0 else "0", size=12, color="red", anchor="start")
s.text(X, 66 + 24 * 6 + 10, "close to the root, each error is", size=11, color="gray", anchor="start")
s.text(X, 66 + 24 * 6 + 26, "about the square of the one before", size=11, color="gray", anchor="start")
s.save("img/tangents.svg")
print([f"{e:.1e}" for e in errs])

"""Seven lines, their lower envelope (blue), the lines it discards (dashed) and one query."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

# tangents to y = 8 - (x - 4)^2 / 2 are on the envelope; the same tangents raised by 1.6 never are
tan = lambda t, up=0: (-(t - 4), 8 - (t - 4) ** 2 / 2 + up + (t - 4) * t)
lines = [tan(t) for t in (0.6, 2.4, 4.2, 6.0, 7.6)] + [tan(t, 1.6) for t in (1.5, 3.3, 5.1)]
X0, X1, Y0, Y1 = 0, 8, 1.5, 11
W, H, L, T = 480, 300, 30, 15
PW, PH = 420, 230
px = lambda x: L + (x - X0) / (X1 - X0) * PW
py = lambda y: T + (Y1 - y) / (Y1 - Y0) * PH
f = lambda l, x: l[0] * x + l[1]
xs = [X0 + (X1 - X0) * k / 800 for k in range(801)]
low = [min(range(len(lines)), key=lambda i: f(lines[i], x)) for x in xs]
used = sorted(set(low))
s = SVG(W, H + 30)
for i, l in enumerate(lines):
    # clip the segment from X0 to X1 to the plot box
    ends = []
    for x in (X0, X1):
        y = f(l, x)
        yc = max(min(y, Y1), Y0)
        ends.append((x if y == yc else (yc - l[1]) / l[0], yc))
    (xa_c, ya_c), (xb_c, yb_c) = ends
    s.line(px(xa_c), py(ya_c), px(xb_c), py(yb_c), color="#999999", dash=i not in used, arrow=False, sw=1)
# the envelope
d = []
for x, i in zip(xs, low):
    d.append(f"{px(x):.1f},{py(f(lines[i], x)):.1f}")
s.path("M" + " L".join(d), color="blue", arrow=False, sw=2.5)
q = 5.2
qi = min(range(len(lines)), key=lambda i: f(lines[i], q))
s.line(px(q), py(Y1), px(q), py(Y0), color="red", dash=True, arrow=False)
s.circle(px(q), py(f(lines[qi], q)), 4.5, stroke="red", fill="red")
s.text(px(q) + 6, py(Y1) + 12, f"query x = {q}", size=11, color="red", anchor="start")
s.text(14, H + 18, f"{len(lines)} lines; {len(used)} of them form the lower envelope (blue), the dashed ones are never the lowest", size=11, color="gray", anchor="start")
s.save("img/envelope.svg")
print("used", used)

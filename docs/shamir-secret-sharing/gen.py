"""A 3-of-5 split drawn over the real numbers for clarity (the algorithm uses a finite field): the secret is f(0) = 4
on the parabola f(x) = 4 + 3x - 0.6x^2 (blue), and the five shares are its values at x = 1..5. Right: two shares
(red) lie on a parabola through every possible secret; three fix the curve and so the secret."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

f = lambda x: 4 + 3 * x - 0.6 * x * x
s = SVG(560, 240)
def panel(x0, curves, pts, title):
    X = lambda x: x0 + 20 + x * 40
    Y = lambda y: 200 - y * 18
    s.line(X(0), Y(0), X(5.6), Y(0), color="#bbbbbb", arrow=False)
    s.line(X(0), Y(-0.5), X(0), Y(10), color="#bbbbbb", arrow=False)
    for g, col, sw in curves:
        s.path("M" + " L".join(f"{X(t / 10):.1f},{Y(g(t / 10)):.1f}" for t in range(0, 57) if -0.6 < g(t / 10) < 10.2), color=col, arrow=False, sw=sw)
    for x, col in pts:
        s.circle(X(x), Y(f(x)), 4, stroke=col, fill=col)
        s.text(X(x), Y(0) + 16, x, size=10, color="gray")
    s.text(x0 + 130, 236, title, size=11, color="gray")
panel(0, [(f, "blue", 2)], [(x, "red") for x in range(1, 6)], "secret f(0) = 4, shares f(1) .. f(5)")
s.circle(20, 200 - 4 * 18, 5, stroke="blue", fill="white", sw=2)
# with shares at 2 and 4 only, other secrets s fit: f_s(x) = s + a x + b x^2 through (2, f(2)) and (4, f(4))
def through(sv):
    y2, y4 = f(2), f(4)
    # s + 2a + 4b = y2, s + 4a + 16b = y4
    b = ((y4 - sv) - 2 * (y2 - sv)) / 8; a = ((y2 - sv) - 4 * b) / 2
    return lambda x: sv + a * x + b * x * x
curves = [(through(sv), "#bbbbbb", 1) for sv in (0, 2, 6, 8)] + [(f, "blue", 1.6)]
panel(290, curves, [(2, "red"), (4, "red")], "two shares fit any secret")
for sv in (0, 2, 4, 6, 8): s.circle(290 + 20, 200 - sv * 18, 3, stroke="gray", fill="white")
s.save("img/shares.svg")

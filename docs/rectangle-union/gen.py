"""sweep: three posters, the strips between their edges, and the covered height in the second strip."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

P = [(0, 0, 4, 3), (2, 2, 6, 5), (5, 1, 8, 4)]
xs, area = sorted({x for a, _, c, _ in P for x in (a, c)}), 0
for u, v in zip(xs, xs[1:]):
    end = high = 0
    for b, d in sorted((b, d) for a, b, c, d in P if a <= u and v <= c): high += max(0, d - max(b, end)); end = max(end, d)
    area += high * (v - u)
assert xs == [0, 2, 4, 5, 6, 8] and area == 29
U, X0, B = 60, 28, 316
s = SVG(X0 * 2 + 8 * U, 350)
X = lambda v: X0 + v * U
Y = lambda v: B - v * U
for (a, b, c, d), fill in zip(P, ("#dde6ff", "#e8e8e8", "#f3e3f5")):
    s.parts.append(f'<rect x="{X(a)}" y="{Y(d)}" width="{(c - a) * U}" height="{(d - b) * U}" fill="{fill}" fill-opacity="0.75" stroke="black" stroke-width="1.8"/>')
for x in xs: s.line(X(x), 6, X(x), B, color="gray", dash=True, arrow=False, sw=1.4); s.text(X(x), 340, Plain(str(x)), size=19, color="gray")
s.line(X(0) - 8, B, X(8) + 8, B, arrow=False, sw=1.6)
s.line(X(3), Y(0) - 2, X(3), Y(5) + 2, color="darkorange", arrow=False, sw=8); s.text(X(3) + 12, Y(2.5) + 7, Plain("5"), size=24, color="darkorange", anchor="start")
s.save("img/sweep.svg")

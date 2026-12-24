"""Six segments, the sweep line at x = 6, the order of the segments it crosses, and the first pair found."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

SEG = [((1, 2), (9, 4)), ((2, 7), (8, 9)), ((3, 5), (11, 1)), ((5, 6.5), (12, 7)), ((7, 4.5), (10, 6)), ((4, 10), (6, 9))]
def orient(a, b, c):
    v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]); return (v > 0) - (v < 0)
def meets(s, t):
    (a, b), (c, d) = s, t
    o = [orient(a, b, c), orient(a, b, d), orient(c, d, a), orient(c, d, b)]
    on = lambda p, q, r: min(p[0], q[0]) <= r[0] <= max(p[0], q[0]) and min(p[1], q[1]) <= r[1] <= max(p[1], q[1])
    return (o[0] != o[1] and o[2] != o[3]) or (o[0] == 0 and on(a, b, c)) or (o[1] == 0 and on(a, b, d)) or (o[2] == 0 and on(c, d, a)) or (o[3] == 0 and on(c, d, b))
pairs = [(i, j) for i in range(len(SEG)) for j in range(i + 1, len(SEG)) if meets(SEG[i], SEG[j])]
assert pairs == [(0, 2)], pairs                  # only A and C meet
X_SWEEP = 6
def y_at(s, x):
    (x1, y1), (x2, y2) = s
    return y1 + (y2 - y1) * (x - x1) / (x2 - x1)
crossing = sorted([i for i, s in enumerate(SEG) if s[0][0] <= X_SWEEP <= s[1][0]], key=lambda i: y_at(SEG[i], X_SWEEP))
# the pair found: 0 and 2 cross; they became neighbours when 2 was inserted at x = 3
S, X0, Y0 = 38, 40, 20
X = lambda x: X0 + x * S
Y = lambda y: Y0 + (11 - y) * S
s = SVG(X0 + 13 * S + 170, Y0 + 11 * S + 56)
s.line(X(X_SWEEP), Y(10.8), X(X_SWEEP), Y(0.2), color="blue", dash=True, arrow=False, sw=1.5)
s.text(X(X_SWEEP), Y(10.8) - 4, "sweep line", size=11, color="blue")
for i, ((x1, y1), (x2, y2)) in enumerate(SEG):
    hot = i in (0, 2)
    s.line(X(x1), Y(y1), X(x2), Y(y2), color="red" if hot else "black", arrow=False, sw=2.5 if hot else 1.5)
    s.text(X(x1) - 8, Y(y1) + 4, chr(65 + i), size=13, color="red" if hot else "black", anchor="end")
# the crossing of 0 and 2
(ax, ay), (bx, by) = SEG[0]; (cx, cy), (dx, dy) = SEG[2]
den = (ax - bx) * (cy - dy) - (ay - by) * (cx - dx)
px = ((ax * by - ay * bx) * (cx - dx) - (ax - bx) * (cx * dy - cy * dx)) / den
py = ((ax * by - ay * bx) * (cy - dy) - (ay - by) * (cx * dy - cy * dx)) / den
s.circle(X(px), Y(py), 5, fill="red", stroke="red")
bx0 = X0 + 13 * S + 10
s.text(bx0, Y0 + 20, f"order at x = {X_SWEEP}, top to bottom:", anchor="start", size=12)
for k, i in enumerate(reversed(crossing)):
    s.text(bx0 + 10, Y0 + 44 + k * 18, chr(65 + i), anchor="start", size=13, color="red" if i in (0, 2) else "black")
s.text(14, Y0 + 11 * S + 28, Tex("A and C become neighbours when C enters at $x = 3$, so their test catches the crossing (red) before the sweep reaches it;"), anchor="start", size=11, color="gray")
s.text(14, Y0 + 11 * S + 44, "segments that are never neighbours in the order are never compared", anchor="start", size=11, color="gray")
s.save("img/sweep.svg")
print([chr(65 + i) for i in crossing], round(px, 2), round(py, 2))

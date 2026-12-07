"""Hilbert curves of order 1, 2 and 3 (2 x 2, 4 x 4 and 8 x 8 cells), each made of four copies of the one before,
and the Morton (Z-order) curve of order 3 for comparison, whose jumps (dashed) cross the grid."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG


def d2xy(n, d):
    x = y = 0; s, t = 1, d
    while s < n:
        rx = 1 & (t >> 1); ry = 1 & (t ^ rx)
        if ry == 0:
            if rx == 1: x, y = s - 1 - x, s - 1 - y
            x, y = y, x
        x += s * rx; y += s * ry; s *= 2; t //= 4
    return x, y


def morton(d):
    x = y = 0
    for b in range(8):
        x |= ((d >> (2 * b)) & 1) << b; y |= ((d >> (2 * b + 1)) & 1) << b
    return x, y


s = SVG(560, 170)
W = 120
for k, (n, f, name) in enumerate(((2, d2xy, "order 1"), (4, d2xy, "order 2"), (8, d2xy, "order 3"), (8, None, "Morton, order 3"))):
    x0, y0, c = 15 + k * 138, 15, W / n
    s.rect(x0, y0, W, W, stroke="#dddddd")
    pts = [(d2xy(n, d) if f else morton(d)) for d in range(n * n)]
    P = [(x0 + (x + 0.5) * c, y0 + W - (y + 0.5) * c) for x, y in pts]
    for (ax, ay), (bx, by), (pa, pb) in zip(P, P[1:], zip(pts, pts[1:])):
        jump = abs(pa[0] - pb[0]) + abs(pa[1] - pb[1]) > 1
        s.line(ax, ay, bx, by, color="red" if jump else "blue", dash=jump, arrow=False, sw=1 if jump else 1.8)
    s.circle(*P[0], 2.5, stroke="blue", fill="blue")
    s.text(x0 + W / 2, y0 + W + 22, name, size=12, color="gray")
s.save("img/orders.svg")

"""Smallest enclosing circle of a few points, and the moment a new point forces a new circle."""
import math
import random
import sys
sys.path.insert(0, "../tools")
from svg import SVG

rnd = random.Random(11)
P = [(rnd.uniform(0.15, 0.85), rnd.uniform(0.2, 0.8)) for _ in range(11)]


def c2(a, b):
    x, y = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    return (x, y, math.dist(a, (x, y)))


def c3(a, b, c):
    bx, by, cx, cy = b[0] - a[0], b[1] - a[1], c[0] - a[0], c[1] - a[1]
    d = 2 * (bx * cy - by * cx)
    ux = (cy * (bx * bx + by * by) - by * (cx * cx + cy * cy)) / d
    uy = (bx * (cx * cx + cy * cy) - cx * (bx * bx + by * by)) / d
    return (a[0] + ux, a[1] + uy, math.hypot(ux, uy))


inside = lambda c, p: math.dist(p, c[:2]) <= c[2] + 1e-12


def mec(pts):
    c = (pts[0][0], pts[0][1], 0)
    for i in range(1, len(pts)):
        if inside(c, pts[i]): continue
        c = (pts[i][0], pts[i][1], 0)
        for j in range(i):
            if inside(c, pts[j]): continue
            c = c2(pts[i], pts[j])
            for k in range(j):
                if not inside(c, pts[k]): c = c3(pts[i], pts[j], pts[k])
    return c


S = 260
def draw(fname, pts, circ, new=None, old=None, note=""):
    s = SVG(S + 40, S + 50)
    X = lambda p: 20 + S * p[0]; Y = lambda p: 20 + S * (1 - p[1])
    if old: s.circle(X(old), Y(old), S * old[2], stroke="gray", dash=True)
    s.circle(X(circ), Y(circ), S * circ[2], stroke="blue", sw=1.5)
    on = [p for p in pts if abs(math.dist(p, circ[:2]) - circ[2]) < 1e-9]
    for p in pts:
        hl = p == new
        s.circle(X(p), Y(p), 5 if hl else 3.5, stroke="red" if hl else ("blue" if p in on else "black"), fill="red" if hl else ("blue" if p in on else "black"))
    s.text(20 + S / 2, S + 44, note, size=12, color="gray")
    s.save(fname)


final = mec(P)
draw("img/circle.svg", P, final, note="blue: the points on the circle; two or three always suffice")
before = mec(P[:-1])
# make the last point fall outside the circle of the others
newp = (before[0] + before[2] * 1.25 * math.cos(0.6), before[1] + before[2] * 1.25 * math.sin(0.6))
pts2 = P[:-1] + [newp]
after = mec(pts2)
draw("img/step.svg", pts2, after, new=newp, old=before, note="a point outside the old circle (dashed) lies on the new one")
print("final", final, "before", before, "after", after)

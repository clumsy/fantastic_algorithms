"""tangents: two circles with their four common tangents, the outer ones blue and the inner ones red, and the
radii to the touch points, each at a right angle to its tangent.
pieces: the area a circle shares with a polygon, summed edge by edge: for each edge, the part of the triangle
(centre, p, q) inside the circle is a sector where the edge is outside and a triangle where it is inside."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG

def tangents(c1, r1, c2, r2):
    out = []
    for s in (1, -1):
        dx, dy = c2[0] - c1[0], c2[1] - c1[1]; d2 = dx * dx + dy * dy; dr = r1 - s * r2; h2 = d2 - dr * dr
        if h2 < 0: continue
        h = math.sqrt(h2)
        for sign in (-1, 1):
            n = ((dx * dr - dy * h * sign) / d2, (dy * dr + dx * h * sign) / d2)
            out.append((s < 0, (c1[0] + n[0] * r1, c1[1] + n[1] * r1), (c2[0] + n[0] * s * r2, c2[1] + n[1] * s * r2)))
    return out

s = SVG(560, 260)
c1, r1, c2, r2 = (150, 130), 75, (410, 140), 45
s.circle(*c1, r1, sw=2); s.circle(*c2, r2, sw=2)
s.circle(*c1, 3, fill="black"); s.circle(*c2, 3, fill="black")
for inner, p, q in tangents(c1, r1, c2, r2):
    col = "red" if inner else "blue"
    ex = ((q[0] - p[0]) * 0.18, (q[1] - p[1]) * 0.18)
    s.line(p[0] - ex[0], p[1] - ex[1], q[0] + ex[0], q[1] + ex[1], color=col, arrow=False, sw=2)
    s.line(c1[0], c1[1], p[0], p[1], color="gray", dash=True, arrow=False); s.line(c2[0], c2[1], q[0], q[1], color="gray", dash=True, arrow=False)
    s.circle(*p, 3.5, stroke=col, fill=col); s.circle(*q, 3.5, stroke=col, fill=col)
s.text(150, 250, "outer tangents: both centres on one side", size=17, color="blue")
s.text(420, 250, "inner: one centre on each side", size=17, color="red")
s.save("img/tangents.svg")

# pieces
s = SVG(520, 290)
O, r = (240, 150), 100
P = [(110, 60), (400, 90), (330, 260), (160, 230)]
def inter(p, q):
    d = (q[0] - p[0], q[1] - p[1]); pp = (p[0] - O[0], p[1] - O[1]); dd = d[0] ** 2 + d[1] ** 2
    a = (d[0] * pp[0] + d[1] * pp[1]) / dd; b = (pp[0] ** 2 + pp[1] ** 2 - r * r) / dd; det = a * a - b
    if det <= 0: return None
    s0, t0 = max(0, -a - math.sqrt(det)), min(1, -a + math.sqrt(det))
    if t0 < 0 or s0 >= 1: return None
    return (p[0] + d[0] * s0, p[1] + d[1] * s0), (p[0] + d[0] * t0, p[1] + d[1] * t0)
def arc(a, b):
    """path along the circle from a to b, the short way round"""
    return f"A{r},{r} 0 0 {1 if (a[0]-O[0])*(b[1]-O[1])-(a[1]-O[1])*(b[0]-O[0]) > 0 else 0} {b[0]:.1f},{b[1]:.1f}"
def ray_hit(p):
    v = (p[0] - O[0], p[1] - O[1]); k = r / math.hypot(*v); return (O[0] + v[0] * k, O[1] + v[1] * k)
s.parts.append('<polygon points="' + " ".join(f"{x},{y}" for x, y in P) + '" fill="none" stroke="black" stroke-width="2"/>')
cols = ["#ffd8a8", "#d0e0ff", "#ffd0d0", "#d8f0d0"]
for i in range(len(P)):
    p, q = P[i], P[(i + 1) % len(P)]
    hp, hq = ray_hit(p) if math.dist(p, O) > r else p, ray_hit(q) if math.dist(q, O) > r else q
    x = inter(p, q)
    if x is None:
        d = f"M{O[0]},{O[1]} L{hp[0]:.1f},{hp[1]:.1f} {arc(hp, hq)} Z"
    else:
        u, v = x
        d = f"M{O[0]},{O[1]} L{hp[0]:.1f},{hp[1]:.1f} " + (arc(hp, u) if math.dist(hp, u) > 0.5 else "") + f" L{u[0]:.1f},{u[1]:.1f} L{v[0]:.1f},{v[1]:.1f} " + (arc(v, hq) if math.dist(v, hq) > 0.5 else "") + " Z"
    s.parts.append(f'<path d="{d}" fill="{cols[i]}" fill-opacity="0.8" stroke="#888888" stroke-width="0.8"/>')
s.circle(*O, r, stroke="blue", sw=1.5)
for p in P: s.line(O[0], O[1], p[0], p[1], color="gray", dash=True, arrow=False)
s.circle(*O, 3, fill="black")
s.parts.append('<polygon points="' + " ".join(f"{x},{y}" for x, y in P) + '" fill="none" stroke="black" stroke-width="2"/>')
s.text(470, 60, "one piece", size=17, color="gray", anchor="end")
s.text(470, 80, "per edge", size=17, color="gray", anchor="end")
s.save("img/pieces.svg")

"""Left: seven half-planes (each a line with its outside hatched by a short tick) and their
intersection, a convex polygon. Right: a star-shaped polygon and its kernel, the
intersection of the half-planes of its edges: the points that can see the whole polygon."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG


def clip(poly, a, b):                            # keep the part of a convex polygon left of a->b
    out = []
    cr = lambda p: (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
    for i, p in enumerate(poly):
        q = poly[(i + 1) % len(poly)]
        cp, cq = cr(p), cr(q)
        if cp >= 0:
            out.append(p)
        if (cp >= 0) != (cq >= 0):
            t = cp / (cp - cq); out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


s = SVG(480, 272)
# left panel: seven lines around a centre
cx, cy, R = 120, 120, 95
box = [(cx - R, cy - R), (cx + R, cy - R), (cx + R, cy + R), (cx - R, cy + R)]
lines = []
for k, (ang, d) in enumerate([(0.2, 45), (1.1, 60), (1.9, 38), (2.8, 55), (3.6, 42), (4.4, 65), (5.3, 50)]):
    nx, ny = math.cos(ang), math.sin(ang)
    px, py = cx + d * nx, cy + d * ny                  # a point on the line; inside is towards the centre
    tx, ty = -ny, nx
    a, b = (px - 200 * tx, py - 200 * ty), (px + 200 * tx, py + 200 * ty)
    # orient so the centre is on the left: screen y is down, so check with the cross product
    if (b[0] - a[0]) * (cy - a[1]) - (b[1] - a[1]) * (cx - a[0]) < 0:
        a, b = b, a
    lines.append((a, b, px, py, nx, ny))
region = box
for a, b, *_ in lines:
    region = clip(region, a, b)
dedup = []
for p in region:
    if not dedup or math.dist(p, dedup[-1]) > 1e-6:
        dedup.append(p)
if math.dist(dedup[0], dedup[-1]) < 1e-6:
    dedup.pop()
region = dedup
s.parts.append('<path d="M' + " L".join(f"{x:.1f},{y:.1f}" for x, y in region) + ' Z" fill="#dde6ff" stroke="blue" stroke-width="1.5" stroke-linejoin="round"/>')
for a, b, px, py, nx, ny in lines:
    s.line(px - 90 * ny, py + 90 * nx, px + 90 * ny, py - 90 * nx, color="#999999", arrow=False)
    for t in (-60, -30, 0, 30, 60):
        x, y = px + t * -ny, py + t * nx
        s.line(x, y, x + 7 * nx, y + 7 * ny, color="#999999", arrow=False)   # ticks on the outside
s.text(cx, 250, "7 half-planes, ticks on the excluded side;", size=11, color="gray")
s.text(cx, 264, f"and the region is a convex {len(region)}-gon", size=11, color="gray")
# right panel: a star and its kernel
X0, Y0 = 360, 120
star = [(X0 + (90 if i % 2 == 0 else 45) * math.cos(math.pi * i / 6 - math.pi / 2), Y0 + (90 if i % 2 == 0 else 45) * math.sin(math.pi * i / 6 - math.pi / 2)) for i in range(12)]
# screen coordinates flip orientation: make the edges counter-clockwise in screen space
kern = [(X0 - 200, Y0 - 200), (X0 + 200, Y0 - 200), (X0 + 200, Y0 + 200), (X0 - 200, Y0 + 200)]
pts = star[::-1] if sum((star[i][0] * star[(i + 1) % 12][1] - star[(i + 1) % 12][0] * star[i][1]) for i in range(12)) < 0 else star
for i in range(12):
    kern = clip(kern, pts[i], pts[(i + 1) % 12])
s.parts.append('<path d="M' + " L".join(f"{x:.1f},{y:.1f}" for x, y in star) + ' Z" fill="none" stroke="black" stroke-width="1.5"/>')
s.parts.append('<path d="M' + " L".join(f"{x:.1f},{y:.1f}" for x, y in kern) + ' Z" fill="#dde6ff" stroke="blue" stroke-width="2"/>')
s.text(X0, 250, "a star-shaped polygon and its kernel:", size=11, color="gray")
s.text(X0, 264, "where a guard sees every wall", size=11, color="gray")
s.save("img/regions.svg")
print(len(region), len(kern))

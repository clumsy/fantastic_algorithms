"""regions: a room like an L with the places from which a guard sees every wall, and a room like a U in which there is none."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain


def clip(poly, a, b):                                    # what is left of a shape without dents on the left of a -> b
    side = lambda p: (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
    out = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        cp, cq = side(p), side(q)
        if cp >= 0: out.append(p)
        if cp * cq < 0: t = cp / (cp - cq); out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


L = [(0, 0), (6, 0), (6, 3), (3, 3), (3, 6), (0, 6)]
U = [(0, 0), (6, 0), (6, 5), (4, 5), (4, 2), (2, 2), (2, 5), (0, 5)]
def seen(room):
    area = [(-9, -9), (9, -9), (9, 9), (-9, 9)]
    for a, b in zip(room, room[1:] + room[:1]): area = clip(area, a, b)
    return area
assert sorted(set(seen(L))) == [(0, 0), (0, 3), (3, 0), (3, 3)] and not seen(U)
s = SVG(520, 258)
C = 36
for x0, room in ((16, L), (290, U)):
    P = lambda p: f"{x0 + C * p[0]},{236 - C * p[1]}"
    if seen(room): s.parts.append(f'<polygon points="{" ".join(map(P, seen(room)))}" fill="#dde6ff" stroke="blue" stroke-width="2"/>')
    s.parts.append(f'<polygon points="{" ".join(map(P, room))}" fill="none" stroke="black" stroke-width="3"/>')
s.text(16 + 1.5 * C, 236 - 1.5 * C + 7, Plain("here"), size=21, color="blue")
s.save("img/regions.svg")

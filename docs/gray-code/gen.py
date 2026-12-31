"""codes: two wheels with eight positions and three rings, black for 1. Left in ordinary counting, right in Gray code."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

gray = lambda i: i ^ i >> 1
assert [format(gray(i), "03b") for i in range(8)] == ["000", "001", "011", "010", "110", "111", "101", "100"]
assert all(bin(gray(i) ^ gray((i + 1) % 8)).count("1") == 1 for i in range(8))
s = SVG(600, 316)
RINGS = ((106, 84), (84, 62), (62, 40))                       # from the outside: the last place, the middle, the first
for cx, code, name in ((150, lambda i: i, "ordinary"), (450, gray, "new")):
    cy = 138
    at = lambda r, k: (cx + r * math.sin(2 * math.pi * k / 8), cy - r * math.cos(2 * math.pi * k / 8))
    for i in range(8):
        for b, (r1, r2) in enumerate(RINGS):
            (xa, ya), (xb, yb), (xc, yc), (xd, yd) = at(r1, i), at(r1, i + 1), at(r2, i + 1), at(r2, i)
            s.parts.append(f'<path d="M{xa:.1f},{ya:.1f} A{r1},{r1} 0 0 1 {xb:.1f},{yb:.1f} L{xc:.1f},{yc:.1f} A{r2},{r2} 0 0 0 {xd:.1f},{yd:.1f} Z" fill="{"black" if code(i) >> b & 1 else "white"}" stroke="#999999" stroke-width="1.2"/>')
        x, y = at(122, i + 0.5); s.text(x, y + 6, Plain(str(i)), size=18, color="gray")
    s.text(cx, 304, Plain(name), size=20)
s.save("img/codes.svg")

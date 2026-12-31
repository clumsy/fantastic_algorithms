"""kicks: the nests after the gnu has moved in, with an arrow for everybody who had to move."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain
from hashes import hash32

nest = lambda x, side: hash32(x, (6, 13)[side] * 0x9E3779B9) % 8
T, way = [[None] * 8, [None] * 8], []
for x in ["ant", "bee", "cat", "dog", "eel", "fox", "gnu"]:
    side, way = 0, []
    while x:
        n = nest(x, side); T[side][n], x, who = x, T[side][n], x
        way.append((who, side, n)); side = 1 - side
assert way == [("gnu", 0, 1), ("bee", 1, 6), ("cat", 0, 6), ("dog", 1, 1)]
W, H, XS = 104, 40, (44, 324)
s = SVG(474, 8 * H + 40)
moved = {(side, n): who for who, side, n in way}
for side in (0, 1):
    s.text(XS[side] + W / 2, 22, Plain(("left", "right")[side]), size=19)
    for on in (False, True):
        for n in range(8):
            if ((side, n) in moved) != on: continue
            free = (side, n) == way[-1][1:]
            s.rect(XS[side], 32 + n * H, W, H, stroke="blue" if free else "darkorange" if on else "gray", fill="#dde6ff" if free else "#ffe2d9" if on else "white", sw=2.4 if on else 1)
            s.text(XS[side] + W / 2, 32 + n * H + 27, Plain(T[side][n] or ""), size=21, color="blue" if free else "darkorange" if on else "black")
    for n in range(8): s.text(XS[side] + (-20 if side == 0 else W + 20), 32 + n * H + 27, Plain(str(n + 1)), size=18, color="gray")
for k, ((_, s1, n1), (_, s2, n2)) in enumerate(zip(way, way[1:]), 1):
    x1, x2 = (XS[0] + W + 4, XS[1] - 5) if s1 == 0 else (XS[1] - 4, XS[0] + W + 5)
    y1, y2 = 32 + (n1 + 0.5) * H + (0 if k != 2 else 6), 32 + (n2 + 0.5) * H + (0 if k != 2 else 6)
    s.line(x1, y1, x2, y2, color="gray", sw=2)
    t = (0.24, 0.5, 0.24)[k - 1]; x, y = x1 + t * (x2 - x1), y1 + t * (y2 - y1)
    s.circle(x, y, 12, stroke="white", fill="white"); s.text(x, y + 6, Plain(str(k)), size=18, color="gray")
s.save("img/kicks.svg")

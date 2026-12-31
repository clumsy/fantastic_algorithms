"""house: the little house in one stroke. The first walk A B D A C B (blue) gets stuck, and the loop C D E C (red) is put in
at C; the numbers are the order of the finished drawing."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

P = {"A": (70, 300), "B": (250, 300), "C": (70, 130), "D": (250, 130), "E": (160, 34)}
first, loop = "ABDACB", "CDEC"
whole = "ABDA" + loop + "B"
lines = [frozenset(p) for p in zip(whole, whole[1:])]
assert len(lines) == len(set(lines)) == 8 and set(map(frozenset, zip(first, first[1:]))) | set(map(frozenset, zip(loop, loop[1:]))) == set(lines)
s = SVG(330, 336)
at = {"AB": (0, 24), "BD": (17, 6), "AD": (-34, 22), "AC": (-17, 6), "CD": (0, -9), "DE": (15, -4), "CE": (-15, -4), "BC": (34, 22)}
for k, (a, b) in enumerate(zip(whole, whole[1:]), 1):
    col = "red" if 5 <= k <= 7 else "blue"
    (x1, y1), (x2, y2) = P[a], P[b]
    s.line(x1, y1, x2, y2, color=col, arrow=False, sw=2.6)
    dx, dy = at["".join(sorted(a + b))]
    s.text((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, Plain(str(k)), size=19, color=col)
for v, (x, y) in P.items():
    s.circle(x, y, 17, fill="white", stroke="black", sw=1.6); s.text(x, y + 7, Plain(v), size=20)
s.save("img/house.svg")

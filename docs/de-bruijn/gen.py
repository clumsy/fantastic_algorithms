"""graph: a room for each pair of digits and a corridor for each code of three digits, from its first two digits to its last two."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

ROW = "0001011100"
assert sorted(ROW[i:i + 3] for i in range(8)) == [format(x, "03b") for x in range(8)]
s = SVG(520, 322)
P, r = {"00": (118, 160), "01": (260, 46), "10": (260, 274), "11": (402, 160)}, 27


def corridor(u, v, bend, word, at):
    (x1, y1), (x2, y2) = P[u], P[v]
    if u == v:
        d = -1 if u == "00" else 1
        s.path(f"M{x1 + d * 18},{y1 - 20} C{x1 + d * 92},{y1 - 70} {x1 + d * 92},{y1 + 70} {x1 + d * 20},{y1 + 21}", color="gray", sw=1.8)
    else:
        L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
        mx, my = (x1 + x2) / 2 - uy * bend, (y1 + y2) / 2 + ux * bend
        s.path(f"M{x1 + ux * r},{y1 + uy * r} Q{mx},{my} {x2 - ux * (r + 2)},{y2 - uy * (r + 2)}", color="gray", sw=1.8)
    s.text(*at, Plain(word), size=19, color="blue")


for word, at in {"000": (24, 166), "001": (166, 92), "010": (216, 166), "011": (356, 92), "100": (166, 240), "101": (306, 166), "110": (356, 240), "111": (496, 166)}.items():
    u, v = word[:2], word[1:]
    corridor(u, v, 34 if {u, v} == {"01", "10"} else 0, word, at)
for v, (x, y) in P.items(): s.circle(x, y, r, fill="white", sw=1.8); s.text(x, y + 8, Plain(v), size=22)
s.save("img/graph.svg")

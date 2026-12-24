"""K4 with weights ab = cd = 1, ac = bd = 3, ad = bc = 4: all four vertices have degree 3, so they must be
paired up and the shortest path between partners walked twice. The three pairings cost 1 + 1, 3 + 3 and
4 + 4; the cheapest repeats ab and cd (dashed red), for a walk of 16 + 2 = 18."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

s = SVG(480, 230)
P = {"a": (60, 40), "b": (240, 40), "c": (60, 180), "d": (240, 180)}
W = {"ab": 1, "cd": 1, "ac": 3, "bd": 3, "ad": 4, "bc": 4}
for e, w in W.items():
    (x1, y1), (x2, y2) = P[e[0]], P[e[1]]
    s.line(x1, y1, x2, y2, color="black", arrow=False)
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    if e in ("ad", "bc"):
        qx, qy = x1 + (x2 - x1) / 4, y1 + (y2 - y1) / 4      # a quarter of the way from the top end
        s.text(qx + (14 if e == "ad" else -14), qy - 4, w, size=13)
    elif e in ("ab", "cd"):
        s.text(mx, my + (-10 if e == "ab" else 22), w, size=13)
    else:
        s.text(mx + (-14 if e == "ac" else 14), my + 5, w, size=13)
for e in ("ab", "cd"):                            # the repeated edges, drawn as a second, bent copy
    (x1, y1), (x2, y2) = P[e[0]], P[e[1]]
    bend = -28 if e == "ab" else 28
    s.path(f"M{x1},{y1} Q{(x1 + x2) / 2},{y1 + bend * 2} {x2},{y2}", color="red", dash=True, arrow=False, sw=2)
for v, (x, y) in P.items():
    s.circle(x, y, 15, stroke="blue", fill="white", sw=2)
    s.text(x, y + 5, v, size=14, italic=True, color="blue")
x0 = 300
s.text(x0, 50, "pairings of the odd vertices", size=13, anchor="start")
for k, (pairs, cost, best) in enumerate(((("a-b", "c-d"), "1 + 1 = 2", True), (("a-c", "b-d"), "3 + 3 = 6", False), (("a-d", "b-c"), "4 + 4 = 8", False))):
    s.text(x0, 82 + 26 * k, Tex(f"{pairs[0]}, {pairs[1]}:  ${cost}$"), size=13, color="red" if best else "gray", anchor="start")
s.text(x0, 176, "walk: 16 + 2 = 18", size=13, color="red", anchor="start")
s.text(x0, 200, "blue: odd degree", size=11, color="gray", anchor="start")
s.save("img/k4.svg")

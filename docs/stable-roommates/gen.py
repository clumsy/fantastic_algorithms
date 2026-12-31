"""ring: four friends, each asked by one and asking another; Ben and David turn to their second choice, and the ring closes."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

WISH = {"Anna": ["Ben", "Clara", "David"], "Ben": ["Clara", "Anna"], "Clara": ["David", "Anna", "Ben"], "David": ["Anna", "Clara"]}   # after everybody has asked
ring, p = [], "Ben"
while p not in ring: ring.append(p); p = WISH[WISH[p][1]][-1]
assert ring == ["Ben", "David"] and [WISH[x][1] for x in ring] == ["Anna", "Clara"]
AT = {"Anna": (116, 40), "Ben": (376, 40), "Clara": (376, 170), "David": (116, 170)}
s = SVG(492, 212); W, H = 92, 40


def arrow(a, b, color, dash, off, sw):
    (x1, y1), (x2, y2) = AT[a], AT[b]
    if y1 == y2: d = 1 if x2 > x1 else -1; s.line(x1 + d * (W / 2 + 4), y1 + off, x2 - d * (W / 2 + 4), y2 + off, color=color, dash=dash, sw=sw)
    else: d = 1 if y2 > y1 else -1; s.line(x1 + off, y1 + d * (H / 2 + 4), x2 + off, y2 - d * (H / 2 + 4), color=color, dash=dash, sw=sw)


for x in ring: arrow(x, WISH[x][0], "#999999", True, 0, 1.8); arrow(x, WISH[x][1], "darkorange", False, 0, 3)
for n, (x, y) in AT.items(): s.rect(x - W / 2, y - H / 2, W, H, stroke="darkorange" if n in ring else "black", fill="#fff4ef" if n in ring else "white", sw=2.2 if n in ring else 1.5); s.text(x, y + 7, Plain(n), size=19)
for x, y, w in ((246, 28, "new"), (246, 196, "new"), (390, 110, "given up"), (102, 110, "given up")): s.text(x, y, Plain(w), size=16, color="darkorange" if w == "new" else "gray", anchor="middle" if w == "new" else "start" if x > 246 else "end")
s.save("img/ring.svg")

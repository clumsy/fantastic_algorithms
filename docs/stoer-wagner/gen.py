"""boats: five boats and the ropes between them. cut: the weakest place, found by trying all 15 ways to make two groups."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

AT = {"A": (180, 176), "B": (50, 108), "C": (205, 40), "D": (380, 46), "E": (374, 170)}
ROPES = {"AB": 4, "BC": 3, "AC": 2, "CD": 2, "DE": 5, "AE": 1}
cost = lambda g: sum(w for e, w in ROPES.items() if (e[0] in g) != (e[1] in g))
groups = ["".join(b for i, b in enumerate("BCDE") if m >> i & 1) for m in range(1, 16)]
best = min(groups, key=cost)
assert best == "DE" and cost(best) == 3 and min(cost(b) for b in "ABCDE") == 6 and len(groups) == 15


def draw(name, side=""):
    s = SVG(430, 214)
    for e, w in ROPES.items():
        (x1, y1), (x2, y2) = AT[e[0]], AT[e[1]]; hot = (e[0] in side) != (e[1] in side)
        s.line(x1, y1, x2, y2, color="darkorange" if hot else "#999999", arrow=False, sw=3 if hot else 1.2 + w * 0.6, dash=hot)
        x, y = (x1 + x2) / 2, (y1 + y2) / 2; s.circle(x, y, 13, stroke="none", fill="white"); s.text(x, y + 7, Plain(str(w)), size=19, color="darkorange" if hot else "black")
    for b, (x, y) in AT.items(): on = b in side; s.circle(x, y, 21, stroke="blue" if on else "black", fill="#dde6ff" if on else "white", sw=2.4 if on else 1.6); s.text(x, y + 7, Plain(b), size=20)
    s.save(f"img/{name}.svg")


draw("boats")
draw("cut", best)

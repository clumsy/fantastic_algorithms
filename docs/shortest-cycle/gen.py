"""rings: the six villages with the steps from A and from B. From A the road between C and D seems to close 5, from B it closes the real 3."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

ROADS = ["AB", "BC", "CD", "DE", "EF", "FA", "BD"]


def water(start):
    at, came, order = {start: 0}, {start: None}, [start]
    for u in order:
        for r in ROADS:
            if u in r:
                v = r.replace(u, "")
                if v not in at: at[v] = at[u] + 1; came[v] = u; order.append(v)
    return at, came


def shortest(start):
    at, came = water(start)
    return min(at[u] + at[v] + 1 for u, v in ROADS if came[u] != v and came[v] != u)


assert [shortest(v) for v in "ABCDEF"] == [5, 3, 3, 3, 5, 5]
s = SVG(556, 296)
for x0, start, title in ((4, "A", "from A, it seems to be 5"), (290, "B", "from B, it is 3")):
    at, came = water(start); P = {v: (x0 + 130 + 88 * math.sin(math.pi * k / 3), 138 - 84 * math.cos(math.pi * k / 3)) for k, v in enumerate("ABCDEF")}
    for u, v in ROADS:
        ring = start == "B" and u in "BCD" and v in "BCD"; tree = came[u] == v or came[v] == u; close = (u, v) == ("C", "D") and start == "A"
        s.line(*P[u], *P[v], color="darkorange" if ring else "blue" if tree else "#999999", arrow=False, sw=4.5 if ring else 2.6 if tree else 2, dash=close or (not tree and not ring))
    for v, (x, y) in P.items():
        s.circle(x, y, 20, stroke="blue" if v == start else "black", fill="#dde6ff" if v == start else "white", sw=2); s.text(x, y + 7, Plain(v), size=20)
        a = "ABCDEF".index(v); s.text(x0 + 130 + 122 * math.sin(math.pi * a / 3), 144 - 118 * math.cos(math.pi * a / 3), Plain(str(at[v])), size=18, color="gray")
    s.text(x0 + 130, 288, Plain(title), size=17, color="gray")
s.save("img/rings.svg")

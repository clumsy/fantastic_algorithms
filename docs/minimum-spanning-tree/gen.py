"""tree: seven villages, twelve possible cables and the cheapest net in red. cut: the same villages in two groups, and the cables
between the groups, the shortest one thick."""
import sys, math
sys.path.insert(0, "../tools")
from svg import SVG, Plain

P = {"a": (60, 60), "b": (190, 40), "c": (320, 70), "d": (90, 190), "e": (220, 160), "f": (340, 210), "g": (200, 260)}
E = [("a", "b", 7), ("a", "d", 5), ("b", "c", 8), ("b", "d", 9), ("b", "e", 7), ("c", "e", 5), ("d", "e", 15), ("d", "g", 6), ("e", "f", 8), ("e", "g", 9), ("f", "g", 11), ("c", "f", 12)]
par = {v: v for v in P}
def find(x):
    while par[x] != x: x = par[x]
    return x
order = sorted(range(len(E)), key=lambda i: (E[i][2], i)); tree = []
for i in order:
    u, v, w = E[i]
    if find(u) != find(v): par[find(u)] = find(v); tree.append(i)
weight = sum(E[i][2] for i in tree)
assert weight == 38 and len(tree) == 6, weight
side = {"a", "d", "g"}
cross = [i for i, (u, v, w) in enumerate(E) if (u in side) != (v in side)]
light = min(cross, key=lambda i: (E[i][2], i))
assert light in tree


def draw(name, cut):
    s = SVG(400, 290)
    if cut: s.parts.append('<path d="M22,24 L104,24 L128,140 L236,216 L236,286 L160,286 L22,214 Z" fill="#dde6ff" stroke="none"/>')
    for i, (u, v, w) in enumerate(E):
        (x1, y1), (x2, y2) = P[u], P[v]
        red = i == light if cut else i in tree; pale = cut and i not in cross
        s.line(x1, y1, x2, y2, color="red" if red else "#dddddd" if pale else "#999999", arrow=False, sw=(4.5 if cut else 2.6) if red else 1.3)
        n = math.hypot(x2 - x1, y2 - y1); nx, ny = (y2 - y1) / n, -(x2 - x1) / n                       # the distance stands beside its cable
        if ny > 0: nx, ny = -nx, -ny
        if not pale: s.text((x1 + x2) / 2 + nx * 14, (y1 + y2) / 2 + ny * 14 + 6, Plain(str(w)), size=17, color="red" if red else "#666666")
    for v, (x, y) in P.items(): s.circle(x, y, 17, fill="white", sw=1.5); s.text(x, y + 6, v, size=18, italic=True)
    s.save(f"img/{name}.svg")


draw("tree", False)
draw("cut", True)
print(weight, [E[i] for i in tree], [E[i] for i in cross], E[light])

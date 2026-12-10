"""cut: a weighted graph of 7 vertices, its minimum spanning tree in red, and one cut (the shaded side against the
rest) whose lightest crossing edge, drawn thick, is in the tree; Kruskal's order of acceptance is numbered."""
import sys, math
sys.path.insert(0, "../tools")
from svg import SVG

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
s = SVG(640, 300)
s.parts.append('<path d="M20,30 L140,30 L140,140 L270,230 L250,295 L20,295 Z" fill="#dde6ff" stroke="none"/>')
s.text(28, 285, "one side of a cut", size=11, color="blue", anchor="start")
for i, (u, v, w) in enumerate(E):
    (x1, y1), (x2, y2) = P[u], P[v]
    on = i in tree
    s.line(x1, y1, x2, y2, color="red" if on else "#999999", arrow=False, sw=4 if i == light else 2 if on else 1)
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    s.text(mx + 6, my - 4, w, size=12, color="red" if on else "gray", anchor="start")
for v, (x, y) in P.items(): s.circle(x, y, 14, fill="white"); s.text(x, y + 5, v, size=13, italic=True)
X0 = 400
s.text(X0, 40, "Kruskal: edges by weight", size=12, color="gray", anchor="start")
for k, i in enumerate(order):
    u, v, w = E[i]; acc = i in tree
    s.text(X0, 62 + k * 18, f"{w:>2}  {u}{v}  " + ("taken" if acc else "skipped: already connected"), size=11, color="red" if acc else "gray", anchor="start")
s.text(X0, 62 + len(order) * 18 + 8, f"total {weight}", size=12, color="red", anchor="start")
s.save("img/cut.svg")
print(weight, [E[i] for i in tree], E[light])

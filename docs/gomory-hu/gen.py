"""tree: the four villages with the number of cables between them, and the tree in which the smallest number on the way between two
villages says how many cables have to break."""
import itertools, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

CABLES = {"AB": 3, "AC": 2, "BC": 5, "BD": 1, "CD": 6}
TREE = {"AB": 5, "BC": 8, "CD": 7}
cut = lambda side: sum(n for e, n in CABLES.items() if (e[0] in side) != (e[1] in side))
for u, v in itertools.combinations("ABCD", 2):
    best = min(cut(set(c) | {u}) for k in range(3) for c in itertools.combinations([x for x in "ABCD" if x not in (u, v)], k))
    way = "ABCD"["ABCD".index(u):"ABCD".index(v) + 1]
    assert best == min(TREE[a + b] for a, b in zip(way, way[1:])), (u, v)
s = SVG(600, 226)
def draw(P, lines, col):
    for e, n in lines.items():
        (x1, y1), (x2, y2) = P[e[0]], P[e[1]]
        s.line(x1, y1, x2, y2, color=col, arrow=False, sw=2)
        x, y = (x1 + x2) / 2, (y1 + y2) / 2
        if col == "blue": s.text(x, y - 14, Plain(str(n)), size=21, color="blue"); continue
        s.circle(x, y, 14, stroke="white", fill="white"); s.text(x, y + 7, Plain(str(n)), size=21)
    for v, (x, y) in P.items(): s.circle(x, y, 20, fill="white", stroke=col if col == "blue" else "black", sw=1.8); s.text(x, y + 7, Plain(v), size=21, color="blue" if col == "blue" else "black")
draw({"A": (36, 113), "B": (150, 32), "C": (150, 194), "D": (264, 113)}, CABLES, "gray")
draw({"A": (352, 113), "B": (424, 113), "C": (500, 113), "D": (574, 113)}, TREE, "blue")
s.save("img/tree.svg")

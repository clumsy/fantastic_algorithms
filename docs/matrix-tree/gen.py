"""diamond: four villages with five roads, and the eight plans that connect them with three."""
import itertools, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

V = "ABCD"
E = [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"), ("A", "C")]
POS = {"A": (0, 0), "B": (1, 0), "C": (1, 1), "D": (0, 1)}


def connected(es):
    seen = {"A"}
    for _ in V: seen |= {b for u, v in es for a, b in ((u, v), (v, u)) if a in seen}
    return len(seen) == 4


plans = [t for t in itertools.combinations(E, 3) if connected(t)]
assert len(plans) == 8 and sum(("A", "B") in t for t in plans) == 5
s = SVG(560, 400)


def draw(x0, y0, size, roads, r):
    P = {v: (x0 + POS[v][0] * size, y0 + POS[v][1] * size) for v in V}
    for e in E:
        on = roads is None or e in roads
        s.line(*P[e[0]], *P[e[1]], color="black" if roads is None else "blue" if on else "#cccccc", arrow=False, sw=2 if roads is None else 4 if on else 1.2, dash=not on)
    for v in V:
        s.circle(*P[v], r, stroke="black", fill="white", sw=1.4)
        if roads is None: s.text(P[v][0], P[v][1] + 7, Plain(v), size=20)


draw(225, 30, 110, None, 19)
for k, t in enumerate(plans): draw(56 + (k % 4) * 128, 206 + (k // 4) * 104, 66, t, 7)
s.save("img/diamond.svg")

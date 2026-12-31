"""towns: two groups of four towns, all joined within a group, and two roads across (blue). The roads of one lucky attempt are thick
and numbered in the order they are drawn."""
import sys
from itertools import combinations
sys.path.insert(0, "../tools")
from svg import SVG, Plain

P = {"A": (60, 44), "B": (200, 44), "C": (60, 196), "D": (200, 196), "E": (360, 44), "F": (500, 44), "G": (360, 196), "H": (500, 196)}
roads = [*combinations("ABCD", 2), *combinations("EFGH", 2), ("B", "E"), ("D", "G")]
drawn = [("A", "C"), ("F", "H"), ("C", "D"), ("E", "G"), ("A", "B"), ("G", "H")]
lump = {v: v for v in P}
for a, b in drawn:
    assert (a, b) in roads and lump[a] != lump[b]
    old = lump[b]
    for v in P: lump[v] = lump[a] if lump[v] == old else lump[v]
assert len(set(lump.values())) == 2 and [r for r in roads if lump[r[0]] != lump[r[1]]] == [("B", "E"), ("D", "G")] and len(roads) == 14
s = SVG(560, 240)
for a, b in roads:
    across = (a, b) in (("B", "E"), ("D", "G"))
    s.line(*P[a], *P[b], color="blue" if across else "black" if (a, b) in drawn else "#999999", arrow=False, sw=3.4 if across or (a, b) in drawn else 1.4)
for k, (a, b) in enumerate(drawn, 1):
    x, y = (P[a][0] + P[b][0]) / 2, (P[a][1] + P[b][1]) / 2
    s.circle(x, y, 13, stroke="white", fill="white"); s.text(x, y + 6, Plain(str(k)), size=18, color="gray")
for v, (x, y) in P.items():
    s.circle(x, y, 17, fill="white", sw=1.5); s.text(x, y + 7, Plain(v), size=20)
s.save("img/towns.svg")

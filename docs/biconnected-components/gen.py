"""graph: the six villages of the post with their numbers. The bridge is dashed, C and D are shaded because everything depends on them."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

P = {"A": (52, 48), "B": (52, 192), "C": (180, 120), "D": (340, 120), "E": (468, 48), "F": (468, 192)}
ROADS = ["AB", "BC", "CA", "CD", "DE", "EF", "FD"]
num, back, bridges, cuts = {}, {}, [], set()


def visit(v, came):
    num[v] = back[v] = len(num) + 1; sets_out = 0
    for r in ROADS:
        if v not in r or r == came: continue
        w = r.replace(v, "")
        if w not in num:
            visit(w, r); sets_out += 1; back[v] = min(back[v], back[w])
            if back[w] > num[v]: bridges.append(r)
            if back[w] >= num[v] and came: cuts.add(v)
        else: back[v] = min(back[v], num[w])
    if not came and sets_out > 1: cuts.add(v)


visit("A", None)
assert [num[v] for v in "ABCDEF"] == [1, 2, 3, 4, 5, 6] and [back[v] for v in "ABCDEF"] == [1, 1, 1, 4, 4, 4] and bridges == ["CD"] and cuts == {"C", "D"}
s = SVG(520, 240)
for r in ROADS:
    s.line(*P[r[0]], *P[r[1]], color="black" if r in bridges else "blue" if r[0] in "ABC" else "darkorange", arrow=False, sw=3, dash=r in bridges)
for v, (x, y) in P.items():
    s.circle(x, y, 21, fill="#dddddd" if v in cuts else "white", sw=1.6); s.text(x, y + 7, Plain(v), size=21)
    dx, dy = {"A": (0, -29), "B": (0, 43), "C": (6, -30), "D": (-6, -30), "E": (0, -29), "F": (0, 43)}[v]
    s.text(x + dx, y + dy, Plain(str(num[v])), size=19, color="gray")
s.save("img/graph.svg")

"""decomposition: the seven villages of the post with the fair village C in the middle, and the hours from there."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

P = {"C": (250, 104), "B": (150, 74), "A": (48, 46), "D": (352, 74), "E": (454, 46), "F": (250, 194), "G": (352, 226)}
ROADS = ["AB", "BC", "CD", "DE", "CF", "FG"]


def hours(a):
    d, todo = {a: 0}, [a]
    for u in todo:
        for r in ROADS:
            if u in r and (w := r.replace(u, "")) not in d: d[w] = d[u] + 1; todo.append(w)
    return d


H = {v: hours(v) for v in P}
near = [(a, b) for a in P for b in P if a < b and H[a][b] <= 3]
through = [(a, b) for a in P for b in P if a < b and H["C"][a] + H["C"][b] <= 3]
assert H["C"] == {"C": 0, "B": 1, "D": 1, "F": 1, "A": 2, "E": 2, "G": 2} and len(near) == 18 and len(through) == 18 and sum(H[a][b] < H["C"][a] + H["C"][b] for a, b in through) == 3
s = SVG(504, 280)
for r in ROADS: s.line(*P[r[0]], *P[r[1]], color="gray", arrow=False, sw=2)
for v, (x, y) in P.items():
    on = v == "C"
    s.circle(x, y, 21, stroke="blue" if on else "black", fill="#dde6ff" if on else "white", sw=2.6 if on else 1.5); s.text(x, y + 7, Plain(v), size=21, color="blue" if on else "black")
    if not on: s.text(x + (34 if v in "FG" else 0), y + (7 if v in "FG" else 44), Plain(str(H["C"][v])), size=19, color="gray")
s.save("img/decomposition.svg")

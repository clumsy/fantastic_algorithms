"""graph: the three stops and five stretches; the best round trip, between B and C, is orange."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

COST = {"AB": 4, "BA": 2, "BC": 1, "CB": 3, "CA": 2}
row = [{v: 0 for v in "ABC"}]
for _ in range(3): row.append({v: min(row[-1][e[0]] + w for e, w in COST.items() if e[1] == v) for v in "ABC"})
assert [list(r.values()) for r in row] == [[0, 0, 0], [2, 3, 1], [3, 4, 4], [6, 7, 5]]
assert min(max((row[3][v] - row[k][v]) / (3 - k) for k in range(3)) for v in "ABC") == 2
s = SVG(420, 292)
s.path("M94,48 C160,16 260,16 326,48", sw=2); s.text(210, 20, Plain("4"), size=21)
s.path("M322,68 C260,90 160,90 98,68", sw=2); s.text(210, 78, Plain("2"), size=21)
s.path("M354,82 C344,150 304,204 240,238", color="darkorange", sw=3.4); s.text(338, 178, Plain("1"), size=21, color="darkorange")
s.path("M222,220 C230,164 272,110 330,76", color="darkorange", sw=3.4); s.text(238, 142, Plain("3"), size=21, color="darkorange")
s.path("M192,234 C132,190 92,140 76,84", sw=2); s.text(100, 172, Plain("2"), size=21)
for n, x, y in (("A", 74, 58), ("B", 348, 58), ("C", 214, 246)): s.circle(x, y, 24, fill="white", stroke="darkorange" if n != "A" else "black", sw=2); s.text(x, y + 8, Plain(n), size=22)
s.save("img/graph.svg")

"""k4: four crossings with three streets each. The two streets that are walked twice are drawn again, dashed and blue."""
import itertools, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

P = {"A": (50, 72), "B": (330, 72), "C": (50, 212), "D": (330, 212)}
M = {"AB": 1, "CD": 1, "AC": 3, "BD": 3, "AD": 4, "BC": 4}
pairs = min((("AB", "CD"), ("AC", "BD"), ("AD", "BC")), key=lambda p: M[p[0]] + M[p[1]])
assert pairs == ("AB", "CD") and sum(M.values()) + sum(M[p] for p in pairs) == 18
way = "ABACDCBDA"
assert sorted("".join(sorted(a + b)) for a, b in zip(way, way[1:])) == sorted([*M, *pairs])
s = SVG(380, 288)
for e, m in M.items():
    (x1, y1), (x2, y2) = P[e[0]], P[e[1]]
    s.line(x1, y1, x2, y2, arrow=False, sw=1.8)
    t = 0.27 if e in ("AD", "BC") else 0.5
    x, y = x1 + t * (x2 - x1), y1 + t * (y2 - y1)
    s.circle(x, y, 12, stroke="white", fill="white"); s.text(x, y + 7, Plain(str(m)), size=20)
for e, bend in (("AB", -84), ("CD", 84)):
    (x1, y1), (x2, y2) = P[e[0]], P[e[1]]
    s.path(f"M{x1},{y1} Q{(x1 + x2) / 2},{y1 + bend} {x2},{y2}", color="blue", dash=True, arrow=False, sw=2.6)
for v, (x, y) in P.items(): s.circle(x, y, 20, fill="white", sw=1.6); s.text(x, y + 7, Plain(v), size=21)
s.save("img/k4.svg")

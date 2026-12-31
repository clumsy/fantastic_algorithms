"""chains: seven deliveries on one road, the time to the right and the place upwards; three lorries are enough, and A, B and C
(dashed rings) all get in each other's way."""
import itertools, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

D = {"A": (0, 50), "B": (10, 10), "C": (10, 30), "D": (50, 30), "E": (60, 10), "F": (70, 40), "G": (70, 60)}
then = lambda a, b: a != b and abs(D[a][1] - D[b][1]) <= D[b][0] - D[a][0]
TRIPS = ("ADF", "BG", "CE")
assert all(then(a, b) for t in TRIPS for a, b in zip(t, t[1:])) and sorted("".join(TRIPS)) == sorted(D)
assert not any(then(a, b) for a, b in itertools.permutations("ABC", 2))
s = SVG(560, 332)
X = lambda v: 74 + 6.2 * D[v][0]; Y = lambda v: 290 - 4.3 * D[v][1]
s.line(40, 290, 540, 290, color="gray", sw=1.6); s.line(40, 290, 40, 4, color="gray", sw=1.6)
for t, x in (("8:00", 74), ("8:30", 74 + 186), ("9:00", 74 + 372)): s.text(x, 316, Plain(t), size=18, color="gray")
for trip, col in zip(TRIPS, ("blue", "darkorange", "purple")):
    for a, b in zip(trip, trip[1:]): s.line(X(a), Y(a), X(b), Y(b), color=col, arrow=False, sw=3)
    for v in trip:
        s.circle(X(v), Y(v), 6.5, fill=col, stroke=col)
        s.text(X(v) + (-26 if v in "BC" else 22), Y(v) + (7 if v in "BCE" else -10), Plain(v), size=20, color=col)
for v in "ABC": s.circle(X(v), Y(v), 14, dash=True, sw=1.8)
s.save("img/chains.svg")

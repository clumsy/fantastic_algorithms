"""tour: home and four doors. Left the way to the nearest door each time, right the shortest round. The minutes are the distances,
rounded."""
import itertools, math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

P = {"home": (5, 1), "A": (8, 2), "B": (12, 5), "C": (5, 5), "D": (1, 1)}
d = lambda a, b: round(math.dist(P[a], P[b]))
long = lambda t: sum(d(a, b) for a, b in zip(t, t[1:]))
near, left = ["home"], {"A", "B", "C", "D"}
while left:
    v = min(sorted(left), key=lambda w: d(near[-1], w)); near.append(v); left.remove(v)
near.append("home")
best = min((["home", *p, "home"] for p in itertools.permutations("ABCD")), key=long)
assert (long(near), long(best)) == (33, 25)
s = SVG(640, 232)
for k, (tour, col, name) in enumerate(((near, "black", "always the nearest: 33"), (best, "blue", "the best: 25"))):
    X = lambda v: 24 + 330 * k + 22 * P[v][0]; Y = lambda v: 176 - 34 * (P[v][1] - 1)
    for a, b in zip(tour, tour[1:]): s.line(X(a), Y(a), X(b), Y(b), color=col, arrow=False, sw=2.4)
    for v in P:
        s.circle(X(v), Y(v), 14 if v != "home" else 8, stroke="red" if v == "home" else "black", fill="red" if v == "home" else "white", sw=1.4)
        if v == "home": s.text(X(v) + 4, Y(v) + 28, Plain("home"), size=17, color="red")
        else: s.text(X(v), Y(v) + 6, Plain(v), size=18)
    s.text(24 + 330 * k + 143, 226, Plain(name), size=18, color="blue" if k else "gray")
s.save("img/tour.svg")

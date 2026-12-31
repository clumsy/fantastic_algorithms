"""two-ways: who stands on which step, and the two walkers. With Hal they come down on two sides; without him both have to pass Cleo."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

KNOW = ["Ann Bob", "Cleo Dan", "Cleo Gus", "Eve Finn", "Dan Hal"]
PAIR = {"Bob": "Cleo", "Dan": "Eve", "Finn": "Gus"}; PAIR.update({v: k for k, v in PAIR.items()})


def steps(alone, know):
    at = {a: 0 for a in alone}
    for k in range(5):
        for x in [x for x in at if at[x] == k]:
            near = [PAIR[x]] if k % 2 else [b for e in know for a, b in (e.split(), e.split()[::-1]) if a == x and PAIR.get(x) != b]
            for y in near: at.setdefault(y, k + 1)
    return at


one = steps(["Ann", "Hal"], KNOW); two = steps(["Ann"], KNOW[:4])
assert one == {"Ann": 0, "Hal": 0, "Bob": 1, "Dan": 1, "Cleo": 2, "Eve": 2, "Gus": 3, "Finn": 3}
assert two == {"Ann": 0, "Bob": 1, "Cleo": 2, "Dan": 3, "Gus": 3, "Eve": 4, "Finn": 4}
s = SVG(560, 344)
Y = lambda k: 300 - k * 66


def draw(X, at, blue, orange, extra, bridge, stop=None):
    P = {n: (X[n], Y(at[n])) for n in X}
    for a, b in extra: s.line(*P[a], *P[b], color="#bbbbbb", arrow=False, dash=True, sw=1.4)
    s.line(*P[bridge[0]], *P[bridge[1]], color="black", arrow=False, sw=5 if PAIR[bridge[0]] == bridge[1] else 1.6)
    for way, col in ((blue, "blue"), (orange, "darkorange")):
        for a, b in zip(way, way[1:]): s.line(*P[a], *P[b], color=col, arrow=False, sw=6 if PAIR.get(a) == b else 2.4)
    for n, (x, y) in P.items():
        col = "blue" if n in blue else "darkorange" if n in orange else "black"
        if n == stop: col = "purple"
        s.rect(x - 29, y - 16, 58, 32, stroke=col, fill="#f3e3f5" if n == stop else "white", sw=2.6 if n == stop else 1.8, dash=n in ("Ann", "Hal")); s.text(x, y + 6, Plain(n), size=18, color=col)


draw({"Ann": 82, "Bob": 82, "Cleo": 82, "Gus": 82, "Finn": 206, "Eve": 206, "Dan": 206, "Hal": 206}, one, ["Gus", "Cleo", "Bob", "Ann"], ["Finn", "Eve", "Dan", "Hal"], [("Cleo", "Dan")], ("Gus", "Finn"))
draw({"Ann": 430, "Bob": 430, "Cleo": 430, "Dan": 368, "Gus": 492, "Eve": 368, "Finn": 492}, two, ["Eve", "Dan", "Cleo"], ["Finn", "Gus", "Cleo"], [("Cleo", "Bob"), ("Bob", "Ann")], ("Eve", "Finn"), "Cleo")
for k in range(5): s.text(14, Y(k) + 6, Plain(str(k)), size=17, color="gray"); s.text(300, Y(k) + 6, Plain(str(k)), size=17, color="gray")
s.save("img/two-ways.svg")

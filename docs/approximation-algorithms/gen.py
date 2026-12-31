"""museum: eight corners, ten corridors, and guards at both ends of three corridors that share no corner.
covers: fourteen villages in two rows; the greedy rule takes three blocks of columns where the two rows would do."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

s = SVG(460, 250)
P = {"A": (60, 60), "B": (170, 36), "C": (290, 50), "D": (390, 110), "E": (290, 160), "F": (170, 130), "G": (70, 200), "H": (190, 222)}
E = ["BF", "AB", "BC", "CD", "DE", "EF", "FA", "FG", "GH", "HE"]
guards, red = [], []
for u, v in E:
    if u not in guards and v not in guards:
        guards += [u, v]; red.append(u + v)
assert red == ["BF", "CD", "GH"]
for u, v in E:
    s.line(*P[u], *P[v], color="red" if u + v in red else "#999999", arrow=False, sw=3.5 if u + v in red else 1.2)
for k, (x, y) in P.items():
    g = k in guards
    s.circle(x, y, 16, fill="#dde6ff" if g else "white", stroke="blue" if g else "black", sw=2 if g else 1)
    s.text(x, y + 6, k, size=17)
s.save("img/museum.svg")

s = SVG(400, 150)
CW, X0, Y0 = 48, 48, 46
for a, b, name in ((0, 4, "West: 8"), (4, 6, "Middle: 4"), (6, 7, "East: 2")):
    s.rect(X0 + a * CW - 18, Y0 - 24, (b - a) * CW - 10, CW + 44, fill="#eef2ff", stroke="blue", sw=1.8)
    s.text(X0 + (a + b - 1) / 2 * CW, Y0 + CW + 42, name, size=16, color="blue")
for r in range(2):
    s.rect(X0 - 26, Y0 - 14 + r * CW, 7 * CW - 4, 28, fill="none", stroke="red", dash=True, sw=1.6)
    for c in range(7):
        s.circle(X0 + c * CW, Y0 + r * CW, 7, fill="white")
s.text(X0 + 3 * CW, 14, "North and South: 7 each", size=16, color="red")
s.save("img/covers.svg")

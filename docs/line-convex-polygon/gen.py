"""chains: a table with eight corners and the line 5y - x = 16. Corner 1 is the lowest and corner 5 the highest (green); between them
the heights are sorted in both directions, and each way crosses the line once (blue sides, red part inside)."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

P = [(2, 0), (6, 0), (8, 2), (8, 6), (6, 8), (2, 8), (0, 6), (0, 2)]
h = [5 * y - x for x, y in P]
assert h == [-2, -6, 2, 22, 34, 38, 30, 10]
X, Y = lambda x: 70 + x * 32, lambda y: 286 - y * 32
s = SVG(400, 320)
s.parts.append('<polygon points="' + " ".join(f"{X(x)},{Y(y)}" for x, y in P) + '" fill="#f2f5ff" stroke="#999999" stroke-width="1.5"/>')
s.line(X(-1.4), Y((16 - 1.4) / 5), X(9.6), Y((16 + 9.6) / 5), color="gray", dash=True, arrow=False)
cut = []
for k in range(8):
    (x1, y1), (x2, y2), a, b = P[k], P[(k + 1) % 8], h[k] - 16, h[(k + 1) % 8] - 16
    if a * b < 0:
        t = a / (a - b); cut.append((x1 + (x2 - x1) * t, y1 + (y2 - y1) * t)); s.line(X(x1), Y(y1), X(x2), Y(y2), color="blue", arrow=False, sw=4.5)
s.line(X(cut[0][0]), Y(cut[0][1]), X(cut[1][0]), Y(cut[1][1]), color="red", arrow=False, sw=3)
for k, (x, y) in enumerate(P):
    top = k in (1, 5)
    s.circle(X(x), Y(y), 14, stroke="darkgreen" if top else "black", fill="#dff2dd" if top else "white", sw=2.4 if top else 1.2); s.text(X(x), Y(y) + 6, k, size=17, color="darkgreen" if top else "black")
s.save("img/chains.svg")

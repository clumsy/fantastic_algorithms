"""fan: a meadow with eight posts. The looks from post 0 are dashed and numbered; the slice of the sheep is light blue, and the only
piece of fence in it is blue."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

P = [(2, 0), (7, 0), (10, 3), (10, 6), (7, 9), (3, 9), (0, 6), (0, 3)]
q = (8, 6)
side = lambda a, b, p: (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
assert all(side(P[i], P[(i + 1) % 8], P[(i + 2) % 8]) > 0 for i in range(8))
lo, hi, looks = 1, 7, []
while hi - lo > 1:
    m = (lo + hi) // 2; looks.append(m)
    if side(P[0], P[m], q) >= 0: lo = m
    else: hi = m
assert looks == [4, 2, 3] and (lo, hi) == (3, 4) and side(P[3], P[4], q) > 0 and side(P[0], P[4], q) == -24 and side(P[0], P[2], q) == 30
s = SVG(460, 334)
X = lambda p: 72 + 32 * p[0]; Y = lambda p: 306 - 30 * p[1]
poly = lambda pts, fill, col, w: s.parts.append('<polygon points="' + " ".join(f"{X(p)},{Y(p)}" for p in pts) + f'" fill="{fill}" stroke="{col}" stroke-width="{w}"/>')
poly([P[0], P[3], P[4]], "#dde6ff", "none", 0)
for k, m in enumerate(looks, 1):
    s.line(X(P[0]), Y(P[0]), X(P[m]), Y(P[m]), color="gray", arrow=False, dash=True, sw=1.6)
    t = 0.5; x, y = X(P[0]) + t * (X(P[m]) - X(P[0])), Y(P[0]) + t * (Y(P[m]) - Y(P[0]))
    s.circle(x, y, 12, stroke="white", fill="white"); s.text(x, y + 6, Plain(str(k)), size=17, color="gray")
poly(P, "none", "black", 1.8)
s.line(X(P[3]), Y(P[3]), X(P[4]), Y(P[4]), color="blue", arrow=False, sw=5)
for i, p in enumerate(P):
    dx, dy = (0, 22) if p[1] == 0 else (0, -12) if p[1] == 9 else (18, 6) if p[0] == 10 else (-18, 6)
    s.circle(X(p), Y(p), 7 if i == 0 else 4.5, fill="black"); s.text(X(p) + dx, Y(p) + dy, Plain(str(i)), size=19)
s.circle(X(q), Y(q), 7, stroke="darkorange", fill="darkorange")
s.text(X(q) - 13, Y(q) + 7, Plain("sheep"), size=19, color="darkorange", anchor="end")
s.save("img/fan.svg")

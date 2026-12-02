"""The combine step of closest pair: the dividing line, the strip of width 2d, and the pair found."""
import math, random, sys
sys.path.insert(0, "../tools")
from svg import SVG
rnd = random.Random(4)
P = sorted((rnd.uniform(0.04, 0.96), rnd.uniform(0.06, 0.94)) for _ in range(18))
mid = len(P) // 2
midx = (P[mid - 1][0] + P[mid][0]) / 2
def best(pts):
    b = (math.inf, None)
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            b = min(b, (math.dist(pts[i], pts[j]), (pts[i], pts[j])))
    return b
dl, pl = best(P[:mid]); dr, pr = best(P[mid:]); d = min(dl, dr)
dall, pall = best(P)
W, H = 480, 320
s = SVG(W + 40, H + 70)
X = lambda p: 20 + W * p[0]; Y = lambda p: 20 + H * (1 - p[1])
s.rect(X((midx - d, 0)), 20, W * 2 * d, H, stroke="none", fill="#eef2ff")
s.line(X((midx, 0)), 14, X((midx, 0)), H + 26, color="gray", dash=True, arrow=False)
for (a, b), col in [(pl, "blue"), (pr, "blue")]:
    s.line(X(a), Y(a), X(b), Y(b), color=col, arrow=False, sw=1.5)
a, b = pall
if (a, b) not in (pl, pr):
    s.line(X(a), Y(a), X(b), Y(b), color="red", arrow=False, sw=2)
    for p in (a, b): s.circle(X(p), Y(p), 9, stroke="red", sw=1.5)
for p in P:
    inside = abs(p[0] - midx) < d
    s.circle(X(p), Y(p), 4, stroke="black", fill="black" if not inside else "blue")
s.text(20, H + 46, "blue: the best pair on each side, distance d; shaded: within d of the line; red: a closer pair across it", anchor="start", size=12, color="gray")
s.save("img/strip.svg")
print("d", d, "all", dall, "crossing", (a, b) not in (pl, pr))

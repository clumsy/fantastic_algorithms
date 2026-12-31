"""Monotone chain on a few points: the lower hull (blue), the upper hull (red), and the points popped."""
import random, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain
rnd = random.Random(3)
P = sorted({(rnd.randint(1, 19), rnd.randint(1, 12)) for _ in range(16)})
cross = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
popped = set()
def half(pts):
    h = []
    for p in pts:
        while len(h) >= 2 and cross(h[-2], h[-1], p) <= 0: popped.add(h.pop())
        h.append(p)
    return h
lo, up = half(P), half(P[::-1])
hull = set(lo) | set(up)
S, X0, Y0 = 26, 20, 20
X = lambda p: X0 + p[0] * S; Y = lambda p: Y0 + (13 - p[1]) * S
s = SVG(X0 + 20 * S + 20, Y0 + 13 * S + 10)
for chain, col in [(lo, "blue"), (up, "red")]:
    for a, b in zip(chain, chain[1:]): s.line(X(a), Y(a), X(b), Y(b), color=col, arrow=False, sw=2)
for p in P:
    on = p in hull
    s.circle(X(p), Y(p), 4 if on else 3.5, stroke="black", fill="black" if on else "white")
s.save("img/hull.svg")

# six nails: on the way there E throws out D and C; right, both halves
N = dict(A=(0, 2), B=(2, 0), C=(3, 1), D=(3, 4), E=(5, 0), F=(6, 3))
def names(pts): return "".join(k for p in pts for k, v in N.items() if v == p)
assert names(half([N[k] for k in "ABCDE"])) == "ABE" and names(half([N[k] for k in "ABCDEF"])) == "ABEF" and names(half([N[k] for k in "FEDCBA"])) == "FDA"
s = SVG(640, 260)
def nails(ox, labels):
    for k, (x, y) in N.items():
        s.circle(ox + x * 44, 210 - y * 44, 5, stroke="black", fill="black")
        dx, dy = labels[k]; s.text(ox + x * 44 + dx, 210 - y * 44 + dy, Plain(k), size=20)
def way(ox, keys, col, dash=False):
    for a, b in zip(keys, keys[1:]): s.line(ox + N[a][0] * 44, 210 - N[a][1] * 44, ox + N[b][0] * 44, 210 - N[b][1] * 44, color=col, arrow=False, sw=2.4, dash=dash)
way(30, "ABCD", "blue"); way(30, "DE", "gray", True)
for k in "CD":
    x, y = 30 + N[k][0] * 44, 210 - N[k][1] * 44
    for q in (1, -1): s.line(x - 11, y - 11 * q, x + 11, y + 11 * q, color="red", arrow=False, sw=2.4)
nails(30, dict(A=(-14, -8), B=(-4, 27), C=(20, 8), D=(-20, 4), E=(4, 27), F=(4, -12)))
way(350, "ABEF", "blue"); way(350, "FDA", "red")
nails(350, dict(A=(-14, -8), B=(-4, 27), C=(4, -12), D=(0, -14), E=(4, 27), F=(18, 6)))
s.save("img/six.svg")

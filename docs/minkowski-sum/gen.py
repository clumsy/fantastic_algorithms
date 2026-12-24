"""A triangle P and a square Q, their Minkowski sum P + Q (Q's shape swept around P), and the
edge directions of P (blue) and Q (red) merged by angle into the edges of the sum."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

P = [(0, 0), (4, 1), (1, 3)]
Q = [(0, 0), (2, 0), (2, 2), (0, 2)]


def edges(A):
    return [((A[(i + 1) % len(A)][0] - A[i][0], A[(i + 1) % len(A)][1] - A[i][1]), i) for i in range(len(A))]


def lowest(A):
    k = min(range(len(A)), key=lambda i: (A[i][1], A[i][0]))
    return A[k:] + A[:k]


Pl, Ql = lowest(P), lowest(Q)
EP = [(e, "P") for e, _ in edges(Pl)]; EQ = [(e, "Q") for e, _ in edges(Ql)]
ang = lambda e: math.atan2(e[1], e[0]) % (2 * math.pi)
merged = sorted(EP + EQ, key=lambda t: (ang(t[0]), t[1]))
S, cur = [], (Pl[0][0] + Ql[0][0], Pl[0][1] + Ql[0][1])
for e, who in merged:
    S.append((cur, who)); cur = (cur[0] + e[0], cur[1] + e[1])
s = SVG(480, 274)
U = 28
X = lambda x, ox: ox + x * U
Y = lambda y, oy: oy - y * U


def poly(A, ox, oy, col, fill):
    s.parts.append('<polygon points="' + " ".join(f"{X(x, ox):.1f},{Y(y, oy):.1f}" for x, y in A) + f'" fill="{fill}" stroke="{col}" stroke-width="2"/>')


poly(P, 30, 130, "blue", "#dde6ff"); s.text(X(1.7, 30), Y(1.4, 130), "P", size=14, color="blue", italic=True)
poly(Q, 30, 220, "red", "none"); s.text(X(1, 30), Y(0.8, 220), "Q", size=14, color="red", italic=True)
# the sum, with copies of Q at P's vertices drawn faintly
ox, oy = 200, 220
for (px, py) in P:
    s.parts.append('<polygon points="' + " ".join(f"{X(px + qx, ox):.1f},{Y(py + qy, oy):.1f}" for qx, qy in Q) + '" fill="none" stroke="#999999" stroke-dasharray="3,3"/>')
pts = [p for p, _ in S]
s.parts.append('<polygon points="' + " ".join(f"{X(x, ox):.1f},{Y(y, oy):.1f}" for x, y in pts) + '" fill="none" stroke="black" stroke-width="1"/>')
for k, (p, who) in enumerate(S):
    q = pts[(k + 1) % len(pts)]
    s.line(X(p[0], ox), Y(p[1], oy), X(q[0], ox), Y(q[1], oy), color="blue" if who == "P" else "red", arrow=False, sw=3)
poly(P, ox, oy, "blue", "none")
s.text(X(3, ox), Y(5.7, oy), "P + Q", size=13)
s.text(14, 250, Tex(f"the {len(S)} edges of $P + Q$ are $P$'s {len(P)} (blue) and $Q$'s {len(Q)} (red), sorted by direction;"), size=11, color="gray", anchor="start")
s.text(14, 266, Tex("dashed: $Q$ placed at each corner of $P$"), size=11, color="gray", anchor="start")
s.save("img/sum.svg")
print(pts)

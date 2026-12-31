"""sum: a table with three corners and a square robot, and the large table, whose sides are those of both in order of direction."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG

P, Q = [(0, 0), (4, 1), (1, 3)], [(0, 0), (2, 0), (2, 2), (0, 2)]
sides = lambda A, who: [((A[(i + 1) % len(A)][0] - A[i][0], A[(i + 1) % len(A)][1] - A[i][1]), who) for i in range(len(A))]
order = sorted(sides(P, "blue") + sides(Q, "darkorange"), key=lambda t: math.atan2(t[0][1], t[0][0]) % (2 * math.pi))
at, corners = (0, 0), []
for (dx, dy), col in order: corners.append((at, col)); at = (at[0] + dx, at[1] + dy)
assert at == (0, 0) and [c for c, _ in corners] == [(0, 0), (2, 0), (6, 1), (6, 3), (3, 5), (1, 5), (0, 2)]
U = 46
s = SVG(556, 262)


def poly(A, ox, oy, col, fill, dash=False, sw=2.4):
    s.parts.append('<polygon points="' + " ".join(f"{ox + x * U:.1f},{oy - y * U:.1f}" for x, y in A) + f'" fill="{fill}" stroke="{col}" stroke-width="{sw}"' + (' stroke-dasharray="4,4"' if dash else "") + "/>")


poly(P, 16, 150, "blue", "#dde6ff"); poly(Q, 16, 252, "darkorange", "#ffe2d9")
ox, oy = 262, 248
poly(P, ox, oy, "blue", "#dde6ff", sw=1.2)
for px, py in P: poly([(px + x, py + y) for x, y in Q], ox, oy, "#999999", "none", True, 1.2)
for k, ((x, y), col) in enumerate(corners):
    p, q = corners[(k + 1) % len(corners)][0]
    s.line(ox + x * U, oy - y * U, ox + p * U, oy - q * U, color=col, arrow=False, sw=5)
s.save("img/sum.svg")

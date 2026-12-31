"""walk: you at (0, 0) looking to (3, 1), a tree, a stone and a well, each with its cross product. fence: the same walk and the
fence from the tree to the stone, cut in the ratio of the two cross products.
products: vectors u and v from one point; the dot product is |u| times the length of v's shadow on u (blue), the cross product the
signed area of the parallelogram they span (shaded red).
straddle: two segments cross exactly when each one's endpoints lie on opposite sides of the other's line."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex, Plain

cross = lambda u, v: u[0] * v[1] - u[1] * v[0]
to, tree, stone, well = (3, 1), (1, 2), (2, 0), (6, 2)
assert [cross(to, p) for p in (tree, stone, well)] == [5, -2, 0]
s = SVG(520, 236)
U = 62; X = lambda x: 60 + x * U; Y = lambda y: 186 - y * U
for x in range(0, 8): s.line(X(x), Y(-0.4), X(x), Y(2.6), color="#e2e2e2", arrow=False)
for y in range(0, 3): s.line(X(-0.4), Y(y), X(7.2), Y(y), color="#e2e2e2", arrow=False)
s.line(X(3), Y(1), X(6.9), Y(2.3), color="gray", arrow=False, dash=True)
s.line(X(0), Y(0), X(3), Y(1), color="black", sw=2.5)
s.circle(X(0), Y(0), 7, fill="black"); s.text(X(0) - 6, Y(0) + 27, "you", size=17)
for p, name, col, dx, dy, a in ((tree, "tree", "blue", -14, 6, "end"), (stone, "stone", "red", 14, 22, "start"), (well, "well", "gray", 2, 30, "middle")):
    s.circle(X(p[0]), Y(p[1]), 8, stroke=col, fill={"blue": "#dde6ff", "red": "#ffdede"}.get(col, "white"), sw=2)
    s.text(X(p[0]) + dx, Y(p[1]) + dy, Plain(f"{name}: {cross(to, p)}".replace("-", "\u2212")), size=18, color=col, anchor=a)
s.text(X(1.35), Y(0.45) - 13, "left", size=16, color="gray"); s.text(X(1.62), Y(0.54) + 24, "right", size=16, color="gray")
s.save("img/walk.svg")

# the fence
k = 5 / 7; m = (tree[0] + k * (stone[0] - tree[0]), tree[1] + k * (stone[1] - tree[1]))
assert abs(cross(to, m)) < 1e-12 and abs(m[0] - 12 / 7) < 1e-12 and abs(m[1] - 4 / 7) < 1e-12
s = SVG(440, 270)
U = 104; X = lambda x: 50 + x * U; Y = lambda y: 232 - y * U
for x in range(0, 4): s.line(X(x), Y(-0.2), X(x), Y(2.15), color="#e2e2e2", arrow=False)
for y in range(0, 3): s.line(X(-0.2), Y(y), X(3.4), Y(y), color="#e2e2e2", arrow=False)
s.line(X(0), Y(0), X(3), Y(1), color="black", sw=2.5)
s.line(X(tree[0]), Y(tree[1]), X(m[0]), Y(m[1]), color="blue", arrow=False, sw=5); s.line(X(m[0]), Y(m[1]), X(stone[0]), Y(stone[1]), color="red", arrow=False, sw=5)
s.circle(X(tree[0]), Y(tree[1]), 8, stroke="blue", fill="#dde6ff", sw=2); s.text(X(tree[0]) - 14, Y(tree[1]) + 6, "tree", size=18, anchor="end")
s.circle(X(stone[0]), Y(stone[1]), 8, stroke="red", fill="#ffdede", sw=2); s.text(X(stone[0]) + 14, Y(stone[1]) + 22, "stone", size=18, anchor="start")
s.text(X(1.36) + 16, Y(1.28), Plain("5"), size=20, color="blue", anchor="start"); s.text(X(1.86) + 14, Y(0.28) + 5, Plain("2"), size=20, color="red", anchor="start")
s.circle(X(m[0]), Y(m[1]), 6, fill="white", stroke="black", sw=2); s.circle(X(0), Y(0), 7, fill="black"); s.text(X(0), Y(0) + 27, "you", size=17)
s.save("img/fence.svg")

# products
s = SVG(520, 250)
O, u, v = (70, 200), (260, -40), (120, -150)
U = (O[0] + u[0], O[1] + u[1]); V = (O[0] + v[0], O[1] + v[1]); UV = (U[0] + v[0], U[1] + v[1])
s.parts.append(f'<polygon points="{O[0]},{O[1]} {U[0]},{U[1]} {UV[0]},{UV[1]} {V[0]},{V[1]}" fill="#ffdddd" stroke="#e57373" stroke-width="1" stroke-dasharray="4,3"/>')
t = (u[0] * v[0] + u[1] * v[1]) / (u[0] ** 2 + u[1] ** 2)
F = (O[0] + t * u[0], O[1] + t * u[1])
s.line(V[0], V[1], F[0], F[1], color="gray", dash=True, arrow=False)
s.line(O[0], O[1], F[0], F[1], color="blue", arrow=False, sw=5)
s.line(O[0], O[1], U[0], U[1], sw=2)
s.line(O[0], O[1], V[0], V[1], sw=2)
s.text(U[0] + 14, U[1] + 5, "u", size=20, italic=True, anchor="start")
s.text(V[0] - 6, V[1] - 8, "v", size=20, italic=True)
s.text(O[0] + 34, O[1] - 18, "θ", size=19)
s.text((O[0] + F[0]) / 2 + 6, (O[1] + F[1]) / 2 + 24, "u · v = |u| × shadow", size=18, color="blue")
s.text((O[0] + UV[0]) / 2 + 30, (O[1] + UV[1]) / 2 - 4, "u × v = area", size=18, color="#c62828")
s.save("img/products.svg")

# straddle
s = SVG(600, 230)
def pair(ox, a, b, c, d, title, extend=None):
    A, B, Cc, D = [(ox + x, y) for x, y in (a, b, c, d)]
    if extend:                                    # both lines, dashed: cd crosses line ab beyond b, and line cd misses ab
        for P1, P2, col in ((A, B, "#7f9cff"), (Cc, D, "#e57373")):
            dx, dy = P2[0] - P1[0], P2[1] - P1[1]
            s.line(P1[0] - dx * extend, P1[1] - dy * extend, P2[0] + dx * extend, P2[1] + dy * extend, color=col, dash=True, arrow=False)
    s.line(A[0], A[1], B[0], B[1], color="blue", arrow=False, sw=2.5)
    s.line(Cc[0], Cc[1], D[0], D[1], color="red", arrow=False, sw=2.5)
    for P, n, col in ((A, "a", "blue"), (B, "b", "blue"), (Cc, "c", "red"), (D, "d", "red")):
        s.circle(P[0], P[1], 4, stroke=col, fill=col)
        s.text(P[0] + (13 if n in "bd" else -13), P[1] + 5, n, size=19, italic=True, color=col)
    for k, line in enumerate(title):
        s.text(ox + 125, 196 + 18 * k, line, size=17)
pair(15, (20, 150), (230, 60), (60, 30), (200, 170), ["each segment's ends are on", "opposite sides of the other: they cross"])
pair(305, (10, 150), (170, 82), (230, 20), (255, 140), [Tex("$c$, $d$ straddle line $ab$, but $a$, $b$ are"), Tex("both on one side of line $cd$: no crossing")], extend=0.35)
s.save("img/straddle.svg")

"""hands: the five ways in which six people at a round table shake hands in pairs without crossing arms.
three: the brackets (()())() as handshakes of eight people, as a binary tree and as a hexagon cut into triangles.
mirror: the walk ())(() goes below zero after three steps; turned round from there on it ends at -2."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG


def words(n):
    out = []
    def go(w, o, c):
        if len(w) == 2 * n: out.append(w); return
        if o < n: go(w + "(", o + 1, c)
        if c < o: go(w + ")", o, c + 1)
    go("", 0, 0); return out


def pairs(w):
    st, out = [], []
    for i, c in enumerate(w):
        if c == "(": st.append(i)
        else: out.append((st.pop(), i))
    return out


def table(s, cx, cy, r, w, color="red"):
    n = len(w)
    at = [(cx + r * math.sin(2 * math.pi * (i + 0.5) / n), cy - r * math.cos(2 * math.pi * (i + 0.5) / n)) for i in range(n)]
    s.circle(cx, cy, r, stroke="#999999")
    for a, b in pairs(w): s.line(*at[a], *at[b], color=color, arrow=False, sw=2.4)
    for i, (x, y) in enumerate(at):
        s.circle(x, y, 11, fill="white"); s.text(x, y + 5, i + 1, size=14)


s = SVG(620, 130)
W3 = words(3); assert len(W3) == 5
for k, w in enumerate(sorted(W3, key=lambda w: dict(pairs(w))[0])): table(s, 62 + k * 124, 65, 46, w)
s.save("img/hands.svg")

w = "(()())()"
def parse(w, i=0):
    if i >= len(w) or w[i] == ")": return None, i
    l, i = parse(w, i + 1); i += 1; r, i = parse(w, i); return (l, r), i
tree, _ = parse(w)
size = lambda t: 0 if t is None else 1 + size(t[0]) + size(t[1])
diag = []
def tri(t, a, b):
    if t is None: return
    k = a + 1 + size(t[0])
    if k - a > 1: diag.append((a, k))
    if b - k > 1: diag.append((k, b))
    tri(t[0], a, k); tri(t[1], k, b)
tri(tree, 0, size(tree) + 1)
assert size(tree) == 4 and len(diag) == 3
s = SVG(600, 210)
s.text(300, 24, w, size=24, mono=True)
table(s, 95, 125, 66, w)
pos = {}
def place(t, depth, x0, x1, path):
    if t is None: return
    x = (x0 + x1) / 2; pos[path] = (x, 64 + depth * 56)
    place(t[0], depth + 1, x0, x, path + "L"); place(t[1], depth + 1, x, x1, path + "R")
place(tree, 0, 215, 385, "")
for p, (x, y) in pos.items():
    for c in "LR":
        if p + c in pos: s.line(x, y, *pos[p + c], color="gray", arrow=False)
for p, (x, y) in pos.items(): s.circle(x, y, 11, fill="#dde6ff", stroke="blue", sw=1.6)
PX, PY, PR = 500, 125, 76
V = [(PX + PR * math.cos(math.pi / 2 + 2 * math.pi * i / 6 + math.pi / 6), PY + PR * math.sin(math.pi / 2 + 2 * math.pi * i / 6 + math.pi / 6)) for i in range(6)]
for i in range(6): s.line(*V[i], *V[(i + 1) % 6], color="black", arrow=False, sw=3 if i == 5 else 1.4)
for a, b in diag: s.line(*V[a], *V[b], color="red", arrow=False, sw=2.4)
s.save("img/three.svg")

bad = "())(()"
s = SVG(430, 196)
X, Y = lambda i: 50 + i * 50, lambda h: 62 - h * 40
s.line(X(0), Y(0), X(6), Y(0), color="gray", arrow=False); s.line(X(0), Y(-1), X(6), Y(-1), color="red", dash=True, arrow=False)
h, at = 0, [0]
for c in bad: h += 1 if c == "(" else -1; at.append(h)
hit = at.index(-1); assert hit == 3 and at[-1] == 0
flip = at[:hit + 1] + [-2 - v for v in at[hit + 1:]]; assert flip[-1] == -2
s.path("M" + " L".join(f"{X(i)},{Y(v)}" for i, v in enumerate(at)), sw=2.4, arrow=False)
s.path("M" + " L".join(f"{X(i)},{Y(v)}" for i, v in enumerate(flip) if i >= hit), color="blue", sw=2.4, dash=True, arrow=False)
for v in (0, -1, -2): s.text(X(0) - 12, Y(v) + 6, str(v).replace("-", "−"), size=16, color="red" if v == -1 else "gray", anchor="end")
s.text(X(6) + 10, Y(0) + 6, "bad", size=16, anchor="start"); s.text(X(6) + 10, Y(-2) + 6, "mirrored", size=16, color="blue", anchor="start")
s.save("img/mirror.svg")

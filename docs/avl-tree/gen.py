"""rotation: a right rotation at x and the left rotation that undoes it, with the subtrees A, B, C keeping their
left-to-right order. sorted: keys 1..7 inserted in order into a plain search tree (a path) and an AVL tree
(perfect, after four rotations), computed below."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

def tri(s, x, y, label):
    s.path(f"M{x},{y} L{x - 16},{y + 34} L{x + 16},{y + 34} Z", color="gray", arrow=False)
    s.text(x, y + 27, label, size=13, italic=True)
def node(s, x, y, k, col="black"):
    s.circle(x, y, 15, stroke=col, fill="white", sw=2 if col != "black" else 1)
    s.text(x, y + 5, k, size=14, color=col, italic=isinstance(k, str))
def edge(s, x1, y1, x2, y2, col="black"):
    s.line(x1, y1, x2, y2, color=col, arrow=False, sw=2 if col != "black" else 1)

s = SVG(560, 170)  # rotation
# left: x with left child y; y has A, B; x has C
edge(s, 140, 40, 95, 85, "red"); edge(s, 140, 40, 180, 77); edge(s, 95, 85, 65, 112); edge(s, 95, 85, 125, 112)
node(s, 140, 40, "x"); node(s, 95, 85, "y", "red"); tri(s, 65, 112, "A"); tri(s, 125, 112, "B"); tri(s, 180, 77, "C")
# right: y with A, and x with B, C
edge(s, 420, 40, 380, 77); edge(s, 420, 40, 465, 85, "red"); edge(s, 465, 85, 435, 112); edge(s, 465, 85, 495, 112)
node(s, 420, 40, "y", "red"); node(s, 465, 85, "x"); tri(s, 380, 77, "A"); tri(s, 435, 112, "B"); tri(s, 495, 112, "C")
s.path("M240,70 C270,55 300,55 330,70", color="black"); s.text(285, 48, "rotate right at x", size=12, color="gray")
s.path("M330,100 C300,115 270,115 240,100", color="black"); s.text(285, 132, "rotate left at y", size=12, color="gray")
s.text(280, 160, Tex("in order: $A$  $y$  $B$  $x$  $C$ on both sides"), size=12, color="gray")
s.save("img/rotation.svg")

# sorted insertion
class N:
    def __init__(s, k): s.k, s.l, s.r, s.h = k, None, None, 1
H = lambda t: t.h if t else 0
def fix(t): t.h = 1 + max(H(t.l), H(t.r)); return t
rot = [0]
def rr(t): y = t.l; t.l = y.r; y.r = t; rot[0] += 1; fix(t); return fix(y)
def rl(t): y = t.r; t.r = y.l; y.l = t; rot[0] += 1; fix(t); return fix(y)
def ins(t, k):
    if not t: return N(k)
    if k < t.k: t.l = ins(t.l, k)
    else: t.r = ins(t.r, k)
    fix(t); b = H(t.l) - H(t.r)
    if b > 1:
        if H(t.l.l) < H(t.l.r): t.l = rl(t.l)
        return rr(t)
    if b < -1:
        if H(t.r.r) < H(t.r.l): t.r = rr(t.r)
        return rl(t)
    return t
t = None
for k in range(1, 8): t = ins(t, k)
assert t.h == 3 and rot[0] == 4, (t.h, rot)
s = SVG(560, 260)
for i in range(7):                                # the path
    x, y = 40 + i * 30, 25 + i * 34
    if i: edge(s, x - 30, y - 34, x, y)
for i in range(7): node(s, 40 + i * 30, 25 + i * 34, i + 1)
s.text(130, 252, "plain search tree: height 7", size=12, color="gray")
def draw(t, x, y, dx):
    for c, sx in ((t.l, -1), (t.r, 1)):
        if c: edge(s, x, y, x + sx * dx, y + 60); draw(c, x + sx * dx, y + 60, dx / 2)
    node(s, x, y, t.k)
draw(t, 420, 60, 70)
s.text(420, 252, "AVL tree: height 3, after 4 rotations", size=12, color="gray")
s.save("img/sorted.svg")
print("ok", t.h, rot[0])

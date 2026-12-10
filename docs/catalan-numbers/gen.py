"""three: the Dyck word (()())() for n = 4 drawn three ways: as a mountain path that never goes below the axis,
as the binary tree w = ( left ) right, and as the triangulation of a hexagon that the tree describes. Below the
path, a bad path reflected after its first touch of -1 (the reflection argument)."""
import sys, math
sys.path.insert(0, "../tools")
from svg import SVG

w = "(()())()"
def parse(w, i=0):
    if i >= len(w) or w[i] == ")": return None, i
    l, i = parse(w, i + 1); i += 1; r, i = parse(w, i); return (l, r), i
tree, _ = parse(w)
size = lambda t: 0 if t is None else 1 + size(t[0]) + size(t[1])
diag = []; tris = []
def tri(t, a, b):
    if t is None: return
    k = a + 1 + size(t[0]); tris.append((a, k, b))
    if k - a > 1: diag.append((a, k))
    if b - k > 1: diag.append((k, b))
    tri(t[0], a, k); tri(t[1], k, b)
tri(tree, 0, size(tree) + 1)
assert size(tree) == 4 and len(diag) == 3 and len(tris) == 4

s = SVG(760, 330)
# 1. mountain path, and a bad path with its reflection
X0, Y0, U = 30, 120, 22
s.text(X0 + 4 * U, 30, "a path that never dips", size=12, color="gray")
s.line(X0, Y0, X0 + 8 * U, Y0, color="gray", arrow=False)
h = 0; pts = [(X0, Y0)]
for i, c in enumerate(w):
    h += 1 if c == "(" else -1; pts.append((X0 + (i + 1) * U, Y0 - h * U))
s.parts.append('<polyline points="' + " ".join(f"{x},{y}" for x, y in pts) + '" fill="none" stroke="red" stroke-width="2"/>')
for i, c in enumerate(w): s.text(X0 + (i + 0.5) * U, Y0 + 18, c, size=13)
bad = "())(()()"[:8]
Y1 = 250
s.text(X0 + 4 * U, 175, "a bad path, reflected after it first hits −1", size=12, color="gray")
s.line(X0, Y1, X0 + 8 * U, Y1, color="gray", arrow=False)
s.line(X0, Y1 + U, X0 + 8 * U, Y1 + U, color="gray", dash=True, arrow=False)
h = 0; pb = [(X0, Y1)]; pr = None; hit = None; hr = 0
for i, c in enumerate(bad):
    d = 1 if c == "(" else -1
    h += d
    if hit is None and h == -1: hit = i + 1; hr = h
    pb.append((X0 + (i + 1) * U, Y1 - h * U))
assert hit is not None
hr = -1; pr = [pb[hit]]
for i in range(hit, 8):
    d = 1 if bad[i] == "(" else -1; hr -= d; pr.append((X0 + (i + 1) * U, Y1 - hr * U))
assert hr == -2
s.parts.append('<polyline points="' + " ".join(f"{x},{y}" for x, y in pb) + '" fill="none" stroke="currentColor" stroke-width="1.5"/>')
s.parts.append('<polyline points="' + " ".join(f"{x},{y}" for x, y in pr) + '" fill="none" stroke="blue" stroke-width="1.5" stroke-dasharray="5 3"/>')
s.text(X0 + 8 * U + 6, Y1 + 2 * U + 4, "ends at −2", size=11, color="blue", anchor="start")
# 2. binary tree
TX = 300
s.text(TX + 90, 30, "( left ) right", size=12, color="gray")
pos = {}
def place(t, depth, x0, x1, path):
    if t is None: return
    x = (x0 + x1) / 2; pos[path] = (x, 60 + depth * 55)
    place(t[0], depth + 1, x0, x, path + "L"); place(t[1], depth + 1, x, x1, path + "R")
place(tree, 0, TX, TX + 180, "")
for p, (x, y) in pos.items():
    for c in "LR":
        if p + c in pos: s.line(x, y, *pos[p + c], color="gray", arrow=False)
for p, (x, y) in pos.items(): s.circle(x, y, 9, fill="white")
# 3. triangulation of the hexagon 0..5
PX, PY, PR = 640, 150, 90
V = [(PX + PR * math.cos(math.pi / 2 + 2 * math.pi * i / 6 + math.pi / 6), PY + PR * math.sin(math.pi / 2 + 2 * math.pi * i / 6 + math.pi / 6)) for i in range(6)]
s.text(PX, 30, "a triangulated hexagon", size=12, color="gray")
for i in range(6): s.line(*V[i], *V[(i + 1) % 6], color="currentColor", arrow=False)
for a, b in diag: s.line(*V[a], *V[b], color="red", arrow=False, sw=2)
for i, (x, y) in enumerate(V): s.text(x + (x - PX) * 0.15, y + (y - PY) * 0.15 + 4, i, size=12, color="gray")
s.text(PX, 285, "root triangle on edge 0–5", size=11, color="gray")
s.text(TX + 90, 290, "the same object, one of C₄ = 14", size=13)
s.save("img/three.svg")
print(w, tree, diag)

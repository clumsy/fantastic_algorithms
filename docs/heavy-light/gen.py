"""chains: the river with nine villages, cut into its main branch (blue) and three side pieces, and all pieces in one row."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

FLOWS = {"B": "A", "C": "A", "D": "B", "E": "B", "F": "D", "G": "D", "H": "F", "I": "C"}
kids = {v: [k for k, p in FLOWS.items() if p == v] for v in "ABCDEFGHI"}
size = lambda v: 1 + sum(map(size, kids[v]))
pieces = []
def cut(v):
    piece, side = [v], []
    while kids[piece[-1]]:
        k = sorted(kids[piece[-1]], key=size); side += k[:-1]; piece.append(k[-1])
    pieces.append(piece)
    for w in reversed(side): cut(w)
cut("A")
assert ["".join(p) for p in pieces] == ["ABDFH", "G", "E", "CI"]
COL = {v: c for p, c in zip(pieces, ("blue", "darkorange", "purple", "black")) for v in p}
P = {"A": (260, 28), "B": (170, 84), "C": (380, 84), "D": (110, 140), "E": (240, 140), "I": (430, 140), "F": (60, 196), "G": (170, 196), "H": (30, 252)}
s = SVG(520, 346)
for v, p in FLOWS.items():
    main = COL[v] == COL[p]
    s.line(*P[p], *P[v], color=COL[v] if main else "gray", arrow=False, sw=5 if main else 1.8, dash=not main)
for v, (x, y) in P.items(): s.circle(x, y, 19, stroke=COL[v], fill="white", sw=2.2); s.text(x, y + 7, Plain(v), size=20, color=COL[v])
x = 24
for p in pieces:
    for v in p: s.rect(x, 298, 48, 42, stroke=COL[v], fill="#dde6ff" if p == pieces[0] else "white", sw=2); s.text(x + 24, 326, Plain(v), size=20, color=COL[v]); x += 48
    x += 12
s.save("img/chains.svg")

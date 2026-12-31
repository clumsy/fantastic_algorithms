"""The 8 subsets of {a, b, c} as a cube, by size from bottom to top. The zeta transform makes one pass per
element: in pass a, every set containing a adds the value of the set without a (blue edges), then pass b
(red), then pass c (green). After the three passes each set holds the sum over all its subsets, each counted
once, because there is exactly one monotone path of passes from T up to S."""
import sys
sys.path.insert(0, "../tools")
import svg
from svg import SVG, Plain

svg.COLORS["green"] = "#2a8a2a"      # a third pass colour, with its own arrowhead

s = SVG(560, 290)
E = "abc"
POS = {0: (190, 268), 1: (70, 186), 2: (190, 186), 4: (310, 186), 3: (70, 98), 5: (190, 98), 6: (310, 98), 7: (190, 20)}
COL = {0: "blue", 1: "red", 2: "green"}
name = lambda S: " ".join(E[i] for i in range(3) if S >> i & 1) if S else "empty"
for S in range(8):
    for i in range(3):
        if S >> i & 1:
            (x1, y1), (x2, y2) = POS[S ^ (1 << i)], POS[S]
            s.line(x1, y1 - 14, x2, y2 + 15, color=COL[i], sw=1.6)
for S, (x, y) in POS.items():
    s.rect(x - 34, y - 14, 68, 28, stroke="black", fill="white")
    s.text(x, y + 6, Plain(name(S)), size=18)
for k in range(3): s.text(400, 110 + 34 * k, Plain(f"{k + 1}. round: {E[k]}"), size=19, color=COL[k], anchor="start")
s.save("img/lattice.svg")

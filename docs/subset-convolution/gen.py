"""The 8 subsets of {a, b, c} as a cube, by size from bottom to top. The zeta transform makes one pass per
element: in pass a, every set containing a adds the value of the set without a (blue edges), then pass b
(red), then pass c (green). After the three passes each set holds the sum over all its subsets, each counted
once, because there is exactly one monotone path of passes from T up to S."""
import sys
sys.path.insert(0, "../tools")
import svg
from svg import SVG, Tex

svg.COLORS["green"] = "#2a8a2a"      # a third pass colour, with its own arrowhead

s = SVG(620, 290)
E = "abc"
POS = {0: (200, 255), 1: (110, 175), 2: (200, 175), 4: (290, 175), 3: (110, 85), 5: (200, 85), 6: (290, 85), 7: (200, 20)}
COL = {0: "blue", 1: "red", 2: "green"}
name = lambda S: "{" + ",".join(E[i] for i in range(3) if S >> i & 1) + "}" if S else "{ }"
for S in range(8):
    for i in range(3):
        if S >> i & 1:
            (x1, y1), (x2, y2) = POS[S ^ (1 << i)], POS[S]
            s.line(x1, y1 - 12, x2, y2 + 12, color=COL[i], sw=1.6)
for S, (x, y) in POS.items():
    s.rect(x - 26, y - 11, 52, 22, stroke="black", fill="white")
    s.text(x, y + 5, name(S), size=13)
for k, i in enumerate(range(3)):
    s.text(350, 120 + 22 * k, Tex(f"pass ${E[i]}$: sets with ${E[i]}$ add the value of the set without ${E[i]}$"), size=12, color=COL[i], anchor="start")
s.text(350, 196, "after all three passes:", size=12, color="gray", anchor="start")
s.text(350, 214, "F(S) = sum of f(T), T inside S", size=12, color="gray", anchor="start")
s.save("img/lattice.svg")

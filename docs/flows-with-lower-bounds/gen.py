"""reduction: an edge u -> v that must carry between 2 and 5 units. Send the 2 up front: the edge keeps capacity
5 - 2 = 3, v has 2 more coming in than going out (fed from the new source S), u has 2 more going out (drained to
the new sink T)."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG
lo, hi = 2, 5
S = SVG(660, 220)
def node(x, y, t, col="black"):
    S.circle(x, y, 17, fill="white", stroke=col, sw=1.6); S.text(x, y + 6, t, size=17, color=col)
node(60, 110, "u"); node(240, 110, "v"); S.line(78, 110, 222, 110, arrow=True, sw=2); S.text(150, 100, f"[{lo}, {hi}]", size=16)
S.text(150, 150, "at least 2, at most 5", size=14, color="gray")
S.line(300, 110, 350, 110, color="gray", arrow=True, sw=2)
node(420, 150, "u"); node(600, 150, "v"); S.line(438, 150, 582, 150, arrow=True, sw=2); S.text(510, 140, str(hi - lo), size=16)
node(600, 40, "S", "red"); node(420, 40, "T", "red")
S.line(600, 58, 600, 132, color="red", arrow=True, sw=2); S.text(612, 100, str(lo), size=16, color="red", anchor="start")
S.line(420, 132, 420, 58, color="red", arrow=True, sw=2); S.text(408, 100, str(lo), size=16, color="red", anchor="end")
S.text(510, 205, "2 sent up front; S and T settle the difference", size=14, color="gray")
S.save("img/reduction.svg")

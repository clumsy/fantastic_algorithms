"""Three overlapping rectangles and the sweep line: the covered part of the line at one position."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG
RECTS = [(1, 1, 6, 4), (3, 2, 9, 7), (7, 0.5, 11, 3)]
XS = 5
S, X0, Y0 = 34, 20, 20
X = lambda x: X0 + x * S; Y = lambda y: Y0 + (8 - y) * S
s = SVG(X0 + 12 * S + 20, Y0 + 9 * S + 40)
for (x1, y1, x2, y2), col in zip(RECTS, ["#dde6ff", "#ffe2d9", "#dff2dd"]):
    s.rect(X(x1), Y(y2), (x2 - x1) * S, (y2 - y1) * S, stroke="black", fill=col)
s.line(X(XS), Y(8.3), X(XS), Y(-0.3), color="gray", dash=True, arrow=False)
cover = sorted((y1, y2) for x1, y1, x2, y2 in RECTS if x1 <= XS < x2)
merged = []
for a, b in cover:
    if merged and a <= merged[-1][1]: merged[-1][1] = max(merged[-1][1], b)
    else: merged.append([a, b])
for a, b in merged: s.line(X(XS), Y(a), X(XS), Y(b), color="red", arrow=False, sw=4)
total = sum(b - a for a, b in merged)
s.text(X(XS) + 8, Y(8.3) + 4, f"covered length here: {total}", anchor="start", size=12, color="red")
s.text(X0, Y0 + 9 * S + 24, "the area is the covered length integrated as the line sweeps from left to right", anchor="start", size=12, color="gray")
s.save("img/sweep.svg")
print("cover at", XS, merged, total)

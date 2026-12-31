"""tiles: 12 times 34 as a floor of 1 + 2 by 3 + 4. The corners are known, and the whole minus the corners is the other two together."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

a, b, c, d = 1, 2, 3, 4
assert (a + b) * (c + d) - a * c - b * d == a * d + b * c == 10
U, X0, Y0 = 62, 46, 40                              # the floor lies on its side, so that it fits a phone: 3 + 4 across, 1 + 2 down
s = SVG(X0 + 7 * U + 14, Y0 + 3 * U + 12)
for x, y, w, h, t, col, fill in ((0, 0, c, a, "1 · 3 = 3", "blue", "#dde6ff"), (c, 0, d, a, "1 · 4 = 4", "darkorange", "#ffe2d9"), (0, a, c, b, "2 · 3 = 6", "darkorange", "#ffe2d9"), (c, a, d, b, "2 · 4 = 8", "blue", "#dde6ff")):
    s.rect(X0 + x * U, Y0 + y * U, w * U, h * U, fill=fill, sw=1.8)
    s.text(X0 + (x + w / 2) * U, Y0 + (y + h / 2) * U + 7, Plain(t), size=21, color=col)
for x, w, t in ((0, c, "3"), (c, d, "4")): s.text(X0 + (x + w / 2) * U, Y0 - 13, Plain(t), size=21, color="gray")
for y, h, t in ((0, a, "1"), (a, b, "2")): s.text(X0 - 18, Y0 + (y + h / 2) * U + 7, Plain(t), size=21, color="gray")
s.save("img/tiles.svg")

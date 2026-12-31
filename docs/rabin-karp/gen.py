"""windows: from the piece 831 to 314. The 8 goes out at the front, and the 4 comes in at the back."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

T = "1432718314"
rest = [int(T[i:i + 3]) % 7 for i in range(8)]
assert rest == [3, 5, 5, 5, 4, 1, 5, 6] and [sum(map(int, T[i:i + 3])) for i in range(8)] == [8, 9, 12, 10, 16, 12, 12, 8] and ((5 - 800) * 10 + 4) % 7 == 6
C, X0 = 52, 10
s = SVG(X0 * 2 + 10 * C, 172)
for k, ch in enumerate(T):
    on = {6: ("darkorange", "#ffe2d9"), 9: ("blue", "#dde6ff")}.get(k, ("#999999", "white"))
    s.rect(X0 + k * C, 58, C, 50, stroke=on[0], fill=on[1], sw=2.4 if k in (6, 9) else 1.2)
    s.text(X0 + k * C + C / 2, 92, Plain(ch), size=25, color="black" if k not in (6, 9) else on[0])
for a, y, dy, t, col in ((6, 48, -9, "831 leaves 5", "gray"), (7, 118, 9, "314 leaves 6", "black")):
    x1, x2 = X0 + a * C + 3, X0 + (a + 3) * C - 3
    s.path(f"M{x1},{y} L{x1},{y + dy} L{x2},{y + dy} L{x2},{y}", color=col, arrow=False, sw=2); s.text((x1 + x2) / 2, y + (dy * 3 if dy > 0 else dy - 8) + (4 if dy > 0 else 0), Plain(t), size=19, color=col)
s.save("img/windows.svg")

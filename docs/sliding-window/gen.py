"""windows: eleven trees and the three longest stretches with two kinds; the longest of all is orange."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

T = "AAPAPCPPCCA"
found = [(a, b) for a in range(11) for b in range(a + 1, 12) if len(set(T[a:b])) == 2 and (a == 0 or len(set(T[a - 1:b])) > 2) and (b == 11 or len(set(T[a:b + 1])) > 2)]
assert found == [(0, 5), (4, 10), (8, 11)]
C, X0 = 49, 8
s = SVG(X0 * 2 + 11 * C, 176)
FILL = {"A": "#ffd9d0", "P": "#e3efc4", "C": "#ecd9f7"}
for k, ch in enumerate(T):
    x = X0 + k * C + C / 2; s.circle(x, 28, 19, fill=FILL[ch], sw=1.6); s.text(x, 35, Plain(ch), size=20); s.text(x, 70, Plain(str(k + 1)), size=16, color="gray")
for r, (a, b) in enumerate(found):
    on = b - a == 6; y = 86 + r * 30
    s.rect(X0 + a * C + 4, y, (b - a) * C - 8, 22, stroke="darkorange" if on else "#999999", fill="#ffe2d9" if on else "#eeeeee", sw=2.4 if on else 1.4); s.text(X0 + (a + b) * C / 2, y + 17, Plain(str(b - a)), size=17, color="darkorange" if on else "gray")
s.save("img/windows.svg")

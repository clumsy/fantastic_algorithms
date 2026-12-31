"""path: the path of 21 kilometres with the first two measurements at 8 and 13; what can be dropped is grey."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

h = lambda x: 300 + 50 * x if x < 15 else 1050 - 40 * (x - 15)
assert h(8) == 700 and h(13) == 950 and max(range(22), key=h) == 15
X = lambda x: 30 + x * 21; Y = lambda m: 214 - (m - 200) * 0.2
s = SVG(500, 262)
s.rect(X(0), 24, X(8) - X(0), 190, stroke="none", fill="#eeeeee"); s.text(X(4), 48, Plain("not here"), size=18, color="gray")
s.line(X(0), 214, X(21), 214, color="black", arrow=False, sw=1.4)
s.line(X(0), Y(h(0)), X(15), Y(h(15)), color="#777777", arrow=False, sw=2.4); s.line(X(15), Y(h(15)), X(21), Y(h(21)), color="#777777", arrow=False, sw=2.4)
for x in (8, 13):
    s.line(X(x), Y(h(x)), X(x), 214, color="darkorange", arrow=False, dash=True, sw=1.8); s.circle(X(x), Y(h(x)), 6.5, stroke="darkorange", fill="darkorange")
    s.text(X(x) - 11, Y(h(x)) - 9, Plain(str(h(x))), size=18, color="darkorange", anchor="end"); s.text(X(x), 235, Plain(str(x)), size=18, color="darkorange")
for x in (0, 21): s.text(X(x), 235, Plain(str(x)), size=18, color="gray")
s.text(X(17), 256, Plain("kilometres"), size=16, color="gray")
s.save("img/path.svg")

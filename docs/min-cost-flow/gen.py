"""network: the roads after the first lorry and after the second. The road between A and B is empty again in the end."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

TOLL = {"FA": 1, "FB": 5, "AB": 1, "AS": 5, "BS": 1}
FIRST, SECOND = ["FA", "AB", "BS"], ["FA", "AS", "FB", "BS"]
assert sum(TOLL[r] for r in FIRST) == 3 and sum(TOLL[r] for r in SECOND) == 12
AT = {"F": (26, 104), "A": (130, 28), "B": (130, 180), "S": (234, 104)}
LAB = {"FA": (64, 54), "FB": (64, 166), "AB": (146, 110), "AS": (196, 54), "BS": (196, 166)}
s = SVG(560, 246)
for x0, used, title in ((4, FIRST, "one lorry for 3"), (296, SECOND, "two lorries for 12")):
    for r, t in TOLL.items():
        (a, b), (c, d) = AT[r[0]], AT[r[1]]; L = ((c - a) ** 2 + (d - b) ** 2) ** 0.5; u, v = (c - a) / L * 21, (d - b) / L * 21
        on = r in used
        s.line(x0 + a + u, b + v, x0 + c - u, d - v, color="blue" if on else "#aaaaaa", sw=3.4 if on else 1.4, dash=not on)
        s.text(x0 + LAB[r][0], LAB[r][1] + 6, Plain(str(t)), size=19, color="blue" if on else "gray")
    for n, (x, y) in AT.items(): s.circle(x0 + x, y, 19, fill="white", sw=1.6); s.text(x0 + x, y + 7, Plain(n), size=19)
    s.text(x0 + 130, 236, Plain(title), size=18, color="gray")
s.save("img/network.svg")

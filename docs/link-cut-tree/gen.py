"""paths: the ten stations after a train from 1 to 8, and after one from 1 to 10. Each line has its own colour."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

UP = {2: 1, 3: 1, 4: 2, 5: 2, 6: 3, 7: 3, 8: 4, 9: 5, 10: 6}
AT = {1: (118, 26), 2: (66, 92), 3: (184, 92), 4: (30, 158), 5: (102, 158), 6: (160, 158), 7: (222, 158), 8: (30, 224), 9: (102, 224), 10: (160, 224)}
BEFORE = {"darkorange": [1, 2, 4, 8], "blue": [3, 6, 10], "purple": [5, 9]}
AFTER = {"darkorange": [1, 3, 6, 10], "blue": [2, 4, 8], "purple": [5, 9]}
assert [sum(v) for v in BEFORE.values()] == [15, 19, 14] and sum(AFTER["darkorange"]) == 20
s = SVG(560, 290)
for x0, lines, title in ((4, BEFORE, "after a train to 8"), (302, AFTER, "after a train to 10")):
    col = {(a, b): c for c, l in lines.items() for a, b in zip(l, l[1:])}
    for v, u in UP.items():
        c = col.get((u, v)); (a, b), (p, q) = AT[u], AT[v]
        s.line(x0 + a, b, x0 + p, q, color=c or "#999999", arrow=False, dash=c is None, sw=5 if c else 1.6)
    for v, (x, y) in AT.items():
        c = next((k for k, l in lines.items() if v in l), "black")
        s.circle(x0 + x, y, 18, stroke=c, fill="white", sw=2.2); s.text(x0 + x, y + 7, Plain(str(v)), size=19)
    s.text(x0 + 126, 278, Plain(title), size=18, color="gray")
s.line(250, 125, 296, 125, color="gray", sw=2)
s.save("img/paths.svg")

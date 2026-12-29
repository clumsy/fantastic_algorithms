"""The powers 1 to 30 of 4, divided by 33, in rows of ten. All the rows are equal, so power 21 = 3 * 7 is power 1 again."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

n, e, d, m = 33, 3, 7, 4
v = [pow(m, k, n) for k in range(1, 31)]
assert v[:10] == v[10:20] == v[20:] and v[e - 1] == 31 and v[e * d - 1] == m
C, X0, Y0 = 37, 98, 32
s = SVG(470, 188)
mark = {0: "blue", e - 1: "red", e * d - 1: "blue"}
for r in range(3):
    y = Y0 + r * 42
    s.text(X0 - 10, y + 22, Plain(f"{10 * r + 1} to {10 * r + 10}"), size=15, color="gray", anchor="end")
    for i in range(10):
        k = 10 * r + i; col = mark.get(k)
        s.rect(X0 + i * C, y, C - 4, 32, stroke=col or "#bbbbbb", sw=2.2 if col else 1.2, fill={"blue": "#dde6ff", "red": "#ffdede"}.get(col, "none"))
        s.text(X0 + i * C + C / 2 - 2, y + 22, Plain(str(v[k])), size=18, color=col or "#777777")
mid = lambda i: X0 + i * C + C / 2 - 2
s.text(mid(0), 22, "message", size=15, color="blue")
s.text(mid(2), 22, "sent", size=15, color="red")
s.text(X0, Y0 + 3 * 42 + 16, Plain("power 21: the message again"), size=15, color="blue", anchor="start")
s.save("img/rows.svg")

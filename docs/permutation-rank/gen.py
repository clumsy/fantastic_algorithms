"""rank: the order Cat, Ann, Dan, Bob. Under each person how many free ones come before, times the lines each of them has, and
the lines to skip, 13 in all."""
import sys
from math import factorial
sys.path.insert(0, "../tools")
from svg import SVG, Plain
order = "CADB"; n = len(order)
used, rows = set(), []
for i, p in enumerate(order):
    rows.append((p, sum(1 for q in "ABCD" if q < p and q not in used), factorial(n - 1 - i))); used.add(p)
total = sum(c * f for _, c, f in rows); assert total == 13
W = 92
s = SVG(520, 150)
for i, (p, c, f) in enumerate(rows):
    x = 60 + i * W
    s.rect(x - 26, 12, 52, 38, stroke="black", fill="#eeeeee"); s.text(x, 38, p, size=22)
    s.text(x, 80, Plain(f"{c} × {f}"), size=18, color="blue"); s.text(x, 116, c * f, size=20, color="red")
    if i: s.text(x - W / 2, 116, "+", size=20, color="gray")
s.text(60 + 4 * W - 10, 116, Plain(f"= {total}"), size=22, color="red")
s.save("img/rank.svg")
print("rank", total)

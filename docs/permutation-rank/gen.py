"""Ranking the permutation 2 0 3 1 of {0, 1, 2, 3}: smaller unused values times factorials."""
import sys
from math import factorial
sys.path.insert(0, "../tools")
from svg import SVG
P = [2, 0, 3, 1]; n = len(P)
used, rows, r = set(), [], 0
for i, v in enumerate(P):
    smaller = sum(1 for u in range(v) if u not in used)
    rows.append((v, smaller, factorial(n - 1 - i))); r += smaller * factorial(n - 1 - i); used.add(v)
CW = 90
s = SVG(20 + n * CW + 260, 170)
for i, (v, sm, f) in enumerate(rows):
    x = 20 + i * CW
    s.rect(x, 20, CW - 10, 36, stroke="black"); s.text(x + (CW - 10) / 2, 44, v, size=18)
    s.text(x + (CW - 10) / 2, 80, f"{sm} smaller", size=12, color="blue")
    s.text(x + (CW - 10) / 2, 100, f"× {n - 1 - i}! = {f}", size=12, color="gray")
    s.text(x + (CW - 10) / 2, 124, sm * f, size=14, color="red")
s.text(20 + n * CW + 10, 44, f"rank = {' + '.join(str(sm * f) for _, sm, f in rows)} = {r}", anchor="start", size=15, color="red")
s.text(20 + n * CW + 10, 70, "smaller: values below it not used earlier", anchor="start", size=12, color="gray")
s.text(20, 156, "the blue digits 2 0 1 0 are the rank written in the factorial number system", anchor="start", size=12, color="gray")
s.save("img/rank.svg")
print("rank", r)

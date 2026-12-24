"""The reachable (sum of group 1, sum of group 2) pairs after each number, for 4 5 2 3 1 3."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex
XS = [4, 5, 2, 3, 1, 3]
S = sum(XS) // 3
reach = {(0, 0)}
stages = [set(reach)]
for x in XS:
    reach = {p for a, b in reach for p in [(a, b), (a + x, b), (a, b + x)] if p[0] <= S and p[1] <= S}
    stages.append(set(reach))
CS, G = 18, 14
s = SVG(20 + len(stages) * ((S + 1) * CS + G) + 10, (S + 1) * CS + 70)
for k, st in enumerate(stages):
    x0 = 20 + k * ((S + 1) * CS + G)
    s.text(x0 + (S + 1) * CS / 2, 16, "start" if k == 0 else f"after {XS[k - 1]}", size=11, color="gray")
    for a in range(S + 1):
        for b in range(S + 1):
            on = (a, b) in st
            goal = (a, b) == (S, S) and k == len(stages) - 1
            s.rect(x0 + b * CS, 24 + (S - a) * CS, CS, CS, stroke="red" if goal and on else "#cccccc", fill="blue" if on else "white", sw=2 if goal and on else 1)
s.text(20, (S + 1) * CS + 50, Tex(f"grid cell $(a, b)$: group 1 sums to $a$, group 2 to $b$; each total is {S}, so the top-right cell means a solution"), anchor="start", size=12, color="gray")
s.save("img/reach.svg")
print(S, [len(x) for x in stages], (S, S) in reach)

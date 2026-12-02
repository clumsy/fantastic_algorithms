"""Meet in the middle on six numbers: subset sums of each half, and the pair that adds up to the target."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG
XS, TARGET = [8, 3, 11, 6, 2, 9], 25
L, R = XS[:3], XS[3:]
def sums(v):
    out = [(0, ())]
    for i, x in enumerate(v): out += [(s + x, m + (x,)) for s, m in out]
    return sorted(out)
SL, SR = sums(L), sums(R)
hit = next((a, b) for a in SL for b in SR if a[0] + b[0] == TARGET)
CW, X0 = 58, 150
s = SVG(X0 + 8 * CW + 30, 230)
s.text(20, 24, f"numbers {XS}, target {TARGET}", anchor="start", size=13)
for row, (name, lst, y) in enumerate([(f"left half {L}", SL, 60), (f"right half {R}", SR, 140)]):
    s.text(X0 - 10, y + 22, name, anchor="end", size=12, color="gray")
    for k, (v, m) in enumerate(lst):
        on = (v, m) in hit
        s.rect(X0 + k * CW, y, CW - 6, 34, stroke="red" if on else "black", sw=2 if on else 1)
        s.text(X0 + k * CW + (CW - 6) / 2, y + 22, v, size=14, color="red" if on else "black")
a, b = hit
ia, ib = SL.index(a), SR.index(b)
s.line(X0 + ia * CW + (CW - 6) / 2, 96, X0 + ib * CW + (CW - 6) / 2, 138, color="red")
s.text(20, 210, f"{a[0]} {'+'.join(map(str, a[1])) and '= ' + '+'.join(map(str, a[1]))} from the left and {b[0]} = {'+'.join(map(str, b[1]))} from the right: {a[0]} + {b[0]} = {TARGET}; 2 × 8 sums instead of 64 subsets", anchor="start", size=12, color="gray")
s.save("img/halves.svg")
print(SL, SR, hit)

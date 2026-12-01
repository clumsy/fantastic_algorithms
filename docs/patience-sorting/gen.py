import sys
sys.path.insert(0, "../tools")
from svg import SVG
import bisect

A = [5, 2, 8, 6, 3, 6, 9, 7]
tops, topIdx, prev, piles = [], [], [-1] * len(A), []
for i, x in enumerate(A):
    p = bisect.bisect_left(tops, x)
    if p > 0: prev[i] = topIdx[p - 1]
    if p == len(tops): tops.append(x); topIdx.append(i); piles.append([])
    else: tops[p] = x; topIdx[p] = i
    piles[p].append(i)
lis, i = [], topIdx[-1]
while i != -1: lis.append(i); i = prev[i]
lis = set(lis)
CW, CH = 50, 34
X0, Y0 = 40, 60
s = SVG(X0 + len(piles) * (CW + 30) + 40, Y0 + max(len(p) for p in piles) * CH + 50)
pos = {}
for p, pile in enumerate(piles):
    x = X0 + p * (CW + 30)
    s.text(x + CW / 2, Y0 - 16, f"pile {p + 1}", size=12, color="gray")
    for d, i in enumerate(pile):
        y = Y0 + d * CH
        on = i in lis
        s.rect(x, y, CW, CH - 4, stroke="red" if on else "black", sw=2 if on else 1)
        s.text(x + CW / 2, y + 20, A[i], color="red" if on else "black")
        pos[i] = (x, y)
for i, pv in enumerate(prev):
    if pv != -1 and i in lis:
        (x1, y1), (x2, y2) = pos[i], pos[pv]
        s.line(x1, y1 + 13, x2 + CW + 2, y2 + 13, color="red")
s.text(X0, Y0 + max(len(p) for p in piles) * CH + 30, "deal order: " + " ".join(map(str, A)) + "   →   longest increasing subsequence " + " ".join(str(A[i]) for i in sorted(lis)), anchor="start", size=13)
s.save("img/piles.svg")
print(piles, sorted(A[i] for i in lis))

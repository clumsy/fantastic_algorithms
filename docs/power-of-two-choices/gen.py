"""Histogram of bin loads for 100,000 balls in 100,000 bins, one random bin vs the better of two."""
import math
import random
import sys
sys.path.insert(0, "../tools")
from svg import SVG

N = 100000


def loads(d, seed):
    rnd = random.Random(seed)
    load = [0] * N
    for _ in range(N):
        best = rnd.randrange(N)
        for _ in range(d - 1):
            c = rnd.randrange(N)
            if load[c] < load[best]: best = c
        load[best] += 1
    h = [0] * (max(load) + 1)
    for l in load: h[l] += 1
    return h


H = {1: loads(1, 1), 2: loads(2, 2)}
K = max(len(h) for h in H.values())
X0, Y0, BW, PH = 70, 30, 76, 220
s = SVG(X0 + K * BW + 160, Y0 + PH + 60)
top = math.log10(N)
y = lambda v: Y0 + PH - PH * math.log10(v) / top if v >= 1 else Y0 + PH
for e in range(0, int(top) + 1):
    yy = Y0 + PH - PH * e / top
    s.line(X0 - 4, yy, X0 + K * BW, yy, color="#dddddd", arrow=False)
    s.text(X0 - 8, yy + 4, f"{10 ** e:,}", anchor="end", size=11, color="gray")
for k in range(K):
    for d, col, off in [(1, "gray", 8), (2, "blue", 40)]:
        v = H[d][k] if k < len(H[d]) else 0
        if v:
            s.rect(X0 + k * BW + off, y(v), 28, Y0 + PH - y(v), stroke=col, fill=col)
            s.text(X0 + k * BW + off + 14, y(v) - 4, f"{v:,}", size=9, color=col)
    s.text(X0 + k * BW + BW / 2, Y0 + PH + 18, k, size=12)
s.text(X0 + K * BW / 2, Y0 + PH + 40, "balls in a bin", size=13)
s.text(X0 - 50, Y0 - 12, "bins (log scale)", anchor="start", size=12, color="gray")
s.rect(X0 + K * BW + 20, Y0 + 10, 14, 14, stroke="gray", fill="gray"); s.text(X0 + K * BW + 40, Y0 + 22, "one random bin", anchor="start", size=12)
s.rect(X0 + K * BW + 20, Y0 + 34, 14, 14, stroke="blue", fill="blue"); s.text(X0 + K * BW + 40, Y0 + 46, "better of two", anchor="start", size=12, color="blue")
s.save("img/loads.svg")
print({d: h for d, h in H.items()})

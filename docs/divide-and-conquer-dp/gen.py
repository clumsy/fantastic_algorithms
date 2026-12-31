"""Forty houses and the last of three post boxes: where it takes over best for the first i houses (red, a staircase), the
places that divide and conquer tries for each i (blue), and the triangle that the plain way tries."""
import random, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

random.seed(7)
x = sorted([random.gauss(c, 4) for c in (10, 40, 55, 90) for _ in range(10)])
n, K = len(x), 3
S, Q = [0.0], [0.0]
for v in x:
    S.append(S[-1] + v); Q.append(Q[-1] + v * v)
cost = lambda j, i: max(0.0, Q[i] - Q[j] - (S[i] - S[j]) ** 2 / (i - j)) if i > j else 0.0
prev = [cost(0, i) for i in range(n + 1)]
boxes = []
for g in range(2, K + 1):
    cur, arg = [float("inf")] * (n + 1), [0] * (n + 1)

    def solve(lo, hi, olo, ohi, depth):
        if lo > hi:
            return
        mid = (lo + hi) // 2
        for j in range(olo, min(mid, ohi) + 1):
            v = prev[j] + cost(j, mid)
            if v < cur[mid]:
                cur[mid], arg[mid] = v, j
        if g == K:
            boxes.append((lo, hi, olo, min(mid, ohi), mid, arg[mid], depth))
        solve(lo, mid - 1, olo, arg[mid], depth + 1)
        solve(mid + 1, hi, arg[mid], ohi, depth + 1)

    solve(0, n, 0, n, 0)
    prev, opt = cur, arg

C, L, T = 11, 46, 8
px = lambda i: L + i * C
py = lambda j: T + (n - j) * C
s = SVG(L + n * C + 14, T + n * C + 58)
# the triangle j <= i that the plain DP scans
s.parts.append(f'<path d="M{px(0)},{py(0)} L{px(n)},{py(0)} L{px(n)},{py(n)} Z" fill="#999999" fill-opacity="0.15" stroke="#999999" stroke-dasharray="5,2"/>')
for lo, hi, olo, ohi, mid, o, d in boxes:
    s.line(px(mid), py(olo), px(mid), py(ohi), color="blue", arrow=False, sw=1.2)
for i in range(n + 1):
    s.circle(px(i), py(opt[i]), 3.4, stroke="red", fill="red")
s.line(px(0), py(0) + 8, px(n), py(0) + 8, color="gray", arrow=False)
s.line(px(0) - 8, py(0), px(0) - 8, py(n), color="gray", arrow=False)
for v in (0, 10, 20, 30, 40):
    s.text(px(v), py(0) + 27, v, size=16, color="gray")
    s.text(px(0) - 14, py(v) + 6, v, size=16, color="gray", anchor="end")
s.text(px(n / 2), py(0) + 50, Plain("how many houses"), size=18, color="gray")
s.text(px(0) + 12, py(n) + 16, Plain("where the last box takes over"), size=18, color="gray", anchor="start")
s.save("img/opt.svg")


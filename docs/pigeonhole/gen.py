"""boxes: the 7 prefix sums of a = 4 9 1 7 5 3 mod 6 dropped into 6 boxes; P3 = 14 and P5 = 26 both land in box 2,
so the run between them, 7 + 5 = 12, is a multiple of 6.
birthday: the probability that k people out of 365 days include a shared birthday, crossing 1/2 at k = 23."""
import sys, math
sys.path.insert(0, "../tools")
from svg import SVG, Tex

a, n = [4, 9, 1, 7, 5, 3], 6
P = [0]
for x in a: P.append(P[-1] + x)
box = {}
first = None
for i, p in enumerate(P):
    if p % n in box and first is None: first = (box[p % n], i)
    box.setdefault(p % n, i)
l, r = first
assert sum(a[l:r]) % n == 0 and (l, r) == (3, 5), (first, P)
s = SVG(660, 260)
s.text(150, 22, f"prefix sums of {' '.join(map(str, a))} mod {n}", size=12, color="gray")
for b in range(n):
    x = 20 + b * 46
    s.rect(x, 150, 40, 70, stroke="#999999")
    s.text(x + 20, 238, b, size=11, color="gray")
stack = {}
for i, p in enumerate(P):
    b = p % n; k = stack.get(b, 0); stack[b] = k + 1
    hot = i in (l, r)
    s.circle(20 + b * 46 + 20, 200 - k * 30, 13, stroke="red" if hot else "black", fill="white", sw=2 if hot else 1)
    s.text(20 + b * 46 + 20, 204 - k * 30, f"P{i}", size=10, color="red" if hot else "black")
s.text(150, 50, f"{len(P)} sums, {n} boxes: P{l} = {P[l]} and P{r} = {P[r]} share box {P[l] % n},", size=12, color="red")
s.text(150, 66, f"so a[{l}..{r}) sums to {P[r] - P[l]}, a multiple of {n}", size=12, color="red")
# birthday curve
X0, Y0, Wd, Ht = 360, 220, 270, 170
q, pts = 1.0, []
for k in range(1, 71):
    pts.append((k, 1 - q)); q *= 1 - k / 365
k23 = next(k for k, p in pts if p > 0.5)
assert k23 == 23
s.line(X0, Y0, X0 + Wd, Y0, color="gray", arrow=False); s.line(X0, Y0, X0, Y0 - Ht, color="gray", arrow=False)
fx = lambda k: X0 + Wd * k / 70; fy = lambda p: Y0 - Ht * p
s.path("M" + " L".join(f"{fx(k):.1f},{fy(p):.1f}" for k, p in pts), color="blue", arrow=False, sw=2)
s.line(X0, fy(0.5), fx(23), fy(0.5), color="red", dash=True, arrow=False); s.line(fx(23), fy(0.5), fx(23), Y0, color="red", dash=True, arrow=False)
for v in (0, 0.5, 1): s.text(X0 - 6, fy(v) + 4, v, size=10, color="gray", anchor="end")
for k in (23, 50, 70): s.text(fx(k), Y0 + 14, k, size=10, color="red" if k == 23 else "gray")
s.text(X0 + Wd / 2, 22, Tex(r"$P($two of $k$ people share a birthday$)$"), size=12, color="gray")
s.text(X0 + Wd / 2, Y0 + 32, "people k", size=11, color="gray")
s.save("img/pigeonhole.svg")
print(P, first)

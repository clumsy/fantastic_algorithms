"""scan: an array as bars above and below zero, with Kadane's running sum, the best sum of a run ending at each
position (orange, reset to the element whenever it would start below zero), and the best run shaded."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

a = [2, -3, 4, -1, 2, 1, -5, 3, -2, 4, -6, 1]
run, best, lo, hi, start, R = 0, -1e9, 0, 0, 0, []
for i, x in enumerate(a):
    if run <= 0: run, start = x, i
    else: run += x
    R.append(run)
    if run > best: best, lo, hi = run, start, i + 1
s = SVG(600, 270)
x0, w, y0, u = 30, 45, 150, 14
s.rect(x0 + lo * w, 14, (hi - lo) * w, 232, stroke="none", fill="#e8f5e9")
s.line(x0 - 10, y0, x0 + len(a) * w + 10, y0, color="gray", arrow=False)
for i, x in enumerate(a):
    s.rect(x0 + i * w + 8, y0 - max(x, 0) * u, w - 16, abs(x) * u, stroke="#2962ff" if x > 0 else "#d63031", fill="#dde6ff" if x > 0 else "#ffdddd")
    s.text(x0 + i * w + w / 2, y0 + 7 * u + 4, str(x), size=15, color="gray")
pts = " ".join(f"{x0 + i * w + w / 2},{y0 - r * u}" for i, r in enumerate(R))
s.parts.append(f'<polyline points="{pts}" fill="none" stroke="darkorange" stroke-width="2.5"/>')
for i, r in enumerate(R): s.circle(x0 + i * w + w / 2, y0 - r * u, 4, stroke="darkorange", fill="darkorange")
s.text(x0 + (lo + hi) / 2 * w, 30, f"best run, sum {best}", size=16, color="darkgreen")
s.save("img/scan.svg")
print(best, lo, hi, R)

# a price chart: the running total of the array is a price, each element a day's change. The best stretch is the
# best buy and sell: buy at the lowest price seen so far, sell at the highest later price.
P = [0]
for x in a: P.append(P[-1] + x)
bl, br, low = 0, 0, 0
for r_ in range(1, len(P)):
    if P[r_ - 1] < P[low]: low = r_ - 1
    if P[r_] - P[low] > P[br] - P[bl]: bl, br = low, r_
assert P[br] - P[bl] == best and (bl, br) == (lo, hi)
s = SVG(600, 250)
x0, w, ym, u = 40, 42, 150, 18
X = lambda i: x0 + i * w; Yp = lambda v: ym - v * u
s.line(X(0) - 10, Yp(0), X(len(a)) + 10, Yp(0), color="#dddddd", arrow=False)
pts = " ".join(f"{X(i)},{Yp(v)}" for i, v in enumerate(P))
s.parts.append(f'<polyline points="{pts}" fill="none" stroke="black" stroke-width="2"/>')
for i, v in enumerate(P):
    s.circle(X(i), Yp(v), 3.5, stroke="black", fill="white", sw=1.5)
s.line(X(bl), Yp(P[bl]), X(br), Yp(P[bl]), color="gray", dash=True, arrow=False)
s.line(X(br), Yp(P[bl]), X(br), Yp(P[br]) + 6, color="darkgreen", sw=2)
s.text(X(br) + 8, (Yp(P[bl]) + Yp(P[br])) / 2 + 4, f"+{best}", size=14, color="darkgreen", anchor="start")
s.circle(X(bl), Yp(P[bl]), 6, stroke="blue", sw=2); s.text(X(bl), Yp(P[bl]) + 24, f"buy at {P[bl]}", size=13, color="blue")
s.circle(X(br), Yp(P[br]), 6, stroke="red", sw=2); s.text(X(br), Yp(P[br]) - 14, f"sell at {P[br]}", size=13, color="red")
s.text(300, 238, "the running total as a price; days " + f"{bl + 1} to {br} are the best stretch, sum {best}", size=12, color="gray")
s.save("img/price.svg")
print("price", bl, br, best)

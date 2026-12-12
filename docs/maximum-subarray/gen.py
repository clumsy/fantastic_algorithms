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

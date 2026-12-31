"""sweep: seven intervals on a line (top) and the count of intervals covering each position (bottom), which steps up at
every left end and down at every right end. Where the count is positive the union covers the line (blue); its largest
value is the most intervals sharing a point (red)."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

I = [(1, 5), (2, 4), (3, 8), (10, 13), (11, 15), (12, 14), (17, 20)]
X = lambda x: 10 + x * 28
s = SVG(720, 280)
for k, (l, r) in enumerate(I):
    y = 20 + k * 16
    s.line(X(l), y, X(r), y, color="black", arrow=False, sw=3)
ev = sorted([(l, 1) for l, r in I] + [(r, -1) for l, r in I], key=lambda e: (e[0], -e[1]))
c = 0; pts = [(X(0), 250)]; best = max
cur = 0; peak = 0
for x, d in ev:
    pts.append((X(x), 250 - cur * 30)); cur += d; pts.append((X(x), 250 - cur * 30)); peak = max(peak, cur)
pts.append((X(21), 250))
s.parts.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + '" fill="#dde6ff" stroke="#2962ff" stroke-width="2"/>')
s.line(X(0), 250, X(21), 250, color="gray", arrow=False)
s.line(X(0), 250 - peak * 30, X(21), 250 - peak * 30, color="#d63031", dash=True, arrow=False)
s.text(X(21) - 4, 250 - peak * 30 - 6, Plain(f"most: {peak}"), size=20, color="#d63031", anchor="end")
union = 0; cur = 0
for x, d in ev:
    if d > 0 and cur == 0: st = x
    cur += d
    if d < 0 and cur == 0: union += x - st; s.line(X(st), 268, X(x), 268, color="#2962ff", arrow=False, sw=4)
s.text(X(21) + 10, 273, Plain(f"{union} hours"), size=20, color="#2962ff", anchor="start")
s.save("img/sweep.svg")
print(union, peak)

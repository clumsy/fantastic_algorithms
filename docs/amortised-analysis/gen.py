"""pushes: the real cost of each of 64 pushes onto an array that doubles when full (1, plus the items copied), as
bars, with the running average cost as a line that stays below 3."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

cap, size, costs = 1, 0, []
for i in range(64):
    c = 1
    if size == cap: c += size; cap *= 2
    size += 1; costs.append(c)
avg = [sum(costs[:i + 1]) / (i + 1) for i in range(64)]
assert max(avg) < 3 and costs[32] == 33
X0, Y0, BW, SC = 50, 200, 8, 5          # origin, bar width, pixels per unit of cost
s = SVG(620, 240)
s.line(X0, Y0, X0 + 64 * BW + 10, Y0, color="gray", arrow=False)
s.line(X0, Y0, X0, Y0 - 34 * SC, color="gray", arrow=False)
for v in (1, 3, 9, 17, 33):
    s.line(X0 - 4, Y0 - v * SC, X0, Y0 - v * SC, color="gray", arrow=False)
    s.text(X0 - 8, Y0 - v * SC + 4, v, size=10, color="gray", anchor="end")
for i, c in enumerate(costs):
    s.rect(X0 + i * BW + 1, Y0 - c * SC, BW - 2, c * SC, stroke="red" if c > 1 else "#bbbbbb", fill="#ffdede" if c > 1 else "#eeeeee")
for k in (1, 5, 9, 17, 33, 64):
    s.text(X0 + (k - 0.5) * BW, Y0 + 14, k, size=9, color="gray")
pts = " L".join(f"{X0 + (i + 0.5) * BW:.1f},{Y0 - a * SC:.1f}" for i, a in enumerate(avg))
s.path("M" + pts, color="blue", arrow=False, sw=2)
s.line(X0, Y0 - 3 * SC, X0 + 64 * BW, Y0 - 3 * SC, color="blue", dash=True, arrow=False)
s.text(X0 + 64 * BW + 14, Y0 - 3 * SC + 4, "3", size=11, color="blue", anchor="start")
s.text(X0 + 30 * BW, 22, "cost of push number k: 1, plus the items copied when the array doubles", size=12, color="gray")
s.text(X0 + 50 * BW, Y0 - 3 * SC - 8, "running average", size=11, color="blue")
s.text(X0 + 32 * BW, Y0 + 32, "push number", size=11, color="gray")
s.save("img/pushes.svg")
print("costs", costs[:10], "max avg", max(avg))

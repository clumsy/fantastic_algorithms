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
X0, Y0, BW, SC = 34, 196, 6.6, 5          # origin, bar width, pixels per unit of cost
s = SVG(486, 254)
s.line(X0, Y0, X0 + 64 * BW + 6, Y0, color="gray", arrow=False)
for v in (3, 9, 17, 33):
    s.line(X0 - 4, Y0 - v * SC, X0, Y0 - v * SC, color="gray", arrow=False)
    s.text(X0 - 8, Y0 - v * SC + 5, v, size=16, color="gray", anchor="end")
for i, c in enumerate(costs):
    s.rect(X0 + i * BW + 0.8, Y0 - c * SC, BW - 1.6, c * SC, stroke="red" if c > 1 else "#bbbbbb", fill="#ffdede" if c > 1 else "#eeeeee")
for k in (1, 9, 17, 33, 64):
    s.text(X0 + (k - 0.5) * BW, Y0 + 20, k, size=16, color="gray")
s.path("M" + " L".join(f"{X0 + (i + 0.5) * BW:.1f},{Y0 - a * SC:.1f}" for i, a in enumerate(avg)), color="blue", arrow=False, sw=2.2)
s.text(X0 + 50 * BW, Y0 - 3 * SC - 9, "average so far", size=16, color="blue")
s.text(X0 + 32 * BW, Y0 + 44, "item", size=16, color="gray")
s.text(X0 + 32 * BW - 8, Y0 - 33 * SC + 14, "copies 32 items", size=16, color="red", anchor="end")
s.save("img/pushes.svg")
print("costs", costs[:10], "max avg", max(avg))

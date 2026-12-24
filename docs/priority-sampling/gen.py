"""Priority sampling of ten weighted items with k = 4: priorities, the threshold, and the estimates."""
import random
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

ITEMS = [("a", 40), ("b", 3), ("c", 12), ("d", 1), ("e", 7), ("f", 25), ("g", 2), ("h", 9), ("i", 4), ("j", 15)]
K = 4
rnd = random.Random(10)
pr = [(key, w, w / (1 - rnd.random())) for key, w in ITEMS]
order = sorted(pr, key=lambda t: -t[2])
tau = order[K][2]
kept = {t[0] for t in order[:K]}
X0, Y0, RH = 40, 40, 26
s = SVG(760, Y0 + len(ITEMS) * RH + 70)
qmax = max(t[2] for t in pr)
sx = lambda v: 140 + 440 * v / qmax
s.text(X0, Y0 - 14, "item  weight", anchor="start", size=12, color="gray")
s.text(sx(0), Y0 - 14, Tex("priority = weight $/\\,u$"), anchor="start", size=12, color="gray")
s.text(700, Y0 - 14, "estimate", size=12, color="gray")
for r, (key, w, q) in enumerate(order):
    y = Y0 + r * RH
    on = key in kept
    col = "blue" if on else "gray"
    s.text(X0 + 8, y + 17, key, color=col)
    s.text(X0 + 62, y + 17, w, anchor="end", color=col)
    s.rect(sx(0), y + 5, sx(q) - sx(0), RH - 10, stroke=col, fill=col)
    s.text(sx(q) + 6, y + 17, f"{q:.1f}", anchor="start", size=11, color=col)
    if on: s.text(700, y + 17, f"{max(w, tau):.1f}", color="blue")
x = sx(tau)
s.line(x, Y0 - 4, x, Y0 + len(ITEMS) * RH + 4, color="red", dash=True, arrow=False)
s.text(x, Y0 + len(ITEMS) * RH + 22, f"τ = {tau:.1f}, the (k+1)-th priority", color="red", size=13)
est = sum(max(w, tau) for key, w, q in pr if key in kept)
s.text(X0, Y0 + len(ITEMS) * RH + 50, f"estimated total {est:.1f}; true total {sum(w for _, w in ITEMS)}", anchor="start", size=13)
s.save("img/priorities.svg")
print([(k, w, round(q, 2)) for k, w, q in order], "tau", tau, "est", est)

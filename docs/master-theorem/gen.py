"""levels: the hours of each level for a job of size 8 in three firms, as bars: two helpers each with half the job (every
level equal), three helpers each with half the job (the bottom does the most), and two helpers when a job takes its size
times its size in hours (the boss does the most)."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

firms = [("two helpers", 2, 1, None), ("three helpers", 3, 1, 3), ("harder work", 2, 2, 0)]
s = SVG(470, 208)
for c, (name, a, d, most) in enumerate(firms):
    together = [a ** i * (8 // 2 ** i) ** d for i in range(4)]
    X, W = 8 + c * 158, 108
    s.text(X + W / 2, 20, Plain(name), size=17)
    for i, v in enumerate(together):
        y, w = 34 + i * 34, W * v / max(together)
        col = "red" if i == most else "blue"
        s.rect(X + (W - w) / 2, y, w, 26, stroke=col, fill="#ffdede" if i == most else "#dde6ff")
        s.text(X + W + 7, y + 19, Plain(str(v)), size=17, color=col, anchor="start")
    s.text(X + W / 2, 194, Plain(f"{sum(together)} hours"), size=17)
    print(name, together, sum(together))
s.save("img/levels.svg")

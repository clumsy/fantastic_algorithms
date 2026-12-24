import math, random, sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

ITEMS = [("a", 1), ("b", 5), ("c", 2), ("d", 8), ("e", 1), ("f", 3)]
rng = random.Random(7)
U = [rng.random() for _ in ITEMS]
keys = [(u ** (1 / w), name, w, u) for (name, w), u in zip(ITEMS, U)]
K = 2
top = sorted(keys, reverse=True)[:K]
rows = sorted(keys, reverse=True)
W, L, RH = 600, 150, 30
H = 40 + RH * len(rows) + 40
s = SVG(W, H)
px = lambda v: L + v * (W - L - 40)
for r, (k, name, w, u) in enumerate(rows):
    y = 30 + r * RH
    chosen = r < K
    col = "red" if chosen else "black"
    s.text(L - 12, y + 16, Tex(f"{name}: $w = {w}$, $u = {u:.2f}$"), anchor="end", size=13, color=col)
    s.rect(L, y + 4, px(k) - L, RH - 10, stroke=col, sw=2 if chosen else 1, fill="none")
    s.text(px(k) + 6, y + 16, f"{k:.3f}", anchor="start", size=12, color=col)
base = 30 + RH * len(rows) + 6
s.line(L, base, W - 40, base, arrow=False)
for v in [0, 0.25, 0.5, 0.75, 1]:
    s.text(px(v), base + 16, f"{v:g}", size=11, color="gray")
s.text(px(0.5), base + 34, "key = u^(1/w); the two largest keys are the sample", size=12, italic=True)
s.save("img/keys.svg")
print([(name, w, round(u, 2), round(k, 3)) for k, name, w, u in sorted(keys, reverse=True)])

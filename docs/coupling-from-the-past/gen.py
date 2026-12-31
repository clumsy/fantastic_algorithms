"""doubling: two frogs on a ladder with seven rungs, one from the top (orange) and one from the bottom (blue), started 2, 4, 8 and 16
minutes ago with the same coins. Only those that started 16 minutes ago have met by now."""
import random, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

random.seed(4)
K, TOP = 16, 6
coin = {t: random.random() for t in range(-K, 0)}
step = lambda x, t: min(TOP, x + 1) if coin[t] < 0.5 else max(0, x - 1)
s = SVG(600, 428)
X = lambda t: 76 + (t + K) * 25
s.text(38, 22, Plain("started"), size=17, color="gray"); s.text(X(0), 22, Plain("now"), size=17, color="gray")
met = []
for r, back in enumerate((2, 4, 8, 16)):
    y0 = 38 + r * 98; Y = lambda v: y0 + (TOP - v) * 12
    for v in range(TOP + 1): s.line(X(-K), Y(v), X(0), Y(v), color="#dddddd", arrow=False)
    s.text(38, Y(3) + 6, Plain(str(back)), size=20)
    ends = []
    for start, col in ((TOP, "darkorange"), (0, "blue")):
        x, pts = start, [(X(-back), Y(start))]
        for t in range(-back, 0): x = step(x, t); pts.append((X(t + 1), Y(x)))
        ends.append(x)
        s.path("M" + " L".join(f"{a},{b}" for a, b in pts), color=col, arrow=False, sw=4 if col == "darkorange" else 2.2)
        s.circle(*pts[0], 4.5, stroke=col, fill=col); s.circle(*pts[-1], 4.5, stroke=col, fill=col)
    met.append(ends[0] == ends[1])
    s.text(X(0) + 14, Y(3) + 6, Plain("met" if met[-1] else "not yet"), size=18, color="black" if met[-1] else "gray", anchor="start")
assert met == [False, False, False, True] and ends[0] == 5
s.save("img/doubling.svg")

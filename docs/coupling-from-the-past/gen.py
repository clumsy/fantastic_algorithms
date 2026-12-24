"""Coupling from the past on a random walk on 0..6 (up or down by one with probability 1/2 each, held at the
ends), a monotone chain. Each row starts the top chain (6) and the bottom chain (0) at time -T, for
T = 2, 4, 8, 16, with the same random number at each time step in every row. They meet before time 0 only
when started at -16, and the state at 0 is then an exact sample."""
import random, sys
sys.path.insert(0, "../tools")
from svg import SVG, Tex

random.seed(4)                    # a seed where the chains first meet when started at -16
K, TOP = 16, 6
u = {t: random.random() for t in range(-K, 0)}
step = lambda x, t: min(TOP, x + 1) if u[t] < 0.5 else max(0, x - 1)
s = SVG(600, 330)
X = lambda t: 70 + (t + K) * 26
rows = [2, 4, 8, 16]
for r, T in enumerate(rows):
    y0 = 20 + r * 76
    Y = lambda v: y0 + (TOP - v) * 9
    s.line(X(-K), Y(0) + 6, X(0), Y(0) + 6, color="#dddddd", arrow=False)
    s.text(20, Y(3) + 4, f"T = {T}", size=12, color="gray", anchor="start")
    paths, finals = [], []
    for start, col in ((TOP, "red"), (0, "blue")):
        x, pts = start, [(X(-T), Y(start))]
        for t in range(-T, 0):
            x = step(x, t); pts.append((X(t + 1), Y(x)))
        finals.append(x)
        s.path("M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts), color=col, arrow=False, sw=2 if col == "red" else 1.6, dash=col == "blue")
        s.circle(*pts[0], 3, stroke=col, fill=col)
    met = finals[0] == finals[1]
    s.text(X(0) + 10, Y(finals[0]) + 4, f"met: sample {finals[0]}" if met else Tex("not met: double $T$"), size=12, color="black" if met else "gray", anchor="start")
for t in range(-K, 1, 4):
    s.text(X(t), 322, t, size=11, color="gray")
s.save("img/doubling.svg")

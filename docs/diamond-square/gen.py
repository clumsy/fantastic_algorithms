"""Midpoint displacement in one dimension, the idea behind diamond-square. Left: the first three rounds, each
setting the midpoints of the last round's segments to the average of their ends plus noise that shrinks by
2^-H per round (gray: the previous round). Right: finished profiles of 1,025 points for H = 0.3, 0.6 and 0.9,
from the same random numbers: smaller H keeps more of the fine noise and gives rougher profiles."""
import random, sys
sys.path.insert(0, "../tools")
from svg import SVG


def midpoint(n, H, seed, rounds=None):
    rnd = random.Random(seed); N = 2 ** n + 1; h = [0.0] * N; amp = 1.0; step = N - 1; r = 0
    while step > 1 and (rounds is None or r < rounds):
        for x in range(step // 2, N, step): h[x] = (h[x - step // 2] + h[x + step // 2]) / 2 + (2 * rnd.random() - 1) * amp
        step //= 2; amp *= 2 ** -H; r += 1
    return h, step


s = SVG(560, 275)
for k in range(1, 4):
    y0 = 50 + (k - 1) * 75
    for rr, col in ((k - 1, "#bbbbbb"), (k, "blue")):
        h, step = midpoint(10, 0.6, 2, rr)
        pts = [(x, h[x]) for x in range(0, 1025, step)]
        s.path("M" + " L".join(f"{20 + 220 * x / 1024:.1f},{y0 - 28 * v:.1f}" for x, v in pts), color=col, arrow=False, sw=1.6 if col == "blue" else 1)
        if col == "blue":
            for x, v in pts: s.circle(20 + 220 * x / 1024, y0 - 28 * v, 2, stroke=col, fill=col)
    s.text(250, y0 + 4, f"round {k}", size=11, color="gray", anchor="start")
for k, H in enumerate((0.3, 0.6, 0.9)):
    y0 = 60 + k * 75
    h, _ = midpoint(10, H, 2)
    s.path("M" + " L".join(f"{320 + 220 * x / 1024:.1f},{y0 - 20 * v:.1f}" for x, v in enumerate(h)), color="blue", arrow=False, sw=1)
    s.text(320, y0 + 26, f"H = {H}", size=11, color="gray", anchor="start")
s.save("img/midpoint.svg")

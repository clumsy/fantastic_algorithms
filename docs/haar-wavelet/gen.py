"""levels: 8 samples and the three rounds of the Haar transform, without the sqrt(2) scaling to keep the numbers whole:
each round replaces pairs by their average (blue) and half-difference (orange), and repeats on the averages. The
constant stretches give zero differences (grey)."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

x = [6, 6, 6, 6, 1, 1, 10, 4]
rows = [([str(v) for v in x], ["s"] * 8)]
a = x[:]; det = []
while len(a) > 1:
    av = [(a[2 * i] + a[2 * i + 1]) / 2 for i in range(len(a) // 2)]
    df = [(a[2 * i] - a[2 * i + 1]) / 2 for i in range(len(a) // 2)]
    det = df + det; a = av
    rows.append(([f"{v:g}" for v in a + det], ["a"] * len(a) + ["d"] * len(det)))
s = SVG(560, 220)
for r, (vals, kinds) in enumerate(rows):
    y = 20 + r * 50
    for i, (v, k) in enumerate(zip(vals, kinds)):
        zero = k == "d" and float(v) == 0
        col = "#2962ff" if k == "a" else "#999999" if zero else "#e67e22" if k == "d" else "black"
        fill = "#e8eeff" if k == "a" else "#f4f4f4" if zero else "#fff1e0" if k == "d" else "white"
        s.rect(80 + i * 58, y, 52, 32, stroke=col, fill=fill, sw=1.5)
        s.text(80 + i * 58 + 26, y + 22, v.replace("-", "−"), size=18, color=col)
    s.text(70, y + 22, ["numbers", "round 1", "round 2", "round 3"][r], size=17, color="gray", anchor="end")
s.save("img/levels.svg")

"""runs: four counters whose steps double, all counting the same thousand cars, and the truth as a dashed line."""
import random, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

rng = random.Random(4)
N = 1000


def run():
    c, says = 0, []
    for _ in range(N):
        if rng.random() < 2.0 ** -c: c += 1
        says.append(2 ** c - 1)
    return says


runs = [run() for _ in range(4)]
assert sorted(r[-1] for r in runs) == [255, 255, 1023, 1023]
W, H, L, B = 560, 316, 66, 62
s = SVG(W, H)
px = lambda v: L + v / N * (W - L - 26)
py = lambda v: H - B - v / 1100 * (H - B - 14)
s.line(L, H - B, W - 14, H - B, color="gray", arrow=False); s.line(L, H - B, L, 8, color="gray", arrow=False)
for v in (0, 500, 1000): s.text(px(v), H - B + 24, Plain(f"{v:,}"), size=17, color="gray"); s.text(L - 10, py(v) + 6, Plain(f"{v:,}"), size=17, color="gray", anchor="end")
s.line(px(0), py(0), px(N), py(N), color="darkorange", dash=True, arrow=False, sw=3)
for k, says in enumerate(runs):
    d, prev = f"M{px(0):.1f},{py(0) - k * 1.6:.1f}", 0
    for i, v in enumerate(says, 1):
        if v != prev: d += f" L{px(i):.1f},{py(prev) - k * 1.6:.1f} L{px(i):.1f},{py(v) - k * 1.6:.1f}"; prev = v
    s.path(d + f" L{px(N):.1f},{py(prev) - k * 1.6:.1f}", color=("blue", "purple", "teal", "gray")[k], arrow=False, sw=2.2)
s.text((L + W) / 2, H - 10, Plain("cars that have come"), size=18); s.text(px(540), py(640), Plain("the truth"), size=18, color="darkorange", anchor="end")
s.save("img/runs.svg")

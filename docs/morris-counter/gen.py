import math, random, sys
sys.path.insert(0, "../tools")
from svg import SVG


def run(n, a, rng, record=False):
    c, pts = 0, []
    for i in range(1, n + 1):
        if rng.random() < (1 + a) ** -c:
            c += 1
        if record:
            pts.append(((1 + a) ** c - 1) / a)
    return c, pts


def axes(s, L, B, W, H, xmax, ymax, xticks, yticks, xlabel, ylabel=None, top=20):
    px = lambda v: L + v / xmax * (W - L - 20)
    py = lambda v: H - B - v / ymax * (H - B - top)
    s.line(L, H - B, W - 10, H - B, arrow=False)
    s.line(L, H - B, L, top - 6, arrow=False)
    for v in xticks:
        s.text(px(v), H - B + 18, f"{v:g}", size=12)
    for v in yticks:
        s.text(L - 8, py(v) + 4, f"{v:g}", size=12, anchor="end")
    s.text((L + W) / 2, H - 6, xlabel, size=13, italic=True)
    if ylabel:
        s.text(L + 6, top - 8, ylabel, size=13, italic=True, anchor="start")
    return px, py


# 1. a few base-2 counters counting to 1000
rng = random.Random(4)
N = 1000
W, H, L, B = 560, 300, 60, 40
s = SVG(W, H)
runs = [run(N, 1, rng, record=True)[1] for _ in range(4)]
ymax = 1200
px, py = axes(s, L, B, W, H, N, ymax, [0, 250, 500, 750, 1000], [0, 250, 500, 750, 1000], "true count n", "estimate 2ᶜ − 1")
s.line(px(0), py(0), px(N), py(N), color="red", dash=True, arrow=False)
for r, pts in enumerate(runs):
    d, prev = f"M{px(0)},{py(0)}", 0
    for i, e in enumerate(pts, 1):
        if e != prev:
            d += f" L{px(i)},{py(prev)} L{px(i)},{py(min(e, ymax))}"
            prev = e
    d += f" L{px(N)},{py(min(prev, ymax))}"
    s.path(d, arrow=False, color="black" if r == 0 else "gray", sw=2 if r == 0 else 1)
s.text(px(N) - 4, py(N) - 8, "n", color="red", anchor="end", size=13, italic=True)
s.save("img/runs.svg")
print("final estimates", [r[-1] for r in runs])

# 2. spread of 5000 estimates at n = 1000 for a = 1 and a = 0.1
W, H, L, B = 300, 220, 30, 40
for a, fname in [(1, "img/spread-a1.svg"), (0.1, "img/spread-a01.svg")]:
    rng = random.Random(9)
    ests = [((1 + a) ** run(N, a, rng)[0] - 1) / a for _ in range(5000)]
    bins = [0] * 16
    for e in ests:
        bins[min(int(e / 250), 15)] += 1
    s = SVG(W, H)
    px, py = axes(s, L, B, W, H, 4000, max(bins) * 1.1, [0, 1000, 2000, 3000, 4000], [], "estimate at n = 1000")
    for i, b in enumerate(bins):
        x1, x2 = px(i * 250), px((i + 1) * 250)
        s.rect(x1 + 1, py(b), x2 - x1 - 2, py(0) - py(b))
    s.line(px(1000), H - B, px(1000), 14, color="red", dash=True, arrow=False)
    mean = sum(ests) / len(ests)
    sd = math.sqrt(sum((e - mean) ** 2 for e in ests) / len(ests))
    s.text(W - 12, 24, f"a = {a:g}", anchor="end", size=13)
    s.text(W - 12, 42, f"mean {mean:.0f}, sd {sd:.0f}", anchor="end", size=13, color="gray")
    s.save(fname)
    print(a, "mean", round(mean), "sd", round(sd), "predicted sd", round(math.sqrt(a * N * (N - 1) / 2)), "max c", max(run(N, a, random.Random(i))[0] for i in range(200)))

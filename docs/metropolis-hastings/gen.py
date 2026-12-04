"""Random-walk Metropolis on a mixture of two unit normals at -4 and 4: the target density on
the left, and the first 1500 states of two chains, step 0.3 (stuck in one mode) and step 5
(jumping between them)."""
import math, random, sys
sys.path.insert(0, "../tools")
from svg import SVG

random.seed(11)
logp = lambda x: math.log(math.exp(-(x + 4) ** 2 / 2) + math.exp(-(x - 4) ** 2 / 2))


def chain(step, n=1500, x=-4.0):
    out, acc = [], 0
    for _ in range(n):
        y = x + step * random.gauss(0, 1)
        if math.log(random.random()) < logp(y) - logp(x):
            x = y; acc += 1
        out.append(x)
    return out, acc / n


Y0, Y1 = -8, 8
s = SVG(480, 300)
T, B = 20, 240
py = lambda v: T + (Y1 - v) / (Y1 - Y0) * (B - T)
# the density, sideways
dens = [(math.exp(logp(v)) / (2 * math.sqrt(2 * math.pi)), v) for v in [Y0 + k * (Y1 - Y0) / 200 for k in range(201)]]
top = max(d for d, _ in dens)
s.path("M" + " L".join(f"{20 + 50 * d / top:.1f},{py(v):.1f}" for d, v in dens), color="black", arrow=False, sw=1.3)
s.text(45, B + 18, "target", size=11, color="gray")
for (step, x0, color) in ((0.3, 90, "red"), (5, 290, "blue")):
    c, acc = chain(step)
    s.line(x0, py(0), x0 + 180, py(0), color="#999999", dash=True, arrow=False)
    s.path("M" + " L".join(f"{x0 + 180 * t / len(c):.1f},{py(v):.1f}" for t, v in enumerate(c)), color=color, arrow=False, sw=0.7)
    far = sum(1 for v in c if v > 0) / len(c)
    s.text(x0 + 90, B + 18, f"step {step}: accepts {100 * acc:.0f}%", size=11, color=color)
    s.text(x0 + 90, B + 34, f"{100 * far:.0f}% of the time above 0", size=11, color=color)
for v in (-4, 0, 4):
    s.text(16, py(v) + 4, v, size=10, color="gray", anchor="end")
s.text(14, 292, "the first 1500 states of each chain, started at -4; time runs left to right", size=11, color="gray", anchor="start")
s.save("img/traces.svg")

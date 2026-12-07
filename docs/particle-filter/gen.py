"""One run of the growth model of Gordon, Salmond and Smith with 300 particles: the hidden state (black), the
particles after each move (gray dots, darker when heavier) and the weighted mean (blue). The observation is
x^2/20 plus noise, so the sign of x is often unclear and the particles split between +x and -x."""
import math, random, sys
sys.path.insert(0, "../tools")
from svg import SVG

random.seed(7)
T, N = 40, 300
g = lambda: random.gauss(0, 1)
move = lambda x, t: x / 2 + 25 * x / (1 + x * x) + 8 * math.cos(1.2 * t) + math.sqrt(10) * g()
x, xs, ys = math.sqrt(10) * g(), [], []
for t in range(1, T + 1):
    x = move(x, t); xs.append(x); ys.append(x * x / 20 + g())
parts = [math.sqrt(10) * g() for _ in range(N)]
clouds, means = [], []
for t in range(1, T + 1):
    parts = [move(p, t) for p in parts]
    lw = [-0.5 * (ys[t - 1] - p * p / 20) ** 2 for p in parts]
    top = max(lw); w = [math.exp(l - top) for l in lw]; S = sum(w); w = [v / S for v in w]
    clouds.append(list(zip(parts, w))); means.append(sum(p * v for p, v in zip(parts, w)))
    u0, c, i, new = random.random() / N, w[0], 0, []
    for k in range(N):
        u = u0 + k / N
        while u > c and i < N - 1: i += 1; c += w[i]
        new.append(parts[i])
    parts = new
s = SVG(520, 250)
X = lambda t: 40 + (t - 1) * 11.6
Y = lambda v: 120 - v * 4.2
for v in (-20, -10, 0, 10, 20):
    s.line(X(1) - 6, Y(v), X(T) + 4, Y(v), color="#eeeeee", arrow=False)
    s.text(X(1) - 10, Y(v) + 4, v, size=10, color="gray", anchor="end")
for t, cl in enumerate(clouds, start=1):
    for p, v in cl[::2]:
        if abs(p) < 27:
            op = min(1, 0.15 + v * 40)
            s.parts.append(f'<circle cx="{X(t):.1f}" cy="{Y(p):.1f}" r="1.3" fill="#888888" fill-opacity="{op:.2f}"/>')
d = " ".join(("M" if t == 1 else "L") + f"{X(t):.1f},{Y(v):.1f}" for t, v in enumerate(xs, start=1))
s.path(d, color="black", arrow=False, sw=1.6)
d = " ".join(("M" if t == 1 else "L") + f"{X(t):.1f},{Y(v):.1f}" for t, v in enumerate(means, start=1))
s.path(d, color="blue", arrow=False, sw=1.6, dash=True)
s.text(X(T / 2), 244, "time step", size=11, color="gray")
s.text(X(1), 14, "black: hidden state; blue, dashed: filter mean; gray: particles", size=11, color="gray", anchor="start")
s.save("img/run.svg")

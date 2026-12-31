"""Along a road: four rounds of noise, each with posts twice as close and half as high as the one above (gray), and their sum
(blue). The dots are the posts of the first round, where the height is always 0."""
import random, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain

random.seed(5)
G = [random.uniform(-1, 1) for _ in range(200)]
fade = lambda t: t * t * t * (t * (t * 6 - 15) + 10)


def noise(x):
    i = int(x // 1); t = x - i
    a, b = G[i % 200] * t, G[(i + 1) % 200] * (t - 1)
    return a + fade(t) * (b - a)


L, N = 4.0, 400
xs = [L * k / N for k in range(N + 1)]
s = SVG(600, 326)
X = lambda x: 10 + x / L * 490
rows = []
for o in range(4):
    f, a = 2 ** o, 0.5 ** o
    rows.append([a * noise(x * f + 17 * o) for x in xs])
total = [sum(r[k] for r in rows) for k in range(N + 1)]
for o, r in enumerate(rows):
    y0 = 40 + o * 52
    s.line(X(0), y0, X(L), y0, color="#eeeeee", arrow=False)
    s.path("M" + " L".join(f"{X(x):.1f},{y0 - 110 * v:.1f}" for x, v in zip(xs, r)), color="gray", arrow=False, sw=1.2)
    s.text(X(L) + 14, y0 + 6, Plain(["first", "second", "third", "fourth"][o]), size=18, color="gray", anchor="start")
y0 = 280
s.line(X(0), y0, X(L), y0, color="#eeeeee", arrow=False)
s.path("M" + " L".join(f"{X(x):.1f},{y0 - 110 * v:.1f}" for x, v in zip(xs, total)), color="blue", arrow=False, sw=1.8)
for i in range(int(L) + 1):
    s.circle(X(i), 40, 4, stroke="gray", fill="gray")
s.text(X(L) + 14, y0 + 6, Plain("all four"), size=18, color="blue", anchor="start")
s.save("img/octaves.svg")

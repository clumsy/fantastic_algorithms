"""The fractal plant L-system (axiom X, X -> F+[[X]-X]-F[-FX]+X, F -> FF, angle 25 degrees) after 1 to 4
generations, drawn by the turtle with branches coloured by how deep in the brackets they are."""
import math, sys
sys.path.insert(0, "../tools")
from svg import SVG


def rewrite(s, rules, n):
    for _ in range(n): s = "".join(rules.get(c, c) for c in s)
    return s


def turtle(s, ang):
    x = y = 0.0; h = math.radians(90); st = []; d = 0; segs = []
    for c in s:
        if c == "F": nx, ny = x + math.cos(h), y + math.sin(h); segs.append((x, y, nx, ny, d)); x, y = nx, ny
        elif c == "+": h += math.radians(ang)
        elif c == "-": h -= math.radians(ang)
        elif c == "[": st.append((x, y, h, d)); d += 1
        elif c == "]": x, y, h, d = st.pop()
    return segs


R = {"X": "F+[[X]-X]-F[-FX]+X", "F": "FF"}
COL = ["brown", "#2a8a2a", "#3aa03a", "#6abf40", "#9bd14a", "#b5d86a"]
s = SVG(560, 250)
for k, n in enumerate((1, 2, 3, 4)):
    segs = turtle(rewrite("X", R, n), 25)
    xs = [v for g in segs for v in (g[0], g[2])]; ys = [v for g in segs for v in (g[1], g[3])]
    sc = 200 / max(max(ys) - min(ys), (max(xs) - min(xs)) * 1.6)
    x0 = 20 + k * 138 + 60 - (max(xs) + min(xs)) / 2 * sc
    for a, b, c, d, dep in segs:
        s.line(x0 + a * sc, 225 - b * sc, x0 + c * sc, 225 - d * sc, color=COL[min(dep, 5)], arrow=False, sw=max(0.6, 2.2 - 0.4 * dep))
    s.text(20 + k * 138 + 60, 244, f"n = {n}: {len(segs)} segments", size=11, color="gray")
s.save("img/plant.svg")

"""splits: a k-d tree of 150 points in the square, splitting alternately by x (vertical lines) and by y (horizontal),
each at the median of its cell. The nearest-neighbour search for the red query reaches only the shaded leaf cells: the
others lie beyond a splitting line farther than the best point found (circle)."""
import sys, random
sys.path.insert(0, "../tools")
from svg import SVG

rnd = random.Random(5)
P = [(rnd.random(), rnd.random()) for _ in range(150)]
q = (0.62, 0.41)
S = 280; X = lambda v: 20 + v * S; Y = lambda v: 20 + (1 - v) * S
s = SVG(320, 320)
s.rect(20, 20, S, S, stroke="black", fill="white")
visited = []
best = [None, 9]
def build(idx, depth, box):
    if not idx: return None
    a = depth % 2; idx.sort(key=lambda i: P[i][a]); m = len(idx) // 2; i = idx[m]
    x0, x1, y0, y1 = box
    node = {"i": i, "a": a, "box": box}
    if a == 0: node["L"] = build(idx[:m], depth + 1, (x0, P[i][0], y0, y1)); node["R"] = build(idx[m + 1:], depth + 1, (P[i][0], x1, y0, y1))
    else: node["L"] = build(idx[:m], depth + 1, (x0, x1, y0, P[i][1])); node["R"] = build(idx[m + 1:], depth + 1, (x0, x1, P[i][1], y1))
    return node
T = build(list(range(150)), 0, (0, 1, 0, 1))
def search(n):
    if not n: return
    visited.append(n)
    p = P[n["i"]]; d = (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
    if d < best[1]: best[0], best[1] = n["i"], d
    diff = q[n["a"]] - p[n["a"]]
    near, far = (n["L"], n["R"]) if diff < 0 else (n["R"], n["L"])
    search(near)
    if diff * diff < best[1]: search(far)
search(T)
for n in visited:
    if n["L"] or n["R"]: continue
    x0, x1, y0, y1 = n["box"]
    s.parts.append(f'<rect x="{X(x0):.1f}" y="{Y(y1):.1f}" width="{(x1 - x0) * S:.1f}" height="{(y1 - y0) * S:.1f}" fill="#2962ff" fill-opacity="0.25" stroke="none"/>')
def lines(n):
    if not n: return
    x0, x1, y0, y1 = n["box"]; p = P[n["i"]]
    if n["a"] == 0: s.line(X(p[0]), Y(y0), X(p[0]), Y(y1), color="#999999", arrow=False)
    else: s.line(X(x0), Y(p[1]), X(x1), Y(p[1]), color="#999999", arrow=False)
    lines(n["L"]); lines(n["R"])
lines(T)
for i, p in enumerate(P): s.circle(X(p[0]), Y(p[1]), 2.5, stroke="black", fill="black" if i != best[0] else "#2962ff")
import math
s.circle(X(q[0]), Y(q[1]), math.sqrt(best[1]) * S, stroke="#2962ff", fill="none", dash=True)
s.circle(X(q[0]), Y(q[1]), 5, stroke="red", fill="red")
s.save("img/splits.svg")
print(len(visited))

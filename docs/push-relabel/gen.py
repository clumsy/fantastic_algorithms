"""A six-vertex network in the middle of push-relabel, drawn with each vertex at its
height: excess (blue numbers) only flows downhill one level at a time, along edges with
room left. Edge labels are flow / capacity."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

names = ["s", "a", "b", "c", "d", "t"]
E = [(0, 1, 10), (0, 2, 8), (1, 2, 5), (1, 3, 5), (2, 4, 10), (3, 2, 7), (3, 5, 8), (4, 3, 3), (4, 5, 6)]
n, s0, t0 = 6, 0, 5
cap = {}
for u, v, c in E:
    cap[(u, v)] = cap.get((u, v), 0) + c; cap.setdefault((v, u), 0)
h = [0] * n; ex = [0] * n; h[s0] = n
flow = {(u, v): 0 for u, v, _ in E}


def push(u, v, d):
    cap[(u, v)] -= d; cap[(v, u)] += d; ex[u] -= d; ex[v] += d
    if (u, v) in flow and (v, u) not in flow:
        flow[(u, v)] += d
    elif (v, u) in flow:
        flow[(v, u)] -= d
    else:
        flow[(u, v)] += d


for v in range(n):
    if cap.get((s0, v), 0) > 0:
        ex[s0] += cap[(s0, v)]; push(s0, v, cap[(s0, v)])
queue, steps = [v for v in range(n) if ex[v] > 0 and v not in (s0, t0)], 0
STOP = 10                                         # draw the state after this many discharge steps
while queue and steps < STOP:
    u = queue.pop(0)
    for v in range(n):
        if ex[u] and cap.get((u, v), 0) > 0 and h[u] == h[v] + 1:
            d = min(ex[u], cap[(u, v)]); push(u, v, d)
            if v not in (s0, t0) and v not in queue:
                queue.append(v)
    if ex[u]:
        h[u] = 1 + min(h[v] for v in range(n) if cap.get((u, v), 0) > 0)
        queue.append(u)
    steps += 1
X = {0: 50, 1: 160, 2: 160, 3: 300, 4: 300, 5: 420}
Y0, DY = 250, 32
P = lambda v: (X[v] + (0 if v in (0, 5) else (-25 if v in (1, 3) else 25)), Y0 - h[v] * DY)
s = SVG(480, 290)
for k in range(n + 1):
    s.line(20, Y0 - k * DY, 460, Y0 - k * DY, color="#eeeeee", arrow=False)
    s.text(12, Y0 - k * DY + 4, k, size=10, color="gray")
for u, v, c in E:
    (x1, y1), (x2, y2) = P(u), P(v)
    f = flow[(u, v)]
    L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5; ux, uy = (x2 - x1) / L, (y2 - y1) / L
    s.line(x1 + 13 * ux, y1 + 13 * uy, x2 - 14 * ux, y2 - 14 * uy, color="red" if f == c else ("black" if f else "#999999"), arrow=True, sw=2 if f else 1)
    t = {(1, 3): 0.55, (2, 4): 0.5, (3, 2): 0.6, (1, 2): 0.5}.get((u, v), 0.45)
    side = {(1, 3): -1, (3, 2): -1, (4, 3): 1}.get((u, v), 1)
    mx, my = x1 + t * (x2 - x1), y1 + t * (y2 - y1)
    s.text(mx + side * 11 * uy, my - side * 11 * ux + 4, f"{f}/{c}", size=10, color="gray")
for v in range(n):
    x, y = P(v)
    s.circle(x, y, 12, stroke="black", fill="#dde6ff" if ex[v] and v not in (s0, t0) else "white")
    s.text(x, y + 4, names[v], size=12, italic=True)
    if ex[v] and v not in (s0, t0):
        s.text(x + 16, y - 10, ex[v], size=12, color="blue", anchor="start")
s.text(14, 284, f"after {STOP} discharge steps: heights on the left axis, excess in blue, saturated edges red; t has received {ex[t0]}", size=11, color="gray", anchor="start")
s.save("img/heights.svg")
print(h, ex, flow)

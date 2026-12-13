"""horizon: a convex hull of 14 points seen in perspective, and a new point outside it. The faces the new point sees are
red; their outline, the horizon, is blue; the incremental step deletes the red faces and joins every horizon edge to the
new point (dashed)."""
import sys, math, random
sys.path.insert(0, "../tools")
from svg import SVG

rnd = random.Random(11)
P = []
while len(P) < 14:
    v = [rnd.uniform(-1, 1) for _ in range(3)]
    if math.hypot(*v) <= 1: P.append([round(x * 1000) for x in v])
def sub(a, b): return [a[i] - b[i] for i in range(3)]
def cross(u, v): return [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
def dot(u, v): return sum(u[i] * v[i] for i in range(3))
def orient(a, b, c, d): return dot(cross(sub(b, a), sub(c, a)), sub(d, a))
def hull(P):
    i0, i1 = 0, 1
    i2 = next(k for k in range(2, len(P)) if any(cross(sub(P[i1], P[i0]), sub(P[k], P[i0]))))
    i3 = next(k for k in range(2, len(P)) if orient(P[i0], P[i1], P[i2], P[k]) != 0)
    if orient(P[i0], P[i1], P[i2], P[i3]) > 0: i1, i2 = i2, i1
    F = [(i0, i1, i2), (i0, i3, i1), (i1, i3, i2), (i2, i3, i0)]
    for p in range(len(P)):
        if p in (i0, i1, i2, i3): continue
        vis = [f for f in F if orient(*(P[i] for i in f), P[p]) > 0]
        if not vis: continue
        E = {(a, b) for f in vis for a, b in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0]))}
        F = [f for f in F if f not in vis] + [(a, b, p) for a, b in E if (b, a) not in E]
    return F
F = hull(P)
yaw, pitch = 0.6, 0.35
def unrot(v):                                   # undo the view rotation, to place the new point in view coordinates
    x, y, z = v
    y, z = y * math.cos(pitch) + z * math.sin(pitch), -y * math.sin(pitch) + z * math.cos(pitch)
    x, z = x * math.cos(yaw) + z * math.sin(yaw), -x * math.sin(yaw) + z * math.cos(yaw)
    return [round(x), round(y), round(z)]
q = unrot([1500, 350, -900])
vis = [f for f in F if orient(*(P[i] for i in f), q) > 0]
E = {(a, b) for f in vis for a, b in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0]))}
horizon = [(a, b) for a, b in E if (b, a) not in E]
def proj(v):
    x, y, z = v
    x, z = x * math.cos(yaw) - z * math.sin(yaw), x * math.sin(yaw) + z * math.cos(yaw)
    y, z = y * math.cos(pitch) - z * math.sin(pitch), y * math.sin(pitch) + z * math.cos(pitch)
    d = 4000 / (4000 + z)
    return (230 + x * d * 0.11, 160 - y * d * 0.11, z)
s = SVG(480, 320)
eye = None
def depth(f): return sum(proj(P[i])[2] for i in f) / 3
for f in sorted(F, key=depth, reverse=True):
    pts = [proj(P[i]) for i in f]
    red = f in vis
    s.parts.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y, _ in pts) + f'" fill="{"#ffb0b0" if red else "#e8eeff"}" fill-opacity="1" stroke="{"#d63031" if red else "#7f9cff"}" stroke-width="1"/>')
Q = proj(q)
for a, b in horizon:
    A, B = proj(P[a]), proj(P[b])
    s.line(A[0], A[1], B[0], B[1], color="#2962ff", arrow=False, sw=3)
    s.line(A[0], A[1], Q[0], Q[1], color="#2962ff", dash=True, arrow=False)
s.circle(Q[0], Q[1], 6, stroke="#d63031", fill="#d63031")
s.save("img/horizon.svg")
print(len(F), len(vis), len(horizon))

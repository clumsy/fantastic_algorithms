"""cut: a concave polygon cut by a directed line; the part on the left (shaded) comes back as one polygon whose
boundary runs along the line between its pieces. union: three overlapping polygons; the stretches of their
edges that no other polygon covers (thick) are the union's boundary, and the shoelace sum over them is its area."""
import sys
sys.path.insert(0, "../tools")
from svg import SVG

def cross3(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
def cut(P, s, e):
    out = []
    for i, cur in enumerate(P):
        prev = P[i - 1]; a = cross3(s, e, cur); b = cross3(s, e, prev)
        if (a < 0) != (b < 0):
            t = a / (a - b); out.append((cur[0] + (prev[0] - cur[0]) * t, cur[1] + (prev[1] - cur[1]) * t))
        if a >= 0: out.append(cur)
    return out
pts = lambda P, ox: " ".join(f"{x + ox:.1f},{y:.1f}" for x, y in P)

s = SVG(600, 260)
# screen coordinates: y down, so "left of the directed line" in the maths sense is the right side on screen
P = [(30, 220), (250, 220), (250, 40), (180, 40), (140, 170), (100, 40), (30, 40)]
S, E = (20, 120), (260, 120)
L = cut(P, E, S)                      # the part above the line on screen
s.parts.append(f'<polygon points="{pts(L, 0)}" fill="#dde6ff" stroke="blue" stroke-width="2"/>')
s.parts.append(f'<polygon points="{pts(P, 0)}" fill="none" stroke="black" stroke-width="1.5"/>')
s.line(S[0], S[1], E[0] + 15, E[1], color="red", sw=2)
s.text(140, 250, "the part above the line, as one polygon", size=17)

Q = [[(330, 60), (470, 60), (470, 170), (330, 170)], [(420, 110), (560, 90), (540, 220), (430, 210)], [(360, 140), (450, 130), (400, 235)]]
for k, R in enumerate(Q):
    s.parts.append(f'<polygon points="{pts(R, 0)}" fill="#ffe0c0" fill-opacity="0.45" stroke="#999999" stroke-width="1" stroke-dasharray="4,3"/>')
def inside(R, p):
    w = False
    for i in range(len(R)):
        a, b = R[i], R[i - 1]
        if (a[1] > p[1]) != (b[1] > p[1]) and p[0] < a[0] + (b[0] - a[0]) * (p[1] - a[1]) / (b[1] - a[1]): w = not w
    return w
for k, R in enumerate(Q):
    for i in range(len(R)):
        a, b = R[i], R[(i + 1) % len(R)]
        n = 200
        run = None
        for t in range(n + 1):
            p = (a[0] + (b[0] - a[0]) * t / n, a[1] + (b[1] - a[1]) * t / n)
            free = not any(inside(Q[j], p) for j in range(len(Q)) if j != k)
            if free and run is None: run = p
            if (not free or t == n) and run is not None:
                s.line(run[0], run[1], p[0], p[1], color="darkorange", arrow=False, sw=3.5); run = None
s.text(445, 250, "uncovered edge stretches", size=17)
s.save("img/cut-union.svg")

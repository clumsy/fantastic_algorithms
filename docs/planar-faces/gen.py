"""walk: a small plane graph with its bounded faces shaded; one face's boundary walk drawn as arrows, keeping the
face on the left: at each vertex the walk leaves by the edge just clockwise of the one it came in on.
slabs: the same graph cut into vertical slabs at its vertices' x coordinates; in the slab holding the query point
the edges are sorted bottom to top, and the edge just below the point (blue) names the face above it."""
import sys, math
sys.path.insert(0, "../tools")
from svg import SVG

V = [(40, 200), (150, 240), (270, 210), (330, 120), (220, 40), (100, 70), (190, 140)]
E = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (5, 6), (6, 2), (1, 6), (6, 4)]
faces = [[0, 1, 6, 5], [1, 2, 6], [2, 3, 4, 6], [4, 5, 6]]
cols = ["#dde6ff", "#ffe0c0", "#ddf0dd", "#f4dcf4"]

def base(s, ox):
    for f, c in zip(faces, cols):
        s.parts.append('<polygon points="' + " ".join(f"{V[i][0] + ox},{V[i][1]}" for i in f) + f'" fill="{c}" stroke="none"/>')
    for u, v in E:
        s.line(V[u][0] + ox, V[u][1], V[v][0] + ox, V[v][1], arrow=False, sw=1.5)
    for x, y in V:
        s.circle(x + ox, y, 4, fill="black")

s = SVG(380, 270)
base(s, 0)
for (x, y), k, dx, dy in zip(V, "ABCDEFG", (-16, 0, 16, 16, 0, -14, -14), (6, 22, 12, 6, -10, -4, 16)):
    s.text(x + dx, y + dy, k, size=17)
walk = faces[2] + [faces[2][0]]
cx = sum(V[i][0] for i in faces[2]) / 4; cy = sum(V[i][1] for i in faces[2]) / 4
for a, b in zip(walk, walk[1:]):
    pa = [V[a][0] + (cx - V[a][0]) * 0.2, V[a][1] + (cy - V[a][1]) * 0.2]
    pb = [V[b][0] + (cx - V[b][0]) * 0.2, V[b][1] + (cy - V[b][1]) * 0.2]
    s.line(pa[0] + (pb[0] - pa[0]) * 0.1, pa[1] + (pb[1] - pa[1]) * 0.1, pa[0] + (pb[0] - pa[0]) * 0.9, pa[1] + (pb[1] - pa[1]) * 0.9, color="red", sw=2)
s.save("img/walk.svg")

s = SVG(380, 270)
xs = sorted(set(x for x, _ in V))
for x in xs:
    s.line(x, 15, x, 262, color="#999999", dash=True, arrow=False)
base(s, 0)
q = (245, 150)
lo = max(x for x in xs if x <= q[0]); hi = min(x for x in xs if x > q[0])
s.parts.append(f'<rect x="{lo}" y="15" width="{hi - lo}" height="247" fill="#ffff99" fill-opacity="0.35" stroke="none"/>')
s.line(V[6][0], V[6][1], V[2][0], V[2][1], color="blue", arrow=False, sw=3.5)
s.circle(*q, 5.5, stroke="red", fill="red")
s.text(q[0] + 9, q[1] - 6, "q", size=18, italic=True, color="red", anchor="start")
for (x, y), k, dx, dy in zip(V, "ABCDEFG", (-16, 12, 14, 16, 12, -12, -14), (6, 20, 14, 6, -8, -6, 16)):
    s.text(x + dx, y + dy, k, size=17)
s.save("img/slabs.svg")

"""The same number of points drawn uniformly at random (left) and by Bridson's Poisson disk
sampling (right): random points clump and leave holes, Poisson disk points keep a minimum
distance r and still look irregular."""
import math, random, sys
sys.path.insert(0, "../tools")
from svg import SVG

random.seed(3)
W = H = 200
r = 16


def bridson(w, h, r, k=30):
    cell = r / math.sqrt(2)
    gw, gh = math.ceil(w / cell), math.ceil(h / cell)
    grid = [-1] * (gw * gh)
    pts, active = [], []

    def fits(x, y):
        if not (0 <= x < w and 0 <= y < h):
            return False
        cx, cy = int(x / cell), int(y / cell)
        for j in range(max(0, cy - 2), min(gh, cy + 3)):
            for i in range(max(0, cx - 2), min(gw, cx + 3)):
                p = grid[j * gw + i]
                if p >= 0 and (pts[p][0] - x) ** 2 + (pts[p][1] - y) ** 2 < r * r:
                    return False
        return True

    def add(x, y):
        grid[int(y / cell) * gw + int(x / cell)] = len(pts)
        active.append(len(pts)); pts.append((x, y))

    add(random.random() * w, random.random() * h)
    while active:
        a = random.randrange(len(active)); px, py = pts[active[a]]
        for _ in range(k):
            ang, rad = 2 * math.pi * random.random(), r * math.sqrt(1 + 3 * random.random())
            x, y = px + rad * math.cos(ang), py + rad * math.sin(ang)
            if fits(x, y):
                add(x, y); break
        else:
            active[a] = active[-1]; active.pop()
    return pts


P = bridson(W, H, r)
U = [(random.random() * W, random.random() * H) for _ in P]
close = lambda Q: sum(1 for i in range(len(Q)) for j in range(i + 1, len(Q)) if math.dist(Q[i], Q[j]) < r)
s = SVG(480, 270)
for ox, Q, name in ((20, U, "uniform"), (260, P, "Poisson disk")):
    s.rect(ox, 20, W, H, stroke="#999999")
    for x, y in Q:
        s.circle(ox + x, 20 + y, 2.6, stroke="black", fill="black")
    s.text(ox + W / 2, 14, f"{name}: {len(Q)} points", size=12)
for (x, y) in P[:1]:
    s.circle(260 + x, 20 + y, r, stroke="blue", dash=True)
    s.circle(260 + x, 20 + y, 2 * r, stroke="blue", dash=True)
s.text(14, 244, f"left: {close(U)} pairs closer than r = {r}, with clumps and holes; right: none, and almost no room for another", size=11, color="gray", anchor="start")
s.text(14, 260, "dashed: the ring between r and 2r in which Bridson's algorithm tries new points around an active one", size=11, color="gray", anchor="start")
s.save("img/compare.svg")
print(len(P), close(U))

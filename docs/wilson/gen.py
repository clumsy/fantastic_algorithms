"""walk: nine rooms like the keys of a phone, with the first walk (dashed) and what is left of it (blue), and the finished maze.
maze: a fair maze of 14 by 14 rooms."""
import random, sys
sys.path.insert(0, "../tools")
from svg import SVG, Plain


def grid(w, h):
    return [[v for v in ((y * w + x - 1) if x > 0 else None, (y * w + x + 1) if x + 1 < w else None,
                         ((y - 1) * w + x) if y > 0 else None, ((y + 1) * w + x) if y + 1 < h else None) if v is not None]
            for y in range(h) for x in range(w)]


def wilson(adj, root, rand, first=None, record=None):
    n = len(adj); inT = [False] * n; nxt = [-1] * n; inT[root] = True
    order = ([first] if first is not None else []) + list(range(n))
    for s in order:
        if inT[s]:
            continue
        walk, u = [s], s
        while not inT[u]:
            nxt[u] = rand.choice(adj[u]); u = nxt[u]; walk.append(u)
        path, u = [s], s
        while not inT[u]:
            inT[u] = True; u = nxt[u]; path.append(u)
        if record is not None:
            record.append((walk, path))
    return nxt


WALKS = [[1, 2, 3, 2, 5], [3, 6, 9, 6, 5], [4, 7, 8, 5], [9, 8]]
inside, arrows, doors, left = {5}, {}, set(), []
for w in WALKS:
    assert w[0] not in inside and w[-1] in inside and not inside & set(w[:-1]) and all(b - 1 in grid(3, 3)[a - 1] for a, b in zip(w, w[1:]))
    for a, b in zip(w, w[1:]): arrows[a] = b
    u, way = w[0], [w[0]]
    while u not in inside: inside.add(u); doors.add(frozenset((u, arrows[u]))); u = arrows[u]; way.append(u)
    left.append(way)
assert left == [[1, 2, 5], [3, 6, 5], [4, 7, 8, 5], [9, 8]] and len(inside) == 9 and len(doors) == 8


def walls(s, w, h, c, x0, y0, open_, sw):
    s.rect(x0, y0, w * c, h * c, stroke="black", sw=sw)
    for v in range(w * h):
        x, y = v % w, v // w
        if x + 1 < w and not open_(v, v + 1): s.line(x0 + (x + 1) * c, y0 + y * c, x0 + (x + 1) * c, y0 + (y + 1) * c, arrow=False, sw=sw)
        if y + 1 < h and not open_(v, v + w): s.line(x0 + x * c, y0 + (y + 1) * c, x0 + (x + 1) * c, y0 + (y + 1) * c, arrow=False, sw=sw)


s = SVG(560, 250)
c = 78
for x0 in (8, 318):
    P = lambda v: (x0 + ((v - 1) % 3 + 0.5) * c, 8 + ((v - 1) // 3 + 0.5) * c)
    if x0 == 8:
        for k in range(4): s.line(x0 + k * c, 8, x0 + k * c, 8 + 3 * c, color="#dddddd", arrow=False); s.line(x0, 8 + k * c, x0 + 3 * c, 8 + k * c, color="#dddddd", arrow=False)
        q = lambda v, dx, dy: "%g,%g" % (P(v)[0] + dx, P(v)[1] + dy)
        s.path("M" + " L".join([q(1, 14, -12), q(3, 12, -12), q(3, 12, 12), q(2, 12, 12), q(5, 12, -16)]), color="gray", dash=True, sw=2)
        s.path("M" + " L".join("%g,%g" % P(v) for v in left[0]), color="blue", arrow=False, sw=4)
    else:
        walls(s, 3, 3, c, x0, 8, lambda a, b: frozenset((a + 1, b + 1)) in doors, 3)
        for d in doors: a, b = d; s.line(*P(a), *P(b), color="blue", arrow=False, sw=1.8)
    for v in range(1, 10):
        x, y = P(v); on = x0 == 8 and v in left[0]
        s.circle(x, y, 13, stroke="blue" if on else "white", fill="#dde6ff" if on else "white"); s.text(x, y + 7, Plain(str(v)), size=20, color="blue" if on else "black")
s.save("img/walk.svg")

M = 14; adj = grid(M, M); nxt = wilson(adj, 0, random.Random(5)); C = 22
s = SVG(M * C + 8, M * C + 8)
walls(s, M, M, C, 4, 4, lambda a, b: nxt[a] == b or nxt[b] == a, 2)
s.save("img/maze.svg")

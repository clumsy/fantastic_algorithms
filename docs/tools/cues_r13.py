"""Detailed margin cues, part R13: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, random, itertools
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import Plain, C, L, R, P, T, W, plot, Tex


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- MCTS
def mcts_ucb():
    kids = [("a", 5, 7), ("b", 1, 3), ("c", 0, 2)]
    N = 12; c = math.sqrt(2)
    items = []
    for n, wv, vv in kids:
        items.append((n, wv / vv, c * math.sqrt(math.log(N) / vv)))
    out = []
    for k, (n, mean, bonus) in enumerate(items):
        y = 10 + k * 28
        out.append(lab(30, y + 15, n, anchor="end"))
        out.append(R(38, y, mean * 80, 20, fill=LB, stroke=B, sw=1)); out.append(R(38 + mean * 80, y, bonus * 80, 20, fill=LR, stroke=Rd, sw=1))
        out.append(lab(42 + (mean + bonus) * 80, y + 15, f"{mean + bonus:.2f}", Rd if n == "b" else Gy, anchor="start"))
    out.append(lab(38, 104, "mean", B, anchor="start")); out.append(lab(110, 104, "bonus", Rd, anchor="start"))
    return pic(*out, h=108)


# ---------------------------------------------------------------- retrograde analysis
def ra_label():
    p = {"m": (190, 56, "L0", Rd), "a": (130, 26, "W1", B), "b": (130, 86, "W1", B), "c": (70, 56, "L2", Rd), "d": (16, 56, "W3", B)}
    out = []
    for a, b in (("a", "m"), ("b", "m"), ("c", "a"), ("c", "b"), ("d", "c")):
        out.append(edge(*p[a][:2], *p[b][:2], r=13, color="#999999", arrow=True))
    for k, (x, y, t, col) in p.items():
        out.append(node(x, y, t, r=13, size=12, stroke=col))
    out.append(lab(190, 86, "mate", Rd))
    return pic(*out, h=106)


# ---------------------------------------------------------------- multiplicative weights
MW_DAYS = [(1, 0, 1), (1, 0, 0), (0, 0, 1), (1, 0, 0)]        # who was wrong: Ann, Bob, Carol


def mw_points():
    w = [8, 8, 8]; total = [24]
    for d in MW_DAYS:
        w = [v // 2 if wrong else v for v, wrong in zip(w, d)]; total.append(sum(w))
    assert w == [1, 8, 2] and total == [24, 16, 14, 12, 11]
    return w, total


def mw_trust():
    w, _ = mw_points()
    return hbars([("Ann", w[0], Gy), ("Bob", w[1], B), ("Carol", w[2], Gy)])


def mw_total():
    # the points of all three after each day, and Bob's 8, which they can't fall below
    _, total = mw_points()
    return vbars(total, hi={4: B}, sub=["0", "1", "2", "3", "4"], line=8, linecol=Rd, h=112)


# ---------------------------------------------------------------- Shapley value
def sh_orders():
    # what each adds to the bill of 42 in two of the six orders: Ann, Bob, Carol and Carol, Ann, Bob
    u, x0, out = 180 / 42, 20, []
    for y, title, parts in ((22, "Ann, Bob, Carol", ((6, G), (6, O), (30, B))), (70, "Carol first", ((42, B),))):
        assert sum(v for v, _ in parts) == 42
        out.append(lab(x0, y - 6, title, anchor="start")); x = x0
        for v, col in parts:
            out.append(boxes(x, y, [str(v)], w=v * u, h=22, size=12, mono=False, hi={0: col})); x += v * u
    return pic(*out, h=98)


def sh_vote():
    # Bob, then Ann, then Carol say yes: with Ann there are 3 votes, so she makes the difference
    out = []
    for k, (who, votes, total) in enumerate((("Bob", 1, 1), ("Ann", 2, 3), ("Carol", 1, 4))):
        x = 24 + k * 60; hit = total >= 3 > total - votes
        out.append(boxes(x, 24, [str(total)], w=50, h=24, size=13, hi={0: B} if hit else {}))
        out.append(lab(x + 25, 16, who, B if hit else Gy))
    out.append(lab(109, 66, "3 are enough", B))
    return pic(*out, h=72)


# ---------------------------------------------------------------- Hilbert curve
def hilbert_pts(order):
    n = 2 ** order; pts = []
    for d in range(n * n):
        x = y = 0; t = d; s = 1
        while s < n:
            rx = 1 & (t // 2); ry = 1 & (t ^ rx)
            if ry == 0:
                if rx == 1:
                    x, y = s - 1 - x, s - 1 - y
                x, y = y, x
            x += s * rx; y += s * ry; t //= 4; s *= 2
        pts.append((x, y))
    return pts


def hil_curve():
    pts = hilbert_pts(3); s = 12; ox, oy = 14, 104
    X = lambda p: (ox + p[0] * s + s / 2, oy - p[1] * s - s / 2)
    out = [P([X(p) for p in pts], color=B, w=1.6)]
    for k in (20, 21):
        out.append(C(*X(pts[k]), 3.6, fill=Rd, stroke=Rd))
    pts2 = [((d & 1) | ((d >> 1) & 2) | ((d >> 2) & 4), ((d >> 1) & 1) | ((d >> 2) & 2) | ((d >> 3) & 4)) for d in range(64)]
    ox2 = 118
    X2 = lambda p: (ox2 + p[0] * s + s / 2, oy - p[1] * s - s / 2)
    out.append(P([X2(p) for p in pts2], color=O, w=1.2))
    out.append(lab(14 + 48, 118, "Hilbert", B)); out.append(lab(ox2 + 48, 118, "Z-order", O))
    return pic(*out, h=122)


def hil_z():
    s = 22; ox, oy = 60, 96
    pts2 = [((d & 1) | ((d >> 1) & 2), ((d >> 1) & 1) | ((d >> 2) & 2)) for d in range(16)]
    X2 = lambda p: (ox + p[0] * s + s / 2, oy - p[1] * s - s / 2)
    out = [P([X2(p) for p in pts2], color=O, w=1.4)]
    for d, p in enumerate(pts2):
        out.append(lab(X2(p)[0] + 5, X2(p)[1] - 3, str(d), Gy, anchor="start"))
    out.append(L(*X2(pts2[7]), *X2(pts2[8]), color=Rd, w=2.4)); out.append(lab(ox + 4 * s + 6, 50, "jump", Rd, anchor="start"))
    return pic(*out, h=102)


# ---------------------------------------------------------------- fractal noise
def fn_octaves():
    rnd = random.Random(3)
    def noise(freq, seed):
        r = random.Random(seed); g = [r.uniform(-1, 1) for _ in range(freq + 2)]
        def f(x):
            t = x * freq; i = int(t); u = t - i; u2 = u * u * (3 - 2 * u)
            return g[i] * (1 - u2) + g[i + 1] * u2
        return f
    fs = [noise(2 ** k * 2, k) for k in range(4)]
    total = lambda x: sum(f(x) / 2 ** k for k, f in enumerate(fs))
    return plot([lambda x: fs[0](x) * 0.6 + 2.6, lambda x: fs[2](x) * 0.25 + 1.6, total], 0, 1, h=110, colors=(Gy, Gy, B), axis=False,
                labels=[(0.92, 3.2, "×1", Gy), (0.92, 2.0, "×¼", Gy), (0.9, -1.2, "sum", B)])


def fn_gradient():
    s = 70; ox, oy = 40, 14
    out = [R(ox, oy, s, s, fill="#f4f4f4", stroke="#999999", sw=1)]
    angs = [0.6, 2.4, 4.0, 5.5]
    corners = [(ox, oy), (ox + s, oy), (ox, oy + s), (ox + s, oy + s)]
    for (x, y), a in zip(corners, angs):
        out.append(L(x, y, x + 22 * math.cos(a), y + 22 * math.sin(a), color=B, w=1.8, arrow=True))
        out.append(C(x, y, 3, fill="black", stroke="black"))
    q = (ox + 26, oy + 44)
    out.append(C(*q, 4, fill=Rd, stroke=Rd))
    for x, y in corners:
        out.append(L(x, y, *q, color=Rd, w=0.8, dash=True))
    out.append(lab(ox + s + 26, 52, "blend 4", Rd, anchor="start"))
    return pic(*out, h=106)


# ---------------------------------------------------------------- diamond-square
def ds_steps():
    out = []
    for k, (title, pts, new) in enumerate((("square", [(0, 0), (4, 0), (0, 4), (4, 4)], [(2, 2)]),
                                            ("diamond", [(0, 0), (4, 0), (0, 4), (4, 4), (2, 2)], [(2, 0), (0, 2), (4, 2), (2, 4)]),
                                            ("next", [(x, y) for x in (0, 2, 4) for y in (0, 2, 4)], [(1, 1), (3, 1), (1, 3), (3, 3)]))):
        s = 13; ox = 10 + k * 72; oy = 12
        out.append(R(ox, oy, 4 * s, 4 * s, fill="none", stroke="#cccccc", sw=0.8))
        for p in pts:
            out.append(C(ox + p[0] * s, oy + p[1] * s, 3.2, fill="black", stroke="black"))
        for p in new:
            out.append(C(ox + p[0] * s, oy + p[1] * s, 3.6, fill=Rd, stroke=Rd))
        out.append(lab(ox + 2 * s, 88, title, Rd if k < 2 else Gy))
    return pic(*out, h=94)


def ds_noise():
    return hbars([("round 1", 1, B), ("round 2", 0.5, B), ("round 3", 0.25, B), ("round 4", 0.125, B)], fmt=lambda v: f"{v:g}·σ")


# ---------------------------------------------------------------- box counting
def bc_scales():
    pts = [(k, k * 1.58) for k in range(1, 7)] + [(7, 9.2), (8, 9.4), (9, 9.5)]
    X = lambda v: v
    return plot([pts], 0, 10, y0=0, y1=11, h=100, colors=(B,), dots=[(x, y, Rd if x >= 7 else B) for x, y in pts],
                labels=[(3, 8, "right", B), (8.2, 7.6, "too small", Rd)])


# ---------------------------------------------------------------- chaos game
def chaos():
    rnd = random.Random(5)
    V = [(110, 8), (14, 112), (206, 112)]
    x, y = 100, 60; out = []
    pts = []
    for i in range(1800):
        vx, vy = V[rnd.randrange(3)]
        x, y = (x + vx) / 2, (y + vy) / 2
        if i > 10:
            pts.append((x, y))
    out.append("".join(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="0.7" fill="blue"/>' for px, py in pts))
    for v in V:
        out.append(C(*v, 3.5, fill=Rd, stroke=Rd))
    return pic(*out, h=118)


# ---------------------------------------------------------------- Mandelbrot
def mb_orbits():
    out = [L(10, 56, 210, 56, color="#dddddd", w=1), L(140, 6, 140, 106, color="#dddddd", w=1)]
    X = lambda z: (140 + z.real * 44, 56 - z.imag * 44)
    for c, col in ((complex(-0.5, 0.5), B), (complex(0.3, 0.6), Rd)):
        z = 0; pts = []
        for _ in range(9):
            z = z * z + c
            if abs(z) > 2.3: pts.append(z); break
            pts.append(z)
        out.append(P([X(0)] + [X(p) for p in pts], color=col, w=1.3))
        for p in pts:
            out.append(C(*X(p), 2.4, fill=col, stroke=col))
    out.append(C(140, 56, 88, fill="none", stroke=Gy, sw=0.8, dash=True))
    out.append(lab(16, 20, "stays", B, anchor="start")); out.append(lab(206, 20, "escapes", Rd, anchor="end"))
    return pic(*out, h=112)


def mb_smooth():
    xs = [i / 50 for i in range(0, 201)]
    band = [(x, math.floor(x)) for x in xs]
    smooth = [(x, x) for x in xs]
    return plot([band, smooth], 0, 4, h=90, colors=(Gy, B), labels=[(3.4, 2.2, "n", Gy), (2.2, 3.0, "n + frac", B)])


# ---------------------------------------------------------------- DLA
def dla_tips():
    rnd = random.Random(9); N = 46; grid = {(N // 2, N // 2)}
    for _ in range(420):
        a = rnd.random() * 2 * math.pi; r = 21
        x, y = int(N / 2 + r * math.cos(a)), int(N / 2 + r * math.sin(a))
        for _ in range(4000):
            dx, dy = rnd.choice(((1, 0), (-1, 0), (0, 1), (0, -1))); x += dx; y += dy
            if not (0 < x < N - 1 and 0 < y < N - 1):
                a = rnd.random() * 2 * math.pi; x, y = int(N / 2 + r * math.cos(a)), int(N / 2 + r * math.sin(a))
            if any((x + ex, y + ey) in grid for ex, ey in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                grid.add((x, y)); break
    s = 2.4; ox = 110 - N * s / 2
    out = "".join(f'<rect x="{ox + x * s:.1f}" y="{4 + y * s:.1f}" width="{s:.1f}" height="{s:.1f}" fill="blue"/>' for x, y in grid)
    return pic(out, C(110, 4 + N * s / 2, 21 * s, fill="none", stroke=Rd, sw=1, dash=True), h=4 + N * s + 4)


# ---------------------------------------------------------------- SHA-256
def sha_blocks():
    out = []
    w = 40
    for k in range(3):
        x = 20 + k * 64
        out.append(R(x, 50, 36, 22, fill=LG, stroke=G, sw=1)); out.append(T(x + 18, 65, f"M{k}", size=12, color=G))
        out.append(arrow(x + 18, 48, x + 18, 34, G))
    for k in range(4):
        x = 4 + k * 64
        out.append(R(x, 10, 28, 22, fill=LB, stroke=B, sw=1)); out.append(T(x + 14, 25, "H" + "₀₁₂₃"[k], size=12, color=B))
        if k < 3:
            out.append(arrow(x + 30, 21, x + 62, 21, Gy))
    out.append(lab(212, 50, "hash", B, anchor="end"))
    return pic(*out, h=80)


def sha_spread():
    v = [2, 16, 48, 73, 95, 116]                   # "hello" against "hallo" after rounds 1 to 6
    return vbars(v, hi={i: B for i in range(6)}, sub=[str(i) for i in range(1, 7)], h=112, top=140, line=128, linecol=Rd)


def sha_ext():
    out = [boxes(10, 30, ["m", "pad"], w=40, h=22, size=12, mono=False, hi={0: G}), boxes(92, 30, ["x"], w=40, h=22, hi={0: Rd}, size=12)]
    out.append(lab(50, 18, "SHA(m)", B)); out.append(arrow(90, 18, 110, 28, B))
    out.append(lab(112, 72, Tex(r"$\operatorname{SHA}(m \,\|\, \text{pad} \,\|\, x)$"), Rd))
    return pic(*out, h=78)


# ---------------------------------------------------------------- Box-Counting Dimension
def bc_three():
    # a line, a zigzag and a patch on the same grid of 8 boxes a side
    out = []; s = 7.2
    for k, name in enumerate(("line", "coast", "patch")):
        x0 = 6 + k * 74; on = set()
        if name == "line": pts = [(0.02 * i * 0.94 + 0.3, 0.02 * i * 0.6 + 1) for i in range(400)]; pts = [p for p in pts if p[0] < 8 and p[1] < 8]
        elif name == "coast":
            seg = [(0.0, 2.6), (8.0, 2.6)]
            for _ in range(5):
                new = []
                for (xa, ya), (xb, yb) in zip(seg, seg[1:]):
                    dx, dy = (xb - xa) / 3, (yb - ya) / 3; new += [(xa, ya), (xa + dx, ya + dy), (xa + 1.5 * dx - dy * 0.866, ya + 1.5 * dy + dx * 0.866), (xa + 2 * dx, ya + 2 * dy)]
                seg = new + [seg[-1]]
            pts = seg
        else: pts = [(i / 4 + 0.1, j / 4 + 0.1) for i in range(32) for j in range(32)]
        on = {(min(7, int(x)), min(7, int(y))) for x, y in pts}
        for i in range(8):
            for j in range(8): out.append(R(x0 + i * s, 62 - j * s - s, s, s, fill=LB if (i, j) in on else "white", stroke="#cccccc", sw=0.5))
        if name != "patch": out.append(P([(x0 + x * s, 62 - y * s) for x, y in pts], color=B, w=1.2))
        else: out.append(R(x0, 62 - 8 * s, 8 * s, 8 * s, fill=B, stroke=B, sw=1))
        out.append(lab(x0 + 4 * s, 80, name))
    return pic(*out, h=86)


# ---------------------------------------------------------------- Merkle Trees
def mk_four():
    j = lambda a, b: (a * 31 + b) % 100; h = [12, 47, 33, 80]; m = [j(12, 47), j(33, 80)]; r = j(*m); assert m == [19, 3] and r == 92
    pos = [(30, 96), (83, 96), (136, 96), (189, 96)]; mid = [(56, 56), (163, 56)]; top = (110, 18); out = []
    for i in range(4): out.append(edge(*mid[i // 2], *pos[i], r=14, color="#999999"))
    for q in mid: out.append(edge(*top, *q, r=14, color="#999999"))
    col = {2: Rd, 3: B}
    out += [node(*pos[i], str(h[i]), r=14, stroke=col.get(i, "black")) for i in range(4)] + [node(*mid[0], "19", r=14, stroke=B), node(*mid[1], "03", r=14, stroke=Rd), node(*top, "92", r=14, stroke=Rd)]
    return pic(*out, h=114)


# ---------------------------------------------------------------- Diamond-Square Terrain
def ds_string():
    # the post's coin tosses: rounds 1, 2 and 3 over each other
    v = [[0, None, None, None, 8, None, None, None, 0], [0, None, 8, None, 8, None, 0, None, 0], [0, 2, 8, 10, 8, 6, 0, -2, 0]]
    X = lambda k: 14 + k * 24; Y = lambda h: 84 - h * 6.6; out = [L(X(0), Y(0), X(8), Y(0), color="#dddddd", w=1)]
    for r, (row_, col, w) in enumerate(zip(v, ("#bbbbbb", Gy, B), (1.2, 1.2, 2))):
        out.append(P([(X(k), Y(h)) for k, h in enumerate(row_) if h is not None], color=col, w=w))
    for k, h in enumerate(v[2]): out.append(C(X(k), Y(h), 3, fill=B if k % 2 else "black", stroke=B if k % 2 else "black"))
    return pic(*out, lab(X(3), Y(10) - 8, "10", B), lab(X(5) + 10, Y(6) - 4, "6", B), lab(X(7), Y(-2) + 16, Plain("−2"), B), h=118)


# ---------------------------------------------------------------- L-Systems
def ls_twig():
    # F -> F[+F]F after one, two and three rounds, drawn by the turtle with turns of 28 degrees
    out = []
    for k, n in enumerate((1, 2, 3)):
        s = "F"
        for _ in range(n): s = s.replace("F", "F[+F]F")
        st, segs = [], []; x = y = 0.0; a = math.pi / 2
        for c in s:
            if c == "F": u, v = x + math.cos(a), y + math.sin(a); segs.append((x, y, u, v)); x, y = u, v
            elif c == "+": a += math.radians(28)
            elif c == "[": st.append((x, y, a))
            elif c == "]": x, y, a = st.pop()
        q = 92 / 2 ** n; x0 = 40 + k * 74
        for x1, y1, x2, y2 in segs: out.append(L(x0 + x1 * q, 100 - y1 * q, x0 + x2 * q, 100 - y2 * q, color=G, w=2.4 - 0.5 * k))
        out.append(lab(x0, 118, str(len(segs)), Gy, size=14))
    return pic(*out, h=124)


# ---------------------------------------------------------------- Rendering the Mandelbrot Set
def mb_line():
    # 0.5 runs away after 5 steps, 0.25 never does
    X = lambda k: 26 + k * 20; Y = lambda v: 108 - v * 32; out = [L(X(0), Y(2), X(9), Y(2), color=Gy, w=1.2, dash=True), lab(12, Y(2) + 5, "2", Gy, size=14), L(X(0), Y(0), X(9), Y(0), color="#cccccc", w=1)]
    for c, col, n in ((0.5, Rd, 5), (0.25, B, 9)):
        z, v = 0.0, [0.0]
        for _ in range(n): z = z * z + c; v.append(z)
        out.append(P([(X(k), Y(h)) for k, h in enumerate(v)], color=col, w=1.8)); out += [C(X(k), Y(h), 3, fill=col, stroke=col) for k, h in enumerate(v)]
    return pic(*out, lab(X(5) + 10, Y(3.0), Plain("c = 0.5"), Rd, anchor="start", size=13), lab(X(9), Y(0.5) - 8, Plain("c = 0.25"), B, anchor="end", size=13), h=116)


# ---------------------------------------------------------------- Monte Carlo Tree Search
def mcts_two():
    # move A won 42 of 70 random games, move B 12 of 30
    out = [node(26, 58, "", r=9, stroke="black", fill="black")]
    for y, n, won, all_, col in ((30, "A", 42, 70, B), (88, "B", 12, 30, O)):
        out += [arrow(35, 58 + (y - 58) * 0.3, 54, y + (58 - y) * 0.12, col), node(68, y, n, r=12, stroke=col), R(90, y - 9, all_ * 1.55, 18, fill="#eeeeee", stroke=Gy, sw=1), R(90, y - 9, won * 1.55, 18, fill=FILL[col], stroke=col, sw=1.4), lab(90, y + 25, f"{won} of {all_}", col, anchor="start", size=13)]
    return pic(*out, h=120)


# ---------------------------------------------------------------- Top Trading Cycles
def ttc_ring():
    # round 2: Bob to Dan to Finn and back
    p = {"Bob": (40, 26), "Dan": (180, 26), "Finn": (110, 100)}; out = []
    for a, b in (("Bob", "Dan"), ("Dan", "Finn"), ("Finn", "Bob")): out.append(edge(*p[a], *p[b], r=22, color=Rd, arrow=True, w=2))
    for k, (x, y) in p.items(): out.append(node(x, y, k, r=19, stroke=Rd, size=14))
    return pic(*out, h=124)


CUES = {
"top-trading-cycles": [
    ("intuition", ttc_ring(), "No two of them can swap. All three together can, and each gets the room they point at."),
],
"l-systems": [
    ("intuition", ls_twig(), "One rule: every stick becomes a stick with a twig and one more stick. After one, two and three rounds."),
],
"merkle-tree": [
    ("intuition", mk_four(), "Four fingerprints and their root. For the third piece you need the blue ones, and you compute the red ones."),
],
"monte-carlo-tree-search": [
    ("intuition", mcts_two(), "A hundred random games. $A$ has done better, so it has had more of them."),
    ("the-ucb-rule", mcts_ucb(), "Share (blue) plus bonus (red). $b$ has the smallest share after $a$, but it was tried only three times.", "You don't need to remember that."),
],
"retrograde-analysis": [
    ("labelling-backwards", ra_label(), "From the mate (LOSS $0$): positions with a move to it are WIN $1$; one whose every move reaches a win is LOSS $2$, and so on."),
],
"multiplicative-weights": [
    ("intuition", mw_trust(), "The points after four days. Ann was wrong three times, Carol twice, and Bob never."),
    ("why-it-works", mw_total(), "The points of all three after each day. They can't fall below Bob's $8$, the dashed line.", "But the points can't all go"),
],
"shapley-value": [
    ("intuition", sh_orders(), "What each adds to the bill of $42$ euros. If Carol gets in first, the others add nothing."),
    ("who-has-the-power", sh_vote(), "The votes after each one has come in. With Ann there are $3$, so she makes the difference.", "Let them come in one after the other again"),
],
"hilbert-curve": [
    ("intuition", hil_curve(), "The order-$3$ Hilbert curve visits $64$ cells, each step to a neighbour; neighbours on the curve (red) are neighbours in the plane."),
    ("locality", hil_z(), "Z-order on $4 \\times 4$: from $7$ to $8$ the curve jumps across the square.", "The simpler Morton or Z-order key"),
],
"fractal-noise": [
    ("intuition", fn_octaves(), "Octaves of noise, each twice the frequency and half the height (two shown gray), add up to the rough blue profile."),
    ("gradient-noise", fn_gradient(), "A random gradient at each lattice corner; a point inside blends the four dot products with its offsets.", "Place a lattice on the plane"),
],
"diamond-square": [
    ("intuition", ds_string(), "The string after three rounds. The blue points came last and moved only by $2$."),
    ("diamonds-and-squares", ds_steps(), "First the middle, then the middles of the sides. Then the same in four smaller squares.", "For a landscape you begin"),
    ("diamonds-and-squares", ds_noise(), "The nudges get smaller with every round, here by half.", "Now you have four small squares."),
],
"box-counting": [
    ("intuition", bc_three(), "The boxes that a line, a coast and a patch touch."),
    ("choosing-the-scales", bc_scales(), "Counts for smaller and smaller boxes. When every point has a box of its own, the line gets flat.", "Not too small."),
],
"chaos-game": [
    ("intuition", chaos(), "After $1800$ jumps, each halfway to a random corner."),
],
"mandelbrot": [
    ("intuition", mb_line(), "Square and add, step by step. One number passes $2$ and is gone, the other never gets beyond $0.5$."),
    ("from-line-to-plane", mb_orbits(), "Two points in the plane. The blue one turns round and settles, the red one leaves the circle.", "How do you square a point?"),
    ("smooth-colouring", mb_smooth(), "Whole numbers make stairs (grey). With the fraction you get a smooth line (blue).", "But not all points with"),
],
"diffusion-limited-aggregation": [
    ("intuition", dla_tips(), "Walkers released on the dashed circle stick where they first touch the cluster: the tips catch most, so arms grow."),
],
"sha-256": [
    ("intuition", sha_blocks(), "One piece after the other is stirred into the state. The last state is the hash."),
    ("the-compression-function", sha_spread(), "How many of the $256$ bits differ for \"hello\" and \"hallo\", round by round. The line is one half.", "How fast does it spread?"),
    ("length-extension-and-hmac", sha_ext(), "Whoever knows the hash can go on stirring from there.", "Don't just put a key in front."),
],
}

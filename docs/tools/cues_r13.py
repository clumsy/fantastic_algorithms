"""Detailed margin cues, part R13: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, random, itertools
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot, Tex


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- MCTS
def mcts_tree():
    p = {"r": (110, 14, "6/12"), "a": (50, 54, "5/7"), "b": (110, 54, "1/3"), "c": (170, 54, "0/2"), "a1": (30, 94, "3/4"), "a2": (74, 94, "1/2")}
    out = []
    for a, b in (("r", "a"), ("r", "b"), ("r", "c"), ("a", "a1"), ("a", "a2")):
        out.append(edge(*p[a][:2], *p[b][:2], r=14, color=B if b in ("a", "a1") else "#999999", w=2.2 if b in ("a", "a1") else 1))
    for k, (x, y, t) in p.items():
        out.append(R(x - 18, y - 10, 36, 20, fill=LB if k in ("r", "a", "a1") else "white", stroke=B if k in ("r", "a", "a1") else "#999999", sw=1, rx=10))
        out.append(T(x, y + 4.5, t, size=12, color=B if k in ("r", "a", "a1") else None))
    out.append(L(30, 106, 30, 124, color=Gy, w=1, dash=True)); out.append(lab(40, 124, "random playout", Gy, anchor="start"))
    return pic(*out, h=128)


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


# ---------------------------------------------------------------- regret matching
def rm_rps():
    regrets = [("rock", 2, Gy), ("paper", 5, B), ("scissors", 3, G)]
    tot = sum(r for _, r, _ in regrets)
    return hbars([(n, r / tot, c) for n, r, c in regrets], fmt=lambda v: f"{round(v * tot)}/{tot}")


def rm_update():
    out = [lab(110, 14, "rock vs paper")]
    rows_ = [("rock", "−1", "0", Gy), ("paper", "0", "+1", B), ("scissors", "+1", "+2", B)]
    for k, (a, u, r, c) in enumerate(rows_):
        y = 26 + k * 22
        out.append(lab(80, y + 14, a, c, anchor="end")); out.append(lab(110, y + 14, u, c)); out.append(lab(170, y + 14, r, c))
    out.append(lab(110, 98, "payoff", Gy)); out.append(lab(170, 98, "regret", Gy))
    return pic(*out, h=104)


# ---------------------------------------------------------------- multiplicative weights
def mw_intro():
    rnd = random.Random(1)
    eta = 0.3; w = [1.0, 1.0, 1.0]; hist = [[1.0], [1.0], [1.0]]
    err = [0.2, 0.5, 0.7]
    for t in range(12):
        for i in range(3):
            if rnd.random() < err[i]:
                w[i] *= (1 - eta)
            hist[i].append(w[i])
    return plot([[(t, v) for t, v in enumerate(h)] for h in hist], 0, 12, y0=0, y1=1, h=96, colors=(B, G, Rd), labels=[(10.5, hist[0][-1] + 0.1, "best", B)])


def mw_hedge():
    w = [1, 1, 1]; losses = [[0, 1, 1], [0, 0, 1], [1, 0, 1]]
    eta = 0.5; rowsv = [w[:]]
    for l in losses:
        w = [wi * (1 - eta) ** li for wi, li in zip(w, l)]; rowsv.append(w[:])
    x0 = 70; ww = 40; out = []
    for i, nm in enumerate(["A", "B", "C"]):
        out.append(lab(x0 + i * ww + ww / 2, 12, nm, [B, G, Rd][i]))
    for k, r_ in enumerate(rowsv):
        y = 18 + k * 22
        out.append(lab(x0 - 6, y + 15, f"t={k}", anchor="end"))
        out.append(boxes(x0, y, [f"{v:g}" for v in r_], w=ww, h=20, size=12, mono=False, hi={0: B} if k == 3 else {}))
    return pic(*out, h=18 + 4 * 22 + 2)


# ---------------------------------------------------------------- top trading cycles
def ttc():
    pts = {"A": (110, 16), "B": (180, 60), "C": (110, 104), "D": (40, 60)}
    wants = {"A": "B", "B": "C", "C": "A", "D": "A"}
    out = []
    for a, b in wants.items():
        col = Rd if a in "ABC" else "#999999"
        out.append(edge(*pts[a], *pts[b], r=13, color=col, arrow=True, w=2 if col == Rd else 1.2))
    for k, (x, y) in pts.items():
        out.append(node(x, y, k, r=13, stroke=Rd if k in "ABC" else "black"))
    out.append(lab(110, 64, "trade", Rd)); out.append(lab(40, 88, "waits", Gy))
    return pic(*out, h=124)


# ---------------------------------------------------------------- Shapley value
def sh_orders():
    v = {(): 0, ("a",): 1, ("b",): 2, ("c",): 0, ("a", "b"): 4, ("a", "c"): 3, ("b", "c"): 3, ("a", "b", "c"): 6}
    def val(S): return v[tuple(sorted(S))]
    out = []
    phis = {"a": 0, "b": 0, "c": 0}
    perms = list(itertools.permutations("abc"))
    for k, o in enumerate(perms):
        y = 6 + k * 16; S = []
        out.append(T(14, y + 12, "".join(o), size=12, mono=True, anchor="start"))
        for j, p_ in enumerate(o):
            m = val(S + [p_]) - val(S); S.append(p_); phis[p_] += m
            out.append(T(64 + "abc".index(p_) * 40, y + 12, str(m), size=12, color=[B, G, O]["abc".index(p_)]))
    for j, p_ in enumerate("abc"):
        out.append(T(64 + j * 40, 6 + 6 * 16 + 14, f"{phis[p_] / 6:.3g}", size=12, color=[B, G, O][j]))
        out.append(T(64 + j * 40, 6 + 6 * 16 + 30, p_, size=12, color=Gy))
    return pic(*out, h=6 + 6 * 16 + 34)


def sh_sample():
    ns = [4 * 2 ** k for k in range(9)]
    pts = [(math.log2(n), 1 / math.sqrt(n)) for n in ns]
    return plot([pts], 2, 10, y0=0, y1=0.55, h=90, colors=(B,), dots=[(x, y, B) for x, y in pts], labels=[(8, 0.25, "1/√samples", B)])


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
                labels=[(3, 8, "slope 1.58", B), (8.2, 7.6, "flat", Rd)])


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


# ---------------------------------------------------------------- L-systems
def ls_rewrite():
    out = [lab(10, 18, "X", B, anchor="start", mono=True)]
    rows_ = [("gen 0", "1"), ("gen 1", "18"), ("gen 2", "89"), ("gen 3", "379")]
    for k, (g, n) in enumerate(rows_):
        out.append(lab(70, 40 + k * 18, g, Gy, anchor="end")); out.append(lab(80, 40 + k * 18, n + " symbols", B, anchor="start"))
    return pic(*out, h=40 + 4 * 18 - 6)


def ls_plant():
    s = "X"
    rules = {"X": "F+[[X]-X]-F[-FX]+X", "F": "FF"}
    for _ in range(4):
        s = "".join(rules.get(c, c) for c in s)
    x, y, a = 110, 116, -90; st = []; segs = []
    step = 2.6
    for c in s:
        if c == "F":
            nx, ny = x + step * math.cos(math.radians(a)), y + step * math.sin(math.radians(a))
            segs.append((x, y, nx, ny)); x, y = nx, ny
        elif c == "+":
            a += 25
        elif c == "-":
            a -= 25
        elif c == "[":
            st.append((x, y, a))
        elif c == "]":
            x, y, a = st.pop()
    xs = [v for sgm in segs for v in (sgm[0], sgm[2])]; ys = [v for sgm in segs for v in (sgm[1], sgm[3])]
    sx = 200 / (max(xs) - min(xs)); sy = 112 / (max(ys) - min(ys)); k = min(sx, sy)
    ox = 110 - (max(xs) + min(xs)) / 2 * k; oy = 4 - min(ys) * k
    d = "".join(f"M{ox + a1 * k:.1f},{oy + b1 * k:.1f}L{ox + a2 * k:.1f},{oy + b2 * k:.1f}" for a1, b1, a2, b2 in segs)
    return pic(f'<path d="{d}" stroke="darkgreen" stroke-width="0.8" fill="none"/>', h=120)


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


def sha_schedule():
    w = 13; x0 = 6
    out = [boxes(x0, 30, [""] * 16, w=w, h=20, fills={i: LG for i in range(16)}, stroke="#999999")]
    t = 16
    out.append(boxes(x0 + 16 * w, 30, [""], w=w, h=20, hi={0: Rd}))
    for j, col in ((t - 2, B), (t - 7, B), (t - 15, O), (t - 16, O)):
        out.append(arc(x0 + (j + 0.5) * w, x0 + (t + 0.5) * w, 30, h=10 + (t - j) * 1.2, color=col, w=1.1))
    out.append(lab(x0 + 8 * w, 72, "W₀ … W₁₅", G)); out.append(lab(x0 + 16.5 * w, 72, "W₁₆", Rd, anchor="end"))
    return pic(*out, h=78)


def sha_ext():
    out = [boxes(10, 30, ["m", "pad"], w=40, h=22, size=12, mono=False, hi={0: G}), boxes(92, 30, ["x"], w=40, h=22, hi={0: Rd}, size=12)]
    out.append(lab(50, 18, "SHA(m)", B)); out.append(arrow(90, 18, 110, 28, B))
    out.append(lab(112, 72, Tex(r"$\operatorname{SHA}(m \,\|\, \text{pad} \,\|\, x)$"), Rd))
    return pic(*out, h=78)


# ---------------------------------------------------------------- Merkle tree
def mk_proof():
    vals = [None] * 15
    out = []
    pts = []
    for lv, cnt in enumerate((1, 2, 4, 8)):
        for i in range(cnt):
            pts.append((14 + (196 / cnt) * (i + 0.5), 14 + lv * 30, lv, i))
    idx = {(lv, i): k for k, (_, _, lv, i) in enumerate(pts)}
    for x, y, lv, i in pts:
        if lv:
            px, py, _, _ = pts[idx[(lv - 1, i // 2)]]
            out.append(L(px, py + 7, x, y - 7, color="#bbbbbb", w=1))
    path = {(3, 5), (2, 2), (1, 1), (0, 0)}
    sib = {(3, 4), (2, 3), (1, 0)}
    for x, y, lv, i in pts:
        col = Rd if (lv, i) in path else B if (lv, i) in sib else "#999999"
        out.append(R(x - 8, y - 7, 16, 14, fill=FILL.get(col, "white"), stroke=col, sw=1.4 if col != "#999999" else 0.6))
    out.append(lab(14 + (196 / 8) * 5.5, 120, "leaf 5", Rd))
    return pic(*out, h=124)


def mk_consistency():
    out = []
    for k in range(6):
        col = G if k < 4 else O
        out.append(R(20 + k * 30, 70, 24, 18, fill=FILL[col], stroke=col, sw=1))
    out.append(R(20, 40, 114, 18, fill="none", stroke=G, sw=1.4)); out.append(lab(77, 53, "old root (4)", G))
    out.append(R(20, 10, 174, 18, fill="none", stroke=O, sw=1.4)); out.append(lab(107, 23, "new root (6)", O))
    return pic(*out, h=94)


CUES = {
"monte-carlo-tree-search": [
    ("intuition", mcts_tree(), "Wins over visits at each node: the search keeps descending the promising branch (blue) and finishes each visit with a random playout."),
    ("the-ucb-rule", mcts_ucb(), "UCB1 at the root after $12$ visits: $b$'s mean is lowest, but its exploration bonus from only $3$ visits puts it on top.", "Each node's choice among its children"),
],
"retrograde-analysis": [
    ("labelling-backwards", ra_label(), "From the mate (LOSS $0$): positions with a move to it are WIN $1$; one whose every move reaches a win is LOSS $2$, and so on."),
],
"regret-matching": [
    ("intuition", rm_rps(), "Positive regrets $2, 5, 3$ in rock-paper-scissors: next round plays paper with chance $5/10$."),
    ("regret-matching", rm_update(), "We played rock against paper, payoff $-1$: paper would have earned $1$ more and scissors $2$ more, and those are added to the regrets.", "In round"),
],
"multiplicative-weights": [
    ("introduction", mw_intro(), "Three experts wrong $20\\%$, $50\\%$, $70\\%$ of the time: each mistake multiplies a weight by $1 - \\eta$, and the best one keeps the most."),
    ("hedge", mw_hedge(), "With $\\eta = \\frac12$ and losses $(0, 1, 1)$, $(0, 0, 1)$, $(1, 0, 1)$, the weights halve per loss; $B$ and $A$ end level, $C$ far behind.", "Each round"),
],
"top-trading-cycles": [
    ("intuition", ttc(), "Each points at the owner of what they want most: $A \\to B \\to C \\to A$ is a cycle and trades; $D$ waits for the next round."),
],
"shapley-value": [
    ("intuition", sh_orders(), "All $6$ orders of $a, b, c$ with each player's added worth on arrival; the averages, the Shapley values, add up to $v(abc) = 6$."),
    ("sampling", sh_sample(), "The error of the sampled estimate falls like $1/\\sqrt{\\text{samples}}$: four times the samples, half the error.", "When nothing is known about"),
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
    ("intuition", ds_steps(), "The square step sets the centre from four corners; the diamond step sets the edge midpoints; then the same on squares half the size."),
    ("diamonds-and-squares", ds_noise(), "Each round halves the spacing and shrinks the noise by $2^{-H}$, here $H = 1$.", "Then halve the size"),
],
"box-counting": [
    ("choosing-the-scales", bc_scales(), "$\\log N$ against $\\log(1/\\varepsilon)$ for a sampled Sierpinski triangle: slope $1.58$ until the boxes reach the sample spacing, then flat."),
],
"chaos-game": [
    ("intuition", chaos(), "Jump halfway to a random corner $1800$ times: the points fill in the Sierpinski triangle."),
],
"l-systems": [
    ("intuition", ls_plant(), "Four generations of $X \\to F{+}[[X]{-}X]{-}F[{-}FX]{+}X$, $F \\to FF$, drawn by a turtle turning $25°$."),
    ("rewriting", ls_rewrite(), "Every symbol is rewritten at once: the string grows from $1$ symbol to $18$, $89$ and $379$.", "Start from an axiom"),
],
"mandelbrot": [
    ("intuition", mb_orbits(), "Orbits of $z \\mapsto z^2 + c$ from $0$: for $c = -0.5 + 0.5i$ it settles (blue); for $c = 0.3 + 0.6i$ it leaves the circle $|z| = 2$ (red)."),
    ("smooth-colouring", mb_smooth(), "The escape count $n$ jumps in steps (bands); adding the fractional part from $\\log\\log|z|$ makes it continuous.", "Points escape after an integer number"),
],
"diffusion-limited-aggregation": [
    ("intuition", dla_tips(), "Walkers released on the dashed circle stick where they first touch the cluster: the tips catch most, so arms grow."),
],
"sha-256": [
    ("intuition", sha_blocks(), "Each $512$-bit block $M_i$ is stirred into the eight-word state $H_i$; the last state is the hash."),
    ("the-compression-function", sha_schedule(), "$W_{16}$ is built from $W_{14}$ and $W_9$ (blue) and $W_1$ and $W_0$ (orange); the same for each word up to $W_{63}$.", "Each block becomes"),
    ("length-extension-and-hmac", sha_ext(), "From $\\mathrm{SHA}(m)$ and $|m|$ alone, anyone can keep hashing $x$ after the padding: HMAC exists to stop this.", "has one well-known weakness"),
],
"merkle-tree": [
    ("intuition", mk_proof(), "To prove leaf $5$ is in the tree: its path to the root (red) needs only the three sibling hashes (blue)."),
    ("consistency-proofs", mk_consistency(), "The first $4$ leaves' tree is a left part of the $6$-leaf tree, so a few hashes connect the old root to the new one.", "An append-only log publishes its root"),
],
}

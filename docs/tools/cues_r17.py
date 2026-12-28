"""Detailed margin cues, part R17: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, random
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot, Tex, Plain


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- zero knowledge (Schnorr)
def zk_moves():
    out = [lab(30, 14, "prover", B), lab(190, 14, "verifier", G)]
    msgs = [("t = gʳ", 34, B, True), ("c", 64, G, False), (Tex("$s = r + cx$"), 94, B, True)]
    for t, y, col, right in msgs:
        out.append(arrow(50 if right else 170, y, 170 if right else 50, y, col)); out.append(lab(110, y - 6, t, col))
    out.append(lab(110, 124, "gˢ = t · yᶜ ?", Rd))
    return pic(*out, h=130)


# ---------------------------------------------------------------- garbled circuits
def gc_gate():
    rows_ = [("A₀ B₀", "C₀"), ("A₀ B₁", "C₀"), ("A₁ B₀", "C₀"), ("A₁ B₁", "C₁")]
    out = [lab(110, 12, "AND, shuffled")]
    order = [2, 0, 3, 1]
    for k, i in enumerate(order):
        y = 20 + k * 22; ins, o = rows_[i]
        opens = i == 2
        out.append(R(30, y, 160, 20, fill=LB if opens else "#f2f2f2", stroke=B if opens else "#999999", sw=1.2))
        out.append(T(70, y + 14, ins, size=12, color=B if opens else Gy))
        out.append(T(150, y + 14, f"Enc({o})", size=12, color=B if opens else Gy))
    out.append(lab(110, 116, "A₁ B₀ opens 1", B))
    return pic(*out, h=120)


# ---------------------------------------------------------------- PSI
def psi_locks():
    out = [lab(50, 14, "Alice: x", B), lab(170, 14, "Bob: x", G)]
    out.append(boxes(20, 24, ["H(x)ᵃ"], w=60, h=22, size=12, mono=False, hi={0: B})); out.append(boxes(140, 24, ["H(x)ᵇ"], w=60, h=22, size=12, mono=False, hi={0: G}))
    out.append(arrow(84, 35, 136, 64, B)); out.append(arrow(136, 35, 84, 64, G))
    out.append(boxes(20, 66, ["H(x)ᵇᵃ"], w=60, h=22, size=12, mono=False, hi={0: Rd})); out.append(boxes(140, 66, ["H(x)ᵃᵇ"], w=60, h=22, size=12, mono=False, hi={0: Rd}))
    out.append(lab(110, 108, "equal", Rd))
    return pic(*out, h=114)


# ---------------------------------------------------------------- GSW
def gsw_noise():
    vals = [("fresh", 1, B), ("× 1", 8, B), ("× 2", 64, O), ("× 3", 512, Rd)]
    out = []
    for k, (n, v, c) in enumerate(vals):
        y = 8 + k * 24
        wd = math.log2(v + 1) * 18 + 4
        out.append(lab(50, y + 15, n, anchor="end")); out.append(R(56, y, wd, 18, fill=FILL[c], stroke=c, sw=1))
    lim = math.log2(300) * 18 + 60
    out.append(L(lim, 2, lim, 104, color=Rd, w=1.4, dash=True)); out.append(lab(lim - 4, 114, "q/4", Rd, anchor="end"))
    return pic(*out, h=118)


# ---------------------------------------------------------------- NTT
def ntt_roots():
    p, w_ = 17, 9   # 9 has order 8 mod 17 (3^2)
    pw = [pow(w_, k, p) for k in range(8)]
    cx, cy, r = 64, 60, 42; out = []
    for k, v in enumerate(pw):
        t = 2 * math.pi * k / 8 - math.pi / 2
        out.append(node(cx + r * math.cos(t), cy + r * math.sin(t), str(v), r=11, size=12, stroke=B if k % 2 == 0 else "black"))
    sq = [pow(w_ * w_, k, p) for k in range(4)]
    out.append(lab(170, 30, "ω = 9 mod 17", Gy)); out.append(lab(170, 54, "ω² = 13", B)); out.append(lab(170, 78, " ".join(map(str, sq)), B))
    return pic(*out, h=116)


# ---------------------------------------------------------------- DCT
def dct_edges():
    a = [1, 2, 4, 7]
    s = 13; out = []
    def draw(vals, x0, col, title):
        for i, v in enumerate(vals):
            out.append(R(x0 + i * s, 70 - v * 8, s - 2, v * 8, fill=FILL.get(col, "#dddddd") if i < 4 else "white", stroke=col if i < 4 else "#bbbbbb", sw=0.8))
        out.append(lab(x0 + len(vals) * s / 2, 88, title, col))
    draw(a + a, 8, Rd, "repeat: jump")
    draw(a + a[::-1], 116, B, "mirror: smooth")
    out.append(L(8 + 4 * s - 1, 10, 8 + 4 * s - 1, 72, color=Rd, w=1, dash=True))
    return pic(*out, h=94)


# ---------------------------------------------------------------- Haar
def haar_steps():
    a = [9, 7, 3, 5]
    avg1 = [8, 4]; d1 = [1, -1]; avg2 = [6]; d2 = [2]
    w = 30; x0 = 70
    out = [lab(x0 - 6, 21, "signal", anchor="end"), boxes(x0, 6, [str(v) for v in a], w=w),
           lab(x0 - 6, 51, "round 1", anchor="end"), boxes(x0, 36, [str(v) for v in avg1 + d1], w=w, hi={0: B, 1: B, 2: Rd, 3: Rd}),
           lab(x0 - 6, 81, "round 2", anchor="end"), boxes(x0, 66, [str(v) for v in avg2 + d2 + d1], w=w, hi={0: B, 1: Rd, 2: Rd, 3: Rd})]
    out.append(lab(x0, 106, "average", B, anchor="start")); out.append(lab(x0 + 4 * w, 106, "details", Rd, anchor="end"))
    return pic(*out, h=110)


# ---------------------------------------------------------------- vector clocks
def vc_diagram():
    ys = [24, 64, 104]; X = lambda t: 34 + t * 34
    out = []
    for k, y in enumerate(ys):
        out.append(L(24, y, 210, y, color="#cccccc", w=1)); out.append(lab(14, y + 4, "PQR"[k], Gy))
    ev = {"a": (0, 1, "100"), "b": (1, 2, "110"), "c": (0, 3, "200"), "d": (2, 3, "111"), "e": (1, 4, "220")}
    for a, b in (("a", "b"), ("b", "d"), ("c", "e")):
        (pa, ta, _), (pb, tb, _) = ev[a], ev[b]
        out.append(L(X(ta), ys[pa], X(tb), ys[pb], color=B, w=1.4, arrow=True))
    for k, (p_, t, v) in ev.items():
        out.append(C(X(t), ys[p_], 4, fill="black", stroke="black"))
        out.append(lab(X(t), ys[p_] - 8 if p_ < 2 else ys[p_] + 18, v, Rd if k in "cd" else B))
    out.append(lab(206, 88, "c, d: neither", Rd, anchor="end"))
    return pic(*out, h=124)


# ---------------------------------------------------------------- CRDTs
def crdt_merge():
    w = 30; x0 = 70
    out = [lab(x0 - 6, 23, "replica 1", anchor="end"), boxes(x0, 8, ["3", "0", "1"], w=w, hi={0: B}),
           lab(x0 - 6, 53, "replica 2", anchor="end"), boxes(x0, 38, ["2", "4", "1"], w=w, hi={1: G}),
           lab(x0 - 6, 89, "merge", Rd, anchor="end"), boxes(x0, 74, ["3", "4", "1"], w=w, hi={0: Rd, 1: Rd, 2: Rd})]
    for i, nm in enumerate("ABC"):
        out.append(lab(x0 + i * w + w / 2, 112, nm, Gy))
    out.append(lab(x0 + 3 * w + 8, 89, "sum 8", Rd, anchor="start"))
    return pic(*out, h=116)


# ---------------------------------------------------------------- Raft
def raft_log():
    logs = [[1, 1, 2, 3, 3], [1, 1, 2, 3, 3], [1, 1, 2, 3], [1, 1, 2], [1, 1]]
    w = 22; x0 = 60; out = []
    for k, lg in enumerate(logs):
        y = 6 + k * 22
        out.append(lab(x0 - 6, y + 15, "leader" if k == 0 else f"s{k + 1}", B if k == 0 else Gy, anchor="end"))
        out.append(boxes(x0, y, [str(t) for t in lg], w=w, h=20, size=12, fills={i: (LG if i < 4 else "white") for i in range(len(lg))}))
    out.append(L(x0 + 4 * w, 2, x0 + 4 * w, 116, color=G, w=1.6, dash=True));     out.append(lab(212, 40, "3 of 5", G, anchor="end"))
    return pic(*out, h=120)


# ---------------------------------------------------------------- k-means
def km_pp():
    rnd = random.Random(4)
    cl = [(0.2, 0.3), (0.75, 0.25), (0.5, 0.8)]
    pts = [(cx + rnd.gauss(0, 0.06), cy + rnd.gauss(0, 0.06)) for cx, cy in cl for _ in range(10)]
    X = lambda p: (14 + p[0] * 192, 8 + p[1] * 100)
    c0 = pts[3]
    out = []
    for p_ in pts:
        d = math.dist(p_, c0)
        rr = 1.5 + d * 8
        out.append(C(*X(p_), rr, fill=LB, stroke=B, sw=0.6))
    out.append(C(*X(c0), 5, fill=Rd, stroke=Rd)); out.append(lab(X(c0)[0], X(c0)[1] + 18, "first", Rd))
    out.append(lab(206, 112, "size ∝ D²", B, anchor="end"))
    return pic(*out, h=116)


# ---------------------------------------------------------------- PageRank
def pr_graph():
    links = {"A": "BC", "B": "C", "C": "A", "D": "C"}
    n = 4; d = 0.85
    r = {k: 1 / n for k in links}
    for _ in range(60):
        nr = {k: (1 - d) / n for k in links}
        for k, outs in links.items():
            for o in outs:
                nr[o] += d * r[k] / len(outs)
        r = nr
    p = {"A": (40, 26), "B": (180, 26), "C": (110, 96), "D": (196, 96)}
    out = []
    for k, outs in links.items():
        for o in outs:
            out.append(edge(*p[k], *p[o], r=14, color="#999999", arrow=True))
    for k, (x, y) in p.items():
        out.append(node(x, y, f"{r[k]:.2f}", r=14, size=12, stroke=B if r[k] > 0.3 else "black"))
        out.append(lab(x, y - 18 if y < 60 else y + 26, k, Gy))
    return pic(*out, h=128)


# ---------------------------------------------------------------- k-d tree
def kd_search():
    pts = [(0.3, 0.4), (0.7, 0.3), (0.2, 0.8), (0.8, 0.75), (0.55, 0.62), (0.1, 0.2)]
    X = lambda p: (14 + p[0] * 192, 8 + p[1] * 100)
    out = [R(14, 8, 192, 100, fill="none", stroke="#999999", sw=1)]
    out.append(L(X((0.55, 0))[0], 8, X((0.55, 0))[0], 108, color=B, w=1.4))
    out.append(L(14, X((0, 0.4))[1], X((0.55, 0))[0], X((0, 0.4))[1], color=G, w=1.2))
    out.append(L(X((0.55, 0))[0], X((0, 0.62))[1], 206, X((0, 0.62))[1], color=G, w=1.2))
    q = (0.48, 0.58); best = (0.55, 0.62)
    for p_ in pts:
        out.append(C(*X(p_), 3, fill="black", stroke="black"))
    out.append(C(*X(q), 4, fill=Rd, stroke=Rd)); out.append(C(*X(q), math.dist(q, best) * 192, fill="none", stroke=Rd, sw=1, dash=True))
    out.append(lab(X(q)[0] - 8, X(q)[1] + 4, "q", Rd, anchor="end"))
    return pic(*out, h=116)


# ---------------------------------------------------------------- Runge-Kutta
def rk_hour():
    # one hour of y' = y from 1: Euler's 2, the midpoint method's 2.5, and the truth e
    exact = [(t / 20, math.exp(t / 20)) for t in range(21)]
    return plot([exact, [(0, 1), (1, 2)], [(0, 1), (1, 2.5)]], 0, 1.35, y0=0.8, y1=2.9, h=110, colors=(Gy, Rd, B),
                dots=[(0, 1, Gy), (1, 2, Rd), (1, 2.5, B), (1, math.e, Gy)],
                labels=[(1.17, 1.93, "2", Rd), (1.17, 2.36, "2.5", B), (1.19, 2.72, "2.718", Gy)])


def rk_half():
    # the look at half-time: walk half an hour at speed 1 to 1.5, then start again at speed 1.5
    return plot([[(0, 1), (0.5, 1.5)], [(0, 1), (1, 2.5)]], 0, 1.35, y0=0.8, y1=2.8, h=110, colors=(Rd, B), dashed=(0,),
                dots=[(0, 1, Gy), (0.5, 1.5, Rd), (1, 2.5, B)],
                labels=[(0.72, 1.36, "speed 1.5", Rd), (1.17, 2.42, "2.5", B)])


def rk_stiff():
    # Euler for y' = -50 y with step 0.1: each step multiplies by -4
    ys = [1]
    for _ in range(3):
        ys.append(ys[-1] + 0.1 * -50 * ys[-1])
    assert [round(v) for v in ys] == [1, -4, 16, -64]
    return plot([[(k, v) for k, v in enumerate(ys)]], 0, 3.5, y0=-72, y1=30, h=110, colors=(Rd,), hlines=(0,),
                dots=[(k, v, Rd) for k, v in enumerate(ys)],
                labels=[(1.1, -22, Plain("\u22124"), Rd), (2, 24, "16", Rd), (2.55, -64, Plain("\u221264"), Rd)])


# ---------------------------------------------------------------- Nelder-Mead
def nm_flip():
    tri = [(60, 90), (120, 96), (90, 40)]
    worst = tri[2]
    cen = ((tri[0][0] + tri[1][0]) / 2, (tri[0][1] + tri[1][1]) / 2)
    refl = (2 * cen[0] - worst[0], 2 * cen[1] - worst[1])
    out = []
    for r_ in (20, 40, 60, 80):
        out.append(C(150, 120, r_, fill="none", stroke="#e4e4e4", sw=1))
    out.append(P(tri, color=Gy, w=1.4, close=True))
    out.append(P([tri[0], tri[1], refl], color=B, w=1.6, close=True, fill=LB))
    out.append(L(*worst, *refl, color=Rd, w=1.2, dash=True, arrow=True))
    out.append(C(*worst, 4, fill=Rd, stroke=Rd)); out.append(lab(worst[0] - 6, worst[1] - 6, "worst", Rd, anchor="end"))
    out.append(lab(206, 20, "valley ↘", Gy, anchor="end"))
    return pic(*out, h=150)


# ---------------------------------------------------------------- dithering
def dith_fs():
    s_ = 34; x0 = 59; y0 = 14
    cells = {(0, 1): ("0.4", Rd), (0, 2): ("7/16", B), (1, 0): ("3/16", B), (1, 1): ("5/16", B), (1, 2): ("1/16", B)}
    out = []
    for r_ in range(2):
        for c in range(3):
            t, col = cells.get((r_, c), ("", None))
            out.append(R(x0 + c * s_, y0 + r_ * s_, s_, s_, fill=FILL.get(col, "white") if col else "#f4f4f4", stroke=col or "#cccccc", sw=1.2 if col else 0.6))
            if t:
                out.append(T(x0 + c * s_ + s_ / 2, y0 + r_ * s_ + 21, t, size=12, color=col))
    out.append(lab(110, y0 + 2 * s_ + 18, "0.4 → black", Rd))
    return pic(*out, h=y0 + 2 * s_ + 24)


# ---------------------------------------------------------------- seam carving
def seam():
    E = [[3, 1, 4, 1, 5], [9, 2, 6, 5, 3], [5, 8, 1, 7, 9], [3, 2, 3, 8, 4]]
    M = [E[0][:]]
    for i in range(1, 4):
        M.append([E[i][j] + min(M[i - 1][max(0, j - 1):j + 2]) for j in range(5)])
    j = min(range(5), key=lambda c: M[3][c]); path = [j]
    for i in range(3, 0, -1):
        j = min(range(max(0, j - 1), min(5, j + 2)), key=lambda c: M[i - 1][c]); path.append(j)
    path = path[::-1]
    s = 24; x0 = 30; out = []
    for i in range(4):
        out.append(boxes(x0, 8 + i * s, [str(v) for v in E[i]], w=s, h=s, size=12, hi={path[i]: Rd}))
    out.append(lab(x0 + 5 * s + 8, 60, f"total {M[3][path[-1]]}", Rd, anchor="start"))
    return pic(*out, h=8 + 4 * s + 6)


# ---------------------------------------------------------------- flood fill
def ff_grid():
    g = ["#######", "#..#..#", "#..#..#", "#.....#", "###.###"]
    s = 16; x0 = 50; out = []
    order = {}
    from collections import deque
    q = deque([(1, 1)]); seen = {(1, 1)}; k = 0
    while q:
        r_, c = q.popleft(); order[(r_, c)] = k; k += 1
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (r_ + dr, c + dc)
            if 0 <= n[0] < 5 and 0 <= n[1] < 7 and g[n[0]][n[1]] == "." and n not in seen:
                seen.add(n); q.append(n)
    for i, rw in enumerate(g):
        for j, ch in enumerate(rw):
            fill = "#555" if ch == "#" else (LB if (i, j) in order else "white")
            out.append(R(x0 + j * s, 8 + i * s, s, s, fill=fill, stroke="#999999", sw=0.5))
    out.append(C(x0 + 1.5 * s, 8 + 1.5 * s, 4, fill=Rd, stroke=Rd))
    out.append(lab(x0 + 3.5 * s, 8 + 5 * s + 14, f"{len(order)} cells filled", B))
    return pic(*out, h=8 + 5 * s + 18)


# ---------------------------------------------------------------- ANS
def ans_slots():
    sym = "aaab"   # a with 3/4, b with 1/4
    w = 22; x0 = rowx(8, w)
    out = [boxes(x0, 24, [sym[i % 4] for i in range(8)], w=w, hi={i: (B if sym[i % 4] == "a" else Rd) for i in range(8)}, sub=[str(i) for i in range(8)])]
    out.append(lab(110, 14, "slots"))
    out.append(lab(110, 80, "a: ×4/3   b: ×4", Gy))
    return pic(*out, h=86)


# ---------------------------------------------------------------- 3D hull
def h3_visible():
    pts = {"a": (30, 96), "b": (110, 110), "c": (190, 90), "d": (100, 30), "e": (150, 50)}
    out = [P([pts["a"], pts["b"], pts["d"]], color="#999999", w=1, close=True, fill="#eeeeee"), P([pts["b"], pts["c"], pts["e"]], color=Rd, w=1.2, close=True, fill=LR),
           P([pts["b"], pts["e"], pts["d"]], color=Rd, w=1.2, close=True, fill=LR)]
    p = (178, 22)
    for k in ("b", "c", "d"):
        out.append(L(*p, *pts[k], color=B, w=1.4, dash=True))
    out.append(C(*p, 4.5, fill=B, stroke=B)); out.append(lab(p[0] + 8, p[1], "p", B, anchor="start"))
    out.append(lab(130, 124, "visible faces", Rd))
    return pic(*out, h=128)


# ---------------------------------------------------------------- line vs convex polygon
def lcp_chains():
    poly = [(40, 90), (100, 104), (176, 80), (196, 40), (130, 12), (56, 28)]
    out = [P(poly, color="black", w=1.4, close=True)]
    out.append(L(14, 70, 210, 46, color=Rd, w=1.6))
    out.append(C(*poly[1], 4.5, fill=B, stroke=B)); out.append(C(*poly[4], 4.5, fill=G, stroke=G))
    out.append(lab(poly[1][0], poly[1][1] + 14, "lowest", B)); out.append(lab(poly[4][0] + 10, poly[4][1] + 2, "highest", G, anchor="start"))
    return pic(*out, h=120)


# ---------------------------------------------------------------- union of intervals
def ui_sweep():
    ivs = [(1, 4), (3, 6), (8, 10)]
    X = lambda v: 14 + v * 18
    out = []
    for k, (a, b) in enumerate(ivs):
        out.append(L(X(a), 12 + k * 12, X(b), 12 + k * 12, color=B, w=3))
    ev = sorted([(a, 1) for a, _ in ivs] + [(b, -1) for _, b in ivs])
    c = 0; pts = [(X(0), 96)]
    for x, d in ev:
        pts.append((X(x), 96 - c * 16)); c += d; pts.append((X(x), 96 - c * 16))
    pts.append((X(11), 96))
    out.append(P(pts, color=Rd, w=1.6))
    out.append(L(X(0), 96, X(11), 96, color="#999999", w=1))
    out.append(lab(X(3.5), 112, "1-6", B)); out.append(lab(X(9), 112, "8-10", B))
    out.append(lab(206, 64, "count", Rd, anchor="end"))
    return pic(*out, h=116)



# ---------------------------------------------------------------- square roots modulo a prime
def sq_tonelli():
    p, a, rows = 41, 5, [(2, 9, 4), (35, 40, 2), (28, 1, 1)]
    assert all(x * x % p == a * t % p and pow(t, o, p) == 1 for x, t, o in rows) and 28 * 28 % p == a
    out = [lab(30, 16, "x", Gy), lab(100, 16, "error t", Gy), lab(176, 16, "order", Gy)]
    for k, (x, t, o) in enumerate(rows):
        y = 42 + k * 28; col = Rd if t == 1 else B
        out += [lab(30, y, str(x), col, size=14), lab(100, y, str(t), col, size=14), lab(176, y, str(o), col, size=14)]
    return pic(*out, h=124)

# ---------------------------------------------------------------- rotating calipers
def rc_width():
    H = [(0, 7), (3, 3), (8, 2), (11, 7), (7, 9), (1, 9)]
    X = lambda p: (22 + p[0] * 16, 118 - p[1] * 11)
    a, b, top = H[1], H[2], H[4]
    e = (b[0] - a[0], b[1] - a[1]); w = (e[0] * (top[1] - a[1]) - e[1] * (top[0] - a[0])) / math.hypot(*e)
    assert abs(w - 6.67) < 0.01
    out = [P([X(p) for p in H], color="black", w=1.4, close=True)]
    for q in (a, top):
        p0, p1 = (q[0] - 0.4 * e[0], q[1] - 0.4 * e[1]), (q[0] + 0.9 * e[0], q[1] + 0.9 * e[1])
        out.append(L(*X(p0), *X(p1), color=B, w=1.6))
    out.append(C(*X(top), 4.5, fill=Rd, stroke=Rd))
    out.append(lab(X(top)[0], X(top)[1] - 8, "farthest", Rd))
    out.append(lab(16, 112, "width 6.67", B, anchor="start"))
    return pic(*out, h=122)

# ---------------------------------------------------------------- trapezoidal map
def tm_walls():
    X = lambda x: 14 + x * 14; Y = lambda y: 112 - y * 10
    s1, s2 = ((2, 6), (9, 8)), ((4, 2), (12, 5))
    out = [P([(X(0), Y(0)), (X(14), Y(0)), (X(14), Y(10)), (X(0), Y(10))], color="black", w=1, close=True)]
    ya = lambda s, x: s[0][1] + (s[1][1] - s[0][1]) * (x - s[0][0]) / (s[1][0] - s[0][0])
    for x, lo, hi in ((2, 0, 10), (4, 0, ya(s1, 4)), (9, ya(s2, 9), 10), (12, 0, 10)):
        out.append(L(X(x), Y(lo), X(x), Y(hi), color="#999999", w=1))
    for sg in (s1, s2):
        out.append(L(X(sg[0][0]), Y(sg[0][1]), X(sg[1][0]), Y(sg[1][1]), color="black", w=2))
    for nm, x, y in (("A", 1, 5), ("B", 3, 3), ("C", 5.5, 9), ("D", 6.5, 5.6), ("E", 8, 1.5), ("F", 10.5, 7.5), ("G", 13, 5)):
        out.append(lab(X(x), Y(y) + 4, nm, B))
    return pic(*out, h=122)

# ---------------------------------------------------------------- conformal prediction
def cp_scores():
    vals = [0.04, 0.06, 0.07, 0.07, 0.08, 0.1, 0.12, 0.2, 0.25, 0.26, 0.26, 0.28, 0.29, 0.3, 0.33, 0.34, 0.41, 0.42, 1.62]
    assert len(vals) == 19
    return vbars([min(v, 0.6) for v in vals], hi={17: Rd}, h=110, top=0.6, show=False, line=0.42)


# ---------------------------------------------------------------- expression parsing
def ep_postfix():
    toks = "3 4 2 * 1 5 - 2 3 ^ ^ / +".split()
    assert len(toks) == 13
    ops = {i: (Rd if t == "^" else B) for i, t in enumerate(toks) if not t.isdigit()}
    out = [boxes(6, 26, toks, w=16, h=22, hi=ops, size=13), lab(110, 16, "postfix", Gy)]
    return pic(*out, h=56)


# ---------------------------------------------------------------- Bron-Kerbosch
def bk_moonmoser():
    out = []
    for g in range(3):
        for i in range(3):
            x, y = 40 + g * 70, 24 + i * 30
            out.append(node(x, y, "abc"[g] + str(i + 1), stroke=B if i == 0 else "black", r=13, size=12))
    return pic(*out, h=96)


# ---------------------------------------------------------------- directed MST
def dm_cycle():
    pos = {"r": (30, 60), "a": (100, 20), "b": (100, 100), "c": (180, 100), "d": (180, 20)}
    out = [arrow(42, 53, 88, 27, B), arrow(180, 88, 180, 33, B), arrow(168, 94, 113, 94, Rd), arrow(113, 106, 168, 106, Rd)]
    out += [lab(60, 32, "4", B), lab(192, 62, "5", B), lab(140, 88, "1", Rd), lab(140, 122, "2", Rd)]
    out += [node(x, y, v, r=12) for v, (x, y) in pos.items()]
    return pic(*out, h=128)


# ---------------------------------------------------------------- bootstrap
def bs_resample():
    rows = [["3", "7", "1", "4", "9"], ["7", "7", "4", "1", "4"], ["9", "3", "3", "1", "4"]]
    out = [boxes(40, 10, rows[0], w=24, h=22, size=13)]
    for k, r in enumerate(rows[1:]):
        out.append(boxes(40, 50 + 34 * k, r, w=24, h=22, size=13, hi={i: B for i in range(5) if r.count(r[i]) > 1}))
    out += [lab(190, 25, "4.8", Gy), lab(190, 65, "4.6", B), lab(190, 99, "4.0", B)]
    return pic(*out, h=118)


# ---------------------------------------------------------------- counting intervals
def ci_order():
    xs = [3, 9, 14, 18, 22, 25, 27, 31, 33, 36, 38, 41, 45, 47, 52, 58, 63, 70, 84, 97]
    assert len(xs) == 20 and xs == sorted(xs)
    out = [L(10, 40, 210, 40, color="#999999", w=1)]
    for i, v in enumerate(xs):
        x = 10 + v * 2; col = Rd if i in (5, 14) else ("black" if 5 < i < 14 else "#999999")
        out.append(C(x, 40, 4 if i in (5, 14) else 3, fill=col, stroke=col))
    out += [lab(10 + 25 * 2, 24, "6th", Rd), lab(10 + 52 * 2, 24, "15th", Rd), brace(60, 114, 54, "95.9%", Rd)]
    return pic(*out, h=86)


# ---------------------------------------------------------------- edge colouring
def ec_fan():
    u, fan = (30, 60), [(120, 100), (150, 60), (120, 20)]
    out = [L(*u, *fan[0], color="black", w=1.2, dash=True), L(*u, *fan[1], color=Rd, w=2.2), L(*u, *fan[2], color=B, w=2.2)]
    out += [node(*u, "u", r=12), node(*fan[0], "v", r=12), node(*fan[1], "f1", r=12, size=12), node(*fan[2], "f2", r=12, size=12)]
    out += [lab(185, 104, "red free", Rd), lab(190, 64, "blue free", B)]
    return pic(*out, h=120)


# ---------------------------------------------------------------- XOR basis
def xb_basis():
    rows = [("9", "1001"), ("5", "0101"), ("3", "0011")]
    out = []
    for k, (v, bits) in enumerate(rows):
        y = 12 + k * 30
        out.append(lab(28, y + 15, v, "black"))
        out.append(boxes(48, y, list(bits), w=22, h=22, hi={k: B}))
    out.append(lab(170, 60, "rank 3", B))
    return pic(*out, h=104)


# ---------------------------------------------------------------- flows with lower bounds
def fl_reduce():
    out = [node(20, 70, "u", r=12), node(95, 70, "v", r=12), arrow(33, 70, 82, 70, "black"), lab(57, 60, "[2, 5]", "black")]
    out += [node(140, 90, "u", r=12), node(200, 90, "v", r=12), arrow(153, 90, 187, 90, "black"), lab(170, 82, "3", "black")]
    out += [node(200, 30, "S", stroke=Rd, r=12), node(140, 30, "T", stroke=Rd, r=12), arrow(200, 43, 200, 77, Rd), arrow(140, 77, 140, 43, Rd)]
    out += [lab(210, 64, "2", Rd), lab(130, 64, "2", Rd)]
    return pic(*out, h=110)


# ---------------------------------------------------------------- offline dynamic connectivity
def od_spans():
    X = lambda t: 16 + t * 27
    out = [L(X(t), 8, X(t), 100, color="#999999", w=0.8, dash=True) for t in range(8)]
    for k, (name, ps) in enumerate((("1-2", [(0, 3)]), ("2-3", [(1, 3), (3, 7)]), ("1-3", [(5, 7)]))):
        y = 14 + k * 28
        for a, b in ps: out.append(R(X(a) + 2, y, X(b) - X(a) - 4, 18, fill=LB, stroke=B))
        out.append(lab(X(ps[0][0]) + 14, y + 13, name, B))
    out += [lab(X(2) + 13, 116, "yes", Rd), lab(X(4) + 13, 116, "no", Rd), lab(X(6) + 13, 116, "yes", Rd)]
    return pic(*out, h=124)


# ---------------------------------------------------------------- Pell
def pe_sqrt7():
    terms = ["2", "1", "1", "1", "4"]
    vals = ["−3", "2", "−3", "1", "−3"]
    out = [boxes(20, 12, terms, w=36, h=24, size=14), boxes(20, 60, vals, w=36, h=24, size=14, hi={3: B})]
    out += [lab(110, 50, "p² − 7q²", Gy)]
    return pic(*out, h=98)


# ---------------------------------------------------------------- virtual tree
def vt_compress():
    pos = {0: (110, 16), 1: (60, 50), 2: (160, 50), 4: (30, 90), 7: (90, 90), 9: (140, 90), 12: (190, 90)}
    keys = {4, 7, 9, 12}
    out = []
    for v, p in ((1, 0), (2, 0), (4, 1), (7, 1), (9, 2), (12, 2)): out.append(L(*pos[p], *pos[v], color="black", w=1.4))
    out += [lab(68, 76, "3", Gy), lab(176, 76, "3", Gy)]
    out += [node(x, y, str(v), stroke=B if v in keys else Rd, r=12, size=12) for v, (x, y) in pos.items()]
    return pic(*out, h=110)


# ---------------------------------------------------------------- confidence sequences
def cs_wealth():
    import math
    s = [11]
    def rnd():
        s[0] = (s[0] * 1103515245 + 12345) % 2147483648; return s[0] / 2147483648
    xs = [1.0 if rnd() < 0.5 else 0.0 for _ in range(60)]
    def path(m):
        w, out = 1.0, [1.0]
        for x in xs: w *= 1 + 0.4 * (x - m) if m < 0.5 else 1 - 0.4 * (x - m); out.append(w)
        return out
    right, wrong = path(0.5), path(0.3)
    Y = lambda v: 100 - math.log10(max(v, 0.05)) * 40
    out = [L(10, Y(20), 210, Y(20), color=Rd, w=1, dash=True), lab(190, Y(20) - 4, "1/α", Rd)]
    out.append(P([(10 + i * 200 / 60, Y(v)) for i, v in enumerate(right)], color=B, w=1.5))
    out.append(P([(10 + i * 200 / 60, Y(min(v, 30))) for i, v in enumerate(wrong)], color="black", w=1.5))
    return pic(*out, h=156)


CUES = {
"zero-knowledge": [
    ("intuition", zk_moves(), "Schnorr's three moves: commit $t = g^r$, receive the challenge $c$, answer $s = r + cx$; the check $g^s = t \\cdot y^c$ needs $x$, but $s$ alone looks random."),
],
"garbled-circuits": [
    ("intuition", gc_gate(), "A garbled AND gate: four rows in shuffled order, each locked by two wire keys; holding $A_1$ and $B_0$ opens exactly one row and yields $C_0$."),
],
"private-set-intersection": [
    ("intuition", psi_locks(), "Each side raises the hash to its own secret power and the other adds theirs: $H(x)^{ab} = H(x)^{ba}$, so common items match."),
],
"gsw-homomorphic": [
    ("intuition", gsw_noise(), "The noise after each multiplication, on a log scale: it grows by a factor each time, and past $q/4$ (dashed) the bit can no longer be read."),
],
"number-theoretic-transform": [
    ("intuition", ntt_roots(), "Modulo $17$, $\\omega = 9$ has order $8$: its powers are $1, 9, 13, 15, 16, 8, 4, 2$, and its square $13$ has order $4$ (blue)."),
],
"discrete-cosine-transform": [
    ("intuition", dct_edges(), "The block $1, 2, 4, 7$ repeated jumps from $7$ back to $1$; mirrored, it continues smoothly, so fewer frequencies are needed."),
],
"haar-wavelet": [
    ("intuition", haar_steps(), "$9, 7, 3, 5$: averages $8, 4$ and half-differences $1, -1$; then $6$ and $2$. Flat stretches give zero details."),
],
"vector-clocks": [
    ("intuition", vc_diagram(), "Stamps $(P, Q, R)$: $a \\to b \\to d$ along messages, so $100 \\le 111$; $c = 200$ and $d = 111$ are each larger somewhere: concurrent."),
],
"crdts": [
    ("intuition", crdt_merge(), "A grow-only counter, one entry per replica: merging takes the larger of each entry, $(3, 4, 1)$, whatever the order; the value is $8$."),
],
"raft": [
    ("intuition", raft_log(), "Terms in each server's log: entry $4$ is on the leader and two others, $3$ of $5$, a majority, so it is committed (green)."),
],
"k-means": [
    ("intuition", km_pp(), "$k$-means++: after the first centre (red), each point is picked next with chance $\\propto D^2$ (circle size), so another cluster is likely."),
],
"pagerank": [
    ("intuition", pr_graph(), "Four pages with damping $0.85$: $C$, linked from three pages, ranks highest, and $A$, linked only by $C$, inherits much of it."),
],
"kd-tree": [
    ("intuition", kd_search(), "Splits alternate vertical (blue) and horizontal (green); from $q$'s cell, the best so far (dashed circle) crosses the vertical wall, so the other side is checked too."),
],
"runge-kutta": [
    ("intuition", rk_hour(), "One hour from $1$ gram. The first speed leads to $2$, the speed at half-time to $2.5$. The truth is the grey curve."),
    ("one-hour-in-one-step", rk_half(), "Walk half an hour (dashed) and read the speed there, $1.5$. Then go back and use it for the whole hour.", "A speed from the middle of the hour"),
    ("when-it-goes-wrong", rk_stiff(), "Each step should bring the number closer to $0$. Instead it jumps to the other side, four times as far away.", "Something dies out quickly"),
],
"nelder-mead": [
    ("intuition", nm_flip(), "The worst corner flips through the midpoint of the other two, down into the valley (blue)."),
],
"dithering": [
    ("intuition", dith_fs(), "Floyd-Steinberg: a $0.4$ grey becomes black, and its error $0.4$ is shared with the neighbours ahead, $\\frac7{16}, \\frac3{16}, \\frac5{16}, \\frac1{16}$."),
],
"seam-carving": [
    ("intuition", seam(), "Pixel energies; the cheapest top-to-bottom path with each step to a neighbour below (red) is the seam to remove."),
],
"flood-fill": [
    ("intuition", ff_grid(), "From the red pixel, the fill spreads through every touching empty pixel and stops at the walls."),
],
"asymmetric-numeral-systems": [
    ("intuition", ans_slots(), "$a$ has $\\frac34$ of the slots and $b$ $\\frac14$: coding $a$ multiplies the state by about $\\frac43$, coding $b$ by $4$."),
],
"convex-hull-3d": [
    ("intuition", h3_visible(), "The new point $p$ sees two faces (red); they are cut away and the rim $b, c, e, d$ is joined to $p$ by new faces."),
],
"line-convex-polygon": [
    ("intuition", lcp_chains(), "The extreme vertices on either side of the line (blue and green), found by binary search, split the outline into two chains, each crossed once."),
],
"union-of-intervals": [
    ("intuition", ui_sweep(), "$[1, 4]$, $[3, 6]$, $[8, 10]$: the counter (red) goes up at starts and down at ends; where it is above zero lies the union, $[1, 6]$ and $[8, 10]$."),
],
"square-roots-mod-p": [
    ("intuition", sq_tonelli(), "$\\sqrt 5$ modulo $41$: the guess $2$ has $2^2 = 5 \\cdot 9$, an error $9$ of order $4$; two corrections reach $28$, with $28^2 \\equiv 5$."),
],
"rotating-calipers": [
    ("intuition", rc_width(), "The narrowest strip lies flush with the edge from $(3, 3)$ to $(8, 2)$; the corner $(7, 9)$ farthest from it sets the width, $34/\\sqrt{26} \\approx 6.67$."),
],
"trapezoidal-map": [
    ("intuition", tm_walls(), "Walls up and down from the four endpoints cut the box around $s_1$ and $s_2$ into $3 \\cdot 2 + 1 = 7$ trapezoids, $A$ to $G$."),
],
'conformal-prediction': [
    ("intuition", cp_scores(), "The $19$ calibration scores sorted (the largest, $1.62$, cut off): with $\\alpha = 0.1$ the band's half-width is the $\\lceil 20 \\cdot 0.9 \\rceil = 18$th, $q = 0.42$ (red)."),
],
'expression-parsing': [
    ("intuition", ep_postfix(), '3 + 4 * 2 / (1 - 5) ^ 2 ^ 3 in postfix: each operator follows its operands, and the two powers (red) come out last-first, since ^ groups from the right.'),
],
'bron-kerbosch': [
    ("intuition", bk_moonmoser(), 'The Moon-Moser graph for $n = 9$: three groups, each vertex joined to all vertices outside its group; a maximal clique takes one vertex from each group, $3^3 = 27$ of them (one in blue).'),
],
'directed-mst': [
    ("intuition", dm_cycle(), "Each vertex's cheapest incoming edge: $b$ and $c$ choose each other (red), a cycle the root $r$ never enters, so it is contracted and re-priced."),
],
'bootstrap': [
    ("intuition", bs_resample(), 'A sample $3, 7, 1, 4, 9$ (mean $4.8$) and two resamples with replacement, repeats in blue; their means $4.6$ and $4.0$ start the bootstrap distribution.'),
],
'counting-intervals': [
    ("intuition", ci_order(), 'Twenty sorted values from any distribution: the 6th and 15th (red) bracket the true median with probability $1 - 2\\,P(K \\le 5) = 95.9\\%$, $K$ binomial.'),
],
'edge-colouring': [
    ("intuition", ec_fan(), 'A fan of $u$: the uncoloured edge $uv$ (dashed), then $f_1$, whose red edge is free at $v$, and $f_2$, whose blue edge is free at $f_1$.'),
],
'xor-basis': [
    ("intuition", xb_basis(), 'The basis of $5, 9, 12, 6$: one number per leading bit (blue); $12 = 9 \\oplus 5$ adds nothing, so there are $2^3 = 8$ distinct XORs.'),
],
'flows-with-lower-bounds': [
    ("intuition", fl_reduce(), 'An edge that must carry $2$ to $5$ units: send $2$ first, leave capacity $3$, and let the new source $S$ and sink $T$ settle the $2$ (red).'),
],
'offline-dynamic-connectivity': [
    ("intuition", od_spans(), 'When each edge is present over seven steps, cut into segment-tree nodes; the three queries of $1$ and $3$ answer yes, no, yes (red).'),
],
'pell-equation': [
    ("intuition", pe_sqrt7(), '$\\sqrt 7 = [2; 1, 1, 1, 4, \\dots]$ and $p^2 - 7q^2$ for its convergents: at the end of the period, $8/3$ gives $1$ (blue), so $8^2 - 7 \\cdot 3^2 = 1$.'),
],
'virtual-tree': [
    ("intuition", vt_compress(), 'The virtual tree of $4, 7, 9, 12$: the keys (blue), their pairwise ancestors $0, 1, 2$ (red), and paths of length $3$ shrunk to one edge.'),
],
'confidence-sequences': [
    ("intuition", cs_wealth(), 'Wealth of a gambler betting against the true mean $0.5$ (blue) stays low; against the wrong $0.3$ (black) it soon passes $1/\\alpha = 20$ (red) and $0.3$ leaves the sequence.'),
],
}

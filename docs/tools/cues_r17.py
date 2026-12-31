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
    # two passwords open one box, and in it lies the next password
    out = [boxes(14, 14, [Plain("fox0")], w=52, h=22, size=12, mono=False, hi={0: B}), boxes(14, 48, [Plain("ink0")], w=52, h=22, size=12, mono=False, hi={0: B})]
    out += [arrow(68, 25, 96, 38, Gy), arrow(68, 59, 96, 46, Gy)]
    out += [R(98, 27, 44, 30, fill=LB, stroke=B, sw=1.4), lab(120, 47, "box", B), arrow(144, 42, 162, 42, Gy)]
    out.append(boxes(164, 31, [Plain("sand")], w=48, h=22, size=12, mono=False, hi={0: Rd}))
    return pic(*out, h=80)


# ---------------------------------------------------------------- PSI
def psi_locks():
    out = [lab(50, 14, "Alice: x", B), lab(170, 14, "Bob: x", G)]
    out.append(boxes(20, 24, ["H(x)ᵃ"], w=60, h=22, size=12, mono=False, hi={0: B})); out.append(boxes(140, 24, ["H(x)ᵇ"], w=60, h=22, size=12, mono=False, hi={0: G}))
    out.append(arrow(84, 35, 136, 64, B)); out.append(arrow(136, 35, 84, 64, G))
    out.append(boxes(20, 66, ["H(x)ᵇᵃ"], w=60, h=22, size=12, mono=False, hi={0: Rd})); out.append(boxes(140, 66, ["H(x)ᵃᵇ"], w=60, h=22, size=12, mono=False, hi={0: Rd}))
    out.append(lab(110, 108, "equal", Rd))
    return pic(*out, h=114)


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


# ---------------------------------------------------------------- Lamport Clocks and Vector Clocks
def vc_two():
    # Bob's answer against Ann's question, and against Cem's bike
    out = []
    for r, (word, a, b) in enumerate((("Ann", (1, 0, 0), (1, 2, 0)), ("Cem", (0, 0, 1), (1, 2, 0)))):
        y = 26 + r * 58
        out += [lab(34, y + 15, word, anchor="end"), lab(34, y + 39, "Bob", anchor="end")]
        out += [boxes(42, y, [str(v) for v in a], w=30, h=20, hi={i: Rd for i in range(3) if a[i] > b[i]}), boxes(42, y + 24, [str(v) for v in b], w=30, h=20, hi={i: B for i in range(3) if b[i] > a[i]})]
        out.append(lab(142, y + 27, "he knew it" if all(x <= z for x, z in zip(a, b)) else "neither", B if r == 0 else Rd, anchor="start"))
    return pic(*out, h=132)


# ---------------------------------------------------------------- Discrete Cosine Transform
def dct_four():
    # 10 20 30 40, rounded to two shapes, and back
    c = lambda k, j: math.cos(math.pi * k * (2 * j + 1) / 8) * math.sqrt((1 if k == 0 else 2) / 4)
    x = [10, 20, 30, 40]; X = [sum(x[j] * c(k, j) for j in range(4)) for k in range(4)]; q = [10 * round(v / 10) for v in X]; back = [sum(q[k] * c(k, j) for k in range(4)) for j in range(4)]
    assert q == [50, -20, 0, 0] and [round(v) for v in back] == [12, 20, 30, 38]
    out = []
    for vals, x0, col, word in ((x, 14, B, "before"), (back, 122, Rd, "after")):
        for j, v in enumerate(vals): out += [R(x0 + j * 22, 78 - v * 1.4, 19, v * 1.4, fill=FILL[col], stroke=col, sw=1.2), lab(x0 + j * 22 + 9.5, 74 - v * 1.4, str(round(v)), col)]
        out.append(lab(x0 + 43, 96, word, col))
    return pic(*out, h=102)


# ---------------------------------------------------------------- Asymmetric Numeral Systems
def ans_walk():
    # aaba from 3: 4, 5, 23, 30 on a line
    X = lambda v: 14 + v * 6.2; out = [L(X(0), 62, X(32), 62, color=Gy, w=1.2)]
    pts = [3, 4, 5, 23, 30]
    for a, b in zip(pts, pts[1:]):
        col = Rd if b == 23 else B
        out.append(arc(X(a), X(b), 58, h=34 if b == 23 else 18 if b == 30 else 9, color=col, arrow=b > 5))
    for v in (3, 5, 23, 30): out += [L(X(v), 58, X(v), 66, color="black", w=1.2), lab(X(v), 82, str(v), "black", size=13)]
    out += [lab(X(14), 24, "b", Rd, size=14), lab(X(26.5), 34, "a", B, size=14), lab(X(4), 42, "a a", B, size=13)]
    return pic(*out, h=88)


# ---------------------------------------------------------------- Bootstrap: Confidence Intervals by Resampling
def bst_hat():
    # five slips, one round of drawing: 1,800 and 3,100 once, 2,200 twice, 7,000 once
    out = [lab(6, 24, "hat", "black", anchor="start"), lab(6, 78, "draw", "black", anchor="start")]
    v = ["1.8", "2.2", "2.5", "3.1", "7.0"]; X = lambda k: 56 + k * 36
    for k, t in enumerate(v): out += [R(X(k) - 15, 8, 30, 24, fill="#eeeeee" if t == "2.5" else "white", stroke=Gy if t == "2.5" else "black", rx=2), lab(X(k), 25, t, Gy if t == "2.5" else "black", size=13)]
    for k, s in enumerate((0, 1, 1, 3, 4)): out += [L(X(s), 33, X(k), 60, color=B if s == 1 else "#999999", w=1.6 if s == 1 else 1.1), R(X(k) - 15, 62, 30, 24, fill=LB if s == 1 else "white", stroke=B if s == 1 else "black", rx=2), lab(X(k), 79, v[s], B if s == 1 else "black", size=13)]
    return pic(*out, lab(X(2), 102, "middle", B), h=108)


# ---------------------------------------------------------------- Maximal Cliques by Bron-Kerbosch
def bk_pivot():
    # Bob knows A, C, D, G; only B, E, F are left to begin with
    at = {"A": (60, 18), "C": (30, 60), "D": (60, 102), "G": (110, 18), "B": (104, 60), "E": (176, 36), "F": (176, 84)}; out = []
    for k in "ACDG": out.append(edge(*at["B"], *at[k], r=12, color="#999999"))
    for k, (x, y) in at.items(): out.append(node(x, y, k, r=12, stroke=Rd if k == "B" else B if k in "EF" else Gy, fill="white" if k in "ACDG" else None))
    return pic(*out, lab(36, 126, "skip", Gy), lab(176, 118, "begin here", B), h=132)


# ---------------------------------------------------------------- Confidence Sequences: Intervals You Can Watch
def cs_money():
    # the money of the post's gambler over 11 tosses, on a scale where each step up is a factor
    v = [1.0]
    for f in "HHHTHHHHHHH": v.append(v[-1] * (1.5 if f == "H" else 0.5))
    X = lambda k: 22 + k * 16.5; Y = lambda w: 100 - math.log(w) * 25
    out = [L(X(0), Y(20), X(11) + 8, Y(20), color=Rd, w=1.2, dash=True), lab(X(0), Y(20) - 6, "20", Rd, anchor="start", size=13), L(X(0), 100, X(11) + 8, 100, color="#999999", w=1), P([(X(k), Y(w)) for k, w in enumerate(v)], color=B, w=2)]
    for k, w in enumerate(v): out.append(C(X(k), Y(w), 3.2, fill=Rd if w > 20 else B, stroke=Rd if w > 20 else B))
    return pic(*out, lab(X(4) + 4, Y(v[4]) + 18, "tails", Gy), lab(X(11), 116, "11 tosses", Gy, anchor="end"), h=122)


# ---------------------------------------------------------------- Conformal Prediction: Intervals for Any Model
def cp_line():
    # nine errors in order and the ten places where the next one can stand
    v = ["0", ".5", "1", "1.5", "2", "2.5", "3", "4", "7"]; w = 21; x0 = 16
    out = [boxes(x0, 34, v, w=w, h=24, size=12, hi={7: Rd})]
    for k in range(10):
        x = x0 + k * w; out.append(arrow(x, 12, x, 31, B if k < 8 else "#999999", w=1.6 if k < 8 else 1.2))
    out += [brace(x0, x0 + 7 * w, 70, Plain("8 of 10 places"), B)]
    return pic(*out, h=104)


# ---------------------------------------------------------------- Confidence Intervals by Counting: Medians, Rare Events, Proportions
def ci_five():
    # five people as coins: only two of 32 outcomes are bad
    out = []
    for r, (row_, col, word) in enumerate((("HHHHH", Rd, "all above"), ("TTTTT", Rd, "all below"), ("HTHHT", B, "fine"))):
        y = 18 + r * 32
        for k, c in enumerate(row_): out.append(node(16 + k * 26, y, c, r=11, stroke=col))
        out.append(lab(142, y + 5, word, col, anchor="start"))
    return pic(*out, h=98)


# ---------------------------------------------------------------- Minimum Spanning Arborescence by Chu-Liu/Edmonds
def dm_ring():
    # B and C feed each other; three ways to break in, by what they cost more
    b, c = (110, 26), (110, 96)
    out = [arc(100, 100, 60, h=1, color="none")] if False else []
    out += [arrow(104, 40, 104, 82, Rd, w=2), arrow(116, 82, 116, 40, Rd, w=2), lab(96, 66, "2", Rd, size=13), lab(125, 66, "1", Rd, size=13)]
    for y1, y2, t, col in ((10, 22, Plain("9 − 1 = 8"), Gy), (46, 32, Plain("6 − 1 = 5"), B), (96, 96, Plain("8 − 2 = 6"), Gy)):
        out += [arrow(68, y1, 95, y2, col, w=2 if col == B else 1.3), lab(64, y1 + 5, t, col, anchor="end")]
    return pic(*out, node(*b, "B", r=13, stroke=Rd), node(*c, "C", r=13, stroke=Rd), lab(140, 66, "the ring", Rd, anchor="start"), h=114)


# ---------------------------------------------------------------- Dithering
def dith_row():
    # five pixels of 40%: black white black white black, and the debts between them
    out = []; w = 38; x0 = 15
    for k, (p, d) in enumerate((("0", "40"), ("1", "−20"), ("0", "20"), ("1", "−40"), ("0", "0"))):
        x = x0 + k * w; out += [R(x, 14, w, 34, fill="black" if p == "0" else "white", stroke="black", sw=1.2)]
        if k < 4: out += [arc(x + w / 2, x + 1.5 * w, 52, h=12, color=Rd, up=False, arrow=True), lab(x + w, 82, Plain(d), Rd, size=13)]
    return pic(*out, lab(110, 102, Plain("2 of 5 = 40%"), "black"), h=108)


# ---------------------------------------------------------------- Expression Parsing: Shunting-Yard and Pratt
def ep_pile():
    # after reading 3 + 4 *: the output and the pile with + below *
    out = [lab(8, 26, "output", "black", anchor="start"), boxes(70, 10, ["3", "4"], w=26, h=24, size=14)]
    for k, (t, col) in enumerate((("*", Rd), ("+", B))): out += [R(74, 58 + k * 26, 44, 24, fill=FILL[col], stroke=col, sw=1.5), T(96, 75 + k * 26, t, size=16, color=col, mono=True)]
    return pic(*out, lab(8, 88, "waiting", "black", anchor="start"), lab(130, 76, "goes first", Rd, anchor="start"), lab(130, 101, "goes last", B, anchor="start"), h=116)


# ---------------------------------------------------------------- Flows with Lower Bounds: Circulations and Demands
def fl_lines():
    # three shifts with two lines each that must be filled, and the seventh nurse
    out = []
    for k, (n, a, col) in enumerate((("early", "11", B), ("late", "112", B), ("night", "22", B))):
        y = 12 + k * 32; out.append(lab(8, y + 16, n, "black", anchor="start"))
        for j in range(2): out += [R(58 + j * 34, y, 30, 22, fill=LB, stroke=B, sw=1.6), lab(73 + j * 34, y + 16, "T" + a[j], B)]
        if len(a) > 2: out += [R(126, y, 30, 22, fill=LG, stroke=G, sw=1.6), lab(141, y + 16, "T" + a[2], G)]
    return pic(*out, lab(166, 60, "is left", G, anchor="start"), h=106)


# ---------------------------------------------------------------- Multiplying Encrypted Bits: the GSW Scheme
def gsw_wipe():
    # the secret (1, 3) through locked bits: 1 then 1 survives, 1 then 0 is wiped out
    out = []
    for r, (m2, res, col) in enumerate((("1", "1, 3", B), ("0", "0, 0", Rd))):
        y = 14 + r * 46
        out += [boxes(6, y, ["1, 3"], w=42, h=26, size=13, hi={0: B}), arrow(50, y + 13, 66, y + 13, Gy), R(68, y, 28, 26, fill="#eeeeee", stroke="black", sw=1.4, rx=4), lab(82, y + 18, "1", "black", size=14), arrow(98, y + 13, 114, y + 13, Gy),
                R(116, y, 28, 26, fill="#eeeeee", stroke="black", sw=1.4, rx=4), lab(130, y + 18, m2, "black", size=14), arrow(146, y + 13, 162, y + 13, Gy), boxes(164, y, [res], w=48, h=26, size=13, hi={0: col})]
    return pic(*out, h=92)


# ---------------------------------------------------------------- Haar Wavelet Transform
def haar_pair():
    # 10 and 4 as 7, give or take 3; 6 and 6 as 6, give or take 0
    out = []; Y = lambda v: 96 - v * 7.4
    for x0, (a, b), txt in ((14, (10, 4), "7 and 3"), (122, (6, 6), "6 and 0")):
        m = (a + b) / 2
        for k, v in enumerate((a, b)): out += [R(x0 + k * 40, Y(v), 32, 96 - Y(v), fill=LB, stroke=B, sw=1.4), lab(x0 + 16 + k * 40, Y(v) - 5, str(v), "black", size=14)]
        out += [L(x0 - 6, Y(m), x0 + 78, Y(m), color=Rd, w=1.6, dash=True), lab(x0 + 36, 116, Plain(txt), Rd, size=15)]
    return pic(*out, h=122)


# ---------------------------------------------------------------- k-means and k-means++
def km_road():
    # houses at 1, 2, 9, 10 and the stations in three rounds
    X = lambda v: 8 + v * 20; out = []
    for k, st in enumerate(((1, 2), (1, 7), (1.5, 9.5))):
        y = 26 + k * 34; out.append(L(X(0.4), y, X(10.4), y, color="#bbbbbb", w=1.2))
        for h in (1, 2, 9, 10): near = min(st, key=lambda s: abs(s - h)); out.append(R(X(h) - 5, y - 5, 10, 10, fill=LB if near == st[0] else LG, stroke=B if near == st[0] else G, sw=1.4))
        for s, col in zip(st, (B, G)): out.append(P([(X(s) - 6, y - 19), (X(s) + 6, y - 19), (X(s), y - 9)], color=col, fill=col, close=True))
    for h in (1, 2, 9, 10): out.append(lab(X(h), 116, str(h), "black", size=13))
    return pic(*out, h=122)


# ---------------------------------------------------------------- k-d Trees
def kd_river():
    # you, a cafe at 200 m, the river at 300 m
    you = (76, 62); r = 44
    out = [R(142, 4, 16, 116, fill=LB, stroke=B, sw=1), lab(150, 134, "river", B), C(*you, r, fill="none", stroke=Rd, sw=1.4, dash=True), C(*you, 4, fill=Rd, stroke=Rd), lab(you[0] - 8, you[1] + 4, "you", Rd, anchor="end")]
    out += [C(you[0] + r * 0.6, you[1] - r * 0.8, 4.5, fill="black"), lab(you[0] + r * 0.6 + 8, you[1] - r * 0.8 - 2, "200", "black", anchor="start"), L(you[0] + 6, you[1], 140, you[1], color=Gy, w=1.2, dash=True), lab(112, you[1] + 15, "300", Gy)]
    for x, y in ((182, 24), (196, 62), (176, 98), (206, 104), (28, 18), (22, 112)): out.append(C(x, y, 3.2, fill="#999999", stroke="#999999"))
    return pic(*out, h=140)


# ---------------------------------------------------------------- Line Through a Convex Polygon in O(log n)
def lcp_hill():
    # the heights of the eight corners around the table, and the line at 16
    v = [-6, 2, 22, 34, 38, 30, 10, -2, -6]; n = [1, 2, 3, 4, 5, 6, 7, 0, 1]
    X = lambda k: 18 + k * 23; Y = lambda h: 84 - h * 1.7
    out = [L(8, Y(16), 212, Y(16), color=Rd, w=1.4, dash=True), P([(X(k), Y(h)) for k, h in enumerate(v)], color=B, w=2)]
    for k, h in enumerate(v): out += [C(X(k), Y(h), 3.6, fill=G if h in (38, -6) else B, stroke=G if h in (38, -6) else B), lab(X(k), 118, str(n[k]), Gy, size=13)]
    return pic(*out, lab(26, Y(16) - 6, "line", Rd), h=124)


CUES = {
"line-convex-polygon": [
    ("intuition", lcp_hill(), "Once round the table, beginning at corner $1$. The height goes up once and down once."),
],
"kd-tree": [
    ("intuition", kd_river(), "Everything beyond the river is further than $300$ metres, and you have a café at $200$."),
],
"k-means": [
    ("intuition", km_road(), "Four houses along a road, and two stations (the triangles) in three rounds."),
],
"haar-wavelet": [
    ("intuition", haar_pair(), "The red line is the average. On the right there is nothing to give or take."),
],
"gsw-homomorphic": [
    ("intuition", gsw_wipe(), "The secret goes through two locked bits. It survives only if both are $1$."),
],
"flows-with-lower-bounds": [
    ("intuition", fl_lines(), "The blue places must be filled first. One nurse of team $2$ is left, and the late shift has room."),
],
"expression-parsing": [
    ("intuition", ep_pile(), "After 3 + 4 *, both signs wait. The times came last and goes first."),
],
"directed-mst": [
    ("intuition", dm_ring(), "Three ways into the ring. Each saves the red pipe that it replaces, so the one for $5$ is the best."),
],
"counting-intervals": [
    ("intuition", ci_five(), "Heads means that a person sleeps more than the middle. Only two of $32$ results put the middle outside."),
],
"conformal-prediction": [
    ("intuition", cp_line(), "The next error can stand in any of ten places. In eight of them it is at most $4$."),
],
"confidence-sequences": [
    ("intuition", cs_money(), "Heads makes your euro $1.5$ times as large, tails halves it. After $11$ tosses you have more than $20$, and you no longer believe that the coin is fair."),
],
"bron-kerbosch": [
    ("intuition", bk_pivot(), "Bob knows four of the others. A group of only those four could always take him in, so begin with Bob, Eve and Finn."),
],
"bootstrap": [
    ("intuition", bst_hat(), "One round, in thousands of euros. $2.2$ came twice, $2.5$ never. The middle is now $2.2$."),
],
"asymmetric-numeral-systems": [
    ("intuition", ans_walk(), "The message $aaba$ walks from $3$ to $30$. Each $a$ is a small step, and the $b$ is a jump."),
],
"discrete-cosine-transform": [
    ("intuition", dct_four(), "The four pixels, and what comes back from only two numbers."),
],
"vector-clocks": [
    ("intuition", vc_two(), "Bob's answer beside the messages of the two others. Whoever is ahead is coloured."),
],
"zero-knowledge": [
    ("intuition", zk_moves(), "Schnorr's three moves: commit $t = g^r$, receive the challenge $c$, answer $s = r + cx$; the check $g^s = t \\cdot y^c$ needs $x$, but $s$ alone looks random."),
],
"garbled-circuits": [
    ("intuition", gc_gate(), "One password from Alice and one from Bob open one box. What lies in it is again a password."),
],
"private-set-intersection": [
    ("intuition", psi_locks(), "Each side raises the hash to its own secret power and the other adds theirs: $H(x)^{ab} = H(x)^{ba}$, so common items match."),
],
"number-theoretic-transform": [
    ("intuition", ntt_roots(), "Modulo $17$, $\\omega = 9$ has order $8$: its powers are $1, 9, 13, 15, 16, 8, 4, 2$, and its square $13$ has order $4$ (blue)."),
],
"crdts": [
    ("intuition", crdt_merge(), "Three doors, and the larger number for each. Whoever calls whom, the sum is $8$."),
],
"raft": [
    ("intuition", raft_log(), "Terms in each server's log: entry $4$ is on the leader and two others, $3$ of $5$, a majority, so it is committed (green)."),
],
"pagerank": [
    ("intuition", pr_graph(), "Four pages with damping $0.85$: $C$, linked from three pages, ranks highest, and $A$, linked only by $C$, inherits much of it."),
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
    ("intuition", dith_row(), "Five pixels that should be $40\\%$ white. The red numbers are what each one hands to the next."),
    ("floyd-steinberg", dith_fs(), "This pixel owes $40\\%$. The four that come after it share the debt, in sixteenths."),
],
"seam-carving": [
    ("intuition", seam(), "Pixel energies; the cheapest top-to-bottom path with each step to a neighbour below (red) is the seam to remove."),
],
"flood-fill": [
    ("intuition", ff_grid(), "From the red pixel the paint comes to every open pixel that touches it, and stops at the walls."),
],
"convex-hull-3d": [
    ("intuition", h3_visible(), "The lamp $p$ lights two faces (red). They go, and new faces run from the rim to $p$."),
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
'edge-colouring': [
    ("intuition", ec_fan(), 'A fan of $u$: the uncoloured edge $uv$ (dashed), then $f_1$, whose red edge is free at $v$, and $f_2$, whose blue edge is free at $f_1$.'),
],
'xor-basis': [
    ("intuition", xb_basis(), 'The basis of $5, 9, 12, 6$: one number per leading bit (blue); $12 = 9 \\oplus 5$ adds nothing, so there are $2^3 = 8$ distinct XORs.'),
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
}

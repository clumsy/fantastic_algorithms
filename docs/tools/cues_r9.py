"""Detailed margin cues, part R9: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, random
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- extended Euclid
def ee_table():
    a, b = 240, 46
    rows_ = [(a, 1, 0), (b, 0, 1)]
    while rows_[-1][0]:
        (r0, s0, t0), (r1, s1, t1) = rows_[-2], rows_[-1]
        q = r0 // r1
        rows_.append((r0 - q * r1, s0 - q * s1, t0 - q * t1))
    rows_ = rows_[:-1]
    out = [lab(52, 12, "r", anchor="middle"), lab(110, 12, "× 240", B), lab(170, 12, "× 46", G)]
    for k, (r, s, t) in enumerate(rows_):
        y = 18 + k * 17
        last = k == len(rows_) - 1
        out.append(T(52, y + 12, str(r), size=12, color=Rd if last else None))
        out.append(T(110, y + 12, str(s), size=12, color=B))
        out.append(T(170, y + 12, str(t), size=12, color=G))
    return pic(*out, h=18 + len(rows_) * 17 + 4)


def ee_crt():
    X = lambda v: 14 + v * 7.6
    out = [L(14, 70, 210, 70, color="#999999", w=1)]
    for v in range(0, 26):
        out.append(L(X(v), 67, X(v), 73, color="#cccccc", w=1))
    for v in range(2, 26, 4):
        out.append(C(X(v), 30, 4, fill=B, stroke=B))
    for v in range(4, 26, 6):
        out.append(C(X(v), 50, 4, fill=G, stroke=G))
    for v in (10, 22):
        out.append(L(X(v), 22, X(v), 70, color=Rd, w=1.4, dash=True)); out.append(lab(X(v), 86, str(v), Rd))
    out.append(lab(212, 34, "≡2 (4)", B, anchor="end")); out.append(lab(212, 54, "≡4 (6)", G, anchor="end"))
    return pic(*out, h=92)


# ---------------------------------------------------------------- Miller-Rabin
def mr_seq():
    n = 561; d, s = 560, 0
    while d % 2 == 0:
        d //= 2; s += 1
    x = pow(2, d, n); seq = [x]
    for _ in range(s):
        x = x * x % n; seq.append(x)
    w = 38; x0 = rowx(len(seq), w)
    out = [lab(110, 14, "2³⁵·²ⁱ mod 561")]
    hi = {i: Rd for i, v in enumerate(seq) if v == 1}
    k = seq.index(1)
    hi[k - 1] = O
    out.append(boxes(x0, 24, [str(v) for v in seq], w=w, size=12, hi=hi, mono=False, sub=[f"i={i}" for i in range(len(seq))]))
    out.append(lab(x0 + (k - 0.5) * w, 84, "67² ≡ 1", O))
    return pic(*out, h=90)


# ---------------------------------------------------------------- Burrows-Wheeler
def bwt_table():
    s = "banana$"
    rots = sorted(s[i:] + s[:i] for i in range(len(s)))
    out = []
    w = 18; x0 = 40
    for r, t in enumerate(rots):
        y = 4 + r * 18
        for k, ch in enumerate(t):
            last = k == len(t) - 1; first = k == 0
            col = Rd if last else B if first else None
            out.append(R(x0 + k * w, y, w, 18, fill=LR if last else LB if first else "white", stroke="#cccccc", sw=0.6))
            out.append(T(x0 + k * w + w / 2, y + 13, ch, size=12, mono=True, color=col))
    out.append(lab(x0 + 0.5 * w, 4 + 7 * 18 + 14, "F", B)); out.append(lab(x0 + 6.5 * w, 4 + 7 * 18 + 14, "L", Rd))
    L_ = "".join(t[-1] for t in rots)
    return pic(*out, h=4 + 7 * 18 + 20)


def bwt_lf():
    Fs = "$aaabnn"; Ls = "annb$aa"
    w = 22; out = []
    xF, xL = 50, 150
    for k in range(7):
        y = 6 + k * 16
        out.append(T(xF, y + 12, Fs[k], size=12, mono=True, color=B if Fs[k] == "a" else None))
        out.append(T(xL, y + 12, Ls[k], size=12, mono=True, color=Rd if Ls[k] == "a" else None))
    aL = [k for k in range(7) if Ls[k] == "a"]; aF = [k for k in range(7) if Fs[k] == "a"]
    for n, (i, j) in enumerate(zip(aL, aF)):
        out.append(L(xL - 8, 6 + i * 16 + 8, xF + 8, 6 + j * 16 + 8, color=[B, G, O][n], w=1.4))
    out.append(lab(xF, 128, "F")); out.append(lab(xL, 128, "L"))
    return pic(*out, h=132)


def bwt_mtf():
    L_ = "annb$aa"
    lst = sorted(set(L_)); codes = []
    for ch in L_:
        i = lst.index(ch); codes.append(i); lst.insert(0, lst.pop(i))
    w = 26; x0 = rowx(7, w)
    out = [boxes(x0, 8, list(L_), w=w), boxes(x0, 40, [str(c) for c in codes], w=w, hi={i: B for i, c in enumerate(codes) if c == 0})]
    out.append(lab(110, 82, "runs → zeros", B))
    return pic(*out, h=88)


# ---------------------------------------------------------------- Stoer-Wagner
def sw_order():
    p = {"a": (24, 60), "b": (90, 20), "c": (90, 100), "d": (180, 60)}
    e = [("a", "b", "3"), ("a", "c", "1"), ("b", "c", "2"), ("b", "d", "1"), ("c", "d", "4")]
    out = [edge(*p[x][:2], *p[y][:2], r=12, color="#999999", label=w) for x, y, w in e]
    order = {"a": "1", "b": "2", "c": "3", "d": "4"}
    for k, (x, y) in p.items():
        out.append(node(x, y, k, r=12, stroke=Rd if k == "d" else B))
        out.append(lab(x + 16 if y < 60 else x, y - 8 if y < 60 else y + 26, f"#{order[k]}", Rd if k == "d" else B, anchor="start" if y < 60 else "middle"))
    out.append(lab(212, 112, "w = 5", Rd, anchor="end"))
    return pic(*out, h=128)


# ---------------------------------------------------------------- min-cost flow
def mcf_refund():
    p = {"s": (18, 60), "a": (90, 20), "b": (90, 100), "t": (196, 60)}
    out = [edge(*p["s"], *p["a"], r=12, color=B, label="1", arrow=True), edge(*p["a"], *p["b"], r=12, color=B, label="1", arrow=True, off=-9),
           edge(*p["b"], *p["t"], r=12, color=B, label="1", arrow=True, off=-9),
           edge(*p["s"], *p["b"], r=12, color=Rd, label="3", arrow=True, off=-9), edge(*p["a"], *p["t"], r=12, color=Rd, label="3", arrow=True)]
    out.append(f'<path d="M{p["b"][0] + 8:.0f},{p["b"][1] - 12:.0f} C108,70 108,50 {p["a"][0] + 8:.0f},{p["a"][1] + 13:.0f}" fill="none" stroke="red" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#cue-ar-red)"/>')
    for k, (x, y) in p.items():
        out.append(node(x, y, k, r=12))
    out.append(lab(124, 66, "−1", Rd, anchor="start"))
    return pic(*out, h=120)


# ---------------------------------------------------------------- segment intersection
def si_sweep():
    segs = [((0.05, 0.2), (0.9, 0.75), B), ((0.1, 0.85), (0.85, 0.15), G), ((0.3, 0.5), (0.95, 0.55), O)]
    X = lambda p: (12 + p[0] * 196, 8 + (1 - p[1]) * 96)
    out = []
    for a, b, c in segs:
        out.append(L(*X(a), *X(b), color=c, w=2))
    sx = 0.38
    out.append(L(X((sx, 0))[0], 4, X((sx, 0))[0], 108, color=Gy, w=1.2, dash=True))
    out.append(lab(X((sx, 0))[0] + 4, 118, "sweep", Gy, anchor="start"))
    out.append(C(*X((0.455, 0.49)), 4, fill=Rd, stroke=Rd))
    out.append(lab(X((0.455, 0.49))[0] + 8, X((0.455, 0.49))[1] + 16, "next", Rd, anchor="start"))
    return pic(*out, h=122)


# ---------------------------------------------------------------- Delaunay
def del_flip():
    A, Bp, Cp, D = (30, 70), (110, 18), (190, 70), (110, 104)
    out = []
    def circ(p, q, r):
        ax, ay = p; bx, by = q; cx, cy = r
        d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
        ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
        uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
        return ux, uy, math.dist((ux, uy), p)
    ux, uy, rr = circ(A, Bp, Cp)
    out.append(C(ux, uy, rr, fill="none", stroke=Rd, sw=1, dash=True))
    out.append(P([A, Bp, Cp, D], color="black", w=1.2, close=True))
    out.append(L(*A, *Cp, color=Rd, w=1.6, dash=True)); out.append(L(*Bp, *D, color=B, w=2))
    for p_ in (A, Bp, Cp, D):
        out.append(C(*p_, 3.5, fill="black", stroke="black"))
    out.append(lab(150, 92, "flip", B, anchor="start"))
    return pic(*out, h=116)


def del_hole():
    rnd = random.Random(1)
    pts = [(40, 30), (100, 14), (170, 34), (190, 90), (120, 110), (40, 96)]
    q = (110, 62)
    out = [P(pts, color="#999999", w=1, close=True, fill=LR)]
    for p_ in pts:
        out.append(L(*q, *p_, color=B, w=1.4))
        out.append(C(*p_, 3, fill="black", stroke="black"))
    out.append(C(*q, 4, fill=B, stroke=B)); out.append(lab(q[0] + 8, q[1] - 6, "p", B, anchor="start"))
    return pic(*out, h=118)


# ---------------------------------------------------------------- Gaussian quadrature
def gq_two():
    f = lambda x: x ** 3 + x * x + 0.3
    r = 1 / math.sqrt(3)
    out = inner(plot([f], -1, 1, y0=-0.8, y1=2.4, h=96, colors=(B,), dots=[(-r, f(-r), Rd), (r, f(r), Rd)], vlines=[-r, r], fill="blue"))
    X = lambda v: 12 + (v + 1) / 2 * 196
    return pic(out, lab(X(-r), 110, "−0.577", Rd), lab(X(r), 110, "0.577", Rd), h=114)


def gq_legendre():
    P3 = lambda x: (5 * x ** 3 - 3 * x) / 2
    r = math.sqrt(3 / 5)
    out = inner(plot([P3], -1, 1, h=90, colors=(B,), dots=[(-r, 0, Rd), (0, 0, Rd), (r, 0, Rd)]))
    X = lambda v: 12 + (v + 1) / 2 * 196
    return pic(out, lab(X(-r), 104, "−0.775", Rd), lab(X(0), 104, "0", Rd), lab(X(r), 104, "0.775", Rd), h=108)


def gq_intro():
    return gq_two()


# ---------------------------------------------------------------- simplex
def sx_walk():
    poly = [(0, 0), (4, 0), (5, 2), (3, 4), (0, 3)]
    X = lambda p: (24 + p[0] * 32, 104 - p[1] * 22)
    out = [P([X(p) for p in poly], color="black", w=1.4, close=True, fill="#eeeeee")]
    path = [(0, 0), (4, 0), (5, 2)]
    for a, b in zip(path, path[1:]):
        out.append(L(*X(a), *X(b), color=Rd, w=2.2, arrow=True))
    for p in poly:
        out.append(C(*X(p), 3.4, fill=Rd if p in path else "black", stroke=Rd if p in path else "black"))
    out.append(lab(X((5, 2))[0] + 6, X((5, 2))[1] - 4, "best", Rd, anchor="start"))
    out.append(arrow(150, 30, 186, 20, B)); out.append(lab(150, 22, "c", B, anchor="end"))
    return pic(*out, h=112)


def sx_ratio():
    w = 30; x0 = 70
    rows_ = [("x₃", "1", "4", "4"), ("x₄", "2", "6", "3"), ("x₅", "−1", "2", "–")]
    out = [lab(x0 + 0.5 * w, 12, "a_ie"), lab(x0 + 1.5 * w, 12, "b"), lab(x0 + 2.5 * w + 4, 12, "ratio")]
    for k, (nm, a, b, r) in enumerate(rows_):
        y = 18 + k * 24
        hi = {2: Rd} if k == 1 else {}
        out.append(lab(x0 - 8, y + 15, nm, Rd if k == 1 else Gy, anchor="end"))
        out.append(boxes(x0, y, [a, b, r], w=w, size=12, mono=False, hi=hi))
    out.append(lab(x0 + 3 * w + 8, 49, "leaves", Rd, anchor="start"))
    return pic(*out, h=94)


def sx_klee():
    eps = 0.25
    pts = [(0, 0), (1, eps), (1, 1 - eps), (0, 1)]
    X = lambda p: (40 + p[0] * 140, 104 - p[1] * 92)
    out = [P([X(p) for p in pts], color="black", w=1.4, close=True, fill="#eeeeee")]
    for a, b in zip(pts, pts[1:]):
        out.append(L(*X(a), *X(b), color=Rd, w=2, arrow=True))
    for k, p in enumerate(pts):
        out.append(C(*X(p), 3.5, fill=Rd, stroke=Rd))
        out.append(lab(X(p)[0] + (10 if p[0] else -10), X(p)[1] + 4, str(k + 1), Rd, anchor="start" if p[0] else "end"))
    out.append(lab(110, 60, "2ᵈ = 4", Rd))
    return pic(*out, h=112)


# ---------------------------------------------------------------- convex hull trick
def cht_env():
    f = lambda x: 2 - 0.25 * (x - 2.5) ** 2
    lines = [(-0.5 * (t - 2.5), f(t) + 0.5 * (t - 2.5) * t) for t in (0.4, 1.8, 3.2, 4.6)] + [(0.05, 2.1)]
    xs = [i / 20 for i in range(0, 101)]
    env = [(x, min(m * x + c for m, c in lines)) for x in xs]
    curves = [[(x, m * x + c) for x in xs] for m, c in lines] + [env]
    out = inner(plot(curves, 0, 5, y0=-0.5, y1=3.2, h=100, colors=("#bbbbbb",) * 5 + (Rd,)))
    X = lambda v: 12 + v / 5 * 196
    return pic(out, L(X(3.2), 6, X(3.2), 92, color=B, w=1.2, dash=True), lab(X(3.2), 110, "query x", B), h=114)


def cht_frog():
    h = [3, 7, 4, 9, 6]
    return vbars(h, hi={4: Rd, 2: B}, labels=[f"h{i}" for i in range(5)], h=96)


# ---------------------------------------------------------------- Hirschberg
def hb_mid():
    m, n = 8, 10; s = 18; x0, y0 = 22, 6
    out = []
    for i in range(m + 1):
        out.append(L(x0, y0 + i * 12, x0 + n * s, y0 + i * 12, color="#e0e0e0" if i != 4 else B, w=0.8 if i != 4 else 1.6))
    for j in range(n + 1):
        out.append(L(x0 + j * s, y0, x0 + j * s, y0 + m * 12, color="#e0e0e0", w=0.8))
    out.append(R(x0, y0, n * s, 4 * 12, fill="none", stroke=G, sw=0) if False else "")
    k = 6
    out.append(C(x0 + k * s, y0 + 4 * 12, 4.5, fill=Rd, stroke=Rd))
    out.append(R(x0, y0, k * s, 4 * 12, fill=LG, stroke=G, sw=1)); out.append(R(x0 + k * s, y0 + 4 * 12, (n - k) * s, 4 * 12, fill=LG, stroke=G, sw=1))
    out.append(lab(x0 + k * s, y0 + m * 12 + 16, "split k", Rd))
    return pic(*out, h=y0 + m * 12 + 20)


def hb_twice():
    out = []
    widths = [1, 0.5, 0.25, 0.125]
    for k, wv in enumerate(widths):
        y = 8 + k * 22
        out.append(R(60, y, 120 * wv, 16, fill=LB, stroke=B, sw=1))
        out.append(lab(54, y + 13, ["mn", "mn/2", "mn/4", "mn/8"][k], anchor="end"))
    out.append(lab(110, 104, "sum ≤ 2mn", B))
    return pic(*out, h=110)


# ---------------------------------------------------------------- divide and conquer DP
def dc_opt():
    w = 22; x0 = 40
    opt = [0, 0, 1, 1, 3, 3, 4, 6]
    out = [lab(x0 - 4, 21, "i", anchor="end"), boxes(x0, 8, [str(i) for i in range(8)], w=w, hi={3: Rd}),
           lab(x0 - 4, 53, "opt", anchor="end"), boxes(x0, 40, [str(v) for v in opt], w=w, hi={3: Rd}, fills={0: LB, 1: LB, 2: LB, 4: LG, 5: LG, 6: LG, 7: LG})]
    out.append(lab(x0 + 1.5 * w, 84, "≤ 1", B)); out.append(lab(x0 + 5.5 * w, 84, "≥ 1", G))
    return pic(*out, h=90)


def dc_kmeans():
    pts = [1, 2, 3, 7, 8, 13, 14, 15]
    cols = [B, B, B, G, G, O, O, O]
    X = lambda v: 14 + v * 13
    out = [L(10, 40, 212, 40, color="#999999", w=1)]
    for v, c in zip(pts, cols):
        out.append(C(X(v), 40, 5, fill=c, stroke=c))
    for a, b, c in ((1, 3, B), (7, 8, G), (13, 15, O)):
        out.append(brace(X(a) - 6, X(b) + 6, 50, f"{a}-{b}", c))
    return pic(*out, h=68)


# ---------------------------------------------------------------- monotonic queue
def mq_window():
    a = [1, 3, 2, 5, 4, 1, 3]
    w = 26; x0 = rowx(7, w)
    out = [boxes(x0, 10, [str(v) for v in a], w=w, fills={i: LB for i in range(2, 6)}, hi={3: B, 4: B, 5: B}, sub=[str(i) for i in range(7)])]
    out.append(lab(110, 70, "deque: 5 4 1", B))
    out.append(lab(x0 + 2.5 * w, 70, "", Gy))
    out.append(lab(x0 + 2.5 * w, 88, "2: useless", Gy))
    return pic(*out, h=94)


def mq_dp():
    nums = [10, 2, -10, 5, 20]; k = 2; dp = []
    for i, v in enumerate(nums):
        best = max([dp[j] for j in range(max(0, i - k), i)] or [0])
        dp.append(v + max(0, best))
    w = 34; x0 = 50
    out = [lab(x0 - 6, 23, "nums", anchor="end"), boxes(x0, 8, [str(v) for v in nums], w=w, size=12),
           lab(x0 - 6, 55, "dp", anchor="end"), boxes(x0, 40, [str(v) for v in dp], w=w, size=12, hi={4: Rd, 3: B, 2: Gy}, mono=False)]
    out.append(brace(x0 + 2 * w, x0 + 4 * w, 66, "last k = 2", B))
    return pic(*out, h=92)


# ---------------------------------------------------------------- histogram method
def hm_rows():
    g = ["0110", "1111", "1101"]
    hgt = [[0] * 4 for _ in range(3)]
    for i in range(3):
        for j in range(4):
            hgt[i][j] = (hgt[i - 1][j] + 1 if i else 1) if g[i][j] == "1" else 0
    s = 22; out = []
    for i in range(3):
        for j in range(4):
            on = g[i][j] == "1"
            out.append(R(14 + j * s, 8 + i * s, s, s, fill=LB if on else "white", stroke="#999999", sw=0.6))
            out.append(T(14 + j * s + s / 2, 8 + i * s + 15, str(hgt[i][j]), size=12, color=B if on else Gy))
    out.append(R(14, 8 + 2 * s, 4 * s, s, fill="none", stroke=Rd, sw=1.8))
    out.append(lab(14 + 2 * s, 92, "heights", Gy))
    bw = 20; hx = 128
    for j, v in enumerate(hgt[2]):
        out.append(R(hx + j * bw, 76 - v * 20, bw - 3, max(v * 20, 0.5), fill=LB, stroke=B, sw=1))
    out.append(lab(hx + 2 * bw, 92, "row 3", Rd))
    return pic(*out, h=96)


def hm_pop():
    hs = [2, 3, 1]
    out = []
    bw = 34; x0 = 40
    for j, v in enumerate([2, 3, 3, 1]):
        col = Rd if j in (1, 2) else Gy
        out.append(R(x0 + j * bw, 86 - v * 22, bw - 4, v * 22, fill=LR if col == Rd else "#dddddd", stroke=col, sw=1))
    out.append(R(x0, 86 - 2 * 22, 3 * bw - 4, 2 * 22, fill="none", stroke=B, sw=1.8))
    out.append(lab(x0 + 3.5 * bw - 2, 100, "pops", Gy)); out.append(lab(x0 + 1.5 * bw, 100, "2 × 3 = 6", B))
    return pic(*out, h=106)


CUES = {
"extended-euclid": [
    ("intuition", ee_table(), "$\\gcd(240, 46)$: each remainder is a combination of $240$ and $46$, down to $2 = -9 \\cdot 240 + 47 \\cdot 46$."),
    ("the-chinese-remainder-theorem", ee_crt(), "$x \\equiv 2 \\pmod 4$ and $x \\equiv 4 \\pmod 6$: $2 \\equiv 4 \\pmod 2$, so they meet, at $10$ and then every $\\text{lcm} = 12$.", "The congruences"),
],
"miller-rabin": [
    ("intuition", mr_seq(), "$561 - 1 = 35 \\cdot 2^4$: from $2^{35}$ the squares reach $1$ through $67$, a square root of $1$ other than $\\pm 1$, so $561$ is composite."),
],
"burrows-wheeler": [
    ("intuition", bwt_table(), "The sorted rotations of $banana\\$$: the last column $L = annb\\$aa$ groups the letters that come before $an$ and $a\\$$."),
    ("undoing-it", bwt_lf(), "The three $a$'s appear in the same order in $L$ as in $F$, so each $L$ position maps to its $F$ position.", "holds the same characters as"),
    ("why-it-helps-compression", bwt_mtf(), "Move-to-front on $annb\\$aa$: each repeat of the letter just used becomes $0$.", "After the transform, move-to-front"),
],
"stoer-wagner": [
    ("intuition", sw_order(), "From $a$, pull in the most tightly tied vertex: $b$ ($3$), then $c$ ($1 + 2$), last $d$ with $1 + 4 = 5$, the cut of the phase."),
],
"min-cost-flow": [
    ("intuition", mcf_refund(), "Unit capacities: first $s, a, b, t$ costs $3$; then $s, b$, back over $a \\to b$ for a refund of $1$, and $a, t$: $3 - 1 + 3 = 5$, total $8$."),
],
"segment-intersection": [
    ("intuition", si_sweep(), "Blue and green are neighbours on the sweep line, so their crossing (red) is the next event found."),
],
"delaunay": [
    ("intuition", del_flip(), "The circle through three of the points contains the fourth, so that diagonal is not Delaunay; the other one is."),
    ("bowyer-watson", del_hole(), "The triangles whose circles contain $p$ are removed; the star-shaped hole (red) is refilled with triangles from $p$.", "Start with one huge triangle"),
],
"gaussian-quadrature": [
    ("introduction", gq_two(), "Two points $\\pm 1/\\sqrt3$ with weight $1$ integrate any cubic on $[-1, 1]$ exactly, here $x^3 + x^2 + 0.3$."),
    ("finding-the-points", gq_legendre(), "For $n = 3$ the points are the roots of $P_3 = \\frac12(5x^3 - 3x)$: $0$ and $\\pm\\sqrt{3/5}$.", "three-term recurrence"),
],
"simplex": [
    ("intuition", sx_walk(), "From the corner $(0, 0)$ the walk takes edges that raise the objective $c$ until no neighbour is better."),
    ("the-tableau", sx_ratio(), "Ratio test: of the rows with $a_{ie} > 0$, $6/2 = 3 < 4/1$, so $x_4$ leaves the basis.", "A pivot picks an entering variable"),
    ("cycling-and-blands-rule", sx_klee(), "The Klee-Minty square: Dantzig's rule visits all $2^d$ corners; in $d$ dimensions that is exponential.", "Neither rule is polynomial"),
],
"convex-hull-trick": [
    ("intuition", cht_env(), "Five lines: only their lower envelope (red) ever answers a query, and the flat fifth line never touches it."),
    ("the-frog", cht_frog(), "Stone $j$ offers the line $-2h_j x + dp[j] + h_j^2$; the jump to $h_4$ takes the lowest line at $x = h_4$.", "Expand the square"),
],
"hirschberg": [
    ("intuition", hb_mid(), "A pass from the top and one from the bottom meet in the middle row (blue) at the split $k$; the two green halves are solved the same way."),
    ("why-it-costs-only-twice", hb_twice(), "Each level covers half the cells of the one above: $mn(1 + \\frac12 + \\frac14 + \\cdots) \\le 2mn$.", "The passes at the top level"),
],
"divide-and-conquer-dp": [
    ("intuition", dc_opt(), "Solving the middle $i = 3$ first, with $opt = 1$: everything left of it searches only up to $1$, everything right from $1$ on."),
    ("k-means-on-a-line", dc_kmeans(), "On a line the best clusters are runs of the sorted points: $1..3$, $7..8$, $13..15$.", "for numbers on a line it can be solved exactly"),
],
"monotonic-queue": [
    ("intuition", mq_window(), "In the window $[2, 6)$ the deque keeps $5, 4, 1$, decreasing; the $2$ before $5$ can never be the maximum again."),
    ("in-a-dynamic-program", mq_dp(), "LeetCode 1425 with $10, 2, -10, 5, 20$ and $k = 2$: $dp_4 = 20 + \\max(dp_2, dp_3) = 37$.", "Many DPs have the form"),
],
"histogram-method": [
    ("intuition", hm_rows(), "Each cell holds the number of ones above it, itself included; row $3$'s heights $2, 3, 0, 2$ are a histogram."),
    ("three-questions", hm_pop(), "When the bar of height $1$ pops the two $3$s and then the $2$, the $2$'s rectangle spans three bars: $2 \\times 3 = 6$.", "Largest rectangle. When a bar is popped"),
],
}

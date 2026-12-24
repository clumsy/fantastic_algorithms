"""More detailed margin cues, part X3: sections the first pass left without a picture (see cues.py, richlib.py)."""
import math, random
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot, Tex


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- de Bruijn bit trick
def db_index():
    x = 0b01101000
    low = x & -x
    out = [lab(14, 18, "x", anchor="start"), boxes(40, 6, list(f"{x:08b}"), w=20, h=20, size=12, hi={4: Rd})]
    out.append(lab(14, 46, "x & −x", anchor="start")); out.append(boxes(70, 34, list(f"{low:08b}"), w=16, h=20, size=12, hi={4: Rd}))
    out.append(lab(110, 80, "× de Bruijn", Gy))
    out.append(lab(110, 98, "top 5 bits → 3", B))
    return pic(*out, h=104)


# ---------------------------------------------------------------- Knuth-Yao
def ky_tree():
    p = {"": (110, 12), "0": (60, 44), "1": (160, 44), "10": (130, 76), "11": (190, 76), "110": (170, 108), "111": (206, 108)}
    leaves = {"0": ("a", B), "10": ("b", G), "110": ("c", O), "111": ("…", Gy)}
    out = []
    for k in p:
        if k:
            out.append(edge(*p[k[:-1]], *p[k], r=9, color="#999999", label=k[-1], lcol=Gy, off=8))
    for k, (x, y) in p.items():
        if k in leaves:
            t, c = leaves[k]; out.append(node(x, y, t, r=10, size=12, stroke=c))
        else:
            out.append(C(x, y, 4, fill="black", stroke="black"))
    out.append(lab(16, 90, "½ ¼ ⅛ …", Gy, anchor="start"))
    return pic(*out, h=122)


# ---------------------------------------------------------------- particle filter
def pf_cycle():
    rnd = random.Random(7)
    xs = [rnd.gauss(0, 1) for _ in range(30)]
    X = lambda v: 110 + v * 34
    out = [L(10, 30, 210, 30, color="#dddddd", w=1), L(10, 80, 210, 80, color="#dddddd", w=1)]
    z = 0.8
    for v in xs:
        out.append(C(X(v), 30, 2.4, fill=Gy, stroke=Gy))
        wgt = math.exp(-(v - z) ** 2 / 0.3)
        out.append(C(X(v), 80, 1 + 5 * wgt, fill=LB, stroke=B, sw=0.8))
    out.append(L(X(z), 44, X(z), 96, color=Rd, w=1.4, dash=True)); out.append(lab(X(z) + 4, 108, "measured", Rd, anchor="start"))
    out.append(lab(14, 20, "predict", Gy, anchor="start")); out.append(lab(14, 70, "weight", B, anchor="start"))
    return pic(*out, h=112)


# ---------------------------------------------------------------- coupling from the past
def cftp_bias():
    p = {"0": (60, 56), "1": (160, 56)}
    out = [edge(60, 56, 160, 56, r=16, color=B, arrow=True, label="1")]
    out.append(f'<path d="M150,44 Q110,10 70,44" fill="none" stroke="gray" stroke-width="1.4" marker-end="url(#cue-ar-gray)"/>'); out.append(lab(110, 22, "½", Gy))
    out.append(f'<circle cx="176" cy="40" r="10" fill="none" stroke="gray" stroke-width="1.4"/>'); out.append(lab(196, 30, "½", Gy))
    out.append(node(60, 56, "0", r=16)); out.append(node(160, 56, "1", r=16, stroke=Rd))
    out.append(lab(60, 92, "π = 1/3", Gy)); out.append(lab(160, 92, "π = 2/3", Gy))
    out.append(lab(110, 112, "meets at 1", Rd))
    return pic(*out, h=118)


def cftp_ising():
    rnd = random.Random(2); n = 8; s = 13; out = []
    grid = [[1 if (i // 3 + j // 4) % 2 == 0 else -1 for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            if rnd.random() < 0.12: grid[i][j] *= -1
            up = grid[i][j] > 0
            out.append(R(60 + j * s, 6 + i * s, s - 1, s - 1, fill=B if up else "#eeeeee", stroke="none", sw=0))
    out.append(lab(30, 50, "+1", B)); out.append(lab(190, 50, "−1", Gy))
    return pic(*out, h=6 + n * s + 4)


# ---------------------------------------------------------------- box counting
def bc_koch():
    rows_ = [("1", "1"), ("1/3", "4"), ("1/9", "16"), ("1/27", "64")]
    out = [lab(60, 12, "box size", Gy), lab(150, 12, "boxes", Gy)]
    for k, (a, b) in enumerate(rows_):
        out.append(lab(60, 32 + k * 18, a)); out.append(lab(150, 32 + k * 18, b, B))
    out.append(lab(110, 112, "dim ≈ 1.26", Rd))
    return pic(*out, h=118)


# ---------------------------------------------------------------- amortised analysis
def am_multipop():
    ops = ["push", "push", "push", "push", "pop 3", "push", "pop 2"]
    cost = [1, 1, 1, 1, 3, 1, 2]
    return pic(inner(vbars(cost, hi={4: Rd, 6: Rd}, labels=["+", "+", "+", "+", "−3", "+", "−2"], h=96, line=2, linecol=B)), lab(212, 14, "≤ 2 per op", B, anchor="end"), h=96)


def am_spike():
    costs = [1] * 15 + [16] + [1] * 8
    return pic(inner(vbars(costs, hi={15: Rd}, h=96, show=False)), lab(110, 14, "one slow push", Rd), h=96)


# ---------------------------------------------------------------- prefix sums
def ps_range():
    a = [3, 1, 4, 1, 5, 9, 2]; P_ = [0]
    for v in a: P_.append(P_[-1] + v)
    w = 22; x0 = 26
    out = [lab(x0 - 6, 23, "a", anchor="end"), boxes(x0 + w / 2, 8, [str(v) for v in a], w=w, fills={i: LB for i in range(2, 5)}),
           lab(x0 - 6, 55, "P", anchor="end"), boxes(x0, 40, [str(v) for v in P_], w=w, hi={2: Rd, 5: B})]
    out.append(lab(110, 88, "14 − 4 = 10", B))
    return pic(*out, h=94)


# ---------------------------------------------------------------- greedy exchange
def ge_smith():
    jobs = [("a", 3, 1), ("b", 1, 2), ("c", 2, 2)]
    order = sorted(jobs, key=lambda j: j[1] / j[2])
    out = [lab(110, 12, "sort by p / w")]
    x = 20; t = 0; cost = 0
    for n, p_, w_ in order:
        col = [B, G, O]["abc".index(n)]
        out.append(R(x, 22, p_ * 30, 22, fill=FILL[col], stroke=col, sw=1)); out.append(T(x + p_ * 15, 37, n, size=12, color=col))
        t += p_; cost += w_ * t; x += p_ * 30
        out.append(lab(x, 62, str(t), Gy))
    out.append(lab(110, 90, f"Σ w·C = {cost}", B))
    return pic(*out, h=96)


def ge_deadlines():
    jobs = [("a", 2, 3), ("b", 3, 6), ("c", 1, 7)]
    out = []; x = 20; t = 0
    for n, p_, d in jobs:
        col = [B, G, O]["abc".index(n)]
        out.append(R(x, 22, p_ * 26, 22, fill=FILL[col], stroke=col, sw=1)); out.append(T(x + p_ * 13, 37, n, size=12, color=col))
        t += p_; x += p_ * 26
        out.append(L(20 + d * 26, 48, 20 + d * 26, 60, color=col, w=1.6)); out.append(lab(20 + d * 26 + (6 if n == "c" else -6 if n == "b" else 0), 74, f"{d}", col, anchor="start" if n == "c" else "end" if n == "b" else "middle"))
    out.append(lab(110, 98, "none late", B))
    return pic(*out, h=104)


# ---------------------------------------------------------------- Monte Carlo variance reduction
def mc_variance():
    return hbars([("plain", 30, Gy), ("antithetic", 1, B)], fmt=lambda v: "1" if v == 30 else "1/30")


# ---------------------------------------------------------------- Reed-Solomon field
def rs_field():
    pw = [1]
    for _ in range(7):
        v = pw[-1] << 1
        if v & 0x100: v ^= 0x11D
        pw.append(v)
    w = 26; x0 = 40
    out = [lab(x0 - 6, 23, "αᵏ", anchor="end"), boxes(x0, 8, [str(v) for v in pw[:7]], w=w, size=12, hi={6: B}),
           lab(x0 - 6, 53, "k", anchor="end"), boxes(x0, 38, [str(k) for k in range(7)], w=w, size=12, stroke="#ffffff")]
    out.append(lab(110, 86, "add = XOR", B))
    return pic(*out, h=92)


# ---------------------------------------------------------------- Bellman-Ford
def bf_rounds():
    p = {"s": (20, 62), "a": (80, 32), "b": (140, 62), "c": (196, 32)}
    out = [edge(*p["s"], *p["a"], r=12, color=B, label="2", arrow=True), edge(*p["a"], *p["b"], r=12, color=G, label="1", arrow=True),
           edge(*p["b"], *p["c"], r=12, color=O, label="3", arrow=True), edge(*p["s"], *p["b"], r=12, color="#999999", label="5", arrow=True, off=-9)]
    d = {"s": "0", "a": "2", "b": "3", "c": "6"}; rnd = {"s": "", "a": "1", "b": "2", "c": "3"}
    for k, (x, y) in p.items():
        out.append(node(x, y, d[k], r=12))
        if rnd[k]: out.append(lab(x, y - 17 if y < 50 else y + 27, f"r{rnd[k]}", Gy))
    return pic(*out, h=94)


def bf_potential():
    out = [lab(40, 34, "edge", Gy), lab(100, 34, "w", Gy), lab(150, 34, "w'", B), lab(110, 14, Tex("$h$: 0, −2, 0"))]
    vals = [("u→v", -2, 0, -2), ("v→x", 3, -2, 0)]
    for k, (e, wv, hu, hv) in enumerate(vals):
        y = 54 + k * 22
        out.append(lab(40, y, e)); out.append(lab(100, y, str(wv))); out.append(lab(150, y, str(wv + hu - hv), B))
    out.append(lab(110, 104, "all ≥ 0", B))
    return pic(*out, h=110)


# ---------------------------------------------------------------- Newton
def nt_digits():
    x = 1.0; rows_ = []
    for _ in range(5):
        x = x - (x * x - 2) / (2 * x); rows_.append(x)
    true = math.sqrt(2)
    out = [lab(110, 12, "√2 from 1")]
    for k, v in enumerate(rows_):
        s = f"{v:.12f}"
        good = next((i for i, (a, b) in enumerate(zip(s, f"{true:.12f}")) if a != b), len(s))
        out.append(T(60, 32 + k * 18, s[:good], size=12, mono=True, color=B, anchor="start"))
        out.append(T(60 + good * 7.44, 32 + k * 18, s[good:], size=12, mono=True, color=Gy, anchor="start"))
    return pic(*out, h=32 + 5 * 18 - 6)


def nt_reciprocal():
    d = 0.7; x = 48 / 17 - 32 / 17 * d; rows_ = [x]
    for _ in range(3):
        x = x * (2 - d * x); rows_.append(x)
    errs = [abs(v - 1 / d) for v in rows_]
    return hbars([(f"step {k}", -math.log2(e) if e > 0 else 60, B) for k, e in enumerate(errs)], fmt=lambda v: Tex(f"$2^{{-{v:.0f}}}$") if v < 59 else "exact")


# ---------------------------------------------------------------- simulated annealing
def sa_landscape():
    f = lambda x: 1.6 + 0.6 * math.sin(3 * x) + 0.3 * math.sin(7 * x) + 0.25 * (x - 1.7) ** 2
    xs = [i / 100 * 3.4 for i in range(101)]
    out = inner(plot([f], 0, 3.4, h=96, colors=(Gy,), axis=False))
    X = lambda v: 12 + v / 3.4 * 196
    lo, hi = min(f(x) for x in xs), max(f(x) for x in xs)
    Y = lambda v: 86 - (v - lo) / (hi - lo) * 76
    a, b = 0.55, 1.6
    pa, pb = (X(a), Y(f(a))), (X(b), Y(f(b)))
    return pic(out, C(*pa, 4, fill=Rd, stroke=Rd), lab(pa[0], pa[1] + 16, "stuck", Rd), C(*pb, 4, fill=B, stroke=B), lab(pb[0], pb[1] + 16, "deep", B),
               f'<path d="M{pa[0]:.0f},{pa[1] - 6:.0f} Q{(pa[0] + pb[0]) / 2:.0f},10 {pb[0]:.0f},{pb[1] - 6:.0f}" fill="none" stroke="darkorange" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#cue-ar-darkorange)"/>', h=104)


def sa_cooling():
    n = 100
    geo = [(k, 2 * 0.96 ** k) for k in range(n)]
    logc = [(k, 2 / math.log(k + 2) * math.log(2)) for k in range(n)]
    return plot([geo, logc], 0, n - 1, y0=0, y1=2, h=90, colors=(B, Rd), labels=[(70, 0.3, "αᵏ", B), (70, 1.2, "c / log k", Rd)])


# ---------------------------------------------------------------- RNG
def rng_lcg():
    m, a, c = 16, 5, 3; x = 0; seq = []
    for _ in range(16):
        seq.append(x); x = (a * x + c) % m
    cx, cy, r = 70, 58, 44; out = []
    for k, v in enumerate(seq):
        t = 2 * math.pi * k / 16 - math.pi / 2
        out.append(T(cx + r * math.cos(t), cy + r * math.sin(t) + 4, str(v), size=12, color=B if k == 0 else None))
    out.append(lab(170, 40, "x ← 5x + 3", Gy)); out.append(lab(170, 58, "mod 16", Gy)); out.append(lab(170, 82, "period 16", B))
    return pic(*out, h=112)


def rng_bias():
    n = 3; counts = [0] * n
    for v in range(8):
        counts[v % n] += 1
    return pic(inner(vbars(counts, hi={0: Rd, 1: Rd}, labels=["0", "1", "2"], h=96, top=3)), lab(212, 14, Tex(r"$x \bmod 3$, $x < 8$"), Gy, anchor="end"), h=96)


# ---------------------------------------------------------------- JL cheaper matrices
def jl_sparse():
    rnd = random.Random(5)
    out = []
    for i in range(6):
        for j in range(14):
            u = rnd.random()
            v = 1 if u < 1 / 6 else -1 if u < 1 / 3 else 0
            col = B if v > 0 else Rd if v < 0 else None
            out.append(R(14 + j * 14, 8 + i * 14, 13, 13, fill=FILL.get(col, "#f4f4f4") if col else "#f4f4f4", stroke="none", sw=0))
            if v:
                out.append(T(14 + j * 14 + 6.5, 8 + i * 14 + 11, "+" if v > 0 else "−", size=12, color=col))
    out.append(lab(110, 8 + 6 * 14 + 16, "⅔ zeros", Gy))
    return pic(*out, h=8 + 6 * 14 + 22)


# ---------------------------------------------------------------- Montgomery
def mg_redc():
    n, R_ = 13, 16
    t = 7 * 11
    m = (t * (-pow(n, -1, R_))) % R_
    u = (t + m * n) // R_
    out = [lab(110, 12, "n = 13, R = 16")]
    rows_ = [("t", str(t)), ("+ m·n", f"{m}·13 = {m * n}"), ("=", str(t + m * n)), ("÷ 16", str(u))]
    for k, (a, b) in enumerate(rows_):
        out.append(lab(80, 34 + k * 20, a, anchor="end")); out.append(lab(92, 34 + k * 20, b, B if k == 3 else None, anchor="start"))
    return pic(*out, h=34 + 4 * 20 - 4)


def mg_form():
    n, R_ = 13, 16
    a, b = 7, 11
    out = [lab(110, 12, Tex(r"$\tilde a = aR \bmod n$"))]
    for k, (nm, v) in enumerate((("7", a), ("11", b))):
        out.append(lab(60, 36 + k * 20, nm)); out.append(lab(110, 36 + k * 20, "→", Gy)); out.append(lab(160, 36 + k * 20, str(v * R_ % n), B))
    out.append(lab(110, 90, Tex("REDC: $(ab)R$"), B))
    return pic(*out, h=96)


# ---------------------------------------------------------------- dot and cross
def dc_orient():
    a, b = (30, 90), (190, 40)
    out = [L(*a, *b, color="black", w=1.6, arrow=True)]
    for p, col, t in (((90, 30), B, "+ left"), ((140, 96), Rd, "− right")):
        out.append(C(*p, 4, fill=col, stroke=col)); out.append(lab(p[0] + 8, p[1] + 4, t, col, anchor="start"))
    out.append(lab(24, 104, "a", anchor="end")); out.append(lab(196, 36, "b", anchor="start"))
    return pic(*out, h=112)


def dc_meet():
    p = (20, 90); r = (170, -60); q = (40, 20); s = (150, 80)
    cr = lambda u, v: u[0] * v[1] - u[1] * v[0]
    t = cr((q[0] - p[0], q[1] - p[1]), s) / cr(r, s)
    X = (p[0] + t * r[0], p[1] + t * r[1])
    out = [L(*p, p[0] + r[0], p[1] + r[1], color=B, w=1.6), L(*q, q[0] + s[0], q[1] + s[1], color=G, w=1.6)]
    out.append(C(*X, 4.5, fill=Rd, stroke=Rd)); out.append(lab(X[0], X[1] - 10, f"t = {t:.2f}", Rd))
    out.append(lab(p[0], p[1] + 16, "p + t r", B, anchor="start")); out.append(lab(q[0], q[1] - 6, "q + u s", G, anchor="start"))
    return pic(*out, h=112)


def dc_dist():
    a, b = (30, 80), (150, 80)
    out = [L(*a, *b, color="black", w=1.8)]
    for p, col in (((90, 26), B), ((196, 40), Rd)):
        t = max(0, min(1, (p[0] - a[0]) / (b[0] - a[0])))
        f = (a[0] + t * (b[0] - a[0]), 80)
        out.append(C(*p, 4, fill=col, stroke=col)); out.append(L(*p, *f, color=col, w=1.2, dash=True)); out.append(C(*f, 3, fill=col, stroke=col))
    out.append(lab(90, 100, "projection", B)); out.append(lab(170, 100, "clamped to b", Rd))
    return pic(*out, h=106)


def dc_angle():
    cx, cy = 110, 60
    pts = [(1, 0.2), (0.3, 1), (-1, 0.6), (-0.6, -0.8), (0.8, -0.5)]
    out = [L(20, cy, 200, cy, color="#dddddd", w=1), R(20, 6, 180, cy - 6, fill=LB, stroke="none", sw=0)]
    order = sorted(range(5), key=lambda i: (pts[i][1] < 0, -pts[i][0] if pts[i][1] >= 0 else pts[i][0]))
    for rank, i in enumerate(order):
        x, y = pts[i]
        out.append(L(cx, cy, cx + x * 60, cy - y * 44, color=B if y >= 0 else O, w=1.6, arrow=True))
        out.append(lab(cx + x * 72, cy - y * 52 + 4, str(rank + 1), B if y >= 0 else O))
    out.append(lab(24, 20, "upper half first", B, anchor="start"))
    return pic(*out, h=116)


# ---------------------------------------------------------------- circles
def ci_line():
    c = (110, 60); r = 36
    out = [C(*c, r, fill="none", stroke="black", sw=1.4), L(14, 40, 206, 72, color=B, w=1.6)]
    d = (192, 32); a = (14, 40)
    t = ((c[0] - a[0]) * d[0] + (c[1] - a[1]) * d[1]) / (d[0] ** 2 + d[1] ** 2)
    f = (a[0] + t * d[0], a[1] + t * d[1])
    hc = math.dist(f, c); half = math.sqrt(r * r - hc * hc); n_ = math.hypot(*d); u = (d[0] / n_, d[1] / n_)
    for sgn in (-1, 1):
        out.append(C(f[0] + sgn * half * u[0], f[1] + sgn * half * u[1], 4, fill=Rd, stroke=Rd))
    out.append(L(*c, *f, color=Gy, w=1, dash=True)); out.append(C(*c, 3, fill="black", stroke="black")); out.append(C(*f, 3, fill=Gy, stroke=Gy))
    out.append(lab(c[0] + 6, c[1] + 16, "h", Gy, anchor="start")); out.append(lab(206, 100, "± √(r² − h²)", Rd, anchor="end"))
    return pic(*out, h=106)


def ci_radical():
    c1, r1, c2, r2 = (80, 60), 40, (150, 60), 30
    d = c2[0] - c1[0]; x = (d * d + r1 * r1 - r2 * r2) / (2 * d)
    out = [C(*c1, r1, fill="none", stroke=B, sw=1.4), C(*c2, r2, fill="none", stroke=G, sw=1.4)]
    out.append(L(c1[0] + x, 8, c1[0] + x, 112, color=Rd, w=1.4, dash=True))
    h = math.sqrt(r1 * r1 - x * x)
    for sgn in (-1, 1):
        out.append(C(c1[0] + x, 60 + sgn * h, 4, fill=Rd, stroke=Rd))
    out.append(lab(c1[0] + x + 6, 114, "radical axis", Rd, anchor="start"))
    return pic(*out, h=118)


CUES = {
"de-bruijn": [
    ("indexing-a-bit", db_index(), "$x \\,\\&\\, {-x}$ keeps the lowest set bit, $2^3$; multiplying the de Bruijn constant by it shifts a unique $5$-bit window to the top, which a table maps to $3$."),
],
"knuth-yao": [
    ("intuition", ky_tree(), "Each random bit picks a branch: outcome $a$ takes all of probability $\\frac12$, $b$ a quarter, $c$ an eighth, read off the binary digits."),
],
"particle-filter": [
    ("intuition", pf_cycle(), "Predicted particles (gray) are weighted by how well they explain the measurement (red): the circles' sizes; resampling then copies the heavy ones."),
],
"coupling-from-the-past": [
    ("coalescence", cftp_bias(), "From $0$ the chain always moves to $1$; from $1$ it moves or stays with chance $\\frac12$. Forward runs can only meet in state $1$, which is biased against $\\pi = (\\frac13, \\frac23)$.", "The obvious idea"),
    ("the-ising-model", cftp_ising(), "An Ising sample at low temperature: neighbouring spins tend to agree, so the grid forms blocks of $+1$ (blue) and $-1$.", "In the Ising model"),
],
"box-counting": [
    ("intuition", bc_koch(), "The Koch curve: each third of the box size needs four times the boxes, so its dimension is $\\log 4 / \\log 3 \\approx 1.26$."),
],
"amortised-analysis": [
    ("three-methods", am_multipop(), "A stack with multipop: the pops of $3$ and $2$ items are expensive, but each item is popped once, so the average stays $\\le 2$."),
    ("what-amortised-does-not-promise", am_spike(), "The amortised cost is low, but one resize still copies everything at once: a single slow operation."),
],
"prefix-sums": [
    ("intuition", ps_range(), "The sum of $a[2..5)$, $4 + 1 + 5$, is $P[5] - P[2] = 14 - 4 = 10$: one subtraction for any length."),
],
"greedy-exchange": [
    ("the-exchange-argument", ge_smith(), "Smith's rule: jobs sorted by $p/w$ ($b, c, a$) finish at $1, 3, 6$; their weighted completion time is $2 + 6 + 6 = 14$.", "So in an optimal order"),
    ("deadlines", ge_deadlines(), "Jackson's rule: jobs by due date; each finishes by its deadline $3, 6, 7$, and swapping any pair could only make one later."),
],
"monte-carlo": [
    ("beating-one-over-root-n", mc_variance(), "For $\\int_0^1 e^x\\,dx$, antithetic pairs $u$, $1 - u$ cut the variance per evaluation $30$ times.", "Antithetic pairs"),
],
"reed-solomon": [
    ("bytes-as-a-field", rs_field(), "In GF$(256)$ every nonzero byte is a power of $\\alpha = 2$: $1, 2, 4, \\ldots, 64$, then reduction by $x^8 + x^4 + x^3 + x^2 + 1$ takes over; addition is XOR."),
],
"bellman-ford": [
    ("intuition", bf_rounds(), "Each round relaxes every edge: after round $k$ the shortest paths of $k$ edges are right, so $c$ gets $6$ in round $3$."),
    ("potentials", bf_potential(), "Reweighting with Bellman-Ford's $h$: $w' = w + h(u) - h(v)$ turns the $-2$ edge into $0$ and keeps every weight non-negative."),
],
"newtons-method": [
    ("intuition", nt_digits(), "Newton for $\\sqrt 2$ from $1$: correct digits (blue) roughly double each step, $1, 3, 6, 12$."),
    ("newton-in-arithmetic", nt_reciprocal(), "$1/0.7$ by $x \\leftarrow x(2 - dx)$ from $\\frac{48}{17} - \\frac{32}{17} d$: the error squares each step.", "Division"),
],
"simulated-annealing": [
    ("intuition", sa_landscape(), "Downhill-only search stays in the first hollow (red); an occasional uphill step lets it climb out and reach the deeper one."),
    ("cooling-schedules", sa_cooling(), "Geometric cooling $T_0 \\alpha^k$ (blue) against Hajek's $c / \\log k$ (red), which is provably correct but far too slow."),
],
"random-number-generators": [
    ("intuition", rng_lcg(), "$x \\leftarrow 5x + 3 \\bmod 16$ visits all $16$ states before repeating: $0, 3, 2, 13, \\ldots$, with no randomness at all."),
    ("from-bits-to-numbers", rng_bias(), "$x \\bmod 3$ for $x$ uniform below $8$: $0$ and $1$ come up three times each, $2$ only twice.", "Integers in"),
],
"johnson-lindenstrauss": [
    ("cheaper-matrices", jl_sparse(), "Achlioptas' sparse matrix: entries $+1$ and $-1$ with chance $\\frac16$ each and $0$ with chance $\\frac23$, scaled by $\\sqrt{3/k}$.", "Random signs"),
],
"montgomery-multiplication": [
    ("intuition", mg_redc(), "REDC with $n = 13$, $R = 16$: adding $m \\cdot 13$ makes $t = 77$ a multiple of $16$, so dividing is a shift."),
    ("montgomery-form", mg_form(), "Each number is kept as $aR \\bmod n$; one REDC after a product removes the extra factor of $R$."),
],
"dot-and-cross": [
    ("left-or-right", dc_orient(), "$\\text{orient}(a, b, c) > 0$ when $c$ is left of $a \\to b$ (blue), $< 0$ when right (red)."),
    ("where-two-lines-meet", dc_meet(), "Two lines $p + tr$ and $q + us$: crossing both sides with $s$ removes $u$ and gives $t$ directly."),
    ("distances", dc_dist(), "Distance to a segment: project onto the line (blue); past an end the projection is clamped to $a$ or $b$ (red)."),
    ("sorting-by-angle", dc_angle(), "Exact angular order: directions in the upper half (blue) come first, then the lower half, each sorted by a cross product."),
],
"circles": [
    ("a-circle-and-a-line", ci_line(), "The foot of the perpendicular from the centre is at distance $h$; the two crossings lie $\\pm\\sqrt{r^2 - h^2}$ along the line from it."),
    ("two-circles", ci_radical(), "Subtracting the two circle equations leaves the radical axis (dashed), which holds both intersection points."),
],
}

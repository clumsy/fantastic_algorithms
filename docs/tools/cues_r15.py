"""Detailed margin cues, part R15: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, random
from math import comb
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import Plain, C, L, R, P, T, W, plot, Tex


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- tail bounds
def tb_three():
    n, t = 100, 0.2   # P(X >= 0.7 n) for a sum of 100 fair coins; mean 50
    markov = 50 / 70; cheb = 25 / 400; chern = math.exp(-2 * n * t * t)
    return hbars([("Markov", markov, Gy), ("Chebyshev", cheb, O), ("Chernoff", chern, B)], fmt=lambda v: f"{v:.2g}")


# ---------------------------------------------------------------- entropy
def en_surprise():
    ps = [0.5, 0.25, 0.125, 0.125]
    out = []
    for k, p in enumerate(ps):
        y = 8 + k * 24
        out.append(R(60, y, p * 220, 18, fill=LB, stroke=B, sw=1)); out.append(lab(54, y + 14, Tex(f"$p{{=}}{p:g}$"), anchor="end"))
        out.append(lab(212, y + 14, f"{-math.log2(p):g} bit" + ("s" if p < 0.5 else ""), Rd, anchor="end"))
    out.append(lab(110, 112, "H = 1.75 bits", B))
    return pic(*out, h=118)


def en_kraft():
    out = []
    p = {"r": (110, 12), "0": (60, 42), "1": (160, 42), "10": (130, 72), "11": (190, 72), "110": (170, 102), "111": (206, 102)}
    leaves = {"0": "a", "10": "b", "110": "c", "111": "d"}
    for k in p:
        if k != "r":
            par = k[:-1] or "r"
            out.append(edge(*p[par], *p[k], r=9, color="#999999", label=k[-1], lcol=Gy, off=8))
    for k, (x, y) in p.items():
        if k in leaves:
            out.append(node(x, y, leaves[k], r=10, stroke=B))
        else:
            out.append(C(x, y, 4, fill="black", stroke="black"))
    out.append(lab(12, 80, Tex(r"$\tfrac12 + \tfrac14 + \tfrac18 + \tfrac18$"), G, anchor="start")); out.append(lab(12, 98, Tex("$= 1$"), G, anchor="start"))
    return pic(*out, h=118)


def en_tree():
    out = []
    for lv in range(4):
        cnt = 2 ** lv
        for i in range(cnt):
            x = 14 + (196 / cnt) * (i + 0.5); y = 12 + lv * 26
            if lv:
                px = 14 + (196 / (cnt // 2)) * (i // 2 + 0.5)
                out.append(L(px, y - 26 + 4, x, y - 4, color="#bbbbbb", w=1))
            out.append(C(x, y, 4 if lv < 3 else 5, fill=B if lv == 3 else "white", stroke=B if lv == 3 else "black", sw=1.2))
    out.append(lab(110, 112, "depth 3", B))
    return pic(*out, h=118)


# ---------------------------------------------------------------- Fermat-Euler
def fe_cycle():
    p, a = 7, 3
    cx, cy, r = 70, 58, 40; out = []
    pw = [pow(a, k, p) for k in range(p - 1)]
    pos = {}
    for k, v in enumerate(pw):
        t = 2 * math.pi * k / (p - 1) - math.pi / 2
        pos[k] = (cx + r * math.cos(t), cy + r * math.sin(t))
    for k in range(p - 1):
        out.append(edge(*pos[k], *pos[(k + 1) % (p - 1)], r=11, color=B, arrow=True, w=1.4))
    for k, v in enumerate(pw):
        out.append(node(*pos[k], str(v), r=11, stroke=Rd if v == 1 else "black"))
    out.append(lab(150, 40, "3ᵏ mod 7", Gy, anchor="start")); out.append(lab(150, 62, "3⁶ ≡ 1", Rd, anchor="start"))
    out.append(lab(150, 84, "× 3 each", B, anchor="start"))
    return pic(*out, h=110)


# ---------------------------------------------------------------- arithmetic coding
def ac_interval():
    probs = [("a", 0.6, B), ("b", 0.3, G), ("c", 0.1, O)]
    out = []
    lo, hi = 0.0, 1.0
    for k, sym in enumerate("ab"):
        y = 10 + k * 34
        x0, x1 = 14, 206
        acc = lo
        for s_, p_, col in probs:
            wdt = (hi - lo) * p_
            X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
            sel = s_ == sym
            out.append(R(X(acc), y, X(acc + wdt) - X(acc), 20, fill=FILL[col] if sel else "white", stroke=col, sw=1.6 if sel else 0.8))
            out.append(T((X(acc) + X(acc + wdt)) / 2, y + 14, s_, size=12, color=col))
            if sel:
                nlo, nhi = acc, acc + wdt
            acc += wdt
        out.append(lab(x0 - 2, y + 34, f"{lo:g}", Gy, anchor="start")); out.append(lab(x1 + 2, y + 34, f"{hi:g}", Gy, anchor="end"))
        lo, hi = nlo, nhi
    out.append(lab(110, 96, f"[{lo:g}, {hi:g})", Rd))
    return pic(*out, h=102)


def ac_scale():
    X = lambda v: 14 + v * 192
    out = [L(X(0), 30, X(1), 30, color="#999999", w=1), L(X(0.5), 22, X(0.5), 38, color=Gy, w=1, dash=True)]
    out.append(R(X(0.56), 24, X(0.78) - X(0.56), 12, fill=LB, stroke=B, sw=1.2))
    out.append(lab(X(0.25), 52, "0", Gy)); out.append(lab(X(0.75), 52, "send 1", Rd))
    out.append(L(X(0), 80, X(1), 80, color="#999999", w=1))
    out.append(R(X(0.12), 74, X(0.56) - X(0.12), 12, fill=LB, stroke=B, sw=1.2))
    out.append(arrow(X(0.67), 40, X(0.34), 70, Gy)); out.append(lab(X(0.85), 72, "× 2", Gy))
    return pic(*out, h=94)


# ---------------------------------------------------------------- LZ77
def lz_copy():
    s = "abcabcabcd"
    w = 20; x0 = rowx(10, w)
    out = [boxes(x0, 30, list(s), w=w, hi={i: B for i in range(3)} | {i: Rd for i in range(3, 9)})]
    out.append(arc(x0 + 3 * w, x0, 30, h=18, color=Rd, arrow=True))
    out.append(lab(x0 + 6 * w, 76, "(3, 6)", Rd))
    return pic(*out, h=82)


def lz_canonical():
    syms = [("a", 1, "0"), ("b", 2, "10"), ("c", 3, "110"), ("d", 3, "111")]
    out = [lab(50, 14, "len", Gy), lab(130, 14, "code", B)]
    for k, (s_, ln, c) in enumerate(syms):
        y = 22 + k * 20
        out.append(lab(24, y + 14, s_)); out.append(lab(50, y + 14, str(ln))); out.append(lab(130, y + 14, c, B, mono=True))
    return pic(*out, h=22 + 4 * 20 + 4)


# ---------------------------------------------------------------- Hamming
def hm_positions():
    bits = ["p", "p", "d", "p", "d", "d", "d"]
    w = 26; x0 = rowx(7, w)
    word = list("0110011")
    out = [boxes(x0, 18, word, w=w, hi={0: B, 1: G, 3: O, 4: Rd}, fills={0: LB, 1: LG, 3: "#ffe2d9"}, sub=[str(i + 1) for i in range(7)])]
    out.append(lab(x0 + 4.5 * w, 10, "flip", Rd))
    out.append(lab(110, 74, "checks 1, 4 fail", Rd)); out.append(lab(110, 90, "1 + 4 = 5", Rd))
    return pic(*out, h=96)


def hm_distance():
    out = []
    for k, (x, col) in enumerate(((50, B), (170, G))):
        out.append(C(x, 56, 34, fill=FILL[col], stroke=col, sw=1, dash=True)); out.append(C(x, 56, 4, fill=col, stroke=col))
    out.append(L(50, 56, 170, 56, color=Gy, w=1)); out.append(lab(110, 50, "d = 3", Gy))
    out.append(C(70, 56, 3.5, fill=Rd, stroke=Rd)); out.append(lab(70, 76, "1 error", Rd))
    return pic(*out, h=100)


def hm_burst():
    w = 13; x0 = 14
    bits = [0] * 14 + [1, 1, 1, 1]
    out = [lab(110, 12, "block-by-block", Gy)]
    out.append(boxes(x0, 18, ["" for _ in range(14)], w=w, h=18, fills={i: LR for i in range(4, 8)}, hi={i: Rd for i in range(4, 8)}))
    out.append(lab(110, 56, "interleaved", B))
    out.append(boxes(x0, 62, ["" for _ in range(14)], w=w, h=18, fills={i: LR for i in (1, 5, 9, 13)}, hi={i: Rd for i in (1, 5, 9, 13)}))
    out.append(lab(110, 98, "1 per block", B))
    return pic(*out, h=104)


# ---------------------------------------------------------------- Reed-Solomon
def rs_poly():
    f = lambda x: 1 + 2 * x - 0.5 * x * x
    out = inner(plot([f], 0, 4, y0=-1.5, y1=3.6, h=96, colors=(B,), dots=[(x, f(x), Rd if x in (1, 3) else B) for x in range(5)]))
    return pic(out, lab(110, 110, "any 3 of 5", B), h=114)


def rs_erasure():
    w = 26; x0 = rowx(7, w)
    out = [boxes(x0, 18, ["m", "m", "?", "m", "c", "c", "c"], w=w, mono=False, hi={2: O}, fills={4: LB, 5: LB, 6: LB})]
    out.append(lab(x0 + 2.5 * w, 64, "known: 1 check", O))
    return pic(*out, h=70)


# ---------------------------------------------------------------- coloured noise
def cn_walk():
    rnd = random.Random(2); s = 0; white = []; brown = []
    for i in range(120):
        v = rnd.gauss(0, 1); white.append((i, v * 0.6 + 4)); s += v * 0.35; brown.append((i, s))
    return plot([white, brown], 0, 119, h=110, colors=(Gy, O), axis=False, labels=[(110, 5.6, "white", Gy), (100, -1.5, "brown", O)])


def cn_voss():
    out = []
    rows_ = 4
    for r_ in range(rows_):
        y = 8 + r_ * 20; per = 2 ** r_
        out.append(lab(40, y + 13, f"row {r_}", anchor="end"))
        for i in range(16):
            redraw = i % per == 0
            out.append(R(44 + i * 10.5, y, 10, 16, fill=LB if redraw else "white", stroke=B if redraw else "#dddddd", sw=0.8))
    out.append(lab(44 + 8 * 10.5, 8 + 4 * 20 + 14, "sum = pink", Pu))
    return pic(*out, h=8 + 4 * 20 + 20)


def cn_spectrum():
    lines = [[(x, -b * x) for x in (0, 4)] for b in (0, 1, 2)]
    return plot(lines, 0, 4, y0=-8.5, y1=1, h=96, colors=(Gy, Pu, O), labels=[(3.4, 0.6, "β=0", Gy), (3.3, -2.8, "β=1", Pu), (2.2, -5.8, "β=2", O)])


# ---------------------------------------------------------------- Bellman-Ford
def bf_negcycle():
    p = {"s": (20, 56), "a": (90, 20), "b": (170, 56), "c": (90, 92)}
    out = [edge(*p["s"], *p["a"], r=12, color="#999999", label="1", arrow=True), edge(*p["a"], *p["b"], r=12, color=Rd, label="2", arrow=True),
           edge(*p["b"], *p["c"], r=12, color=Rd, label="−4", arrow=True), edge(*p["c"], *p["a"], r=12, color=Rd, label="1", arrow=True, off=-9)]
    for k, (x, y) in p.items():
        out.append(node(x, y, k, r=12, stroke=Rd if k in "abc" else "black"))
    out.append(lab(196, 100, "sum −1", Rd, anchor="end"))
    return pic(*out, h=112)


def bf_arb():
    p = {"$": (30, 80), "€": (110, 16), "£": (190, 80)}
    out = [edge(*p["$"], *p["€"], r=13, color=B, label="0.9", arrow=True), edge(*p["€"], *p["£"], r=13, color=B, label="0.9", arrow=True),
           edge(*p["£"], *p["$"], r=13, color=B, label="1.3", arrow=True)]
    for k, (x, y) in p.items():
        out.append(node(x, y, k, r=13))
    out.append(lab(110, 96, "1.053 > 1", Rd))
    return pic(*out, h=100)


# ---------------------------------------------------------------- Floyd-Warshall
def fw_via():
    # the turn of d: b -> a is 7 so far, b -> d 3 and d -> a 2
    p = {"b": (24, 72), "d": (110, 22), "a": (196, 72)}
    out = [edge(*p["b"], *p["a"], r=12, color="#999999", label="7", off=-10, arrow=True), edge(*p["b"], *p["d"], r=12, color=B, label="3", arrow=True), edge(*p["d"], *p["a"], r=12, color=B, label="2", arrow=True)]
    for k, (x, y) in p.items():
        out.append(node(x, y, k, r=12, stroke=B if k == "d" else "black"))
    out.append(lab(110, 108, Plain("3 + 2 = 5"), B))
    return pic(*out, h=114)


def fw_next():
    out, x = [], [22, 80, 138, 196]
    out += [edge(x[i], 24, x[i + 1], 24, r=12, color=Rd, label=w, arrow=True) for i, w in enumerate("212")]
    out += [node(x[i], 24, v, r=12) for i, v in enumerate("bcda")]
    out.append(lab(110, 60, "5 hours", Rd))
    return pic(*out, h=66)


def fw_diag():
    # a circle of three roads, 2 + 1 - 4 = -1: after the loops the whole diagonal is negative
    inf = math.inf; D = [[0, 2, inf], [inf, 0, 1], [-4, inf, 0]]
    for k in range(3):
        for i in range(3):
            for j in range(3): D[i][j] = min(D[i][j], D[i][k] + D[k][j])
    assert all(D[i][i] < 0 for i in range(3))
    w = 36; x0 = 56; out = []
    for i, r_ in enumerate(D):
        out.append(boxes(x0, 8 + i * 26, [str(v).replace("-", "\u2212") for v in r_], w=w, h=24, mono=False, hi={i: Rd}))
    out.append(lab(110, 104, Plain("all below 0"), Rd))
    return pic(*out, h=110)


# ---------------------------------------------------------------- MST
def mst_cut():
    p = {"a": (24, 26), "b": (24, 90), "c": (80, 58), "d": (150, 26), "e": (150, 90), "f": (200, 58)}
    out = [f'<rect x="4" y="4" width="98" height="110" rx="10" fill="#dde6ff" stroke="blue" stroke-width="1" stroke-dasharray="4 3"/>']
    e = [("a", "b", "2"), ("a", "c", "3"), ("b", "c", "1"), ("c", "d", "5"), ("c", "e", "4"), ("b", "e", "7"), ("d", "f", "2"), ("e", "f", "3"), ("d", "e", "6")]
    for x, y, wv in e:
        cross = (x in "abc") != (y in "abc")
        best = (x, y) == ("c", "e")
        out.append(edge(*p[x], *p[y], r=10, color=Rd if best else ("#999999" if cross else "#cccccc"), w=2.4 if best else 1.2, label=wv))
    for k, (x, y) in p.items():
        out.append(node(x, y, k, r=10))
    return pic(*out, h=118)


def mst_ties():
    p = {"a": (40, 56), "b": (180, 56)}
    out = [f'<circle cx="40" cy="56" r="26" fill="#dde6ff" stroke="blue"/>', f'<circle cx="180" cy="56" r="26" fill="#dff2dd" stroke="darkgreen"/>']
    out.append(f'<path d="M64,46 Q110,20 156,46" fill="none" stroke="red" stroke-width="2"/>'); out.append(f'<path d="M64,66 Q110,92 156,66" fill="none" stroke="red" stroke-width="2"/>')
    out.append(lab(110, 30, "3 (#2)", Rd)); out.append(lab(110, 94, "3 (#5)", Rd))
    out.append(lab(40, 60, "A", B)); out.append(lab(180, 60, "B", G))
    return pic(*out, h=106)


# ---------------------------------------------------------------- Newton
def nt_fail():
    f = lambda x: math.atan(x)
    out = inner(plot([f], -4, 4, y0=-1.6, y1=1.6, h=96, colors=(B,)))
    X = lambda v: 12 + (v + 4) / 8 * 196; Y = lambda v: 86 - (v + 1.6) / 3.2 * 76
    x0 = 1.6; x1 = x0 - math.atan(x0) * (1 + x0 * x0)
    out2 = [out, L(X(x0), Y(f(x0)), X(x1), Y(0), color=Rd, w=1.4), C(X(x0), Y(f(x0)), 3.5, fill=Rd, stroke=Rd), C(X(x1), Y(0), 3.5, fill=Rd, stroke=Rd)]
    out2.append(lab(X(x0), Y(f(x0)) - 8, "x₀ = 1.6", Rd)); out2.append(lab(X(x1) + 4, Y(0) + 14, f"x₁ ≈ {x1:.1f}", Rd, anchor="start"))
    return pic(*out2, h=100)


def nt_jacobian():
    out = [lab(110, 14, "J Δ = −F")]
    J = [["2x", "1"], ["1", "−2y"]]
    for i, r_ in enumerate(J):
        out.append(boxes(40, 24 + i * 24, r_, w=36, h=22, size=12, mono=False, hi={0: B, 1: B}))
    out.append(boxes(130, 24, ["Δx"], w=36, h=22, size=12, mono=False)); out.append(boxes(130, 48, ["Δy"], w=36, h=22, size=12, mono=False))
    out.append(lab(124, 52, "·", Gy))
    return pic(*out, h=80)


# ---------------------------------------------------------------- inclusion-exclusion
def ie_venn():
    out = [f'<circle cx="80" cy="46" r="34" fill="#dde6ff" fill-opacity="0.6" stroke="blue"/>', f'<circle cx="130" cy="46" r="34" fill="#dff2dd" fill-opacity="0.6" stroke="darkgreen"/>',
           f'<circle cx="105" cy="86" r="34" fill="#ffe5e5" fill-opacity="0.6" stroke="red"/>']
    for x, y, t in ((66, 40, "+1"), (144, 40, "+1"), (105, 104, "+1"), (105, 36, "+2−1"), (82, 76, "+2−1"), (128, 76, "+2−1"), (105, 64, "3−3+1")):
        out.append(lab(x, y, t, Gy))
    return pic(*out, h=124)


def ie_colour():
    p = {"a": (30, 30), "b": (110, 20), "c": (190, 30), "d": (70, 90), "e": (150, 90)}
    col = {"a": B, "c": B, "d": B, "b": Rd, "e": G}
    out = []
    for x, y in (("a", "b"), ("b", "c"), ("a", "e"), ("b", "d"), ("b", "e"), ("c", "e"), ("d", "e")):
        out.append(edge(*p[x], *p[y], r=11, color="#bbbbbb"))
    for k, (x, y) in p.items():
        out.append(node(x, y, k, r=11, stroke=col[k]))
    out.append(lab(110, 116, "3 classes", B))
    return pic(*out, h=120)


# ---------------------------------------------------------------- simulated annealing
def sa_accept():
    Ts = [2.0, 0.5, 0.1]
    curves = [[(d / 20, math.exp(-(d / 20) / T)) for d in range(0, 61)] for T in Ts]
    return plot(curves, 0, 3, y0=0, y1=1, h=96, colors=(Rd, O, B), labels=[(2.4, 0.4, "T = 2", Rd), (1.0, 0.25, "T = .5", O), (0.5, 0.06, "T = .1", B)])


# ---------------------------------------------------------------- Catalan
def cat_split():
    s = "(())()"
    w = 22; x0 = rowx(6, w)
    out = [boxes(x0, 20, list(s), w=w, hi={0: Rd, 3: Rd}, fills={1: LB, 2: LB, 4: LG, 5: LG})]
    out.append(brace(x0 + w, x0 + 3 * w, 46, "inside", B)); out.append(brace(x0 + 4 * w, x0 + 6 * w, 46, "after", G))
    out.append(lab(110, 90, "C₃ = Σ Cᵢ Cⱼ = 5", Gy))
    return pic(*out, h=96)


def cat_paths():
    steps = "(()())"
    X = lambda i: 20 + i * 30; Y = lambda h: 90 - h * 24
    h = 0; pts = [(X(0), Y(0))]
    for i, ch in enumerate(steps):
        h += 1 if ch == "(" else -1; pts.append((X(i + 1), Y(h)))
    out = [L(X(0), Y(0), X(6), Y(0), color="#999999", w=1), L(X(0), Y(-1), X(6), Y(-1), color=Rd, w=1, dash=True)]
    out.append(P(pts, color=B, w=2))
    for x, y in pts:
        out.append(C(x, y, 3, fill=B, stroke=B))
    out.append(lab(206, Y(-1) + 4, "−1", Rd, anchor="end"))
    return pic(*out, h=Y(-1) + 10)


# ---------------------------------------------------------------- random number generators
def rng_randu():
    rnd_x = 1; pts = []
    for _ in range(600):
        a = rnd_x; rnd_x = (65539 * rnd_x) % 2 ** 31; b = rnd_x; rnd_x = (65539 * rnd_x) % 2 ** 31; c = rnd_x
        pts.append((a / 2 ** 31, b / 2 ** 31, c / 2 ** 31))
    # view along the direction that shows the 15 planes: project onto (9x - 6y + z)
    out = []
    for a, b, c in pts:
        u = 9 * a - 6 * b + c
        out.append(f'<circle cx="{40 + a * 170:.1f}" cy="{104 - (u + 6) * 6:.1f}" r="1.2" fill="blue"/>')
    out.append(lab(34, 104 - 15 * 6 + 4, "9", Gy, anchor="end")); out.append(lab(34, 104 - 1 * 6 + 4, "−5", Gy, anchor="end"))
    return pic(*out, h=110)


def rng_xorshift():
    w = 12; x0 = 30
    x = "0010110100110110"
    out = [lab(x0 - 4, 21, "x", anchor="end"), boxes(x0, 8, list(x), w=w, h=18, size=12)]
    shifted = (x + "0" * 13)[13:13 + 16]
    out.append(lab(x0 - 4, 45, "≪13", B, anchor="end")); out.append(boxes(x0, 32, list(shifted), w=w, h=18, size=12, hi={i: B for i in range(3)}))
    res = "".join("1" if p != q else "0" for p, q in zip(x, shifted))
    out.append(lab(x0 - 4, 75, "⊕", Rd, anchor="end")); out.append(boxes(x0, 62, list(res), w=w, h=18, size=12, hi={i: Rd for i in range(3)}))
    return pic(*out, h=88)


CUES = {
"tail-bounds": [
    ("intuition", tb_three(), "Chance that $100$ fair coins show $70$ or more heads, bounded three ways: Markov $0.71$, Chebyshev $0.063$, Chernoff $0.00034$."),
],
"entropy": [
    ("intuition", en_surprise(), "Probabilities $\\frac12, \\frac14, \\frac18, \\frac18$ carry $1, 2, 3, 3$ bits of surprise; the average is $H = 1.75$ bits."),
    ("codes-and-the-kraft-inequality", en_kraft(), "The prefix code $0, 10, 110, 111$ as tree leaves; its lengths satisfy $\\sum 2^{-\\ell_i} = 1$.", "A prefix code gives each symbol"),
    ("counting-bounds", en_tree(), "Eight possible answers need eight leaves, so some path asks $\\log_2 8 = 3$ questions.", "The same argument bounds algorithms"),
],
"fermat-euler": [
    ("intuition", fe_cycle(), "Powers of $3$ modulo $7$: $1, 3, 2, 6, 4, 5$, and then $3^6 \\equiv 1$ closes the cycle after $p - 1 = 6$ steps."),
],
"arithmetic-coding": [
    ("intuition", ac_interval(), "With $P(a, b, c) = .6, .3, .1$: $a$ zooms into $[0, .6)$, then $b$ into its middle slice, $[.36, .54)$."),
    ("finite-precision", ac_scale(), "Once the interval lies in the upper half, the first bit is $1$: send it and double the interval.", "The exact interval needs more and more digits"),
],
"lz77-deflate": [
    ("intuition", lz_copy(), "$abcabcabcd$: after $abc$, the pair $(3, 6)$ copies six characters from three back, overlapping itself."),
    ("the-deflate-format", lz_canonical(), "Lengths $1, 2, 3, 3$ alone fix the canonical code $0, 10, 110, 111$.", "A dynamic block sends its two Huffman codes"),
],
"hamming-codes": [
    ("intuition", hm_positions(), "Hamming(7,4) with parity at $1, 2, 4$: bit $5$ flips, checks $1$ and $4$ fail, and $1 + 4 = 5$ names it."),
    ("distance", hm_distance(), "Codewords at distance $3$: a word with one error stays nearer its own codeword.", "The Hamming distance between two bit strings"),
    ("one-more-parity-bit", hm_burst(), "A burst of $4$ flips in one block defeats it; interleaving spreads the burst to one flip in each of four blocks.", "When errors come in bursts"),
],
"reed-solomon": [
    ("evaluating-a-polynomial", rs_poly(), "A message of $k = 3$ coefficients sent as $5$ values; any $3$ of them recover the parabola, so two can be lost."),
    ("erasures", rs_erasure(), "A byte known to be missing costs one check byte; an error at an unknown place costs two.", "When the bad positions are already known"),
],
"coloured-noise": [
    ("intuition", cn_walk(), "White noise (gray) and its running sum, brown noise (orange): the sum wanders slowly."),
    ("pink", cn_voss(), "Voss-McCartney: row $r$ is redrawn every $2^r$ samples (blue); the sum of the rows is pink noise.", "No finite filter integrates"),
    ("any-slope", cn_spectrum(), "On log scales the power falls like $f^{-\\beta}$: flat white, pink $\\beta = 1$, brown $\\beta = 2$.", "Spectral synthesis makes any colour exactly"),
],
"bellman-ford": [
    ("negative-cycles", bf_negcycle(), "The cycle $a, b, c$ sums to $2 - 4 + 1 = -1$; every round still lowers its distances, so round $V$ exposes it."),
    ("negative-cycles", bf_arb(), "Rates $0.9 \\cdot 0.9 \\cdot 1.3 = 1.053 > 1$; with weights $-\\log r$ the cycle is negative.", "Negative cycles have uses"),
],
"floyd-warshall": [
    ("intuition", fw_via(), "The turn of $d$. So far it takes $7$ hours from $b$ to $a$. Through $d$ it takes $5$."),
    ("the-way-itself", fw_next(), "The best way from $b$ to $a$, one town after the other.", "To read off a way"),
    ("negative-weights", fw_diag(), "Three roads in a circle, $2 + 1 - 4 = -1$. The loops leave a negative number for every place on it.", "But you must not win"),
],
"minimum-spanning-tree": [
    ("intuition", mst_cut(), "For the split $\\{a, b, c\\}$ against the rest, the lightest crossing edge, $c$-$e$ of weight $4$, belongs to a minimum spanning tree."),
    ("three-algorithms", mst_ties(), "Two edges of weight $3$ join fragments $A$ and $B$; comparing by edge index makes both fragments pick $\\#2$.", "needs tie-breaking to be safe"),
],
"newtons-method": [
    ("when-it-fails", nt_fail(), "Newton on $\\arctan x$ from $x_0 = 1.6$: the tangent is so flat that $x_1 \\approx -2.0$, further from the root at $0$, and it diverges."),
    ("several-unknowns", nt_jacobian(), "For $x^2 + y = a$, $x - y^2 = b$ each step solves $J \\Delta = -F$ with the $2 \\times 2$ Jacobian.", "the tangent line becomes the Jacobian"),
],
"inclusion-exclusion": [
    ("intuition", ie_venn(), "Each region's count in $|A| + |B| + |C| - |A \\cap B| - \\cdots + |A \\cap B \\cap C|$: every element ends up counted once."),
    ("colouring", ie_colour(), "A $3$-colouring is three independent sets covering the vertices: $\\{a, c, d\\}$, $\\{b\\}$, $\\{e\\}$.", "Can the vertices of a graph be coloured"),
],
"simulated-annealing": [
    ("the-acceptance-rule", sa_accept(), "Chance $e^{-\\Delta/T}$ of accepting a move that is worse by $\\Delta$: at $T = 2$ often, at $T = 0.1$ almost never.", "compute"),
],
"catalan-numbers": [
    ("intuition", cat_split(), "$(())()$ splits at the partner of its first $($: $()$ inside and $()$ after, so $C_n = \\sum C_i C_{n-1-i}$."),
    ("the-reflection", cat_paths(), "$(()())$ as a path of up and down steps that never goes below $0$; the bad paths touch $-1$ (dashed).", "Write"),
],
"random-number-generators": [
    ("testing", rng_randu(), "RANDU: $9x_i - 6x_{i+1} + x_{i+2}$ (up) is always a whole number from $-5$ to $9$, so every triple of outputs lies on one of $15$ planes."),
    ("xorshift-and-xoshiro", rng_xorshift(), "One xorshift step, $x \\oplus (x \\ll 13)$: each output bit is the XOR of two state bits, a linear map over GF(2).", "Marsaglia's xorshift"),
],
}

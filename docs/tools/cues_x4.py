"""More detailed margin cues, part X4: sections the first pass left without a picture (see cues.py, richlib.py)."""
import math, random
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot, Plain, Tex


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- polygon operations
def po_centroid():
    poly = [(0, 0), (4, 0), (4, 3), (0, 3)]
    s = 26; ox, oy = 40, 100
    X = lambda p: (ox + p[0] * s, oy - p[1] * s)
    out = [P([X(p) for p in poly], color="black", w=1.4, close=True, fill="#eeeeee")]
    cols = [B, G, O, Pu]
    o = (1, 1)
    for i in range(4):
        a, b = poly[i], poly[(i + 1) % 4]
        out.append(P([X(o), X(a), X(b)], color=cols[i], w=0.8, close=True, fill="none"))
        c = ((o[0] + a[0] + b[0]) / 3, (o[1] + a[1] + b[1]) / 3)
        out.append(C(*X(c), 2.6, fill=cols[i], stroke=cols[i]))
    out.append(C(*X((2, 1.5)), 4.5, fill=Rd, stroke=Rd)); out.append(lab(X((2, 1.5))[0] + 8, X((2, 1.5))[1] - 6, "(2, 1.5)", Rd, anchor="start"))
    return pic(*out, h=108)


def po_union():
    out = [R(30, 30, 90, 60, fill="none", stroke="#bbbbbb", sw=1, rx=0), R(80, 14, 100, 56, fill="none", stroke="#bbbbbb", sw=1, rx=0)]
    path = [(30, 30), (80, 30), (80, 14), (180, 14), (180, 70), (120, 70), (120, 90), (30, 90)]
    out.append(P(path, color=B, w=2.2, close=True, fill=LB))
    out.append(lab(110, 108, "outer edges", B))
    return pic(*out, h=114)


# ---------------------------------------------------------------- Walsh-Hadamard
def wh_xorconv():
    f = [1, 2, 0, 1]; g = [0, 1, 2, 0]
    h = [sum(f[a] * g[b] for a in range(4) for b in range(4) if a ^ b == s) for s in range(4)]
    w = 30; x0 = 60
    out = [lab(x0 - 6, 23, "f", anchor="end"), boxes(x0, 8, [str(v) for v in f], w=w),
           lab(x0 - 6, 51, "g", anchor="end"), boxes(x0, 36, [str(v) for v in g], w=w),
           lab(x0 - 6, 85, Tex(r"$f \circledast g$"), B, anchor="end"), boxes(x0, 70, [str(v) for v in h], w=w, hi={i: B for i in range(4)}, sub=["00", "01", "10", "11"])]
    return pic(*out, h=110)


def wh_spectrum():
    f = lambda x: (x & 1) & (x >> 1 & 1)   # AND of two bits
    W_ = [sum((-1) ** (f(x) ^ bin(a & x).count("1") % 2) for x in range(4)) for a in range(4)]
    return pic(inner(vbars([abs(v) for v in W_], hi={i: (B if v > 0 else Rd) for i, v in enumerate(W_)}, labels=["0", "x₁", "x₂", Tex(r"$x_1{\oplus}x_2$")], h=96, top=2)),
               lab(212, 14, "f = x₁ x₂", Gy, anchor="end"), h=96)


# ---------------------------------------------------------------- Paillier
def pa_scheme():
    p, q = 5, 7; n = p * q; n2 = n * n; m, r = 4, 3
    c = pow(1 + n, m, n2) * pow(r, n, n2) % n2
    out = [lab(110, 12, "n = 35")]
    out.append(boxes(30, 22, ["(1+n)ᵐ"], w=64, h=22, size=12, mono=False, hi={0: B})); out.append(lab(104, 37, "·", Gy))
    out.append(boxes(116, 22, ["rⁿ"], w=50, h=22, size=12, mono=False, hi={0: Gy})); out.append(lab(64, 62, "m = 4", B)); out.append(lab(141, 62, "mask, r = 3", Gy))
    out.append(lab(110, 88, f"c = {c}", Rd))
    return pic(*out, h=94)


# ---------------------------------------------------------------- LWE
def lwe_equations():
    out = [lab(110, 12, "s = (3, 5)")]
    rows_ = [("12", "40", "+1"), ("7", "61", "−2"), ("55", "9", "+1")]
    for k, (a1, a2, e) in enumerate(rows_):
        y = 22 + k * 24
        b = (int(a1) * 3 + int(a2) * 5 + int(e.replace("−", "-"))) % 97
        out.append(boxes(30, y, [a1, a2], w=30, h=20, size=12)); out.append(lab(104, y + 15, "→", Gy))
        out.append(boxes(118, y, [str(b)], w=34, h=20, size=12, hi={0: B})); out.append(lab(170, y + 15, e, Rd, anchor="start"))
    out.append(lab(170, 12, "error", Rd, anchor="start"))
    return pic(*out, h=22 + 3 * 24 + 2)


def lwe_add():
    X = lambda v: 14 + v * 48
    out = [L(X(0), 60, X(4), 60, color="#999999", w=1)]
    for k in range(5):
        out.append(L(X(k), 54, X(k), 66, color=Gy, w=1)); out.append(lab(X(k), 82, str(k % 4)))
    for (m, wd, col, y) in ((1, 5, B, 40), (2, 6, G, 40), (3, 11, Rd, 24)):
        out.append(L(X(m) - wd, y, X(m) + wd, y, color=col, w=3))
    out.append(lab(X(1), 32, "1", B)); out.append(lab(X(2), 32, "2", G)); out.append(lab(X(3), 16, "1 + 2", Rd))
    return pic(*out, h=88)


# ---------------------------------------------------------------- zero knowledge
def zk_extract():
    out = [lab(110, 12, "one t, two c")]
    out.append(boxes(20, 22, ["c₁", "s₁"], w=34, h=22, size=12, mono=False, hi={0: B, 1: B}))
    out.append(boxes(132, 22, ["c₂", "s₂"], w=34, h=22, size=12, mono=False, hi={0: G, 1: G}))
    out.append(arrow(56, 52, 96, 72, Gy)); out.append(arrow(164, 52, 124, 72, Gy))
    out.append(boxes(60, 74, ["x = Δs / Δc"], w=100, h=22, size=12, mono=False, hi={0: Rd}))
    return pic(*out, h=102)


def zk_simulate():
    out = [lab(60, 14, "real", B), lab(160, 14, "simulated", G)]
    for k, (a, b) in enumerate((("t = gʳ", "c, s random"), ("c", "t = gˢ y⁻ᶜ"), (Tex("$s = r + cx$"), ""))):
        y = 30 + k * 22
        out.append(lab(60, y + 4, a, B)); out.append(lab(160, y + 4, b, G))
    out.append(lab(110, 104, "identical", Rd))
    return pic(*out, h=110)


def zk_fs():
    out = [boxes(20, 22, ["t"], w=30, h=22, hi={0: B}), lab(64, 37, "→", Gy), boxes(78, 22, ["c = H(t, y, m)"], w=110, h=22, size=12, mono=False, hi={0: O})]
    out.append(arrow(133, 48, 133, 66, Gy)); out.append(boxes(80, 68, ["(t, s)"], w=106, h=22, size=12, mono=False, hi={0: B}))
    out.append(lab(40, 82, "signature", B))
    return pic(*out, h=98)


# ---------------------------------------------------------------- garbled circuits
def gc_ot():
    out = [lab(50, 14, "garbler", B), lab(170, 14, "evaluator", G)]
    out.append(boxes(20, 24, ["L₀"], w=30, h=22, size=12, mono=False, hi={0: B})); out.append(boxes(54, 24, ["L₁"], w=30, h=22, size=12, mono=False, hi={0: B}))
    out.append(boxes(156, 24, ["b = 1"], w=46, h=22, size=12, mono=False, hi={0: G}))
    out.append(L(84, 66, 156, 66, color=Gy, w=1.4, arrow=True)); out.append(lab(120, 60, "OT", Gy))
    out.append(boxes(156, 74, ["L₁"], w=46, h=22, size=12, mono=False, hi={0: Rd}))
    out.append(lab(50, 88, "b unseen", Gy))
    return pic(*out, h=104)


def gc_cost():
    return hbars([("8-bit cmp", 29, B), ("16-bit cmp", 61, G), ("16-bit add", 77, O)], fmt=lambda v: f"{v:g} gates")


# ---------------------------------------------------------------- PSI
def psi_hash():
    out = [boxes(20, 22, [Tex("$H($555-0100$)$")], w=96, h=22, size=12, mono=False, hi={0: B}), lab(126, 37, "sent", Gy, anchor="start")]
    out.append(lab(68, 64, "hash all 10⁴", Rd))
    out.append(arrow(68, 70, 68, 82, Rd)); out.append(boxes(20, 84, ["555-0100"], w=96, h=22, size=12, mono=False, hi={0: Rd})); out.append(lab(126, 99, "found", Rd, anchor="start"))
    return pic(*out, h=112)


# ---------------------------------------------------------------- GSW
def gsw_gadget():
    out = [lab(110, 12, "G⁻¹: bits")]
    out.append(boxes(30, 22, ["13"], w=34, h=22, size=12, hi={0: B})); out.append(lab(80, 37, "→", Gy))
    out.append(boxes(96, 22, list("1011"), w=22, h=22, size=12, hi={i: G for i in range(4)}))
    out.append(lab(140, 62, "1, 2, 4, 8", Gy))
    out.append(lab(110, 86, "0/1: small", G))
    return pic(*out, h=92)


# ---------------------------------------------------------------- NTT Newton inverse
def ntt_newton():
    return hbars([("step 0", 1, B), ("step 1", 2, B), ("step 2", 4, B), ("step 3", 8, B)], fmt=lambda v: f"{v:g} terms")


# ---------------------------------------------------------------- DCT
def dct_makhoul():
    x = ["x₀", "x₁", "x₂", "x₃", "x₄", "x₅"]
    v = ["x₀", "x₂", "x₄", "x₅", "x₃", "x₁"]
    w = 28; x0 = rowx(6, w)
    out = [boxes(x0, 10, x, w=w, mono=False), boxes(x0, 64, v, w=w, mono=False, hi={0: B, 1: B, 2: B, 3: O, 4: O, 5: O})]
    for i, s in enumerate(x):
        j = v.index(s)
        out.append(L(x0 + i * w + w / 2, 34, x0 + j * w + w / 2, 62, color=B if i % 2 == 0 else O, w=1))
    out.append(lab(110, 104, "then one FFT", Gy))
    return pic(*out, h=108)


def dct_jpeg():
    s = 12; out = []
    Q = [[16, 11, 10, 16, 24, 40, 51, 61], [12, 12, 14, 19, 26, 58, 60, 55], [14, 13, 16, 24, 40, 57, 69, 56], [14, 17, 22, 29, 51, 87, 80, 62],
         [18, 22, 37, 56, 68, 109, 103, 77], [24, 35, 55, 64, 81, 104, 113, 92], [49, 64, 78, 87, 103, 121, 120, 101], [72, 92, 95, 98, 112, 100, 103, 99]]
    for i in range(8):
        for j in range(8):
            t = (Q[i][j] - 10) / 111
            shade = int(255 - t * 170)
            out.append(R(60 + j * s, 6 + i * s, s - 1, s - 1, fill=f"#{shade:02x}{shade:02x}ff", stroke="none", sw=0))
    out.append(lab(54, 18, "16", B, anchor="end")); out.append(lab(60 + 8 * s + 6, 6 + 8 * s - 2, "99", B, anchor="start"))
    out.append(lab(110, 6 + 8 * s + 16, "÷ Q, round", Gy))
    return pic(*out, h=6 + 8 * s + 22)


# ---------------------------------------------------------------- Haar
def haar_edges():
    sig = [2] * 8 + [6] * 8
    coef = []
    a = sig[:]
    while len(a) > 1:
        coef = [(a[2 * i] - a[2 * i + 1]) / 2 for i in range(len(a) // 2)] + coef
        a = [(a[2 * i] + a[2 * i + 1]) / 2 for i in range(len(a) // 2)]
    nz = sum(1 for c in coef if c)
    out = [inner(vbars([v for v in sig], h=60, show=False, hi={i: B for i in range(16)}))]
    out.append(lab(110, 82, f"{nz} of 15 nonzero", Rd))
    return pic(*out, h=88)


def haar_image():
    s = 50; x0 = 60; y0 = 8
    out = [R(x0, y0, s, s, fill=LB, stroke=B, sw=1), R(x0 + s, y0, s, s, fill="white", stroke=Gy, sw=0.8), R(x0, y0 + s, s, s, fill="white", stroke=Gy, sw=0.8), R(x0 + s, y0 + s, s, s, fill="white", stroke=Gy, sw=0.8)]
    out.append(lab(x0 + s / 2, y0 + s / 2 + 4, "copy", B)); out.append(lab(x0 + 1.5 * s, y0 + s / 2 + 4, "H")); out.append(lab(x0 + s / 2, y0 + 1.5 * s + 4, "V")); out.append(lab(x0 + 1.5 * s, y0 + 1.5 * s + 4, "D"))
    return pic(*out, h=y0 + 2 * s + 6)


# ---------------------------------------------------------------- vector clocks: Lamport
def vc_lamport():
    ys = [24, 70]; X = lambda t: 34 + t * 36
    out = []
    for k, y in enumerate(ys):
        out.append(L(24, y, 210, y, color="#cccccc", w=1)); out.append(lab(14, y + 4, "PQ"[k], Gy))
    ev = [(0, 0, "1"), (0, 1, "2"), (1, 0, "1"), (1, 2, "3"), (0, 4, "3")]
    out.append(L(X(1), ys[0], X(2), ys[1], color=B, w=1.4, arrow=True))
    for p_, t, v in ev:
        out.append(C(X(t), ys[p_], 4, fill="black", stroke="black")); out.append(lab(X(t), ys[p_] - 9 if p_ == 0 else ys[p_] + 18, v, B))
    out.append(lab(206, 112, "3 vs 3: no order", Rd, anchor="end"))
    return pic(*out, h=116)


def vc_compare():
    w = 30; x0 = 60
    out = [lab(x0 - 6, 23, "V(a)", anchor="end"), boxes(x0, 8, ["1", "1", "0"], w=w), lab(x0 - 6, 53, "V(b)", anchor="end"), boxes(x0, 38, ["2", "1", "1"], w=w, hi={0: B, 2: B})]
    out.append(lab(x0 + 3 * w + 8, 38, "a → b", B, anchor="start"))
    return pic(*out, h=68)


# ---------------------------------------------------------------- CRDTs
def crdt_orset():
    out = [lab(50, 14, "replica 1", Gy), lab(170, 14, "replica 2", Gy)]
    out.append(boxes(20, 22, ["x#a"], w=60, h=22, size=12, mono=False, hi={0: B})); out.append(boxes(140, 22, ["x#a"], w=60, h=22, size=12, mono=False))
    out.append(lab(50, 62, Plain("add → x#b"), G)); out.append(lab(170, 62, "remove #a", Rd))
    out.append(boxes(80, 76, ["x#b"], w=60, h=22, size=12, mono=False, hi={0: G})); out.append(lab(110, 112, "x stays", G))
    return pic(*out, h=116)


def crdt_rga():
    chars = [("H", "1A"), ("i", "2A"), ("!", "3B")]
    out = []
    x = 20
    for k, (c, i) in enumerate(chars):
        out.append(boxes(x, 20, [c], w=40, h=24, hi={0: B if i.endswith("A") else O})); out.append(lab(x + 20, 62, i, Gy))
        x += 60
    out.append(arc(100, 140, 20, h=16, color=O, arrow=True)); out.append(lab(170, 12, "after 2A", O))
    return pic(*out, h=70)


# ---------------------------------------------------------------- Raft
def raft_terms():
    out = []
    terms = [(0, 3, "1", B), (3, 4, "2", Gy), (4, 9, "3", G)]
    for a, b, t, c in terms:
        out.append(R(10 + a * 22, 30, (b - a) * 22 - 2, 22, fill=FILL.get(c, "#eeeeee") if c != Gy else "#eeeeee", stroke=c, sw=1))
        out.append(T(10 + (a + b) / 2 * 22, 45, f"term {t}" if b - a > 1 else t, size=12, color=c))
    out.append(lab(10 + 3.5 * 22, 70, "split vote", Gy)); out.append(lab(110, 14, "time →", Gy))
    return pic(*out, h=76)


def raft_overlap():
    out = []
    for k in range(5):
        x = 22 + k * 40
        inA = k < 3; inB = k >= 2
        col = Rd if inA and inB else B if inA else G
        out.append(node(x, 50, f"s{k + 1}", r=13, size=12, stroke=col))
    out.append(brace(10, 116, 70, "committed", B)); out.append(brace(92, 208, 26, "voters", G, up=True))
    return pic(*out, h=92)


# ---------------------------------------------------------------- k-means++ ratios
def km_ratios():
    return hbars([("random seed", 4.67, Gy), ("k-means++", 1.37, B)], fmt=lambda v: f"{v:g}×")


# ---------------------------------------------------------------- PageRank
def pr_converge():
    d = 0.85
    pts = [(k, d ** k) for k in range(0, 21)]
    return plot([pts], 0, 20, y0=0, y1=1, h=90, colors=(B,), labels=[(14, 0.35, "error ≤ dᵏ", B)])


def pr_personal():
    p = {"me": (110, 56), "a": (50, 24), "b": (170, 24), "c": (50, 92), "d": (190, 96)}
    out = [edge(*p["me"], *p[k], r=13, color="#999999", arrow=True) for k in ("a", "b", "c")]
    out.append(edge(*p["b"], *p["d"], r=13, color="#999999", arrow=True))
    vals = {"me": "", "a": ".2", "b": ".2", "c": ".2", "d": ".05"}
    for k, (x, y) in p.items():
        out.append(node(x, y, vals[k] if k != "me" else "me", r=13, size=12, stroke=Rd if k == "me" else B))
    return pic(*out, h=112)


# ---------------------------------------------------------------- k-d tree
def kd_build():
    pts = [(2, 3), (5, 4), (9, 6), (4, 7), (8, 1), (7, 2)]
    X = lambda p: (14 + p[0] * 19, 112 - p[1] * 14)
    out = [R(14, 14, 190, 98, fill="none", stroke="#999999", sw=1)]
    out.append(L(X((7, 0))[0], 14, X((7, 0))[0], 112, color=B, w=1.6)); out.append(lab(X((7, 0))[0], 10, "x = 7", B))
    out.append(L(14, X((0, 4))[1], X((7, 0))[0], X((0, 4))[1], color=G, w=1.4)); out.append(L(X((7, 0))[0], X((0, 6))[1], 204, X((0, 6))[1], color=G, w=1.4))
    for p_ in pts:
        out.append(C(*X(p_), 3.2, fill="black", stroke="black"))
    return pic(*out, h=118)


def kd_curse():
    return hbars([("d = 2", 22, B), ("d = 4", 72, B), ("d = 8", 903, O), ("d = 16", 19371, Rd)], fmt=lambda v: f"{v:,}", unit=0.0058)


# ---------------------------------------------------------------- flood fill
def ff_conn():
    g = ["#..", ".#.", "..#"]
    s = 22; out = []
    for k, (x0, title) in enumerate(((20, "4-conn"), (130, "8-conn"))):
        for i in range(3):
            for j in range(3):
                on = g[i][j] == "#"
                out.append(R(x0 + j * s, 10 + i * s, s, s, fill=(LB if k == 1 else LR) if on else "white", stroke="#999999", sw=0.6))
        out.append(lab(x0 + 1.5 * s, 10 + 3 * s + 16, title, Rd if k == 0 else B))
    out.append(lab(20 + 1.5 * s, 10 + 3 * s + 32, "3 regions", Rd)); out.append(lab(130 + 1.5 * s, 10 + 3 * s + 32, "1 region", B))
    return pic(*out, h=10 + 3 * s + 38)


def ff_twopass():
    s = 22; x0 = 30
    lbl = [[1, 1, 0, 2, 2], [0, 1, 0, 0, 2], [3, 1, 1, 1, 2]]
    out = []
    for i, r_ in enumerate(lbl):
        for j, v in enumerate(r_):
            col = {1: B, 2: G, 3: O}.get(v)
            out.append(R(x0 + j * s, 10 + i * s, s, s, fill=FILL.get(col, "white") if col else "white", stroke="#999999", sw=0.6))
            if v: out.append(T(x0 + j * s + s / 2, 10 + i * s + 15, str(v), size=12, color=col))
    out.append(lab(x0 + 5 * s + 10, 40, "1 = 3", O, anchor="start"))
    out.append(lab(x0 + 5 * s + 10, 58, "union-find", Gy, anchor="start"))
    return pic(*out, h=10 + 3 * s + 6)



# ---------------------------------------------------------------- Chinese remainder theorem, any moduli
def cr_any():
    X = lambda v: 14 + v * 7.6
    assert [x for x in range(24) if x % 4 == 2 and x % 6 == 4] == [10, 22]
    out = [L(14, 70, 210, 70, color="#999999", w=1)]
    for v in range(0, 26):
        out.append(L(X(v), 67, X(v), 73, color="#cccccc", w=1))
    for v in range(2, 26, 4):
        out.append(C(X(v), 30, 4, fill=B, stroke=B))
    for v in range(4, 26, 6):
        out.append(C(X(v), 50, 4, fill=G, stroke=G))
    for v in (10, 22):
        out.append(L(X(v), 22, X(v), 70, color=Rd, w=1.4, dash=True)); out.append(lab(X(v), 86, str(v), Rd))
    out.append(lab(62, 13, Tex(r"$\equiv 2\ (4)$"), B)); out.append(lab(162, 13, Tex(r"$\equiv 4\ (6)$"), G))
    return pic(*out, h=92)

CUES = {
"polygon-operations": [
    ("the-centroid", po_centroid(), "The $4 \\times 3$ rectangle split into triangles from one point: their centroids weighted by area average to the centroid $(2, 1.5)$."),
    ("area-of-a-union", po_union(), "The union's boundary (blue) is the stretches of each edge that lie inside no other polygon; the shoelace sum over it is the area."),
],
"walsh-hadamard": [
    ("xor-convolution", wh_xorconv(), "XOR convolution: entry $s$ of $f \\circledast g$ sums $f_a g_b$ over $a \\oplus b = s$; the transform turns it into a pointwise product.", "The transform of a single entry"),
    ("the-walsh-spectrum", wh_spectrum(), "The Walsh spectrum of $f = x_1 \\land x_2$: every linear function agrees with it on $3$ of $4$ inputs or $1$, so $|W| = 2$ everywhere.", "Write a Boolean function"),
],
"paillier": [
    ("the-scheme", pa_scheme(), "Toy Paillier with $n = 35$: $m = 4$ goes in the exponent of $1 + n$, multiplied by the random mask $r^n$, all modulo $n^2$.", "Choose two large primes"),
],
"learning-with-errors": [
    ("noisy-linear-equations", lwe_equations(), "Samples $b = \\langle a, s \\rangle + e \\bmod 97$ for $s = (3, 5)$: without the small errors $e$, two samples would give $s$ away."),
    ("adding-and-the-noise-budget", lwe_add(), "Adding ciphertexts adds the messages $1 + 2 = 3$ and their noises; the sum's noise is wider but still inside its slot.", "Ciphertexts add componentwise"),
],
"zero-knowledge": [
    ("why-it-convinces", zk_extract(), "A prover who could answer two challenges for one commitment would reveal $x = (s_1 - s_2)/(c_1 - c_2)$: so answering needs the key.", "Suppose a prover could answer"),
    ("why-it-reveals-nothing", zk_simulate(), "Working backwards from random $c$ and $s$ gives transcripts distributed exactly like real ones, so a transcript teaches nothing."),
    ("signatures-by-fiat-shamir", zk_fs(), "Fiat-Shamir: the challenge becomes $H(t, y, m)$, so $(t, s)$ is a signature on $m$ that anyone holding $y$ can check."),
],
"garbled-circuits": [
    ("oblivious-transfer", gc_ot(), "Oblivious transfer: the evaluator with bit $1$ gets label $L_1$ only, and the garbler never learns which one was taken."),
    ("what-it-costs", gc_cost(), "Gate counts of the demo's circuits: $29$ and $61$ for $8$- and $16$-bit comparison, $77$ for a $16$-bit adder."),
],
"private-set-intersection": [
    ("why-hashes-are-not-enough", psi_hash(), "A hashed phone number is safe only if the space is large: hashing all $10^4$ numbers of an exchange finds it at once."),
],
"gsw-homomorphic": [
    ("ciphertexts-are-matrices", gsw_gadget(), "$G^{-1}$ writes each entry in binary, $13 = 1011_2$: a matrix of $0$s and $1$s that keeps the error small when multiplied.", "The gadget has an inverse"),
],
"number-theoretic-transform": [
    ("newton-for-power-series", ntt_newton(), "Newton for $1/f$: $g \\leftarrow g(2 - fg)$ doubles the number of correct terms each step, $1, 2, 4, 8$."),
],
"discrete-cosine-transform": [
    ("computing-it-with-an-fft", dct_makhoul(), "Makhoul's reordering: the even samples, then the odd ones reversed; one FFT of that and a rotation give the DCT."),
    ("jpeg", dct_jpeg(), "JPEG's luminance quantisation table: high frequencies (bottom right) are divided by larger numbers, up to $121$, and mostly round to $0$."),
],
"haar-wavelet": [
    ("edges-and-noise", haar_edges(), "A step from $2$ to $6$ in $16$ samples: only the details that straddle the jump are nonzero, one at the top level here."),
    ("images-and-smoother-wavelets", haar_image(), "One round on an image: a half-size copy and three detail images, horizontal, vertical and diagonal."),
],
"vector-clocks": [
    ("lamport-clocks", vc_lamport(), "Lamport counters: the message makes $Q$'s event $3$, after $P$'s $2$; but $P$'s later $3$ ties with it, so equal or smaller counts prove no order."),
    ("vector-clocks", vc_compare(), "$V(a) = (1, 1, 0) \\le V(b) = (2, 1, 1)$ in every entry, and they differ: $a$ happened before $b$.", "Every process keeps a vector"),
],
"crdts": [
    ("sets-and-add-wins", crdt_orset(), "Observed-remove set: one replica removes tag $\\#a$ while the other adds $x$ again as $\\#b$; the merge keeps $\\#b$, so $x$ stays."),
    ("text", crdt_rga(), "RGA: each character has an id like $2A$, and an insertion says \"after $2A$\", which stays meaningful whatever others type."),
],
"raft": [
    ("terms-and-elections", raft_terms(), "Terms over time: term $2$ ended in a split vote with no leader, so a new election started term $3$.", "Time is divided into numbered terms"),
    ("why-committed-entries-survive", raft_overlap(), "A committed entry is on a majority (blue) and a winner's voters are a majority (green): they share $s_3$, which refuses a candidate missing the entry.", "A server votes only for a candidate"),
],
"k-means": [
    ("k-means-plus-plus", km_ratios(), "Cost after Lloyd's algorithm against the true clustering: $4.67\\times$ from random seeds, $1.37\\times$ from $k$-means++.", "In the demo's tests"),
],
"pagerank": [
    ("power-iteration", pr_converge(), "Power iteration: the error shrinks by at least $d = 0.85$ per pass, whatever the size of the web; about $170$ passes reach $10^{-12}$."),
    ("personalised-pagerank", pr_personal(), "Jumping back always to one page ranks the others by how easily walks reach them from it: close pages high, far ones low."),
],
"kd-tree": [
    ("splitting-at-medians", kd_build(), "Six points: the median $x = 7$ splits first (blue), then each half at its median $y$ (green)."),
    ("the-curse-of-dimensionality", kd_curse(), "Nodes visited per query among $20{,}000$ uniform points: $22$ in $2$ dimensions, $903$ in $8$, $19{,}371$ (nearly all) in $16$."),
],
"flood-fill": [
    ("a-stack-of-pixels", ff_conn(), "A diagonal line of pixels: with four neighbours it is three separate regions, with eight it is one.", "Which pixels count as connected"),
    ("all-regions-at-once", ff_twopass(), "Two-pass labelling: the first pass gives provisional labels and records that $1$ and $3$ meet; union-find then merges them."),
],
"chinese-remainder": [
    ("any-moduli", cr_any(), "$x \\equiv 2 \\pmod 4$ and $x \\equiv 4 \\pmod 6$: $2 \\equiv 4 \\pmod 2$, so they meet, at $10$ and then every $\\text{lcm} = 12$.", "Two congruences"),
],
}

"""More detailed margin cues, part X2: sections the first pass left without a picture (see cues.py, richlib.py)."""
import math, random
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot, Tex


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- Burrows / misc helpers
def chain(words, y=20, w=None, cols=None):
    out = []; x = 10
    for k, wd in enumerate(words):
        wdt = len(wd) * 7.6 + 12
        c = (cols or [B] * len(words))[k]
        out.append(R(x, y, wdt, 22, fill=FILL.get(c, "white"), stroke=c, sw=1.2, rx=4)); out.append(T(x + wdt / 2, y + 15, wd, size=12, color=c, mono=True))
        x += wdt + 6
    return out


# ---------------------------------------------------------------- predictive text
def pt_trie():
    p = {"": (110, 14), "t": (110, 46), "th": (110, 78), "the": (60, 110), "tha": (160, 110)}
    out = []
    for k in ("t", "th", "the", "tha"):
        out.append(edge(*p[k[:-1]], *p[k], r=10, color="#999999", label=k[-1], lcol=Gy))
    best = {"t": "the", "th": "the", "the": "the", "tha": "that"}
    for k, (x, y) in p.items():
        out.append(node(x, y, "", r=10, stroke=B if k else "black"))
        if k:
            out.append(lab(x + 14, y + 4, best[k], B, anchor="start", mono=True))
    return pic(*out, h=126)


# ---------------------------------------------------------------- min mean cycle
def mmc_ratio():
    vals = [("k = 0", 2.0), ("k = 1", 2.5), ("k = 2", 3.0)]
    return pic(inner(hbars([(n, v, B if v == 3.0 else Gy) for n, v in vals], fmt=lambda v: f"{v:g}")), h=96)


# ---------------------------------------------------------------- partition refinement
def pr_swap():
    a = ["a", "b", "c", "d", "e"]
    w = 30; x0 = rowx(5, w)
    out = [boxes(x0, 18, a, w=w, hi={2: Rd, 4: Rd}), lab(110, 12, "S = {c, e}", Rd)]
    out.append(arc(x0 + 0.5 * w, x0 + 2.5 * w, 40, h=14, color=B, arrow=False, up=False))
    out.append(boxes(x0, 68, ["c", "e", "a", "d", "b"], w=w, hi={0: Rd, 1: Rd}))
    out.append(L(x0 + 2 * w, 62, x0 + 2 * w, 96, color=B, w=2.2))
    out.append(lab(110, 112, "2 swaps", B))
    return pic(*out, h=116)


# ---------------------------------------------------------------- convex hull (monotone chain)
def ch_chain():
    pts = [(0.05, 0.6), (0.2, 0.2), (0.35, 0.45), (0.5, 0.1), (0.65, 0.5), (0.8, 0.25), (0.95, 0.55)]
    X = lambda p: (12 + p[0] * 196, 104 - p[1] * 92)
    def cross(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lower = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    out = [P([X(p) for p in lower], color=B, w=2)]
    for p in pts:
        on = p in lower
        out.append(C(*X(p), 3.6, fill=B if on else Rd, stroke=B if on else Rd))
    out.append(lab(X((0.35, 0.45))[0], X((0.35, 0.45))[1] - 8, "dropped", Rd))
    return pic(*out, h=112)


# ---------------------------------------------------------------- polygon area
def pa_three():
    s = 20; ox, oy = 40, 100
    poly = [(0, 0), (4, 0), (4, 2), (2, 4), (0, 3)]
    X = lambda p: (ox + p[0] * s, oy - p[1] * s)
    out = [P([X(p) for p in poly], color="black", w=1.4, close=True, fill="#eeeeee")]
    A2 = sum(poly[i][0] * poly[(i + 1) % 5][1] - poly[(i + 1) % 5][0] * poly[i][1] for i in range(5))
    out.append(lab(170, 30, f"A = {A2 / 2:g}", B)); out.append(lab(170, 50, "shoelace", Gy))
    q = (1, 2)
    out.append(C(*X(q), 3.5, fill=Rd, stroke=Rd)); out.append(L(*X(q), 212 - 0, X(q)[1], color=Rd, w=1.2, arrow=True))
    out.append(lab(170, 82, "1 crossing: in", Rd))
    return pic(*out, h=108)


# ---------------------------------------------------------------- rectangle union
def ru_sweep():
    rects = [(1, 1, 5, 4), (3, 2, 8, 6), (6, 0, 9, 3)]
    s = 20; ox, oy = 14, 110
    X = lambda x: ox + x * s; Y = lambda y: oy - y * s * 0.9
    out = []
    for (a, b, c, d), col in zip(rects, (B, G, O)):
        out.append(R(X(a), Y(d), (c - a) * s, (d - b) * s * 0.9, fill=FILL[col], stroke=col, sw=1))
    sx = 4
    out.append(L(X(sx), 4, X(sx), oy, color=Rd, w=1.6, dash=True))
    out.append(L(X(sx) + 4, Y(1), X(sx) + 4, Y(6), color=Rd, w=3)); out.append(lab(X(sx) + 8, Y(3.5), "5", Rd, anchor="start"))
    return pic(*out, h=oy + 4)


# ---------------------------------------------------------------- largest rectangle (stack)
def lr_stack():
    h = [2, 1, 5, 6, 2, 3]
    bw = 26; x0 = 30; base = 96; out = []
    for i, v in enumerate(h):
        best = i in (2, 3)
        out.append(R(x0 + i * bw, base - v * 13, bw - 3, v * 13, fill=LR if best else "#dddddd", stroke=Rd if best else "#999999", sw=1))
        out.append(lab(x0 + i * bw + 11, base + 14, str(v)))
    out.append(R(x0 + 2 * bw, base - 5 * 13, 2 * bw - 3, 5 * 13, fill="none", stroke=B, sw=2))
    out.append(lab(x0 + 4 * bw + 6, 30, "5 × 2 = 10", B, anchor="start"))
    out.append(arrow(x0 + 4.5 * bw, 50, x0 + 4.5 * bw, base - 2 * 13 - 4, Gy)); out.append(lab(x0 + 4.5 * bw + 4, 46, "pops", Gy, anchor="start"))
    return pic(*out, h=base + 18)


# ---------------------------------------------------------------- FFT
def fft_values():
    w = 30; x0 = 70
    out = [lab(x0 - 6, 23, "A(ωᵏ)", anchor="end"), boxes(x0, 8, ["3", "1", "−1", "1"], w=w, mono=False),
           lab(x0 - 6, 53, "B(ωᵏ)", anchor="end"), boxes(x0, 38, ["2", "0", "2", "0"], w=w, mono=False),
           lab(x0 - 6, 89, "product", Rd, anchor="end"), boxes(x0, 74, ["6", "0", "−2", "0"], w=w, mono=False, hi={i: Rd for i in range(4)})]
    out.append(lab(x0 + 2 * w, 116, "O(n)", Rd))
    return pic(*out, h=120)


# ---------------------------------------------------------------- counting inversions
def ci_jump():
    # the halves 2 5 8 and 1 6 7: the 1 goes first
    w = 28
    out = [boxes(20, 46, ["2", "5", "8"], w=w, hi={0: Rd, 1: Rd, 2: Rd}), boxes(126, 46, ["1", "6", "7"], w=w, hi={0: B})]
    out.append(arc(126 + w / 2, 10, 44, h=40, color=B, arrow=True)); out.append(lab(76, 10, "1 goes first", B))
    out.append(lab(20 + 1.5 * w, 86, "front half")); out.append(lab(126 + 1.5 * w, 86, "back half"))
    out.append(lab(110, 108, "+3 wrong pairs", Rd))
    return pic(*out, h=114)


# ---------------------------------------------------------------- union-find
def uf_compress():
    before = [(110, 12), (110, 40), (110, 68), (110, 96)]
    out = []
    p1 = [(50, 14), (50, 42), (50, 70), (50, 98)]
    for a, b in zip(p1, p1[1:]):
        out.append(edge(*b, *a, r=9, color="#999999", arrow=True))
    for k, p_ in enumerate(p1):
        out.append(node(*p_, "", r=9, stroke=Rd if k == 3 else "black"))
    out.append(arrow(80, 56, 110, 56, Gy))
    root = (170, 16)
    leaves = [(132, 70), (170, 70), (208, 70)]
    for l in leaves:
        out.append(edge(*l, *root, r=9, color=B, arrow=True))
    out.append(node(*root, "", r=9))
    for k, l in enumerate(leaves):
        out.append(node(*l, "", r=9, stroke=Rd if k == 2 else "black"))
    out.append(lab(150, 102, "all → root", B))
    return pic(*out, h=108)


# ---------------------------------------------------------------- approximation algorithms
def apx_setcover():
    sets = [("S₁", 5, B), ("S₂", 3, G), ("S₃", 2, O)]
    return hbars([(n, v, c) for n, v, c in sets], fmt=lambda v: f"+{v:g} new")


# ---------------------------------------------------------------- Gaussian quadrature
def gq_count():
    out = [lab(110, 14, "n points")]
    out.append(boxes(30, 22, ["x₁", "x₂", "x₃"], w=26, h=22, mono=False, hi={0: Rd, 1: Rd, 2: Rd}))
    out.append(boxes(130, 22, ["w₁", "w₂", "w₃"], w=26, h=22, mono=False, hi={0: B, 1: B, 2: B}))
    out.append(lab(69, 64, "move", Rd)); out.append(lab(169, 64, "weigh", B))
    out.append(lab(110, 90, "degree ≤ 5", Gy))
    return pic(*out, h=96)


# ---------------------------------------------------------------- Poisson disk
def pd_clumps():
    rnd = random.Random(3)
    out = []
    for _ in range(40):
        out.append(C(14 + rnd.random() * 90, 10 + rnd.random() * 90, 2.4, fill=Rd, stroke=Rd))
    pts = []
    tries = 0
    while len(pts) < 40 and tries < 5000:
        tries += 1
        p = (120 + rnd.random() * 90, 10 + rnd.random() * 90)
        if all(math.dist(p, q) > 11 for q in pts):
            pts.append(p)
    for p in pts:
        out.append(C(*p, 2.4, fill=B, stroke=B))
    out.append(lab(59, 116, "random", Rd)); out.append(lab(165, 116, "Poisson disk", B))
    return pic(*out, h=120)


# ---------------------------------------------------------------- low discrepancy
def ld_vdc():
    def vdc(n):
        v, d = 0, 1
        while n:
            d *= 2; v += (n & 1) / d; n >>= 1
        return v
    X = lambda v: 14 + v * 192
    out = [L(14, 40, 206, 40, color="#999999", w=1)]
    for k in range(1, 8):
        v = vdc(k)
        out.append(C(X(v), 40, 4, fill=Rd if k == 7 else B, stroke=Rd if k == 7 else B)); out.append(lab(X(v), 28, str(k), Rd if k == 7 else B))
    out.append(lab(14, 60, "0", anchor="start")); out.append(lab(206, 60, "1", anchor="end"))
    out.append(lab(110, 80, "7 = 111₂ → .111₂", Rd))
    return pic(*out, h=86)


# ---------------------------------------------------------------- modular inverse
def mi_euclid():
    out = [lab(110, 12, "3x + 11y = 1")]
    rows_ = [("11", "0", "1"), ("3", "1", "0"), ("2", "−3", "1"), ("1", "4", "−1")]
    for k, (r, x, y) in enumerate(rows_):
        yy = 20 + k * 18
        col = Rd if k == 3 else None
        out.append(T(60, yy + 13, r, size=12, color=col)); out.append(T(110, yy + 13, x, size=12, color=B if k == 3 else None)); out.append(T(160, yy + 13, y, size=12, color=col))
    out.append(lab(110, 110, "3⁻¹ ≡ 4 (mod 11)", B))
    return pic(*out, h=116)


def mi_all():
    p = 11; inv = [0, 1]
    for i in range(2, p):
        inv.append((-(p // i) * inv[p % i]) % p)
    w = 18; x0 = 34
    out = [lab(x0 - 6, 23, "i", anchor="end"), boxes(x0, 8, [str(i) for i in range(1, p)], w=w, stroke="#ffffff", hi={2: G, 3: B}),
           lab(x0 - 6, 53, "i⁻¹", anchor="end"), boxes(x0, 38, [str(v) for v in inv[1:]], w=w, hi={2: G, 3: B})]
    out.append(lab(110, 82, "3 known, 4 next", B))
    return pic(*out, h=88)


# ---------------------------------------------------------------- stable roommates
def sr_cycle():
    pts = {"A": (40, 26), "B": (180, 26), "C": (180, 96), "D": (40, 96)}
    out = []
    for a, b in (("A", "B"), ("B", "C"), ("C", "D"), ("D", "A")):
        out.append(edge(*pts[a], *pts[b], r=13, color=O, arrow=True, label="2nd", lcol=O))
    for k, (x, y) in pts.items():
        out.append(node(x, y, k, r=13))
    out.append(lab(110, 64, "rotation", O))
    return pic(*out, h=122)


# ---------------------------------------------------------------- auction (intuition)
def auc_prices():
    pts = [(0, 0), (1, 1.2), (2, 1.2), (3, 2.1), (4, 2.6), (5, 2.6)]
    return plot([pts], 0, 5, y0=0, y1=3, h=90, colors=(B,), dots=[(x, y, B) for x, y in pts], labels=[(4, 2.9, "price", B)])


# ---------------------------------------------------------------- b-matching
def bm_copies():
    out = []
    for k, y in enumerate((24, 60, 96)):
        out.append(node(40, y, f"v{'₁₂₃'[k]}", r=12, size=12, stroke=B))
    out.append(lab(40, 120, "b(v) = 3", B))
    for k, y in enumerate((24, 60, 96)):
        out.append(edge(40, y, 170, 60, r=12, color="#999999"))
    out.append(node(170, 60, "u", r=12))
    return pic(*out, h=124)


# ---------------------------------------------------------------- Chinese postman
def cp_match():
    p = {"a": (24, 24), "b": (196, 24), "c": (24, 96), "d": (196, 96)}
    out = [edge(*p["a"], *p["b"], r=12, color="#bbbbbb", label="3", dash=True), edge(*p["c"], *p["d"], r=12, color="#bbbbbb", label="7", dash=True),
           edge(*p["a"], *p["c"], r=12, color=Rd, w=2.2, label="4", dash=True), edge(*p["b"], *p["d"], r=12, color=Rd, w=2.2, label="2", dash=True)]
    for k, (x, y) in p.items():
        out.append(node(x, y, k, r=12, stroke=Rd))
    out.append(lab(110, 64, "4 + 2 = 6", Rd))
    return pic(*out, h=118)


def cp_directed():
    out = []
    p = {"a": (40, 56), "b": (180, 56)}
    out.append(node(40, 56, "+2", r=14, size=12, stroke=Rd)); out.append(node(180, 56, "−2", r=14, size=12, stroke=B))
    out.append(arrow(56, 56, 164, 56, O)); out.append(lab(110, 48, "flow 2", O))
    out.append(lab(40, 90, "in > out", Rd)); out.append(lab(180, 90, "out > in", B))
    return pic(*out, h=100)


# ---------------------------------------------------------------- matrix-tree
def mt_weights():
    p = {1: (30, 30), 2: (110, 30), 3: (70, 96)}
    out = [edge(*p[1], *p[2], r=11, color=B, label="2"), edge(*p[2], *p[3], r=11, color=B, label="3"), edge(*p[1], *p[3], r=11, color=B, label="1", off=-9)]
    for k, (x, y) in p.items():
        out.append(node(x, y, str(k), r=11))
    out.append(lab(170, 40, Tex(r"$2 \cdot 3 + 2 \cdot 1$"), Gy)); out.append(lab(170, 58, Tex(r"$+\ 3 \cdot 1$"), Gy)); out.append(lab(170, 82, Tex("$= 11$"), Rd))
    return pic(*out, h=112)


CUES = {
"predictive-text": [
    ("intuition", pt_trie(), "Each node of the trie remembers the most frequent word through it: after $t$ or $th$ the answer $the$ is waiting there, $tha$ gives $that$."),
],
"min-mean-cycle": [
    ("intuition", mmc_ratio(), "For one vertex, the average cost per extra step from $D_k$ to $D_n$; its worst over $k$, here $3$, is what the formula takes."),
],
"partition-refinement": [
    ("intuition", pr_swap(), "Refining $\\{a, ..., e\\}$ by $S = \\{c, e\\}$: two swaps bring $c$ and $e$ to the front, and the slice splits in two."),
],
"convex-hull": [
    ("intuition", ch_chain(), "The lower chain from left to right: a point that makes the chain turn the wrong way (red) is dropped."),
],
"polygon-area": [
    ("intuition", pa_three(), "One pentagon, three tools: the shoelace sum gives $A = 13$, and a ray from the red point crosses once, so it is inside."),
],
"rectangle-union": [
    ("intuition", ru_sweep(), "At this position the sweep line is covered over length $5$; that length changes only at rectangle edges."),
],
"largest-rectangle": [
    ("intuition", lr_stack(), "Bars $2, 1, 5, 6, 2, 3$: the bar of height $2$ pops $6$ and $5$; the $5$'s rectangle spans two bars, $10$, the largest."),
],
"fft": [
    ("intuition", fft_values(), "In value form, multiplying two polynomials is one product per point, $O(n)$; the FFT converts in $O(n \\log n)$."),
],
"counting-inversions": [
    ("intuition", ci_jump(), "The $1$ jumps ahead of the three people still waiting in the front half. All three are larger."),
],
"union-find": [
    ("intuition", uf_compress(), "Path compression: after one find from the bottom of a chain, every node on the path points straight at the root."),
],
"approximation-algorithms": [
    ("intuition", apx_setcover(), "Greedy set cover takes the set covering the most still-uncovered elements: $5$ new, then $3$, then $2$."),
],
"gaussian-quadrature": [
    ("intuition", gq_count(), "Three points and three weights are six numbers to choose: enough to integrate every polynomial up to degree $5$ exactly."),
],
"poisson-disk": [
    ("intuition", pd_clumps(), "Forty random points clump and leave holes (red); forty with a minimum spacing spread evenly (blue)."),
],
"low-discrepancy": [
    ("intuition", ld_vdc(), "The van der Corput points: $k$ in binary, read backwards after the point; $7 = 111_2$ lands at $0.111_2 = 0.875$, into the largest gap."),
],
"modular-inverse": [
    ("one-inverse", mi_euclid(), "The same steps in a table: every row is $3x + 11y$. In the last one it is $1$, so $x = 4$ is the inverse of $3$.", "Euclid's way"),
    ("all-inverses-up-to-n", mi_all(), "All inverses on the clock with $11$ hours. The one of $4$ comes from the one of $3$, since $11 = 2 \\cdot 4 + 3$.", "Take $4$ on the clock"),
],
"stable-roommates": [
    ("intuition", sr_cycle(), "When people still hold several names, a chain of second choices $A \\to B \\to C \\to D \\to A$ closes into a rotation, and everyone in it moves along."),
],
"auction-algorithm": [
    ("intuition", auc_prices(), "An object's price over the rounds: it only goes up, by each bid's margin plus $\\varepsilon$, so the bidding ends."),
],
"b-matching": [
    ("intuition", bm_copies(), "A vertex with $b(v) = 3$ becomes three copies, each allowed one partner."),
],
"chinese-postman": [
    ("the-algorithm", cp_match(), "Four odd vertices and their distances: the cheapest pairing is $a$-$c$ with $b$-$d$, $4 + 2 = 6$ (against $3 + 7$), and those paths are walked twice.", "Compute shortest paths between all vertices"),
    ("variants", cp_directed(), "Directed: a vertex with $2$ more edges in than out sends its surplus along shortest paths, a minimum-cost flow."),
],
"matrix-tree": [
    ("variants", mt_weights(), "With weights $2, 3, 1$ on a triangle, the determinant sums the products over its three spanning trees: $6 + 2 + 3 = 11$."),
],
}

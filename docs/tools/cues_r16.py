"""Detailed margin cues, part R16: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, random
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot, Plain, Tex


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- Johnson-Lindenstrauss
def jl_hist(k, h=90):
    rnd = random.Random(k); vals = []
    for _ in range(2000):
        vals.append(sum(rnd.gauss(0, 1) ** 2 for _ in range(k)) / k)
    bins = [0] * 30
    for v in vals:
        i = int(v / 3 * 30)
        if 0 <= i < 30: bins[i] += 1
    return bins


def jl_intro():
    out = []
    for k_, col, y0 in ((1, Gy, 50), (20, B, 108)):
        bins = jl_hist(k_); mx = max(bins)
        for i, b in enumerate(bins):
            hgt = b / mx * 40
            out.append(R(14 + i * 6.4, y0 - hgt, 5.6, hgt, fill=FILL.get(col, "#dddddd") if col == B else "#dddddd", stroke=col, sw=0.5))
        out.append(lab(206, y0 - 30, f"k = {k_}", col, anchor="end"))
    X1 = 14 + 10 * 6.4
    out.append(L(X1, 4, X1, 110, color=Rd, w=1, dash=True)); out.append(lab(X1, 122, "1", Rd))
    return pic(*out, h=126)


def jl_one():
    bins = jl_hist(50); mx = max(bins)
    out = []
    for i, b in enumerate(bins):
        hgt = b / mx * 70
        lo, hi = 0.8, 1.2
        col = B if lo * 10 <= i < hi * 10 else Gy
        out.append(R(14 + i * 6.4, 80 - hgt, 5.6, hgt, fill=LB if col == B else "#dddddd", stroke=col, sw=0.5))
    out.append(lab(14 + 10 * 6.4, 96, "|x|² = 1", Rd)); out.append(lab(200, 20, "k = 50", B, anchor="end"))
    return pic(*out, h=100)


# ---------------------------------------------------------------- Montgomery multiplication
def mm_words():
    out = [lab(110, 12, "+a·bᵢ, +m·n")]
    rows_ = [("t", ["3", "7", "2", "0"], {}), ("+m·n", ["…", "…", "…", "6"], {3: B}), ("=", ["4", "1", "0", "0"], {3: G}), ("÷ word", ["", "4", "1", "0"], {})]
    w = 30; x0 = 80
    for k, (nm, items, hi) in enumerate(rows_):
        y = 20 + k * 24
        out.append(lab(x0 - 6, y + 15, nm, anchor="end")); out.append(boxes(x0, y, items, w=w, h=22, size=12, hi=hi, mono=False))
    out.append(lab(x0 + 3.5 * w, 20 + 4 * 24 + 10, "0", G))
    return pic(*out, h=20 + 4 * 24 + 14)


# ---------------------------------------------------------------- Durand-Kerner
def dk_paths():
    roots = [complex(1, 0), complex(-0.5, 0.87), complex(-0.5, -0.87)]
    p = lambda z: z ** 3 - 1
    zs = [1.3 * complex(0.4, 0.9) ** k for k in range(3)]
    hist = [zs[:]]
    for _ in range(10):
        new = []
        for i, z in enumerate(zs):
            d = 1
            for j, w_ in enumerate(zs):
                if i != j: d *= z - w_
            new.append(z - p(z) / d)
        zs = new; hist.append(zs[:])
    X = lambda z: (110 + z.real * 40, 58 - z.imag * 40)
    out = [L(20, 58, 200, 58, color="#eeeeee", w=1), L(110, 4, 110, 112, color="#eeeeee", w=1)]
    cols = [B, G, O]
    for i in range(3):
        out.append(P([X(h[i]) for h in hist], color=cols[i], w=1.4))
        out.append(C(*X(hist[0][i]), 3, fill="white", stroke=cols[i], sw=1.4))
    for r_ in roots:
        out.append(C(*X(r_), 4, fill=Rd, stroke=Rd))
    out.append(lab(206, 20, "z³ = 1", Rd, anchor="end"))
    return pic(*out, h=116)


def dk_stop():
    pts = [(k, max(-15.7, -2 ** (k / 1.6) + 1)) for k in range(0, 12)]
    return plot([pts], 0, 11, y0=-17, y1=1, h=96, colors=(B,), hlines=[-15.7], labels=[(8.5, -13.6, "rounding", Rd)])


# ---------------------------------------------------------------- circles
def ci_tangent():
    c = (70, 58); r = 34; pt = (190, 58)
    d = math.dist(c, pt); ang = math.acos(r / d)
    tx, ty = c[0] + r * math.cos(-ang), c[1] + r * math.sin(-ang)
    out = [C(*c, r, fill="none", stroke="black", sw=1.4), L(*c, tx, ty, color=B, w=1.6), L(tx, ty, *pt, color=Rd, w=1.6), L(*c, *pt, color=Gy, w=1, dash=True)]
    out.append(C(*c, 3, fill="black", stroke="black")); out.append(C(*pt, 3.5, fill=Rd, stroke=Rd))
    out.append(lab(c[0] + 8, c[1] - 18, "r", B)); out.append(lab(130, 40, "√(d² − r²)", Rd, anchor="start")); out.append(lab(130, 74, "d", Gy))
    out.append(f'<path d="M{tx - 6:.1f},{ty + 3:.1f} l4,6 l6,-3" fill="none" stroke="gray" stroke-width="1"/>')
    return pic(*out, h=106)


# ---------------------------------------------------------------- Manhattan distance
def md_diamond():
    s = 14; cx, cy = 70, 56; out = []
    for x in range(-3, 4):
        for y in range(-3, 4):
            d = abs(x) + abs(y)
            col = B if d == 3 else "#dddddd"
            out.append(C(cx + x * s, cy - y * s, 3 if d == 3 else 2, fill=col, stroke=col))
    out.append(C(cx, cy, 4, fill=Rd, stroke=Rd))
    out.append(P([(cx + 3 * s, cy), (cx, cy - 3 * s), (cx - 3 * s, cy), (cx, cy + 3 * s)], color=B, w=1, close=True))
    out.append(lab(160, 40, "d = 3", B))
    out.append(lab(160, 62, "turn 45°:", Gy)); out.append(lab(160, 80, "a square", Gy))
    return pic(*out, h=110)


# ---------------------------------------------------------------- polygon operations
def po_cut():
    poly = [(30, 90), (120, 100), (190, 60), (140, 14), (50, 30)]
    out = [P(poly, color="#999999", w=1.2, close=True)]
    cut_x = 110
    kept = []
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        if a[0] <= cut_x: kept.append(a)
        if (a[0] - cut_x) * (b[0] - cut_x) < 0:
            t = (cut_x - a[0]) / (b[0] - a[0]); kept.append((cut_x, a[1] + t * (b[1] - a[1])))
    out.append(P(kept, color=B, w=1.8, close=True, fill=LB))
    out.append(L(cut_x, 4, cut_x, 112, color=Rd, w=1.4, dash=True))
    for q in kept:
        if q[0] == cut_x:
            out.append(C(*q, 4, fill=Rd, stroke=Rd))
    out.append(lab(cut_x + 6, 110, "cut", Rd, anchor="start"))
    return pic(*out, h=116)


# ---------------------------------------------------------------- Walsh-Hadamard
def wh_matrix():
    H = [[1]]
    for _ in range(2):
        H = [r_ + r_ for r_ in H] + [r_ + [-v for v in r_] for r_ in H]
    s = 22; x0 = 30; out = []
    for i, r_ in enumerate(H):
        for j, v in enumerate(r_):
            out.append(R(x0 + j * s, 8 + i * s, s, s, fill=LB if v > 0 else LR, stroke="#999999", sw=0.6))
            out.append(T(x0 + j * s + s / 2, 8 + i * s + 15, "+" if v > 0 else "−", size=13, color=B if v > 0 else Rd))
    a = [1, 0, 1, 0]; ha = [sum(H[i][j] * a[j] for j in range(4)) for i in range(4)]
    out.append(lab(x0 + 4 * s + 30, 8 + 0 * s + 15, "a", Gy)); out.append(lab(x0 + 4 * s + 64, 8 + 0 * s + 15, "Ha", Gy))
    for i in range(4):
        out.append(lab(x0 + 4 * s + 30, 8 + i * s + 30, str(a[i]))); out.append(lab(x0 + 4 * s + 64, 8 + i * s + 30, str(ha[i]), B))
    return pic(*out, h=8 + 5 * s + 6)


# ---------------------------------------------------------------- Paillier
def pa_add():
    # the locked 3 and the locked 4 of the post, multiplied on the clock with 225 hours, are a locked 7
    assert 53 * 223 % 225 == 119
    out = [boxes(24, 22, ["53"], w=56, h=24, size=13, hi={0: B}), lab(110, 38, "\u00d7", Gy), boxes(140, 22, ["223"], w=56, h=24, size=13, hi={0: G})]
    out += [lab(52, 14, "holds 3", B), lab(168, 14, "holds 4", G), arrow(110, 48, 110, 64, Gy)]
    out += [boxes(82, 66, ["119"], w=56, h=24, size=13, hi={0: Rd}), lab(146, 82, "holds 7", Rd, anchor="start")]
    return pic(*out, h=98)


# ---------------------------------------------------------------- BK-tree
def bk_tree():
    p = {"book": (110, 14), "books": (30, 58), "cake": (110, 58), "boo": (190, 58), "cape": (80, 102), "cart": (140, 102)}
    e = [("book", "books", "1"), ("book", "cake", "4"), ("book", "boo", "1"), ("cake", "cape", "1"), ("cake", "cart", "2")]
    out = []
    for a, b, d in e:
        col = Rd if b == "cake" else "#999999"
        out.append(edge(*p[a], *p[b], r=12, color=col, label=d, lcol=Rd if b == "cake" else Gy))
    for k, (x, y) in p.items():
        wd = len(k) * 7.6 + 10
        col = Rd if k in ("cake", "cape") else "black"
        out.append(R(x - wd / 2, y - 10, wd, 20, fill=LR if col == Rd else "white", stroke=col, sw=1.2, rx=10))
        out.append(T(x, y + 4.5, k, size=12, mono=True, color=col if col == Rd else None))
    out.append(lab(14, 120, "query cape", Rd, anchor="start"))
    return pic(*out, h=124)


# ---------------------------------------------------------------- maximum subarray
def ms_kadane():
    a = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    cur, best, bests, curs = 0, -99, [], []
    for v in a:
        cur = max(v, cur + v); best = max(best, cur); curs.append(cur)
    w = 20; x0 = 30
    out = [lab(x0 - 4, 23, "a", anchor="end"), boxes(x0, 8, [str(v) for v in a], w=w, size=12, hi={i: B for i in range(3, 7)}),
           lab(x0 - 4, 53, "run", anchor="end"), boxes(x0, 38, [str(v) for v in curs], w=w, size=12, hi={6: Rd})]
    out.append(lab(110, 86, "best 6", Rd))
    return pic(*out, h=92)


# ---------------------------------------------------------------- pairwise sums / turnpike
def pw_turnpike():
    pts = [0, 2, 5, 9]
    X = lambda v: 20 + v * 20
    out = [L(X(0), 30, X(9), 30, color="#999999", w=1)]
    for v in pts:
        out.append(C(X(v), 30, 4.5, fill=B, stroke=B)); out.append(lab(X(v), 50, str(v), B))
    out.append(arc(X(0), X(9), 30, h=20, color=Rd)); out.append(lab(X(4.5), 8, "9 = max", Rd))
    ds = sorted(b - a for i, a in enumerate(pts) for b in pts[i + 1:])
    out.append(lab(110, 78, " ".join(map(str, ds)), Gy))
    return pic(*out, h=84)


# ---------------------------------------------------------------- line graphs
def lg_clique():
    v = (56, 60); ends = {"a": (16, 18), "b": (16, 102), "c": (104, 60)}
    out = []
    for k, e in ends.items():
        out.append(edge(*v, *e, r=8, color=[B, G, O]["abc".index(k)], w=2.2, label=k, lcol=[B, G, O]["abc".index(k)]))
        out.append(node(*e, "", r=8))
    out.append(node(*v, "v", r=10, size=12))
    q = {"a": (150, 24), "b": (150, 96), "c": (202, 60)}
    for x, y in (("a", "b"), ("b", "c"), ("a", "c")):
        out.append(edge(*q[x], *q[y], r=11, color=Rd, w=1.6))
    for k, (x, y) in q.items():
        out.append(node(x, y, k, r=11, size=12, stroke=[B, G, O]["abc".index(k)]))
    out.append(arrow(116, 60, 136, 60, Gy))
    return pic(*out, h=116)


# ---------------------------------------------------------------- Dot and Cross Products: Lines and Segments
def dc_crosswise():
    # (3, 1) and (1, 2), crosswise: 3 * 2 - 1 * 1
    out = [boxes(70, 8, ["3", "1"], w=52, h=26, size=15, hi={0: B, 1: Rd}), boxes(70, 64, ["1", "2"], w=52, h=26, size=15, hi={0: Rd, 1: B})]
    out += [L(100, 37, 144, 61, color=B, w=2), L(144, 37, 100, 61, color=Rd, w=2)]
    out += [lab(62, 26, "to", anchor="end"), lab(62, 82, "tree", anchor="end"), lab(122, 110, Plain("6 − 1 = 5, left"), B)]
    return pic(*out, h=116)


def dc_tree():
    # the tree of the post, its nearest place on the path, and the distance 5 / sqrt(10)
    X = lambda x: 24 + x * 58; Y = lambda y: 118 - y * 50
    t = (3 * 1 + 1 * 2) / 10; f = (3 * t, t); assert f == (1.5, 0.5) and abs(math.hypot(1 - f[0], 2 - f[1]) - 5 / math.sqrt(10)) < 1e-12
    out = [L(X(0), Y(0), X(3), Y(1), w=1.8, color="black", arrow=True), L(X(1), Y(2), X(f[0]), Y(f[1]), color=B, w=1.4, dash=True)]
    out += [C(X(1), Y(2), 4.5, fill=G, stroke=G), C(X(f[0]), Y(f[1]), 4, fill=B, stroke=B)]
    out += [lab(X(1) - 9, Y(2) + 5, "tree", G, anchor="end"), lab(X(1.25) + 8, Y(1.25) + 2, "1.58", B, anchor="start"), lab(X(1.5) + 2, Y(0.5) + 19, "halfway", B, anchor="start")]
    return pic(*out, h=130)


# ---------------------------------------------------------------- Montgomery Multiplication
def mg_strike():
    # 36 + 7 + 7 = 50, strike out the zero: 5
    assert (5 * 10 - 36) % 7 == 0
    out = [boxes(x, 24, [t], w=36, h=26, size=15, hi={0: c}) for x, t, c in ((8, "36", B), (66, "7", Gy), (118, "7", Gy))]
    out += [lab(55, 42, "+", size=15), lab(110, 42, "+", size=15), lab(164, 42, "=", size=15), lab(192, 43, "50", Rd, size=17), L(195, 48, 205, 30, color=Rd, w=1.8)]
    return pic(*out, lab(110, 76, Plain("5 is left"), Rd), h=84)


def mg_digits():
    out = []
    for r, (a, b, c) in enumerate((("1520", "+ 0", "152|0"), ("152", "+ 388", "54|0"))):
        y = 26 + r * 34; k, z = c.split("|")
        out += [lab(58, y, a, "black", anchor="end", size=15), lab(66, y, Plain(b), B, anchor="start", size=15), arrow(118, y - 5, 142, y - 5, Gy), lab(176, y, k, "black", anchor="end", size=15), lab(178, y, z, Rd, anchor="start", size=15), L(177, y + 2, 189, y - 12, color=Rd, w=1.6)]
    assert (1520 + 0) / 10 == 152 and (152 + 4 * 97) / 10 == 54
    return pic(*out, h=74)


CUES = {
"dot-and-cross": [
    ("intuition", dc_crosswise(), "You look to $(3, 1)$, and the tree is at $(1, 2)$. Blue minus red is positive, so it is on your left."),
    ("distances", dc_tree(), "The tree is $5 / \\sqrt{10} \\approx 1.58$ from the path. The nearest place is halfway.", "Which place on the path"),
],
"johnson-lindenstrauss": [
    ("intuition", jl_intro(), "The squared length of a unit vector after projection: noisy onto one direction ($k = 1$), tightly near $1$ when averaged over $k = 20$."),
    ("one-length", jl_one(), "With $k = 50$ random normal rows, $|Ax|^2$ falls within $20\\%$ of $|x|^2 = 1$ (blue) almost every time.", "Let"),
],
"montgomery-multiplication": [
    ("intuition", mg_strike(), "Only the remainder modulo $7$ counts, so add $7$ until there is a zero at the end."),
    ("redc", mg_digits(), "One digit after the other. Each time a multiple of $97$ makes the last digit $0$.", "Do it digit by digit."),
    ("word-by-word", mm_words(), "Each step makes the last word zero and strikes it out. The number in the middle stays short."),
],
"durand-kerner": [
    ("intuition", dk_paths(), "Durand-Kerner on $z^3 - 1$ from $1.3$ times the powers of $0.4 + 0.9i$ (open circles): the three guesses push apart and each settles on a root (red)."),
    ("when-to-stop", dk_stop(), "$\\log_{10}$ of the error per iteration: it falls faster and faster, then stops at the rounding floor.", "A guess cannot be closer to a root"),
],
"circles": [
    ("intuition", ci_tangent(), "A tangent from a point at distance $d$: the radius meets it at a right angle, so its length is $\\sqrt{d^2 - r^2}$."),
],
"manhattan-distance": [
    ("intuition", md_diamond(), "The grid points at distance $3$ from the red centre form a diamond; turned by $45°$, it becomes a square."),
],
"polygon-operations": [
    ("intuition", po_cut(), "Cutting a pentagon by a line: keep the corners on one side and add the two points where edges cross the line (red)."),
],
"walsh-hadamard": [
    ("intuition", wh_matrix(), "The $4 \\times 4$ Hadamard matrix of signs; the transform of $a = (1, 0, 1, 0)$ is $(2, 2, 0, 0)$."),
],
"paillier": [
    ("intuition", pa_add(), "Multiply the two locked numbers. The result is locked as well, and it holds the sum."),
],
"bk-tree": [
    ("intuition", bk_tree(), "Query $cape$ within $1$ edit: $d(cape, book) = 4$, so only the child labelled $3..5$ can hold answers; that is $cake$'s branch, and $cape$ is found."),
],
"maximum-subarray": [
    ("intuition", ms_kadane(), "Kadane on $-2, 1, -3, 4, -1, 2, 1, -5, 4$: the run restarts at $4$ and peaks at $6$, the stretch $4, -1, 2, 1$."),
],
"pairwise-sums": [
    ("intuition", pw_turnpike(), "Points $0, 2, 5, 9$ and their six distances; the largest, $9$, fixes the two ends, and each next largest places one more point."),
],
"line-graphs": [
    ("intuition", lg_clique(), "The three edges at one vertex become three dots in the line graph, all joined: a triangle."),
],
}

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


# ---------------------------------------------------------------- Paillier
def pa_add():
    # the locked 3 and the locked 4 of the post, multiplied on the clock with 225 hours, are a locked 7
    assert 53 * 223 % 225 == 119
    out = [boxes(24, 22, ["53"], w=56, h=24, size=13, hi={0: B}), lab(110, 38, "\u00d7", Gy), boxes(140, 22, ["223"], w=56, h=24, size=13, hi={0: G})]
    out += [lab(52, 14, "holds 3", B), lab(168, 14, "holds 4", G), arrow(110, 48, 110, 64, Gy)]
    out += [boxes(82, 66, ["119"], w=56, h=24, size=13, hi={0: Rd}), lab(146, 82, "holds 7", Rd, anchor="start")]
    return pic(*out, h=98)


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


# ---------------------------------------------------------------- BK-Trees: Searching by Edit Distance
def bk_berlin():
    # Berlin on the left, a ring of 490 to 510 km, you and your friend in it
    out = [node(20, 60, "", r=5, stroke="black", fill="black"), lab(8, 84, "Berlin", "black", anchor="start")]
    for q, col, d in ((130, Gy, True), (150, B, False), (170, Gy, True)):
        pts = [(20 + q * math.cos(a), 60 - q * math.sin(a)) for a in [(-20 + k * 4) * math.pi / 180 for k in range(11)]]
        out.append(P(pts, color=col, w=1.6 if col == B else 1.1, dash=d))
    out += [C(170, 60, 20, fill="none", stroke=Rd, sw=1.6), node(170, 60, "", r=4, stroke=B, fill=B), node(178, 48, "", r=4, stroke=Rd, fill=Rd), arrow(28, 60, 162, 60, "#999999"), lab(90, 54, "500", Gy)]
    return pic(*out, lab(196, 64, "you", B, anchor="start"), lab(194, 36, "he", Rd, anchor="start"), h=118)


# ---------------------------------------------------------------- Circles: Intersections, Tangents and Shared Areas
def ci_pond():
    # radius 3, distance 5, string 4
    c = (66, 62); u = 26; r = 3 * u * 0.62; k = 0.62 * u; pt = (c[0] + 5 * k * 1.7, c[1])
    c = (62, 62); s = 27; r = 3 * s * 0.62; d = 5 * s * 0.62 * 1.0; pt = (c[0] + 5 * r / 3, 62); tx, ty = c[0] + r * 0.6, c[1] - r * 0.8
    return pic(C(*c, r, fill=LB, stroke=B, sw=1.4), L(*c, tx, ty, color="black", w=1.6), L(tx, ty, *pt, color=Rd, w=2), L(*c, *pt, color=Gy, w=1, dash=True), C(*c, 3, fill="black"), C(*pt, 4, fill=Rd, stroke=Rd), lab(tx - 22, ty + 28, "3", "black", size=15), lab((tx + pt[0]) / 2 + 8, (ty + pt[1]) / 2 - 8, "4", Rd, size=15), lab((c[0] + pt[0]) / 2, 80, "5", Gy, size=15), lab(pt[0] + 8, 67, "you", Rd, anchor="start"), h=118)


def ci_path():
    # radius 5, distance 3, 4 to either side
    c = (110, 66); u = 10.5; y = 66 - 3 * u
    return pic(C(*c, 5 * u, fill=LB, stroke=B, sw=1.4), L(20, y, 200, y, color="black", w=1.4), L(110 - 4 * u, y, 110 + 4 * u, y, color=Rd, w=3), L(110, y, *c, color=Gy, w=1.4, dash=True), L(*c, 110 + 4 * u, y, color="black", w=1.2), C(*c, 3, fill="black"), lab(100, 54, "3", Gy, size=14), lab(136, 60, "5", "black", size=14), lab(88, y - 6, "4", Rd, size=14), lab(132, y - 6, "4", Rd, size=14), h=122)


def ci_masts():
    # 13, 15, 14 apart: 5 along, 12 up
    k = 7.2; a = (54, 100); b = (54 + 14 * k, 100); m = (54 + 5 * k, 100 - 12 * k)
    return pic(L(*a, *b, color="black", w=1.4), L(*a, *m, color=B, w=1.8), L(*b, *m, color=G, w=1.8), L(m[0], 100, *m, color=Rd, w=1.4, dash=True), C(*m, 4, fill=Rd, stroke=Rd), C(*a, 4, fill=B, stroke=B), C(*b, 4, fill=G, stroke=G), lab(58, 54, "13", B, size=14), lab(136, 54, "15", G, size=14), lab(m[0] + 10, 76, "12", Rd, size=14), lab(72, 116, "5", "black", size=14), lab(122, 116, "9", "black", size=14), h=122)


# ---------------------------------------------------------------- Durand-Kerner: All Roots of a Polynomial
def dk_two():
    # guesses 0 and 4 on the line, chairs at 1 and 2, three rounds
    X = lambda v: 16 + v * 46; out = [L(X(0) - 6, 86, X(4) + 6, 86, color=Gy, w=1.2)]
    for v in range(5): out += [L(X(v), 82, X(v), 90, color=Gy, w=1), lab(X(v), 106, str(v), Rd if v in (1, 2) else Gy, size=14)]
    rows_ = [(0, 4), (0.5, 2.5), (0.875, 2.125), (0.9875, 2.0125)]
    for a, b in zip(rows_, rows_[1:]):
        k = rows_.index(a); y1, y2 = 12 + k * 20, 12 + (k + 1) * 20
        out += [L(X(a[0]), y1, X(b[0]), y2, color=B, w=1.6), L(X(a[1]), y1, X(b[1]), y2, color=G, w=1.6)]
    for k, (p, q) in enumerate(rows_): out += [C(X(p), 12 + k * 20, 4, fill=B, stroke=B), C(X(q), 12 + k * 20, 4, fill=G, stroke=G)]
    return pic(*out, L(X(1), 76, X(1), 86, color=Rd, w=2), L(X(2), 76, X(2), 86, color=Rd, w=2), h=112)


# ---------------------------------------------------------------- Johnson-Lindenstrauss Random Projections
def jl_four():
    # the squares of the four mixtures and their average
    out = []; Y = lambda v: 96 - v * 3.2
    for k, (sg, v) in enumerate((("+ + +", 1), ("+ + −", 9), ("+ − +", 25), ("− + +", 1))): out += [R(20 + k * 48, Y(v), 32, 96 - Y(v), fill=LB, stroke=B, sw=1.4), lab(36 + k * 48, Y(v) - 5, str(v), "black", size=14), lab(36 + k * 48, 113, Plain(sg), Gy)]
    return pic(*out, L(12, Y(9), 208, Y(9), color=Rd, w=1.6, dash=True), lab(206, Y(9) - 5, Plain("average 9"), Rd, anchor="end"), h=120)


# ---------------------------------------------------------------- Manhattan Distance: Farthest Pairs and Spanning Trees
def md_walk():
    # from A (1, 1) to B (4, 5): two ways, both 7 blocks
    s = 24; X = lambda x, y: (44 + (x - 1) * s, 108 - (y - 1) * s); out = []
    for x in range(1, 6): out.append(L(*X(x, 0.7), *X(x, 5.3), color="#dddddd", w=1.2))
    for y in range(1, 6): out.append(L(*X(0.7, y), *X(5.3, y), color="#dddddd", w=1.2))
    out += [P([X(1, 1), X(4, 1), X(4, 5)], color=B, w=2.6), P([X(1, 1), X(1, 2), X(2, 2), X(2, 4), X(3, 4), X(3, 5), X(4, 5)], color=Rd, w=2.6)]
    out += [node(*X(1, 1), "A", r=10), node(*X(4, 5), "B", r=10)]
    return pic(*out, lab(156, 60, Plain("3 + 4 = 7"), "black", anchor="start", size=13), h=122)


# ---------------------------------------------------------------- Maximum Subarray Sum
def ms_drop():
    # after day 2 the past is -1: with it day 3 gives 3, without it 4
    out = [lab(8, 26, "day", Gy, anchor="start"), lab(8, 52, "earned", "black", anchor="start")]
    for k, (d, v) in enumerate((("1", "2"), ("2", "−3"), ("3", "4"))):
        x = 66 + k * 50; out += [lab(x + 18, 26, d, Gy), R(x, 34, 36, 26, fill="#eeeeee" if k < 2 else LB, stroke=Gy if k < 2 else B, sw=1.5), lab(x + 18, 52, v, Gy if k < 2 else B, size=15)]
    out += [brace(66, 152, 66, Plain("−1"), Rd), L(159, 30, 159, 98, color=Rd, w=1.6, dash=True)]
    return pic(*out, lab(184, 88, "begin here", B), h=104)


# ---------------------------------------------------------------- Rebuilding a Set from Its Pairwise Sums
def pw_slip():
    # the ten sums: what the guess and each new parcel explain
    v = [8, 11, 13, 17, 19, 22, 23, 25, 28, 34]; w = 20; x0 = 10
    col = [B] * 3 + [G] * 3 + [O] * 4
    out = [boxes(x0, 12, [str(x) for x in v], w=w, h=26, size=13, hi=dict(enumerate(col)))]
    for a, b, t, c in ((0, 3, "a, b, c", B), (3, 6, "d = 14", G), (6, 10, "e = 20", O)): out.append(brace(x0 + a * w, x0 + b * w, 44, Plain(t), c))
    return pic(*out, h=82)


# ---------------------------------------------------------------- Polygon Cuts, Centroids and Unions
def po_ell():
    # the L, the middles of its two parts, and the balance point outside it
    k = 17; X = lambda p: (40 + p[0] * k, 116 - p[1] * k)
    out = [P([X(p) for p in ((0, 0), (6, 0), (6, 2), (2, 2), (2, 6), (0, 6))], color="black", w=1.6, fill=LB, close=True), L(*X((0, 2)), *X((2, 2)), color=Gy, w=1.2, dash=True)]
    out += [C(*X((3, 1)), 4, fill=B, stroke=B), lab(X((3, 1))[0] + 8, X((3, 1))[1] + 5, "12", B, anchor="start", size=14), C(*X((1, 4)), 4, fill=B, stroke=B), lab(X((1, 4))[0], X((1, 4))[1] - 9, "8", B, size=14)]
    out += [L(*X((3, 1)), *X((1, 4)), color=Gy, w=1.2), C(*X((2.2, 2.2)), 5, fill=Rd, stroke=Rd), lab(X((2.2, 2.2))[0] + 10, X((2.2, 2.2))[1] - 4, "balance", Rd, anchor="start")]
    return pic(*out, h=122)


# ---------------------------------------------------------------- Walsh-Hadamard Transform
def wh_across():
    # from two numbers to sum and difference and back
    out = []
    for y, a, b in ((26, "7", "3"), (92, "10", "4")): out += [C(80, y, 17, fill=LB if y > 50 else "white", stroke=B if y > 50 else "black", sw=1.8), C(144, y, 17, fill="#ffe2d9" if y > 50 else "white", stroke=O if y > 50 else "black", sw=1.8), T(80, y + 6, Plain(a), size=17), T(144, y + 6, Plain(b), size=17)]
    return pic(*out, L(80, 45, 80, 71, color=B, w=2, arrow=True), L(133, 40, 94, 76, color=B, w=2, arrow=True), L(91, 40, 130, 76, color=O, w=2, arrow=True), L(144, 45, 144, 71, color=O, w=2, arrow=True), T(52, 98, Plain("sum"), size=13, color=B, anchor="end"), T(168, 98, Plain("less"), size=13, color=O, anchor="start"), h=116)


def wh_guess():
    # how good each guess is: one long bar gives the machine away
    out = [L(10, 54, 210, 54, color="gray", w=1.2)]
    for k, v in enumerate((6, -8, 5, 8, -6, 40, 7, -5)): out.append(R(18 + k * 24, 54 - max(v, 0), 17, abs(v), fill=B if v == 40 else "#cccccc", stroke="none", sw=0))
    return pic(*out, T(146, 84, Plain("gives it away"), size=13, color=B), h=94)


CUES = {
"walsh-hadamard": [
    ("intuition", wh_across(), "Seven and three become ten and four. Nothing is lost."),
    ("the-walsh-spectrum", wh_guess(), "One long bar is enough, and the machine can be guessed. A good cipher has none."),
],
"polygon-operations": [
    ("intuition", po_ell(), "An L out of cardboard. It balances between the two middles, nearer to the larger part, and that is outside the L."),
],
"pairwise-sums": [
    ("intuition", pw_slip(), "Three numbers for the first three parcels, three more for the fourth, and four for the fifth. All ten are used up."),
],
"maximum-subarray": [
    ("intuition", ms_drop(), "The first two days together are $-1$. Day $3$ is better off without them."),
],
"manhattan-distance": [
    ("intuition", md_walk(), "Two ways from $A$ to $B$. Both have seven blocks, and there are $33$ more."),
],
"circles": [
    ("intuition", ci_pond(), "The string touches the pond at a right angle to the radius. So it is $4$ long."),
    ("a-circle-and-a-line", ci_path(), "The path is $3$ from the middle. It is $4$ to the edge in both directions."),
    ("two-circles", ci_masts(), "Two right triangles with the same height. $5$ km along the line and $12$ km up, the two edges meet."),
],
"bk-tree": [
    ("intuition", bk_berlin(), "He is at most $10$ km from you. So he is between $490$ and $510$ km from Berlin, and all others are out."),
],
"dot-and-cross": [
    ("intuition", dc_crosswise(), "You look to $(3, 1)$, and the tree is at $(1, 2)$. Blue minus red is positive, so it is on your left."),
    ("distances", dc_tree(), "The tree is $5 / \\sqrt{10} \\approx 1.58$ from the path. The nearest place is halfway.", "Which place on the path"),
],
"johnson-lindenstrauss": [
    ("intuition", jl_four(), "Four mixtures of Ann and Ben. Each is noisy, but their average is the right square of the distance, $9$."),
    ("all-pairs", jl_one(), "With $50$ mixtures, nearly every square is within $20\\%$ of the right one (blue)."),
],
"montgomery-multiplication": [
    ("intuition", mg_strike(), "Only the remainder modulo $7$ counts, so add $7$ until there is a zero at the end."),
    ("redc", mg_digits(), "One digit after the other. Each time a multiple of $97$ makes the last digit $0$.", "Do it digit by digit."),
    ("word-by-word", mm_words(), "Each step makes the last word zero and strikes it out. The number in the middle stays short."),
],
"durand-kerner": [
    ("intuition", dk_two(), "Two guests start at $0$ and $4$. After three rounds they are almost on their chairs, $1$ and $2$."),
    ("aberth", dk_paths(), "Three guests for $z^3 - 1$. Two of the chairs are beside the line."),
    ("when-to-stop", dk_stop(), "The error shrinks faster and faster, until only rounding is left.", "Don't wait until the formula gives"),
],
"paillier": [
    ("intuition", pa_add(), "Multiply the two locked numbers. The result is locked as well, and it holds the sum."),
],
"line-graphs": [
    ("intuition", lg_clique(), "Three streets at one crossing become three points that are all joined."),
],
}

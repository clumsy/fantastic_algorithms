"""Detailed margin cues, part R12: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, random
from math import comb
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot, Plain, Tex


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


def bip(left, right, edges, h=None, dy=28, x1=40, x2=180, r=10, lsub=None):
    """a bipartite graph: edges [(i, j, colour, width, dashed)]"""
    out = []
    Lp = [(x1, 14 + k * dy) for k in range(len(left))]; Rp = [(x2, 14 + k * dy) for k in range(len(right))]
    for e in edges:
        i, j, col = e[:3]; wd = e[3] if len(e) > 3 else 1.2; dash = e[4] if len(e) > 4 else False
        out.append(edge(*Lp[i], *Rp[j], r=r, color=col, w=wd, dash=dash))
    for k, t in enumerate(left):
        out.append(node(*Lp[k], t, r=r, size=12))
    for k, t in enumerate(right):
        out.append(node(*Rp[k], t, r=r, size=12))
    return out, (h or 14 + max(len(left), len(right)) * dy - 6)


# ---------------------------------------------------------------- online matching
def om_greedy():
    out, h = bip(["1", "2"], ["a", "b"], [(0, 0, Rd, 2.4), (0, 1, "#bbbbbb"), (1, 0, "#bbbbbb", 1.2, True)])
    out.append(lab(110, h + 14, "2 finds a taken", Rd))
    return pic(*out, h=h + 18)


def om_half():
    out, h = bip(["1", "2", "3"], ["a", "b", "c"], [(0, 1, Rd, 2.4), (1, 2, Rd, 2.4), (0, 0, B, 1.6, True), (1, 1, B, 1.6, True), (2, 2, B, 1.6, True)])
    out.append(lab(110, h + 14, "greedy 2, best 3", Gy))
    return pic(*out, h=h + 18)


# ---------------------------------------------------------------- Micali-Vazirani
def mv_bridge():
    p = {"f1": (30, 104), "a": (60, 66), "s": (90, 28), "t": (130, 28), "b": (160, 66), "f2": (190, 104)}
    out = [edge(*p["f1"], *p["a"], r=10, color=G, w=1.6), edge(*p["a"], *p["s"], r=10, color=G, w=2.6),
           edge(*p["s"], *p["t"], r=10, color=O, w=2.4, label="bridge"), edge(*p["t"], *p["b"], r=10, color=Rd, w=2.6), edge(*p["b"], *p["f2"], r=10, color=Rd, w=1.6)]
    for k, (x, y) in p.items():
        out.append(node(x, y, k[0] if k[0] != "f" else "", r=10, stroke=B if k.startswith("f") else "black"))
    out.append(lab(30, 124, "free", B)); out.append(lab(190, 124, "free", B))
    return pic(*out, h=128)


def mv_flip():
    w = 30; x0 = rowx(6, w)
    out = []
    for k, (y, matched) in enumerate(((20, {1, 3}), (70, {0, 2, 4}))):
        for i in range(6):
            out.append(C(x0 + i * w + w / 2, y, 5, fill="white", stroke="black", sw=1.2))
        for i in range(5):
            m = i in matched
            out.append(L(x0 + i * w + w / 2 + 5, y, x0 + (i + 1) * w + w / 2 - 5, y, color=B if m else "#999999", w=2.6 if m else 1, dash=not m))
    out.append(lab(110, 44, "2 matched"))
    out.append(lab(110, 94, "3 matched", B))
    return pic(*out, h=100)


def mv_ddfs():
    return mv_bridge().replace(">bridge<", ">(s, t)<")


# ---------------------------------------------------------------- b-matching
def bm_intro():
    p = {"u": (40, 56, "u", B, "b=2"), "a": (160, 20, "a"), "b": (160, 56, "b"), "c": (160, 92, "c")}
    out = []
    for k, col in (("a", B), ("b", B), ("c", "#999999")):
        out.append(edge(40, 56, *p[k][:2], r=12, color=col, w=2.4 if col == B else 1))
    for k, v in p.items():
        out.append(node(*v[:2], v[2], r=12, stroke=v[3] if len(v) > 3 else "black"))
    out.append(lab(40, 86, "b(u) = 2", B))
    return pic(*out, h=112)


def bm_gadget():
    out = []
    for k, y in enumerate((30, 70)):
        out.append(node(30, y, f"u{'₁₂'[k]}", r=12, size=12, stroke=B))
    out.append(node(110, 30, "e", r=10, size=12, stroke=O)); out.append(node(110, 70, "e'", r=10, size=12, stroke=O))
    out.append(node(190, 50, "v", r=12, size=12))
    for y in (30, 70):
        out.append(edge(30, y, 110, 30, r=12, r2=10, color="#999999"))
    out.append(edge(110, 30, 110, 70, r=10, color=O)); out.append(edge(110, 70, 190, 50, r=10, r2=12, color="#999999"))
    out.append(lab(8, 104, "b(u) copies", B, anchor="start"))
    return pic(*out, h=110)


# ---------------------------------------------------------------- Chinese postman
def cp_odd():
    p = {"a": (24, 24), "b": (110, 24), "c": (196, 24), "d": (24, 96), "e": (110, 96), "f": (196, 96)}
    e = [("a", "b", "3"), ("b", "c", "2"), ("a", "d", "4"), ("b", "e", "1"), ("c", "f", "5"), ("d", "e", "2"), ("e", "f", "3")]
    deg = {k: sum(k in (x, y) for x, y, _ in e) for k in p}
    out = []
    for x, y, w in e:
        out.append(edge(*p[x], *p[y], r=11, color=Rd if (x, y) == ("b", "e") else "#999999", w=2.4 if (x, y) == ("b", "e") else 1.2, label=w))
    for k, (x, y) in p.items():
        out.append(node(x, y, str(deg[k]), r=11, stroke=Rd if deg[k] % 2 else "black"))
    return pic(*out, h=112)


# ---------------------------------------------------------------- subset convolution / SOS
def sc_sizes():
    out = [lab(110, 14, "S = {0, 1, 2}")]
    rows_ = [("{0} ∪ {1, 2}", "1 + 2 = 3", B), ("{0, 1} ∪ {1, 2}", "2 + 2 ≠ 3", Rd)]
    for k, (a, b, c) in enumerate(rows_):
        out.append(lab(108, 40 + k * 22, a, c, anchor="end")); out.append(lab(116, 40 + k * 22, b, c, anchor="start"))
    return pic(*out, h=74)


# ---------------------------------------------------------------- matrix-tree
def mt_lap():
    p = {1: (24, 20), 2: (84, 20), 3: (84, 80), 4: (24, 80)}
    e = [(1, 2), (2, 3), (3, 4), (4, 1), (1, 3)]
    out = [edge(*p[a], *p[b], r=10, color="#999999") for a, b in e]
    for k, (x, y) in p.items():
        out.append(node(x, y, str(k), r=10))
    Lm = [["2", "−1", "0"], ["−1", "3", "−1"], ["0", "−1", "2"]]
    w = 28; x0 = 116
    for i, r_ in enumerate(Lm):
        out.append(boxes(x0, 18 + i * 22, r_, w=w, h=22, size=12, mono=False, hi={i: B}))
    out.append(lab(x0 + 1.5 * w, 100, "det = 8", Rd))
    return pic(*out, h=106)


# ---------------------------------------------------------------- de Bruijn
def db_cycle():
    seq = "00010111"
    n = 8; cx, cy, r = 70, 58, 40
    out = []
    for k, ch in enumerate(seq):
        t = 2 * math.pi * k / n - math.pi / 2
        out.append(node(cx + r * math.cos(t), cy + r * math.sin(t), ch, r=10, stroke=B if k < 3 else "black"))
    words = [seq[i:] + seq[:i] for i in range(n)]
    words = [w_[:3] for w_ in words]
    for k, wd in enumerate(sorted(words)):
        out.append(lab(150 + (k // 4) * 36, 22 + (k % 4) * 20, wd, B if wd == "000" else Gy, mono=True))
    return pic(*out, h=110)


def db_lyndon():
    lw = ["0", "001", "011", "1"]
    out = []
    x = 14
    cols = [B, G, O, Pu]
    for wd, c in zip(lw, cols):
        wdt = len(wd) * 18
        out.append(boxes(x, 14, list(wd), w=18, h=22, size=12, hi={i: c for i in range(len(wd))}))
        x += wdt + 10
    out.append(lab(110, 62, "0·001·011·1", Gy))
    return pic(*out, h=68)


# ---------------------------------------------------------------- Lucas
def lu_seats(cx, cy, r, chosen, dot=6, off=0):
    """a round table with five seats; the chosen ones are filled"""
    out = C(cx, cy, r, fill="none", stroke="#999999", sw=1)
    for i in range(5):
        a = 2 * math.pi * (i + off) / 5
        out += C(cx + r * math.sin(a), cy - r * math.cos(a), dot, fill=B if i in chosen else "white", stroke=B if i in chosen else "#999999", sw=1.2)
    return out


def lu_tables():
    # 13 people: two tables of five and three chairs; one whole table and one chair are chosen
    out = [lu_seats(44, 42, 26, range(5)), lu_seats(118, 42, 26, ())]
    for i in range(3):
        out.append(C(172 + i * 18, 42, 6, fill=B if i == 0 else "white", stroke=B if i == 0 else "#999999", sw=1.2))
    out += [lab(44, 92, "1 of 2 tables", B, anchor="middle"), lab(180, 92, "1 of 3 chairs", B)]
    return pic(*out, h=98)


def lu_turns():
    # two of five seats, turned by one seat at a time: five different choices
    out = [lu_seats(24 + i * 43, 30, 14, {i % 5, (i + 1) % 5}, dot=4.4) for i in range(5)]
    assert len({frozenset({i % 5, (i + 1) % 5}) for i in range(5)}) == 5
    out.append(lab(110, 70, "one group of 5", B))
    return pic(*out, h=76)


def lu_fives():
    # the fives in 13!, 9! and 4!
    w, x0, out = 14.6, 28, []
    for r, n in enumerate((13, 9, 4)):
        y = 6 + r * 30
        out.append(lab(x0 - 5, y + 15, Plain(f"{n}!"), anchor="end"))
        out.append(boxes(x0, y, [str(v) if v % 5 == 0 else "" for v in range(1, n + 1)], w=w, h=20, size=12, hi={v - 1: Rd for v in range(1, n + 1) if v % 5 == 0}))
    out.append(lab(124, 81, Plain("2 − 1 − 0 = 1"), Rd, anchor="start"))
    return pic(*out, h=96)


# ---------------------------------------------------------------- partition numbers
def pn_row(x, y, n, col, fill, r=6):
    return "".join(C(x + i * (2 * r + 2), y, r, fill=fill, stroke=col, sw=1.2) for i in range(n))


def pn_take():
    # 7 = 4 + 2 + 1: take the pile of 1 away, and any split of the other 6 stones may be left
    out = [pn_row(24, 16, 4, B, LB), pn_row(24, 32, 2, B, LB), pn_row(24, 48, 1, Rd, LR)]
    out += [lab(100, 53, "take 1 away", Rd, anchor="start"), lab(100, 22, "6 are left:", B, anchor="start"), lab(100, 37, "11 ways", B, anchor="start")]
    return pic(*out, h=62)


def pn_cancel():
    # both leave four stones, so both count p(4) = 5 ways, once with plus and once with minus
    out = [pn_row(24, 20, 3, Rd, LR), pn_row(24, 58, 2, Rd, LR), pn_row(24, 74, 1, Rd, LR)]
    out += [lab(82, 25, "4 left: + 5", B, anchor="start"), lab(82, 70, Plain("4 left: \u2212 5"), Rd, anchor="start")]
    return pic(*out, h=88)


def pn_recur():
    p = [1, 1, 2, 3, 5, 7, 11, 15]
    assert p[7] == p[6] + p[5] - p[2] - p[0]
    w = 22; x0 = rowx(8, w)
    out = [boxes(x0, 30, [str(v) for v in p], w=w, hi={6: B, 5: B, 2: Rd, 0: Rd}, sub=[str(i) for i in range(8)])]
    out.append(lab(110, 14, "11+7\u22122\u22121 = 15", Rd))
    return pic(*out, h=74)


# ---------------------------------------------------------------- Knuth-Yao
def ky_vn():
    out = []
    pairs = [("H", "H", Gy, "again"), ("H", "T", B, "out H"), ("T", "H", B, "out T"), ("T", "T", Gy, "again")]
    for k, (a, b, c, t) in enumerate(pairs):
        y = 8 + k * 24
        out.append(boxes(40, y, [a, b], w=22, h=20, size=12, hi={0: c, 1: c} if c == B else {}))
        out.append(lab(100, y + 15, t, c, anchor="start"))
    out.append(lab(206, 56, "q(1−q)", B, anchor="end"))
    return pic(*out, h=8 + 4 * 24 + 2)


# ---------------------------------------------------------------- particle filter
def pf_degeneracy():
    rnd = random.Random(2)
    w = [rnd.random() ** 8 for _ in range(12)]
    s = sum(w); w = [v / s for v in w]
    ess = 1 / sum(v * v for v in w)
    top = max(range(12), key=lambda i: w[i])
    return pic(inner(vbars([round(v, 2) for v in w], hi={top: Rd}, h=96, show=False)), lab(212, 14, f"ESS ≈ {ess:.1f}", Rd, anchor="end"), h=96)


# ---------------------------------------------------------------- coupling from the past
def cftp():
    rnd = random.Random(4)
    T_ = 12; hi, lo = 5, 0; tops, bots = [hi], [lo]
    for t in range(T_):
        u = rnd.random()
        step = 1 if u < 0.5 else -1
        hi = min(5, max(0, hi + step)); lo = min(5, max(0, lo + step))
        tops.append(hi); bots.append(lo)
    X = lambda t: 14 + t * 16; Y = lambda v: 96 - v * 16
    out = [P([(X(t), Y(v)) for t, v in enumerate(tops)], color=Rd, w=1.8), P([(X(t), Y(v)) for t, v in enumerate(bots)], color=B, w=1.8)]
    meet = next(t for t in range(T_ + 1) if tops[t] == bots[t])
    out.append(C(X(meet), Y(tops[meet]), 4.5, fill="black", stroke="black"))
    out.append(lab(X(meet), Y(tops[meet]) + 18, "meet", None))
    out.append(lab(X(0) + 2, 12, "top", Rd, anchor="start")); out.append(lab(X(0) + 2, 112, "bottom", B, anchor="start"))
    return pic(*out, h=116)


# ---------------------------------------------------------------- Moser-Tardos
def mt_resample():
    out = []
    clauses = [("x₁ ∨ x₂ ∨ ¬x₃", Gy), ("¬x₂ ∨ x₄ ∨ x₅", Rd), ("x₃ ∨ ¬x₅ ∨ x₆", Gy)]
    for k, (c, col) in enumerate(clauses):
        y = 10 + k * 24
        out.append(R(20, y, 130, 20, fill=LR if col == Rd else "white", stroke=col, sw=1.2))
        out.append(T(85, y + 14, c, size=12, color=col if col == Rd else None))
    out.append(lab(160, 39, "false", Rd, anchor="start"))
    out.append(lab(110, 96, "redraw x₂ x₄ x₅", B))
    return pic(*out, h=102)


def mt_lll():
    p = {"C": (110, 56)}
    out = []
    nb = [(40, 24), (180, 24), (40, 90), (180, 90)]
    for x, y in nb:
        out.append(edge(110, 56, x, y, r=14, r2=10, color="#999999"))
        out.append(node(x, y, "", r=10))
    out.append(node(110, 56, "C", r=14, stroke=B))
    out.append(lab(110, 112, "d = 4, p = 2⁻ᵏ", Gy))
    return pic(*out, h=116)


# ---------------------------------------------------------------- Exact Sampling from Random Bits (Knuth-Yao)
def ky_five():
    # three tosses give eight equal results; five are answers, three are kept and doubled
    w = 24; x0 = 14
    out = [boxes(x0, 12, [str(k) for k in range(8)], w=w, h=24, size=14, hi={k: B if k < 5 else O for k in range(8)}), brace(x0, x0 + 5 * w, 42, "done", B), brace(x0 + 5 * w, x0 + 8 * w, 42, "keep", O)]
    x1 = x0 + w; out += [arrow(x0 + 6.5 * w, 70, x0 + 5.5 * w, 88, O), boxes(x1, 92, [str(k) for k in range(6)], w=w, h=24, size=14, hi={k: B if k < 5 else Rd for k in range(6)})]
    return pic(*out, lab(x1 + 6 * w + 6, 109, "again", Rd, anchor="start"), h=122)


# ---------------------------------------------------------------- Subset Transforms and Fast Subset Convolution
def sos_kitchen():
    # eggs and flour: the four baskets, two rounds, 1 3 4 10
    p = {"": (110, 100, "1"), "e": (44, 60, "3"), "f": (176, 60, "4"), "ef": (110, 20, "10")}; out = []
    for a, b, col in (("", "e", B), ("f", "ef", B), ("", "f", Rd), ("e", "ef", Rd)): out.append(edge(p[a][0], p[a][1], p[b][0], p[b][1], r=17, color=col, arrow=True))
    for k, (x, y, v) in p.items(): out.append(node(x, y, v, r=15, size=15))
    return pic(*out, lab(134, 116, "empty", Gy, anchor="start"), lab(44, 90, "eggs", B), lab(176, 90, "flour", Rd), lab(134, 18, "both", Gy, anchor="start"), h=124)


# ---------------------------------------------------------------- Maximum Weight Matching (Weighted Blossom)
def wm_prices():
    # the prices of the four players and the games they cover: 2, 3 and 2
    out = []; p = ("0.5", "1.5", "1.5", "0.5")
    for i in range(4): out += [R(8 + i * 54, 44, 42, 28, fill=LB, stroke=B, rx=6), lab(29 + i * 54, 64, p[i], B, size=15), lab(29 + i * 54, 34, ("Ann", "Bob", "Cleo", "Dan")[i], "black")]
    for i, w in enumerate(("2", "3", "2")): out += [P([(32 + i * 54, 80), (32 + i * 54, 88), (80 + i * 54, 88), (80 + i * 54, 80)], color=Rd if i != 1 else "#999999", w=1.8), lab(56 + i * 54, 106, w, Rd if i != 1 else Gy, size=15)]
    return pic(*out, h=112)


def wm_three():
    # three friends: a common price of 1 instead of one half each
    p = [(110, 24), (70, 88), (150, 88)]; out = [C(110, 64, 58, fill="none", stroke=B, sw=1.6, dash=True)]
    out += [L(*p[i], *p[(i + 1) % 3], color="#999999", w=1.6) for i in range(3)] + [node(x, y, "0", r=12, size=14) for x, y in p]
    return pic(*out, lab(110, 72, "1", B, size=18), h=126)


# ---------------------------------------------------------------- Berlekamp-Massey
def bm_miss():
    # at 41 the rule says 39; at 11 the old one said 9: both miss by 2
    out = [lab(70, 16, "says", Gy), lab(116, 16, "comes", Gy), lab(168, 16, "misses", Gy)]
    for k, (t, a, b, col) in enumerate((("old", "9", "11", Rd), ("new", "39", "41", Rd), ("mixed", "41", "41", B))):
        y = 24 + k * 30; out += [lab(44, y + 18, t, anchor="end"), boxes(52, y, [a, b], w=44, h=26, size=15, mono=False), lab(168, y + 18, "2" if col == Rd else "0", col, size=16)]
    return pic(*out, h=118)


# ---------------------------------------------------------------- Gaussian Quadrature
def gq_field():
    # a field with the width 1 + x^2, measured at -0.577 and 0.577
    X = lambda x: 110 + x * 84; Y = lambda v: 98 - v * 38; t = 3 ** -0.5
    out = [P([(X(-1), Y(0))] + [(X(k / 20), Y(1 + (k / 20) ** 2)) for k in range(-20, 21)] + [(X(1), Y(0))], color=B, w=2, fill=LB, close=True)]
    for x in (-t, t): out += [L(X(x), Y(0), X(x), Y(1 + x * x), color=Rd, w=2.4), C(X(x), Y(1 + x * x), 4, fill=Rd, stroke=Rd)]
    return pic(*out, lab(X(-t), 116, Plain("\u22120.577"), Rd), lab(X(t), 116, "0.577", Rd), h=122)


CUES = {
"gaussian-quadrature": [
    ("intuition", gq_field(), "The two red widths are both $1\\frac13$. Together they give exactly the size of the field."),
],
"berlekamp-massey": [
    ("intuition", bm_miss(), "The old rule and the new one have both missed by $2$. Mixed together the misses cancel."),
],
"weighted-matching": [
    ("intuition", wm_prices(), "The prices of neighbours add up to the mark of their game. The two red games are worth as much as all prices together."),
    ("three-friends", wm_three(), "The three name a price of $1$ together, and each of them alone asks for nothing.", "So the rule needs an addition."),
],
"online-matching": [
    ("intuition", om_greedy(), "Vertex $1$ arrives and takes $a$; then $2$, whose only neighbour is $a$, finds it gone. Shuffling the seats first limits that loss."),
    ("greedy-gets-half", om_half(), "Greedy's edges (red) touch every edge of the best matching (blue dashed); each red edge touches at most two, so greedy gets at least half.", "Greedy never leaves an arriving vertex"),
],
"micali-vazirani": [
    ("intuition", mv_bridge(), "Two searches climb from the free vertices and meet at the bridge $s$-$t$; the path through it is a shortest augmenting path."),
    ("phases", mv_flip(), "Flipping an augmenting path swaps matched and unmatched edges: $2$ matched edges become $3$.", "An augmenting path runs between two unmatched"),
    ("double-depth-first-search", mv_ddfs(), "From the bridge $(s, t)$, a green search from $s$ and a red one from $t$ step down towards two different free vertices.", "For a bridge"),
],
"b-matching": [
    ("introduction", bm_intro(), "With $b(u) = 2$, vertex $u$ may take two of its three edges (blue)."),
    ("size-and-alternatives", bm_gadget(), "The gadget: $b(u)$ copies of $u$, and each edge becomes a path through two new vertices, so ordinary matching solves it.", "The gadget graph has"),
],
"chinese-postman": [
    ("intuition", cp_odd(), "Degrees at each corner: $b$ and $e$ are odd, so a closed walk must repeat a path between them; here the edge $b$-$e$ of length $1$."),
],
"subset-convolution": [
    ("intuition", sos_kitchen(), "How many recipes each basket allows. First the blue arrows for the eggs, then the red ones for the flour."),
    ("fast-subset-convolution", sc_sizes(), "If the sizes add up to the size of the basket, nothing is in both parts.", "The trick is the size."),
],
"matrix-tree": [
    ("intuition", mt_lap(), "A $4$-cycle with one diagonal: its Laplacian with row and column $1$ struck out has determinant $8$, its number of spanning trees."),
],
"de-bruijn": [
    ("intuition", db_cycle(), "The cycle $00010111$: reading three bits at each position gives all eight words $000..111$, each once."),
    ("lyndon-words", db_lyndon(), "The Lyndon words whose length divides $3$, in order: $0, 001, 011, 1$; joined, they make the de Bruijn sequence.", "A Lyndon word is a nonempty word"),
],
"lucas-theorem": [
    ("intuition", lu_tables(), "Thirteen people, six tickets. Only choices with whole tables are left: $2 \\cdot 3 = 6$ ways."),
    ("whole-tables", lu_turns(), "Two of the five seats, turned by one seat at a time. After five turns the first choice is back.", "Choices that split a table"),
    ("counting-the-carries", lu_fives(), "The fives in $13!$, $9!$ and $4!$. One of them is in neither part, and that is the carry.", "Why carries?"),
],
"partition-numbers": [
    ("intuition", pn_take(), "The split $4 + 2 + 1$. Without its pile of $1$, six stones are left, and they can be split in $11$ ways."),
    ("seven-stones", pn_cancel(), "A pile of $3$, or piles of $2$ and $1$: four stones are left both times. One is added, the other subtracted.", "Two that cancel"),
    ("the-rule", pn_recur(), "The ways for $0$ to $7$ stones. For $7$, go back by $1$ and $2$ and add, then by $5$ and $7$ and subtract.", "and you stop when there are no stones left"),
],
"knuth-yao": [
    ("intuition", ky_five(), "One of five. The three results that are left over are doubled with one more toss, and five of the six are answers."),
    ("a-fair-bit-from-a-biased-coin", ky_vn(), "The two blue rows are equally likely, however bent the coin is."),
],
"particle-filter": [
    ("resampling-and-degeneracy", pf_degeneracy(), "Twelve particles after a few steps without resampling: two carry almost all the weight, and the effective sample size $1/\\sum w_i^2$ is about $3$ of $12$."),
],
"coupling-from-the-past": [
    ("intuition", cftp(), "A walk on $0..5$ from the top and from the bottom with the same coin flips: once they meet, every start between them has met too."),
],
"moser-tardos": [
    ("intuition", mt_resample(), "The middle clause is false, so its three variables $x_2, x_4, x_5$ are drawn again at random."),
    ("the-local-lemma", mt_lll(), "Each clause fails with chance $p = 2^{-k}$ and shares variables with at most $d$ others; if $ep(d + 1) \\le 1$, resampling ends quickly.", "Take a formula in conjunctive normal form"),
],
}

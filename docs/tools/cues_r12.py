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


# ---------------------------------------------------------------- Micali-Vazirani
def mv_bridge():
    p = {"f1": (30, 104), "a": (60, 66), "s": (90, 28), "t": (130, 28), "b": (160, 66), "f2": (190, 104)}
    out = [edge(*p["f1"], *p["a"], r=10, color=G, w=1.6), edge(*p["a"], *p["s"], r=10, color=G, w=2.6),
           edge(*p["s"], *p["t"], r=10, color=O, w=2.4, label="bridge"), edge(*p["t"], *p["b"], r=10, color=Rd, w=2.6), edge(*p["b"], *p["f2"], r=10, color=Rd, w=1.6)]
    for k, (x, y) in p.items():
        out.append(node(x, y, k[0] if k[0] != "f" else "", r=10, stroke=B if k.startswith("f") else "black"))
    out.append(lab(30, 124, "free", B)); out.append(lab(190, 124, "free", B))
    return pic(*out, h=128)


# ---------------------------------------------------------------- subset convolution / SOS
def sc_sizes():
    out = [lab(110, 14, "S = {0, 1, 2}")]
    rows_ = [("{0} ∪ {1, 2}", "1 + 2 = 3", B), ("{0, 1} ∪ {1, 2}", "2 + 2 ≠ 3", Rd)]
    for k, (a, b, c) in enumerate(rows_):
        out.append(lab(108, 40 + k * 22, a, c, anchor="end")); out.append(lab(116, 40 + k * 22, b, c, anchor="start"))
    return pic(*out, h=74)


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


# ---------------------------------------------------------------- b-Matching
def bm_twice():
    # Ann with two games becomes two Anns with one each
    out = [C(34, 56, 17, fill=LB, stroke=B, sw=1.8), lab(34, 61, "Ann", B, size=13), L(50, 48, 82, 32, color=Gy), L(50, 64, 82, 80, color=Gy), arrow(94, 56, 124, 56)]
    for y in (32, 80): out += [C(150, y, 17, fill=LB, stroke=B, sw=1.8), lab(150, y + 5, "Ann", B, size=13), L(167, y, 204, y, color=Gy)]
    return pic(*out, lab(34, 98, Plain("two games"), Gy), lab(150, 118, Plain("one each"), Gy), h=124)


# ---------------------------------------------------------------- Chinese Postman Problem
def cp_odd():
    # two streets: in and out. three streets: in, out, in again
    out = [L(16, 50, 48, 50, color=B, w=2), arrow(70, 50, 98, 50, B, w=2), C(59, 50, 11), L(128, 50, 156, 50, color=B, w=2), arrow(180, 50, 206, 50, B, w=2), L(168, 92, 168, 62, color=O, w=2.4), C(168, 50, 11)]
    return pic(*out, lab(59, 24, Plain("in and out"), B), lab(168, 24, Plain("in and out"), B), lab(160, 88, Plain("in, and then?"), O, anchor="end"), h=102)


# ---------------------------------------------------------------- Coupling from the Past
def cftp_frogs():
    # two frogs, the same coin: after heads both are on the warm stone
    out = []
    for x, a, b in ((26, True, True), (134, False, True)):
        for k, (y, name, on, c) in enumerate(((30, "cold", a, B), (82, "warm", b, O))):
            out += [f'<ellipse cx="{x + 30}" cy="{y + 12}" rx="28" ry="9" fill="#eeeeee" stroke="#999999" stroke-width="1.2"/>']
            if on: out.append(C(x + 30 - (8 if (x > 100) else 0), y, 7, fill=FILL[c] if x < 100 else FILL[O], stroke=c if x < 100 else O, sw=1.8))
            if on and x > 100: out.append(C(x + 38, y, 7, fill=LB, stroke=B, sw=1.8))
            out.append(lab(x + 30, y + 35, name, Gy))
    return pic(*out, arrow(92, 62, 126, 62), lab(109, 52, "heads", "black"), h=122)


# ---------------------------------------------------------------- De Bruijn Sequences
def db_over():
    # 1234 and 2345 share three keys
    out = []
    for i, c in enumerate("12345"): out += [R(30 + i * 32, 40, 32, 30, fill="white", stroke="#999999"), lab(46 + i * 32, 61, c, "black", size=17)]
    return pic(*out, brace(30, 158, 34, None, B, up=True), brace(62, 190, 76, None, O), lab(94, 20, Plain("one code"), B), lab(126, 102, Plain("the next one"), O), h=110)


# ---------------------------------------------------------------- Matrix-Tree Theorem
def mt_two_piles():
    # the road between A and B: left out, or A and B become one village
    def net(x0, ab, merged):
        P = {"A": (x0, 22), "B": (x0 + 44, 22), "C": (x0 + 44, 66), "D": (x0, 66)}
        if merged: P["A"] = P["B"] = (x0 + 22, 22)
        out = [L(*P[a], *P[b], color="black", w=1.6) for a, b in ("BC", "CD", "DA", "AC")] if not merged else [L(x0 + 16, 22, x0, 66, w=1.6), L(x0, 66, x0 + 44, 66, w=1.6), P_(x0)]
        if ab: out.append(L(*P["A"], *P["B"], color=O, w=2, dash=True))
        for k, (x, y) in P.items():
            if merged and k == "B": continue
            out += [R(x - 18, y - 12, 36, 24, fill="#ffe2d9", stroke=O, sw=1.6, rx=12), lab(x, y + 5, Plain("AB"), O, size=14)] if merged and k == "A" else [C(x, y, 11, fill="white", stroke="black"), lab(x, y + 5, Plain(k), "black", size=13)]
        return out
    def P_(x0): return L(x0 + 24, 22, x0 + 40, 66, w=1.6) + L(x0 + 32, 22, x0 + 50, 62, w=1.6)
    return pic(*net(22, True, False), *net(146, False, True), lab(44, 98, "3 plans", Gy, size=14), lab(168, 98, "5 plans", Gy, size=14), h=106)


# ---------------------------------------------------------------- Micali-Vazirani Matching
def mv_down():
    # two walkers on a mountain: two separate ways, or one place both have to pass
    out = []
    for x0, meet in ((56, False), (164, True)):
        a = [(x0, 12), (x0 - 24, 36), (x0 if meet else x0 - 30, 62), (x0 - 24 if not meet else x0, 92)]
        b = [(x0, 12), (x0 + 24, 36), (x0 if meet else x0 + 30, 62), (x0 + 24 if not meet else x0, 92)]
        out += [P(a[:3] if meet else a, color=B, w=2.6), P(b[:3] if meet else b, color=O, w=2.6)]
        if meet: out += [L(x0, 62, x0, 92, color="#999999", w=1.6, dash=True), C(x0, 62, 8, fill=FILL.get(Pu, "white"), stroke=Pu, sw=2)]
        else: out += [C(*a[3], 5, fill=B, stroke=B), C(*b[3], 5, fill=O, stroke=O)]
        out.append(C(x0, 12, 4, fill="black"))
    return pic(*out, h=102)


# ---------------------------------------------------------------- Moser-Tardos and the Local Lemma
def mot_dies_out():
    # complaints after each round: every one that is settled brings less than one new one
    out = [L(16, 90, 206, 90, w=1.4)]
    for i, n in enumerate((5, 4, 4, 2, 1, 0)):
        for j in range(n): out.append(C(32 + i * 30, 80 - j * 15, 5.5, fill=O if j == n - 1 else "#ffe2d9", stroke=O))
    return pic(*out, h=98)


# ---------------------------------------------------------------- Online Bipartite Matching by Ranking
def om_two_doors():
    # the first guest likes both rooms, the second only one: the wrong key for the first leaves nothing
    out = []
    for x0, ok in ((14, False), (124, True)):
        a, b = (0, 1) if ok else (1, None)
        for g in (0, 1):
            for r in (0, 1):
                if g == 1 and r == 0: continue
                got = (g == 0 and r == a) or (g == 1 and r == b); out.append(L(x0 + 12, 24 + g * 44, x0 + 62, 24 + r * 44, color=(B if ok else O) if got else "#bbbbbb", w=3 if got else 1.2, dash=not got))
        for g in (0, 1): out += [C(x0 + 10, 24 + g * 44, 11, fill="white", stroke="black"), lab(x0 + 10, 29 + g * 44, str(g + 1), "black", size=14)]
        for r in (0, 1): out.append(R(x0 + 62, 13 + r * 44, 20, 22, fill="#ffe2d9" if r == 0 else LB, stroke="black"))
    return pic(*out, h=92)


# ---------------------------------------------------------------- Particle Filter
def pf_copies():
    # how well four toys fit, and how many copies each of them gets
    out = [L(14, 58, 206, 58, w=1.4)]
    for x, h, n in ((38, 3, 0), (84, 26, 2), (132, 38, 2), (184, 3, 0)):
        out.append(R(x - 13, 58 - h, 26, h, fill=LB if n else "#dddddd", stroke=B if n else "#999999", sw=1.4))
        for k in range(n): out += [L(x, 62, x - 9 + k * 18, 76, color=B, w=1.4), C(x - 9 + k * 18, 82, 6, fill=B, stroke=B)]
    return pic(*out, h=94)


CUES = {
"particle-filter": [
    ("intuition", pf_copies(), "How well four toys fit, and below it their copies. The two at the edge have none."),
],
"online-matching": [
    ("intuition", om_two_doors(), "On the left the first guest got the only room that the second one likes. On the right both have one."),
],
"moser-tardos": [
    ("intuition", mot_dies_out(), "Each column is a round, and each dot a complaint. One is settled each time, and less than one new one comes."),
],
"micali-vazirani": [
    ("intuition", mv_down(), "On the left both get down separately. On the right there is a place that both have to pass."),
],
"matrix-tree": [
    ("intuition", mt_two_piles(), "Without the road from A to B there are three plans, and with it five. Then A and B are like one village."),
],
"de-bruijn": [
    ("intuition", db_over(), "Five keys try two codes, because the end of the first is the beginning of the second."),
],
"coupling-from-the-past": [
    ("intuition", cftp_frogs(), "Two frogs and one coin. After heads both sit on the warm stone, and it no longer matters where they began."),
],
"chinese-postman": [
    ("intuition", cp_odd(), "With two streets you come in and go out. With three you come in a second time, and there is no way out."),
],
"b-matching": [
    ("intuition", bm_twice(), "Ann may play two games. So invite two Anns, and let each of them play once."),
],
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
"subset-convolution": [
    ("intuition", sos_kitchen(), "How many recipes each basket allows. First the blue arrows for the eggs, then the red ones for the flour."),
    ("fast-subset-convolution", sc_sizes(), "If the sizes add up to the size of the basket, nothing is in both parts.", "The trick is the size."),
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
}

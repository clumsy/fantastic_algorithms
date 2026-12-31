"""Detailed margin cues, part R3: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math
from richlib import (pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import Plain, C, L, R, P, T, W, plot, Tex


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- Lyndon
def lyndon_split():
    s = "banana"
    facs = ["b", "an", "an", "a"]
    w = 26; x0 = rowx(6, w); out = []; k = 0
    cols = [B, G, G, O]
    for f, c in zip(facs, cols):
        out.append(boxes(x0 + k * w, 14, list(f), w=w, hi={i: c for i in range(len(f))}))
        k += len(f)
    out.append(lab(110, 60, Tex(r"b $\ge$ an $\ge$ an $\ge$ a")))
    return pic(*out, h=68)


def lyndon_rotation():
    s = "cabab"
    rots = sorted((s[i:] + s[:i], i) for i in range(len(s)))
    out = []
    for r, (t, i) in enumerate(rots[:3]):
        y = 6 + r * 24
        out.append(boxes(60, y, list(t), w=20, h=20, size=12, hi={j: B for j in range(5)} if r == 0 else {}))
        out.append(lab(52, y + 15, f"i={i}", B if r == 0 else Gy, anchor="end"))
    out.append(lab(170, 21, "least", B, anchor="start"))
    return pic(*out, h=6 + 3 * 24 + 2)


# ---------------------------------------------------------------- Manacher's Algorithm
def man_copy():
    # RACECAR: what is known on the left of the E is known on the right
    out = []
    for i, x in enumerate("RACECAR"):
        c = B if i > 3 else Rd if i == 3 else "black"
        out += [R(12 + i * 28, 40, 28, 30, fill=LB if i > 3 else "white", stroke="#999999"), lab(26 + i * 28, 61, x, c, size=17)]
    for k, h in ((1, 14), (2, 26), (3, 38)): out.append(P([(110 + math.copysign(28 * k * abs(t) ** 0.6, t), 38 - h * (1 - t * t)) for t in [j / 12 for j in range(-12, 13)]], color="#999999", w=1.3, dash=True))
    return pic(*out, lab(54, 90, Plain("read"), "black"), lab(166, 90, Plain("known"), B), h=98)


# ---------------------------------------------------------------- Weighted Reservoir Sampling
def wr_best():
    # one ticket or four: the best of four lies further to the right
    X = lambda v: 20 + 180 * v; out = []
    for y, ts, name in ((34, [0.62], "one ticket"), (84, [0.71, 0.28, 0.55, 0.83], "four tickets")):
        out.append(L(X(0), y, X(1), y, color="#999999"))
        for t in ts: on = t == max(ts); out.append(C(X(t), y, 6 if on else 4, fill=B if on else "white", stroke=B if on else Gy))
        out.append(lab(X(0), y - 14, name, Gy, anchor="start"))
    return pic(*out, lab(X(0), 108, "0"), lab(X(1), 108, "1"), h=114)


# ---------------------------------------------------------------- Dancing Links
def dlx_ring():
    # five in a ring; the one at the top has stepped out, and her two neighbours have joined hands
    cx, cy, r = 110, 78, 38; a = [-math.pi / 2 + k * 2 * math.pi / 5 for k in range(5)]
    q = [(cx + r * math.cos(t), cy + r * math.sin(t)) for t in a]; q[0] = (cx, 16)
    out = [L(*q[i], *q[i + 1], color=Gy, w=2) for i in (1, 2, 3)] + [L(*q[4], *q[1], color=O, w=2.4), L(*q[0], *q[1], color=B, w=1.6, dash=True), L(*q[0], *q[4], color=B, w=1.6, dash=True)]
    out += [C(x, y, 9, fill=LB if k == 0 else "white", stroke=B if k == 0 else "black", sw=1.6) for k, (x, y) in enumerate(q)]
    return pic(*out, lab(128, 20, Plain("knows both"), B, anchor="start"), h=126)


# ---------------------------------------------------------------- MinHash and LSH
def mh_top_card():
    # five cards: three are on both lists, and any of them may lie on top
    out = []
    for i, (n, both) in enumerate((("a", False), ("b", True), ("c", True), ("d", True), ("f", False))):
        x = 12 + i * 40; out += [R(x, 14, 34, 46, fill=LB if both else "white", stroke=B if both else "#999999", sw=1.6, rx=4), lab(x + 17, 44, Plain(n), B if both else Gy, size=19)]
    out += [P([(54, 68), (54, 76), (164, 76), (164, 68)], color=B, w=1.6), lab(109, 94, "on both lists", B, size=14)]
    return pic(*out, h=102)


# ---------------------------------------------------------------- Myers' Bit-Parallel Edit Distance
def my_stairs():
    # the blue column as a staircase: level, down three times, up twice
    hs = [4, 4, 3, 2, 1, 2, 3]; out = []; X = lambda i: 14 + i * 28; Y = lambda v: 96 - v * 20
    for i, h in enumerate(hs):
        out.append(L(X(i), Y(h), X(i + 1), Y(h), color="black", w=2.4))
        if i and h != hs[i - 1]: out.append(L(X(i), Y(hs[i - 1]), X(i), Y(h), color=O if h > hs[i - 1] else B, w=2.4))
        out.append(lab(X(i) + 14, Y(h) - 5, str(h), Gy, size=14))
    return pic(*out, h=94)


# ---------------------------------------------------------------- Patience Sorting
def pat_neighbour():
    # a card goes on the third pile, so the one on top of the second is smaller and came before it
    out = []
    for i, (v, c) in enumerate(((2, "black"), (3, O), (9, "black"))): out += [R(14 + i * 48, 34, 34, 46, fill="#ffe2d9" if c == O else "white", stroke=c, sw=1.8 if c == O else 1.3, rx=3), lab(31 + i * 48, 63, str(v), c, size=18)]
    out += [R(164, 6, 34, 46, fill=LB, stroke=B, sw=1.8, rx=3), lab(181, 35, "7", B, size=18), P([(181, 58), (181, 70), (152, 70)], color=B, w=1.8), L(158, 70, 148, 70, color=B, w=1.8, arrow=True)]
    return pic(*out, h=90)


# ---------------------------------------------------------------- Quotient Filters
def qf_halves():
    # the number 45: the first digit is the place, the second goes on the slip
    out = [lab(28, 58, "45", "black", size=26), L(44, 44, 84, 28, color=B, w=1.8, arrow=True), L(44, 60, 84, 76, color=O, w=1.8, arrow=True)]
    return pic(*out, lab(92, 32, "place 4", B, anchor="start", size=17), R(94, 62, 30, 30, fill="#ffe2d9", stroke=O, sw=1.8), lab(109, 84, "5", O, size=18), h=100)


# ---------------------------------------------------------------- Space-Saving
def ss_takeover():
    # the smallest line gets a new owner, who goes on counting there
    out = []
    for x0, last, c in ((10, ("C", "1"), "black"), (124, ("D", "2"), O)):
        for i, (a, b) in enumerate((("A", "3"), ("B", "2"), last)):
            col = c if i == 2 else "black"; out += [R(x0, 8 + i * 28, 86, 24, fill="#ffe2d9" if i == 2 and c == O else "white", stroke=col if i == 2 else "#999999", sw=1.8 if i == 2 else 1), lab(x0 + 20, 26 + i * 28, a, col, size=16), lab(x0 + 66, 26 + i * 28, b, col, size=16)]
    return pic(*out, L(100, 76, 120, 76, color=O, w=1.8, arrow=True), h=96)


# ---------------------------------------------------------------- t-Digest
def td_piles():
    # small piles at the ends, large ones in the middle
    out = [L(8, 92, 212, 92, color="gray", w=1.4)]
    for k, n in enumerate((1, 3, 5, 6, 5, 3, 1)):
        for j in range(n): out.append(C(26 + k * 28, 84 - j * 13, 6, fill=O if n == 1 else LB, stroke=O if n == 1 else B, sw=1.4))
    return pic(*out, T(26, 110, Plain("short"), size=13, color="gray"), T(194, 110, Plain("long"), size=13, color="gray"), h=118)


# ---------------------------------------------------------------- Ternary and Golden-Section Search
def ts_lower_one():
    # the lower of two measurements, and the end beyond it that can be dropped
    return pic(R(8, 10, 62, 84, fill="#eeeeee", stroke="none", sw=0), P([(8, 90), (70, 58), (118, 32), (150, 16), (212, 56)], color="#777777", w=2), L(8, 94, 212, 94, w=1.2), L(70, 58, 70, 94, color=O, w=1.6, dash=True), L(118, 32, 118, 94, color=O, w=1.6, dash=True),
               C(70, 58, 5, fill=O, stroke=O), C(118, 32, 5, fill=O, stroke=O), T(38, 28, Plain("not here"), size=13, color="gray"), T(70, 110, Plain("lower"), size=13, color=O), T(118, 110, Plain("higher"), size=13, color=O), h=118)


def ts_halve():
    # standing in the middle and feeling that it goes up
    return pic(P([(12, 78), (150, 18), (208, 50)], color="#777777", w=2), L(12, 86, 208, 86, w=1.2), C(106, 37, 6, fill=B, stroke=B), L(112, 26, 136, 15, color=B, w=2.4, arrow=True), R(12, 80, 94, 12, fill="#dddddd", stroke="none", sw=0), T(58, 106, Plain("gone"), size=13, color="gray"), h=114)


# ---------------------------------------------------------------- Wavelet Trees
def wt_two_sides():
    # a stretch that stays in one piece on both sides
    out = []
    row = (7, 2, 5, 8, 6, 3, 1, 4)
    for i, v in enumerate(row): on = 1 <= i <= 5; out += [R(18 + i * 23, 8, 23, 22, fill=LB if on else "white", stroke=B if on else "#aaaaaa", sw=1.6 if on else 1), T(29.5 + i * 23, 24, Plain(str(v)), size=14)]
    for x0, half in ((8, (2, 3, 1, 4)), (118, (7, 5, 8, 6))):
        for j, v in enumerate(half): on = 1 <= row.index(v) <= 5; out += [R(x0 + j * 23, 74, 23, 22, fill=LB if on else "white", stroke=B if on else "#aaaaaa", sw=1.6 if on else 1), T(x0 + 11.5 + j * 23, 90, Plain(str(v)), size=14)]
    return pic(*out, L(84, 34, 58, 68, color="gray", w=1.6, arrow=True), L(136, 34, 162, 68, color="gray", w=1.6, arrow=True), h=106)


CUES = {
"wavelet-tree": [
    ("intuition", wt_two_sides(), "The blue ones were side by side, and on both sides they still are."),
],
"ternary-search": [
    ("intuition", ts_lower_one(), "Before the lower one there can’t be a summit."),
    ("on-arrays", ts_halve(), "It goes up here, so everything behind you is out."),
],
"t-digest": [
    ("intuition", td_piles(), "Those at the ends are alone in their pile, so nothing is lost there."),
],
"space-saving": [
    ("intuition", ss_takeover(), "D comes, and all lines are full. It takes the line of C, which has the smallest number, and goes on counting there."),
],
"quotient-filter": [
    ("intuition", qf_halves(), "The number is cut in two. One part is the place, and the other is on the slip."),
],
"patience-sorting": [
    ("intuition", pat_neighbour(), "The 7 goes on the 9. The 3 next to it is smaller, or the 7 would lie there. So the 3 is its neighbour."),
],
"myers-bit-parallel": [
    ("intuition", my_stairs(), "The column as a staircase. No step is higher than one, so up, level and down are enough to describe it."),
],
"minhash": [
    ("intuition", mh_top_card(), "Any of the five cards may lie on top. For three of them the two lists agree."),
],
"dancing-links": [
    ("intuition", dlx_ring(), "One has stepped out, and her neighbours have joined hands. She still knows both, so she can step back in at once."),
],
"weighted-reservoir": [
    ("intuition", wr_best(), "With four tickets there are four tries, and the best of them usually lies further to the right."),
],
"manacher": [
    ("intuition", man_copy(), "Once you know that the E is the middle, you know the right half without looking at it."),
],
"lyndon-factorization": [
    ("intuition", lyndon_split(), "$banana = b \\cdot an \\cdot an \\cdot a$: Lyndon words that never increase, the only such split."),
    ("least-rotation", lyndon_rotation(), "The rotations of $cabab$ in order: the least, $ababc$, starts at $i = 1$.", "The smallest rotation of"),
],
}

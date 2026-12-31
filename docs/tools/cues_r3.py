"""Detailed margin cues, part R3: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math
from richlib import (pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import Plain, C, L, R, P, T, W, plot, Tex


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- wavelet tree
def wt_levels():
    a = [3, 1, 6, 2, 7, 0, 5, 4]
    bits = [int(v >= 4) for v in a]
    lo = [v for v in a if v < 4]; hi = [v for v in a if v >= 4]
    w = 21; x0 = 38
    out = [boxes(x0, 6, [str(v) for v in a], w=w, h=20, size=12, stroke="#ffffff"),
           boxes(x0, 26, [str(b) for b in bits], w=w, h=20, size=12, hi={i: (B if b else G) for i, b in enumerate(bits)})]
    out.append(lab(x0 - 4, 41, "≥4?", anchor="end"))
    y = 72
    out.append(boxes(10, y, [str(v) for v in lo], w=w, h=20, size=12, hi={i: G for i in range(4)}))
    out.append(boxes(122, y, [str(v) for v in hi], w=w, h=20, size=12, hi={i: B for i in range(4)}))
    out.append(lab(10 + 2 * w, y + 34, "0-3", G)); out.append(lab(122 + 2 * w, y + 34, "4-7", B))
    out.append(arrow(x0 + 2 * w, 48, 10 + 2 * w, y - 2, G)); out.append(arrow(x0 + 6 * w, 48, 122 + 2 * w, y - 2, B))
    return pic(*out, h=y + 40)


def wt_ranges():
    bits = [0, 0, 1, 0, 1, 0, 1, 1]
    w = 22; x0 = rowx(8, w)
    out = [boxes(x0, 18, [str(b) for b in bits], w=w, h=20, size=12, fills={i: LR for i in range(2, 6)}, hi={i: Rd for i in range(2, 6)})]
    out.append(brace(x0 + 2 * w, x0 + 6 * w, 16, "[2, 6)", Rd, up=True))
    out.append(lab(x0, 58, "2 zeros before", anchor="start"))
    out.append(boxes(rowx(4, w) - 30, 70, ["", "", "", ""], w=w, h=20, size=12, fills={2: LR, 3: LR}, hi={2: Rd, 3: Rd}))
    out.append(lab(rowx(4, w) - 30 + 4 * w + 8, 85, "left: [2, 4)", Rd, anchor="start"))
    return pic(*out, h=98)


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


# ---------------------------------------------------------------- patience sorting
def patience_piles():
    deal = [5, 2, 8, 3, 9, 1, 6]
    piles = []
    for c in deal:
        for p in piles:
            if p[-1] >= c:
                p.append(c); break
        else:
            piles.append([c])
    w, h, x0 = 34, 20, 30; out = []
    lis = {2, 3, 6}
    lisv = [2, 3, 6]
    for j, p in enumerate(piles):
        for k, c in enumerate(p):
            y = 14 + k * h
            on = c in lisv and c == next((v for v in p if v in lisv), None)
            out.append(R(x0 + j * (w + 8), y, w, h, fill=LR if on else "white", stroke=Rd if on else "#999999", sw=1.6 if on else 0.8))
            out.append(T(x0 + j * (w + 8) + w / 2, y + 14, str(c), size=12, color=Rd if on else None))
        out.append(lab(x0 + j * (w + 8) + w / 2, 10, f"p{j + 1}"))
    out.append(lab(110, 96, "5 2 8 3 9 1 6", Gy))
    return pic(*out, h=102)


# ---------------------------------------------------------------- ternary search
def ts_golden():
    f = lambda x: (x - 0.62) ** 2
    out = inner(plot([f], 0, 1, h=90, colors=("black",), vlines=[0.382, 0.618], axis=False))
    X = lambda v: 12 + v * 196
    return pic(out, lab(X(0.382), 104, ".382", B), lab(X(0.618), 104, ".618", Rd), lab(X(0), 104, "0"), lab(X(1), 104, "1"), h=108)


def ts_slope():
    a = [1, 3, 6, 8, 7, 4, 2]
    out = inner(vbars(a, hi={3: Rd, 4: B}, labels=[str(i) for i in range(7)], h=100))
    return pic(out, h=100)


# ---------------------------------------------------------------- quotient filter
def qf_split():
    out = [lab(110, 14, "101 | 0110")]
    out.append(boxes(30, 22, list("101"), w=22, h=22, hi={0: B, 1: B, 2: B}))
    out.append(boxes(30 + 3 * 22 + 6, 22, list("0110"), w=22, h=22, hi={i: Rd for i in range(4)}))
    out.append(lab(30 + 33, 60, "q: slot 5", B)); out.append(lab(30 + 72 + 44, 60, "r: stored", Rd))
    w = 22; x0 = rowx(8, w)
    out.append(boxes(x0, 70, ["", "", "", "", "", "r", "", ""], w=w, h=20, size=12, hi={5: Rd}, sub=[str(i) for i in range(8)]))
    return pic(*out, h=104)


# ---------------------------------------------------------------- t-digest
def td_scale():
    d = 20
    k = lambda q: d / (2 * math.pi) * math.asin(2 * q - 1)
    pts = [(q / 200, k(q / 200)) for q in range(201)]
    out = inner(plot([pts], 0, 1, h=96, colors=(B,), hlines=[k(0.5) + j for j in range(-3, 4)], axis=False))
    return pic(out, lab(14, 110, "q = 0", anchor="start"), lab(206, 110, "1", anchor="end"), lab(110, 110, "k(q)", B), h=114)


# ---------------------------------------------------------------- space saving
def ss_rule():
    w = 40; x0 = 50
    out = [lab(x0 - 6, 23, "before", anchor="end"), boxes(x0, 8, ["a 5", "b 3", "c 2"], w=w, size=12, mono=False, hi={2: Rd}),
           lab(x0 - 6, 67, "+ d", B, anchor="end"), boxes(x0, 52, ["a 5", "b 3", "d 3"], w=w, size=12, mono=False, hi={2: B})]
    out.append(arrow(x0 + 2.5 * w, 32, x0 + 2.5 * w, 50, B)); out.append(lab(x0 + 2.5 * w, 92, "err ≤ 2", B))
    return pic(*out, h=98)


def ss_bound():
    return vbars([5, 3, 3], hi={2: B}, labels=["a", "b", "d"], h=100, line=11 / 3, linecol=Rd)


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


CUES = {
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
"wavelet-tree": [
    ("intuition", wt_levels(), "Values $3, 1, 6, 2, 7, 0, 5, 4$: one bit each, is it $\\ge 4$? Zeros go left in order, ones right."),
    ("ranges-map-to-ranges", wt_ranges(), "Positions $[2, 6)$ hold two zeros, and two zeros come before position $2$: so they sit at $[2, 4)$ of the left child.", "The tree works because"),
],
"lyndon-factorization": [
    ("intuition", lyndon_split(), "$banana = b \\cdot an \\cdot an \\cdot a$: Lyndon words that never increase, the only such split."),
    ("least-rotation", lyndon_rotation(), "The rotations of $cabab$ in order: the least, $ababc$, starts at $i = 1$.", "The smallest rotation of"),
],
"patience-sorting": [
    ("intuition", patience_piles(), "Dealing $5, 2, 8, 3, 9, 1, 6$ makes $3$ piles, and $2, 3, 6$ is an increasing run of length $3$, one card per pile."),
],
"ternary-search": [
    ("golden-section", ts_golden(), "Probes at $.382$ and $.618$: after cutting to $[.382, 1]$ the old $.618$ is the new left probe, so each step costs one evaluation."),
    ("on-arrays", ts_slope(), "$a[3] = 8 > a[4] = 7$: the slope is falling, so the peak is at $3$ or left of it.", "For an array that rises and then falls"),
],
"quotient-filter": [
    ("intuition", qf_split(), "Fingerprint $1010110$: the quotient $101 = 5$ picks the slot, and only the remainder $0110$ is stored there."),
],
"t-digest": [
    ("the-scale-function", td_scale(), "$k(q) = \\frac{\\delta}{2\\pi} \\arcsin(2q - 1)$: each centroid spans one unit of $k$ (dashed), which is a sliver of $q$ near the ends."),
],
"space-saving": [
    ("intuition", ss_rule(), "Counters $a{:}5, b{:}3, c{:}2$: the newcomer $d$ takes $c$'s counter as $3$, at most $2$ too high."),
    ("guarantees", ss_bound(), "The counts add up to $n = 11$, so the smallest of the $k = 3$ is at most $n/k$ (dashed), the most any estimate is over.", "The counts always add up"),
],
}

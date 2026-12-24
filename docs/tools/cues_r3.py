"""Detailed margin cues, part R3: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math
from richlib import (pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot, Tex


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


# ---------------------------------------------------------------- Myers
def myers_column():
    P_, T_ = "abc", "abd"
    w, h, x0, y0 = 26, 20, 50, 22
    D = [[i + j if i == 0 or j == 0 else 0 for j in range(4)] for i in range(4)]
    for i in range(1, 4):
        for j in range(1, 4):
            D[i][j] = min(D[i - 1][j] + 1, D[i][j - 1] + 1, D[i - 1][j - 1] + (P_[i - 1] != T_[j - 1]))
    out = []
    for j, ch in enumerate(" " + T_):
        out.append(T(x0 + j * w + w / 2, 15, ch, size=12, color=Gy, mono=True))
    for i in range(4):
        out.append(T(x0 - 10, y0 + i * h + 14, (" " + P_)[i], size=12, color=Gy, mono=True))
        out.append(boxes(x0, y0 + i * h, [str(v) for v in D[i]], w=w, h=h, size=12, hi={3: B}))
    for i in range(1, 4):
        d = D[i][3] - D[i - 1][3]
        out.append(lab(x0 + 4 * w + 8, y0 + i * h + 4, f"{d:+d}" if d else "0", Rd if d else Gy, anchor="start"))
    out.append(lab(x0 + 4 * w + 8, y0 - 6, "Δ", Rd, anchor="start"))
    return pic(*out, h=y0 + 4 * h + 6)


def myers_carry():
    w = 20; x0 = 70
    a = "0100111"; b = "0000001"; s = "0101000"
    out = [lab(x0 - 6, 21, "X", anchor="end"), boxes(x0, 6, list(a), w=w, h=20, size=12, hi={4: B, 5: B, 6: B}),
           lab(x0 - 6, 45, "+ 1", anchor="end"), boxes(x0, 30, list(b), w=w, h=20, size=12),
           lab(x0 - 6, 75, "sum", anchor="end"), boxes(x0, 60, list(s), w=w, h=20, size=12, hi={3: Rd, 4: Gy, 5: Gy, 6: Gy})]
    out.append(f'<path d="M{x0 + 6.5 * w:.0f},82 C{x0 + 6 * w:.0f},96 {x0 + 4 * w:.0f},96 {x0 + 3.5 * w:.0f},84" fill="none" stroke="red" stroke-width="1.3" stroke-dasharray="3 2"/>')
    out.append(lab(x0 - 6, 104, "carry", Rd, anchor="end"))
    return pic(*out, h=108)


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


# ---------------------------------------------------------------- dancing links
def dlx_cover():
    cols = "1234567"
    rows_ = {"A": "1..4..7", "B": "1..4...", "C": "...45.7", "D": "..3.56.", "E": ".23..67", "F": ".2....7"}
    w, h, x0, y0 = 22, 16, 40, 20
    out = [T(x0 + j * w + w / 2, 14, c, size=12, color=Gy) for j, c in enumerate(cols)]
    sol = {"B", "D", "F"}
    for r, (name, pat) in enumerate(rows_.items()):
        y = y0 + r * h
        out.append(lab(x0 - 6, y + 12, name, Rd if name in sol else Gy, anchor="end"))
        for j, ch in enumerate(pat):
            on = ch != "."
            out.append(R(x0 + j * w, y, w, h, fill=(LR if name in sol else LB) if on else "white", stroke="#cccccc", sw=0.6))
            if on:
                out.append(C(x0 + j * w + w / 2, y + h / 2, 3, fill=Rd if name in sol else B, stroke=Rd if name in sol else B))
    out.append(lab(x0 + 7 * w + 4, y0 + 3 * h + 4, "BDF", Rd, anchor="start"))
    return pic(*out, h=y0 + 6 * h + 4)


# ---------------------------------------------------------------- MinHash
def mh_perm():
    order = ["e", "b", "a", "d", "c", "f"]
    A = {"a", "b", "c"}; Bs = {"b", "c", "d", "e"}
    w = 28; x0 = 30; out = [lab(x0 - 4, 23, "π", anchor="end")]
    out.append(boxes(x0, 8, order, w=w))
    for r, (S, nm, col) in enumerate(((A, "A", B), (Bs, "B", G))):
        y = 40 + r * 28
        out.append(lab(x0 - 4, y + 15, nm, col, anchor="end"))
        first = next(c for c in order if c in S)
        out.append(boxes(x0, y, [c if c in S else "" for c in order], w=w, hi={order.index(first): Rd}, fills={i: FILL[col] for i, c in enumerate(order) if c in S and c != first}))
    out.append(lab(x0 + 6 * w + 4, 70, "", Gy, anchor="start"))
    return pic(*out, h=98)


def mh_shingles():
    words = ["the", "cat", "sat", "on", "the", "mat"]
    out = []
    xs = [8]
    for wd in words[:-1]:
        xs.append(xs[-1] + len(wd) * 7.6 + 12)
    for x, wd in zip(xs, words):
        out.append(T(x, 18, wd, size=13, anchor="start"))
    for k in range(4):
        x1 = xs[k] - 2; x2 = xs[k + 2] + len(words[k + 2]) * 7.6 + 2
        y = 28 + k * 10
        col = [B, G, O, Pu][k]
        out.append(L(x1, y, x2, y, color=col, w=2))
    out.append(lab(110, 82, "4 shingles"))
    return pic(*out, h=88)


# ---------------------------------------------------------------- weighted reservoir
def wr_keys():
    xs = [i / 100 for i in range(0, 101)]
    curves = [[(x, x ** (1 / wt)) for x in xs] for wt in (1, 2, 4)]
    return plot(curves, 0, 1, y0=0, y1=1, h=100, colors=(Gy, B, Rd), labels=[(0.55, 0.42, "w=1", Gy), (0.32, 0.66, "w=2", B), (0.14, 0.9, "w=4", Rd)])


def wr_why():
    wts = [1, 2, 4]
    return vbars([w / 7 for w in wts], hi={2: Rd, 1: B}, labels=[Tex(f"$w{{=}}{w}$") for w in (1, 2, 4)], h=100, show=False, top=0.6)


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


# ---------------------------------------------------------------- Manacher
def man_mirror():
    s = "abacabad"
    w = 24; x0 = rowx(8, w)
    out = [boxes(x0, 30, list(s), w=w, fills={i: LB for i in range(7)}, hi={3: B, 1: G, 5: G}, sub=[str(i) for i in range(8)])]
    out.append(brace(x0, x0 + 7 * w, 28, "centre 3", B, up=True))
    out.append(arc(x0 + 1.5 * w, x0 + 5.5 * w, 56, h=26, color=G, up=False, arrow=True))
    out.append(lab(x0 + 3.5 * w, 100, "d₁[5] = d₁[1]", G))
    return pic(*out, h=106)


def man_radii():
    s = "abacaba"
    d1 = []
    for i in range(7):
        k = 1
        while i - k >= 0 and i + k < 7 and s[i - k] == s[i + k]:
            k += 1
        d1.append(k)
    w = 26; x0 = rowx(7, w) + 10
    return pic(lab(x0 - 6, 23, "s", anchor="end"), boxes(x0, 8, list(s), w=w),
               lab(x0 - 6, 51, "d₁", anchor="end"), boxes(x0, 36, [str(v) for v in d1], w=w, hi={3: Rd, 1: B, 5: B}), h=64)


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


CUES = {
"wavelet-tree": [
    ("intuition", wt_levels(), "Values $3, 1, 6, 2, 7, 0, 5, 4$: one bit each, is it $\\ge 4$? Zeros go left in order, ones right."),
    ("ranges-map-to-ranges", wt_ranges(), "Positions $[2, 6)$ hold two zeros, and two zeros come before position $2$: so they sit at $[2, 4)$ of the left child.", "The tree works because"),
],
"myers-bit-parallel": [
    ("intuition", myers_column(), "Edit distance from $abc$ to $abd$: down the last column each cell differs from the one above by $-1$, $0$ or $+1$."),
    ("the-step", myers_carry(), "$X + 1$: the run of three ones at the bottom turns to zeros and the carry sets the next bit, all in one addition instead of a loop.", "Each cell's new difference depends"),
],
"lyndon-factorization": [
    ("intuition", lyndon_split(), "$banana = b \\cdot an \\cdot an \\cdot a$: Lyndon words that never increase, the only such split."),
    ("least-rotation", lyndon_rotation(), "The rotations of $cabab$ in order: the least, $ababc$, starts at $i = 1$.", "The smallest rotation of"),
],
"dancing-links": [
    ("algorithm-x", dlx_cover(), "Knuth's example: rows $B, D, F$ cover each of the $7$ columns exactly once."),
],
"minhash": [
    ("intuition", mh_perm(), "One shuffle $\\pi$: the first member of $A = \\{a, b, c\\}$ is $b$, and of $B$ it is $e$; they agree with chance $J = 2/5$."),
    ("jaccard-similarity", mh_shingles(), "The shingles of $w = 3$ words: $the\\ cat\\ sat$, $cat\\ sat\\ on$, and so on.", "Turn each document into a set"),
],
"weighted-reservoir": [
    ("intuition", wr_keys(), "Key $u^{1/w}$ against $u$: the heavier the item, the closer its key is pushed towards $1$."),
    ("why-it-works", wr_why(), "Weights $1, 2, 4$: the largest key belongs to each with chance $w_i / \\sum w = 1/7, 2/7, 4/7$.", "$u^{1/w}$ has"),
],
"patience-sorting": [
    ("intuition", patience_piles(), "Dealing $5, 2, 8, 3, 9, 1, 6$ makes $3$ piles, and $2, 3, 6$ is an increasing run of length $3$, one card per pile."),
],
"ternary-search": [
    ("golden-section", ts_golden(), "Probes at $.382$ and $.618$: after cutting to $[.382, 1]$ the old $.618$ is the new left probe, so each step costs one evaluation."),
    ("on-arrays", ts_slope(), "$a[3] = 8 > a[4] = 7$: the slope is falling, so the peak is at $3$ or left of it.", "For an array that rises and then falls"),
],
"manacher": [
    ("intuition", man_mirror(), "Inside the palindrome $abacaba$ centred at $3$, the answer at $5$ is copied from its mirror at $1$."),
    ("radii", man_radii(), "$d_1$ for $abacaba$: the centre $3$ reaches $4$ characters each way, so its palindrome has length $2 \\cdot 4 - 1 = 7$.", "For each position"),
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

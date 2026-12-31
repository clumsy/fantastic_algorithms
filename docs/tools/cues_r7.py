"""Detailed margin cues, part R7: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, heapq, itertools
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot, Plain


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- rectangle union
def ru_tree():
    ys = [0, 1, 3, 4, 6]
    w = 40; x0 = 44
    out = [lab(x0 - 6, 22, "cover", anchor="end"), boxes(x0, 8, ["1", "0", "1", "0"], w=w, hi={0: B, 2: B}, sub=["0-1", "1-3", "3-4", "4-6"])]
    out.append(lab(x0, 74, "covered length", anchor="start")); out.append(lab(x0 + 4 * w, 74, "2", B, anchor="end"))
    out.append(brace(x0, x0 + 2 * w, 84, "node 0-3: 1", Gy))
    return pic(*out, h=106)


# ---------------------------------------------------------------- largest rectangle
def lr_grid():
    g = ["1011", "1111", "0111"]
    heights = [[0] * 4 for _ in range(3)]
    for i in range(3):
        for j in range(4):
            heights[i][j] = (heights[i - 1][j] + 1 if i else 1) if g[i][j] == "1" else 0
    s = 22; x0 = 22; out = []
    for i in range(3):
        for j in range(4):
            on = g[i][j] == "1"
            best = i in (1, 2) and j in (1, 2, 3)
            out.append(R(x0 + j * s, 10 + i * s, s, s, fill=LR if best else LB if on else "white", stroke=Rd if best else "#999999", sw=1.2 if best else 0.6))
            out.append(T(x0 + j * s + s / 2, 10 + i * s + 15, g[i][j], size=12, color=Rd if best else None))
    out.append(lab(x0 + 2 * s, 92, "grid"))
    hv = heights[2]
    bw = 22; hx = 130
    for j, v in enumerate(hv):
        col = Rd if j else Gy
        out.append(R(hx + j * bw, 76 - v * 20, bw - 3, v * 20, fill=LR if col == Rd else "#dddddd", stroke=col, sw=1))
        out.append(lab(hx + j * bw + (bw - 3) / 2, 90, str(v)))
    out.append(lab(hx + 2 * bw, 106, "row 3", Gy)); out.append(lab(x0 + 2 * s, 106, "area 6", Rd))
    return pic(*out, h=110)


# ---------------------------------------------------------------- Karatsuba
def kara_three():
    out = [lab(110, 14, "12 × 34")]
    rows_ = [("a·c", "1·3 = 3", B), ("b·d", "2·4 = 8", G), ("(a+b)(c+d)", "3·7 = 21", O)]
    for k, (n, v, c) in enumerate(rows_):
        y = 26 + k * 22
        out.append(lab(90, y + 14, n, c, anchor="end")); out.append(lab(100, y + 14, v, c, anchor="start"))
    out.append(lab(110, 108, "21 − 3 − 8 = 10", O))
    out.append(lab(110, 126, "300 + 100 + 8", Gy))
    return pic(*out, h=132)


# ---------------------------------------------------------------- linear sieve
def ls_owner():
    n = 30; spf = [0] * (n + 1); primes = []
    for i in range(2, n + 1):
        if spf[i] == 0:
            spf[i] = i; primes.append(i)
        for p in primes:
            if p > spf[i] or i * p > n:
                break
            spf[i * p] = p
    cols = {2: B, 3: G, 5: O}
    w = 20; out = []
    for k, v in enumerate(range(2, 30)):
        r, c = divmod(k, 10)
        x, y = 10 + c * w, 8 + r * 24
        prime = spf[v] == v
        col = Rd if prime else cols.get(spf[v], Pu)
        out.append(R(x, y, w, 22, fill="white" if prime else FILL.get(col, "white"), stroke=Rd if prime else "#cccccc", sw=1.2 if prime else 0.6))
        out.append(T(x + w / 2, y + 15, str(v), size=12, color=Rd if prime else col))
    out.append(lab(10, 94, "2", B, anchor="start")); out.append(lab(30, 94, "3", G, anchor="start")); out.append(lab(50, 94, "5", O, anchor="start"))
    out.append(lab(212, 94, "primes", Rd, anchor="end"))
    return pic(*out, h=100)


# ---------------------------------------------------------------- Gauss-Jordan
def gj_pivot():
    m = [["1", "2", "1"], ["2", "1", "3"], ["−3", "1", "2"]]
    w = 28; x0 = 70; out = []
    for i, r in enumerate(m):
        out.append(lab(x0 - 8, 22 + i * 24, f"row {i}", Rd if i == 2 else Gy, anchor="end"))
        out.append(boxes(x0, 8 + i * 24, r, w=w, h=22, size=12, hi={0: Rd} if i == 2 else {}, mono=False))
    out.append(lab(x0 + 3 * w + 6, 74, "largest", Rd, anchor="start"))
    return pic(*out, h=84)


# ---------------------------------------------------------------- next permutation
def nextperm():
    a = [1, 3, 5, 4, 2]
    w = 30; x0 = rowx(5, w)
    out = [boxes(x0, 10, [str(v) for v in a], w=w, hi={1: Rd, 3: B}, fills={2: LG, 3: LB, 4: LG})]
    out.append(brace(x0 + 2 * w, x0 + 5 * w, 36, "falling", G))
    out.append(arc(x0 + 1.5 * w, x0 + 3.5 * w, 10, h=14, color=Rd, arrow=False))
    b = [1, 4, 2, 3, 5]
    out.append(boxes(x0, 70, [str(v) for v in b], w=w, hi={1: B}, fills={2: LG, 3: LG, 4: LG}))
    out.append(lab(x0 + 3.5 * w, 108, "reversed", G))
    return pic(*out, h=112)


# ---------------------------------------------------------------- meet in the middle
def mitm_halves():
    A = [3, 5]; Bv = [7, 2]
    sa = sorted({sum(c) for k in range(3) for c in itertools.combinations(A, k)})
    sb = sorted({sum(c) for k in range(3) for c in itertools.combinations(Bv, k)})
    t = 12
    w = 26; out = []
    out.append(lab(8, 23, "{3,5}", anchor="start")); out.append(boxes(60, 8, [str(v) for v in sa], w=w, hi={sa.index(3): B}))
    out.append(lab(8, 61, "{7,2}", anchor="start")); out.append(boxes(60, 46, [str(v) for v in sb], w=w, hi={sb.index(9): B}))
    out.append(lab(110, 96, "3 + 9 = 12", B))
    return pic(*out, h=102)


def mitm_pointers():
    A = [0, 3, 5, 8]; Bv = [9, 7, 2, 0]
    w = 28; x0 = 50
    out = [lab(x0 - 6, 31, "A ↑", anchor="end"), boxes(x0, 16, [str(v) for v in A], w=w, hi={1: B}),
           lab(x0 - 6, 69, "B ↓", anchor="end"), boxes(x0, 54, [str(v) for v in Bv], w=w, hi={1: B})]
    out.append(arrow(x0 + 1.5 * w, 8, x0 + 2.5 * w, 8, B)); out.append(arrow(x0 + 1.5 * w, 88, x0 + 2.5 * w, 88, B))
    out.append(lab(x0 + 4 * w + 6, 50, "≤ 11", Rd, anchor="start"))
    return pic(*out, h=96)


# ---------------------------------------------------------------- three partition
def tp_sums():
    nums = [3, 1, 1, 2, 2, 3]
    g = [B, B, G, O, O, G]
    w = 26; x0 = rowx(6, w)
    out = [boxes(x0, 10, [str(v) for v in nums], w=w, hi={i: g[i] for i in range(6)})]
    out.append(lab(40, 62, "4", B)); out.append(lab(110, 62, "4", G)); out.append(lab(180, 62, "4", O))
    out.append(lab(40, 78, "s₁", B)); out.append(lab(110, 78, "s₂", G)); out.append(lab(180, 78, "rest", O))
    return pic(*out, h=86)


# ---------------------------------------------------------------- Ranking Permutations
def prank_book():
    # four chapters of six lines; line 13 is in Cat's chapter
    out = []
    for k, n in enumerate(("Ann", "Bob", "Cat", "Dan")):
        x = 10 + k * 51; col = Rd if k == 2 else Gy
        out += [R(x, 24, 46, 74, fill="#eeeeee" if k < 2 else "white", stroke=col, sw=1.8 if k == 2 else 1), lab(x + 23, 17, n, Rd if k == 2 else "black")]
        for i in range(6):
            hot = k == 2 and i == 1; out.append(L(x + 7, 34 + i * 11, x + 39, 34 + i * 11, color=Rd if hot else "#bbbbbb", w=3 if hot else 1.4))
    return pic(*out, brace(10, 107, 104, "skip 12", Gy), lab(135, 122, "then 1", Rd), h=136)


# ---------------------------------------------------------------- Gauss-Jordan Elimination
def gj_cafe():
    # a coffee and a cake 7, two coffees and a cake 10: the difference is one coffee
    out = [lab(96, 16, "coffee", Gy), lab(140, 16, "cake", Gy), lab(184, 16, "price", Gy)]
    for k, (nums, col) in enumerate(((["2", "1", "10"], None), (["1", "1", "7"], None), (["1", "0", "3"], B))):
        y = 24 + k * 28 + (6 if k == 2 else 0); out.append(boxes(74, y, nums, w=44, h=26, size=15, mono=False, hi={0: B, 2: B} if col else {}))
    return pic(*out, lab(60, 71, "minus", Gy, anchor="end"), L(60, 82, 206, 82, color=Gy, w=1.2), h=116)


# ---------------------------------------------------------------- Fast Fourier Transform
def fft_three():
    # 6 2 2 2 is 3 times flat, 2 times slow and once fast
    out = []; u = 7
    for k, (name, s, pat) in enumerate((("flat", 3, (1, 1, 1, 1)), ("slow", 2, (1, 0, -1, 0)), ("fast", 1, (1, -1, 1, -1)))):
        y = 30 + k * 40; out += [lab(12, y + 4, name, anchor="start"), L(62, y, 176, y, color="#999999", w=1), lab(208, y + 5, f"{s}", B, anchor="end", size=15)]
        for i, v in enumerate(pat): out += [L(74 + i * 30, y, 74 + i * 30, y - s * v * u, color=B, w=2), C(74 + i * 30, y - s * v * u, 4, fill=B, stroke=B)]
    assert [3 + 2 * a + b for a, b in zip((1, 0, -1, 0), (1, -1, 1, -1))] == [6, 2, 2, 2]
    return pic(*out, h=126)


def fft_digits():
    # 12 times 34 without carrying: 3, 10, 8
    out = [boxes(70, 8, ["1", "2"], w=34, h=24, size=14), boxes(150, 8, ["3", "4"], w=34, h=24, size=14), lab(127, 25, "by")]
    out += [boxes(76, 50, ["3", "10", "8"], w=36, h=24, size=14, hi={0: B, 1: B, 2: B}), lab(130, 94, Plain("4 + 6 = 10"), Gy)]
    return pic(*out, h=102)


# ---------------------------------------------------------------- Segment Trees with Lazy Propagation
def seg_note():
    # the pair 3 and 4: 14 with a note, and what is below before and after it is passed on
    out = []
    for x, top, note, kids, title in ((10, "14", "+3", ("7", "1"), "note"), (126, "14", "", ("10", "4"), "passed on")):
        out += [R(x, 24, 84, 30, fill=LR if note else "white", stroke=Rd if note else "#999999"), lab(x + (30 if note else 42), 45, top, "black", size=16), lab(x + 60, 45, note, Rd, size=16)]
        for k, v in enumerate(kids): out += [R(x + k * 44, 68, 40, 30, fill="white", stroke=B if not note else "#999999"), lab(x + k * 44 + 20, 89, v, B if not note else Gy, size=16)]
        out.append(lab(x + 42, 15, title, Rd if note else Gy))
    return pic(*out, arrow(98, 60, 122, 60, Gy), h=106)


# ---------------------------------------------------------------- Huffman Coding
def huff_read():
    # reading 0 110: down to a, back to the top, then down to b
    p = {"t": (60, 18), "a": (24, 58), "m": (96, 58), "cd": (62, 98), "br": (132, 98)}; out = []
    for a, b, bit, col in (("t", "a", "0", "#999999"), ("t", "m", "1", B), ("m", "cd", "0", "#999999"), ("m", "br", "1", B)):
        out.append(edge(*p[a], *p[b], r=9, color=col, w=2.2 if col == B else 1.2)); x = (p[a][0] + p[b][0]) / 2 + (-9 if bit == "0" else 9); out.append(lab(x, (p[a][1] + p[b][1]) / 2, bit, col if col == B else Gy))
    out += [C(*p["t"], 8, fill="white", stroke="black"), C(*p["m"], 8, fill="white", stroke="black"), C(*p["br"], 8, fill="white", stroke="black")]
    out += [R(p["a"][0] - 11, 48, 22, 22, fill="white", stroke="black"), lab(p["a"][0], 64, "a", "black", size=14), lab(p["cd"][0], 103, "c d", Gy, size=14)]
    out += [edge(*p["br"], 98, 134, r=9, color=B, w=2.2), R(87, 124, 22, 22, fill=LB, stroke=B), lab(98, 140, "b", B, size=14), lab(104, 114, "0", B), edge(*p["br"], 168, 134, r=9, color="#999999", w=1.2), lab(168, 141, "r", Gy, size=14), lab(162, 114, "1", Gy)]
    return pic(*out, h=150)


# ---------------------------------------------------------------- Lowest Common Ancestor
def lca_far():
    # both would land on the same one: that may be too far, because there is a nearer one
    p = {"A": (110, 16), "B": (110, 58), "u": (64, 104), "v": (156, 104)}; out = []
    for a, b in (("A", "B"), ("B", "u"), ("B", "v")): out.append(edge(*p[a], *p[b], r=12, color="#999999", w=1.4))
    for x, y, c, s in ((50, 96, 40, 1), (170, 96, 180, -1)): out.append(P([(x, y), (c, 50), (98 if s > 0 else 122, 18)], color=Rd, w=1.6, dash=True))
    out += [node(*p["A"], "", r=11, stroke=Rd), node(*p["B"], "", r=11, stroke=B), node(*p["u"], "", r=11), node(*p["v"], "", r=11)]
    return pic(*out, lab(126, 63, "nearer", B, anchor="start"), lab(134, 14, "too far", Rd, anchor="start"), h=122)


CUES = {
"lowest-common-ancestor": [
    ("intuition", lca_far(), "Both would land on the same one, but there is a nearer one below her. So the jump is too large."),
],
"huffman-coding": [
    ("intuition", huff_read(), "The way $1$, $1$, $0$ leads to b. Then the next letter begins at the top again."),
],
"segment-tree": [
    ("intuition", seg_note(), "Below the note the old numbers are still there. Only when somebody asks for one of them is it passed on."),
],
"fft": [
    ("intuition", fft_three(), "The three waves in $6, 2, 2, 2$, with their strengths on the right. Add them up place by place."),
    ("multiplying-large-numbers", fft_digits(), "Every digit times every other gives $3$, $10$ and $8$. Carry the one, and it is $408$."),
],
"permutation-rank": [
    ("intuition", prank_book(), "Four chapters with six lines each. Cat, Ann, Dan, Bob is the second line of Cat's chapter."),
],
"rectangle-union": [
    ("the-covered-length", ru_tree(), "Elementary intervals $0$-$1$, $1$-$3$, $3$-$4$, $4$-$6$ with cover counts $1, 0, 1, 0$: the covered length is $1 + 1 = 2$."),
],
"largest-rectangle": [
    ("grids", lr_grid(), "Seen from the third row, $0, 2, 3$ and $3$ free tiles lie one behind the other. The largest carpet that ends here has $2 \\times 3 = 6$."),
],
"karatsuba": [
    ("intuition", kara_three(), "$12 \\times 34$ with $a, b = 1, 2$ and $c, d = 3, 4$: three products, and the middle term $ad + bc = 21 - 3 - 8 = 10$."),
],
"linear-sieve": [
    ("intuition", ls_owner(), "Each composite in $2..29$ is coloured by its smallest prime factor, the one product that crosses it out; primes in red."),
],
"gauss-jordan": [
    ("intuition", gj_cafe(), "Take the smaller bill away from the larger one. What is left is one coffee, and it costs $3$."),
    ("small-numbers", gj_pivot(), "In the first column the last line has the largest number. Begin with that one.", "So always begin with the line"),
],
"next-permutation": [
    ("intuition", nextperm(), "$1, 3, 5, 4, 2$: the tail $5, 4, 2$ falls; swap the $3$ with $4$, the next larger in the tail, and reverse the tail: $1, 4, 2, 3, 5$."),
],
"meet-in-the-middle": [
    ("intuition", mitm_halves(), "Target $12$ from $3, 5, 7, 2$: the halves' subset sums are $0, 3, 5, 8$ and $0, 2, 7, 9$, and $3 + 9 = 12$."),
    ("variants", mitm_pointers(), "Closest to $11$ without going over: one pointer climbs $A$, the other descends $B$.", "Sorting both lists turns"),
],
"three-partition": [
    ("intuition", tp_sums(), "$3, 1, 1, 2, 2, 3$ into three groups of $4$: the table tracks only the pair $(s_1, s_2)$, and the third group is whatever is left."),
],
}

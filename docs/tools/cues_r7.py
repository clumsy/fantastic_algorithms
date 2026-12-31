"""Detailed margin cues, part R7: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, heapq, itertools
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot, Plain


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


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


# ---------------------------------------------------------------- Gauss-Jordan
def gj_pivot():
    m = [["1", "2", "1"], ["2", "1", "3"], ["−3", "1", "2"]]
    w = 28; x0 = 70; out = []
    for i, r in enumerate(m):
        out.append(lab(x0 - 8, 22 + i * 24, f"row {i}", Rd if i == 2 else Gy, anchor="end"))
        out.append(boxes(x0, 8 + i * 24, r, w=w, h=22, size=12, hi={0: Rd} if i == 2 else {}, mono=False))
    out.append(lab(x0 + 3 * w + 6, 74, "largest", Rd, anchor="start"))
    return pic(*out, h=84)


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


# ---------------------------------------------------------------- Karatsuba Multiplication
def kara_cross():
    # every digit meets every other: the two ends one by one, the two that cross only together
    P1, P2 = {"1": (66, 22), "2": (154, 22)}, {"3": (66, 84), "4": (154, 84)}
    out = [L(66, 34, 66, 70, color=B, w=2.4), L(154, 34, 154, 70, color=B, w=2.4), L(76, 32, 144, 74, color=O, w=2.4), L(144, 32, 76, 74, color=O, w=2.4)]
    for k, (x, y) in {**P1, **P2}.items(): out += [C(x, y, 13, fill="white", stroke="black"), lab(x, y + 6, k, "black", size=16)]
    return pic(*out, h=102)


# ---------------------------------------------------------------- Linear Sieve
def ls_job():
    # 2, 3 and 5 all divide 30; only the smallest may cross it out
    out = [C(168, 54, 20, fill=LB, stroke=B, sw=1.6), lab(168, 60, "30", "black", size=17), L(150, 72, 186, 36, color=B, w=2.6)]
    for y, p in ((18, "2"), (54, "3"), (90, "5")):
        on = p == "2"; out += [C(34, y, 13, fill=LB if on else "white", stroke=B if on else Gy, sw=1.6), lab(34, y + 6, p, B if on else Gy, size=16), L(50, y, 142 if on else 116, 48 if on else 54 + (y - 54) * 0.4, color=B if on else "#aaaaaa", w=2 if on else 1.2, dash=not on, arrow=on)]
    return pic(*out, h=108)


# ---------------------------------------------------------------- Meet in the Middle
def mitm_tree():
    # one deep tree of choices against two that are half as deep
    out = []
    def tree(x, y, w, d, col):
        if d == 0: return [C(x, y, 1.8, fill=col, stroke=col, sw=0.5)]
        r = []
        for s in (-1, 1): r += [L(x, y, x + s * w, y + 18, color=col, w=1)] + tree(x + s * w, y + 18, w / 2, d - 1, col)
        return r
    out += tree(62, 10, 26, 4, "#999999") + tree(144, 10, 8, 2, B) + tree(188, 10, 8, 2, B)
    return pic(*out, lab(62, 102, Plain("16 ends"), Gy, size=14), lab(166, 102, Plain("4 and 4"), B, size=14), h=110)


# ---------------------------------------------------------------- Next Permutation
def np_tail():
    # the digits as bars: from the back they rise, until the 3 breaks the row
    out = [L(16, 92, 204, 92, w=1.4)]
    for i, v in enumerate((1, 3, 5, 4, 2)):
        x = 26 + i * 36; tail = i > 1; hot = i == 1
        out += [R(x, 92 - v * 14, 26, v * 14, fill="#ffe2d9" if hot else LB if tail else "white", stroke=O if hot else B if tail else "#999999", sw=1.8), lab(x + 13, 87 - v * 14, str(v), O if hot else B if tail else Gy, size=15)]
    return pic(*out, h=98)


# ---------------------------------------------------------------- Area of a Union of Rectangles
def ru_stick():
    # two posters overlap; on the stick the shared piece counts once
    out = [R(20, 34, 76, 48, fill=LB, stroke=B, sw=1.6), R(58, 12, 80, 48, fill="none", stroke=Gy, sw=1.6), L(77, 12, 77, 82, color=O, w=5)]
    out += [L(168, 12, 168, 82, color=O, w=5), lab(180, 52, Plain("once"), O, anchor="start", size=15), L(100, 70, 156, 60, color=Gy, w=1.4, dash=True)]
    return pic(*out, h=94)


# ---------------------------------------------------------------- Three-Way Partition
def tp_third_rest():
    # the bags of the first and the second, and the rest for the third
    out = []
    for x, bags, col in ((40, (4,), B), (110, (2, 2), B), (180, (3, 1), O)):
        y = 90
        for b in bags: y -= b * 15; out.append(R(x - 20, y, 40, b * 15 - 2, fill=LB if col == B else "#ffe2d9", stroke=col, sw=1.8)); out.append(T(x, y + b * 7.5 + 4, Plain(str(b)), size=14 if b > 1 else 12))
    return pic(*out, L(10, 91, 210, 91, w=1.4), T(40, 108, Plain("first"), size=13, color=B), T(110, 108, Plain("second"), size=13, color=B), T(180, 108, Plain("the rest"), size=13, color=O), h=116)


CUES = {
"three-partition": [
    ("intuition", tp_third_rest(), "The first two have 4 each. So the rest is 4 as well."),
],
"rectangle-union": [
    ("intuition", ru_stick(), "Where both posters are, the stick is covered from top to bottom. The part they share counts only once."),
],
"next-permutation": [
    ("intuition", np_tail(), "The blue tail only falls, so it can't get any larger. The orange 3 in front of it has to go up."),
],
"meet-in-the-middle": [
    ("intuition", mitm_tree(), "With each receipt the ways double. Two short trees have far fewer ends than one long one."),
],
"linear-sieve": [
    ("intuition", ls_job(), "All three divide the $30$. But crossing it out is the job of the $2$, because it is the smallest."),
],
"karatsuba": [
    ("intuition", kara_cross(), "Four lines for four products. You need the blue ones one by one, but the two orange ones only together."),
],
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
"largest-rectangle": [
    ("grids", lr_grid(), "Seen from the third row, $0, 2, 3$ and $3$ free tiles lie one behind the other. The largest carpet that ends here has $2 \\times 3 = 6$."),
],
"gauss-jordan": [
    ("intuition", gj_cafe(), "Take the smaller bill away from the larger one. What is left is one coffee, and it costs $3$."),
    ("small-numbers", gj_pivot(), "In the first column the last line has the largest number. Begin with that one.", "So always begin with the line"),
],
}

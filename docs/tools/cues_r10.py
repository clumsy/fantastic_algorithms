"""Detailed margin cues, part R10: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, random
from math import gcd
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot, Tex


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- binary exponentiation
def bexp():
    bits = "1101"   # 13
    w = 44; x0 = rowx(4, w)
    pw = ["x⁸", "x⁴", "x²", "x"]
    out = [lab(110, 12, "13 = 1101₂"), boxes(x0, 18, list(bits), w=w, hi={i: B for i, b in enumerate(bits) if b == "1"})]
    for i, (p, b) in enumerate(zip(pw, bits)):
        out.append(lab(x0 + i * w + w / 2, 60, p, B if b == "1" else Gy))
    out.append(lab(110, 84, "x¹³ = x⁸·x⁴·x", B))
    return pic(*out, h=90)


# ---------------------------------------------------------------- Poisson disk
def pd_annulus():
    rnd = random.Random(6); cx, cy, r = 110, 60, 22
    out = [C(cx, cy, 2 * r, fill=LB, stroke=B, sw=1), C(cx, cy, r, fill="white", stroke=B, sw=1, dash=True)]
    out.append(C(cx, cy, 4, fill="black", stroke="black"))
    others = [(cx - 30, cy - 30), (cx + 38, cy + 16)]
    for p in others:
        out.append(C(*p, 3, fill="black", stroke="black")); out.append(C(*p, r, fill="none", stroke="#cccccc", sw=0.8))
    for (dx, dy, ok) in ((30, -22, True), (-36, 10, True), (34, 20, False)):
        col = G if ok else Rd
        out.append(C(cx + dx, cy + dy, 3.5, fill=col, stroke=col))
    out.append(lab(cx + 2 * r + 8, 20, "r..2r", B, anchor="start"))
    return pic(*out, h=118)


def pd_grid():
    c = 26; x0, y0 = 40, 8
    out = []
    for i in range(5):
        for j in range(5):
            near = abs(i - 2) <= 2 and abs(j - 2) <= 2
            out.append(R(x0 + j * c, y0 + i * c, c, c, fill=LB if near and not (i == 2 and j == 2) else "white", stroke="#bbbbbb", sw=0.6))
    for (i, j) in ((0, 1), (1, 4), (3, 0), (4, 3), (2, 3)):
        out.append(C(x0 + j * c + 9, y0 + i * c + 12, 3, fill="black", stroke="black"))
    out.append(C(x0 + 2 * c + 13, y0 + 2 * c + 13, 4, fill=Rd, stroke=Rd))
    out.append(lab(x0 + 5 * c + 6, y0 + 2 * c + 16, "r/√2", Gy, anchor="start"))
    return pic(*out, h=y0 + 5 * c + 6)


# ---------------------------------------------------------------- Metropolis-Hastings
def mh_accept():
    p = lambda x: math.exp(-(x - 0.5) ** 2 / 0.04) + 0.5 * math.exp(-(x - 0.2) ** 2 / 0.005)
    X = lambda v: 12 + v * 196
    out = [inner(plot([p], 0, 1, y0=0, y1=1.2, h=100, colors=(Gy,)))]
    Y = lambda v: 90 - v / 1.2 * 80
    x, up, dn = 0.42, 0.5, 0.65
    out.append(C(X(x), Y(p(x)), 4, fill="black", stroke="black"))
    out.append(arrow(X(x), Y(p(x)) - 6, X(up), Y(p(up)) - 6, B)); out.append(lab(X(up), Y(p(up)) - 12, "always", B))
    out.append(arrow(X(x), Y(p(x)) + 8, X(dn), Y(p(dn)) + 8, O)); out.append(lab(X(dn) + 6, Y(p(dn)) + 20, f"p {p(dn) / p(x):.2f}", O, anchor="start"))
    return pic(*out, h=104)


# ---------------------------------------------------------------- Wilson
def wilson_walk():
    s = 24; x0, y0 = 30, 10; n = 6
    out = []
    for i in range(4):
        for j in range(n):
            out.append(C(x0 + j * s * 1.4, y0 + i * s, 2.4, fill="#999999", stroke="#999999"))
    X = lambda j, i: (x0 + j * s * 1.4, y0 + i * s)
    tree = [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3)]
    for a, b in zip(tree, tree[1:]):
        out.append(L(*X(*a), *X(*b), color="black", w=2.4))
    walk = [(1, 0), (2, 0), (2, 1), (1, 1), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (3, 3)]
    for a, b in zip(walk, walk[1:]):
        out.append(L(*X(*a), *X(*b), color="#bbbbbb", w=1.2, dash=True))
    erased = [(1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (3, 3)]
    for a, b in zip(erased, erased[1:]):
        out.append(L(*X(*a), *X(*b), color=B, w=2.4))
    out.append(C(*X(1, 0), 4.5, fill=B, stroke=B))
    out.append(lab(x0 + 2.8 * s * 1.4, y0 + 3 * s + 20, "tree", None)); out.append(lab(X(2, 1)[0] - 6, X(2, 1)[1] + 4, "loop", Gy, anchor="end"))
    return pic(*out, h=y0 + 3 * s + 26)


# ---------------------------------------------------------------- low discrepancy
def ld_error():
    ns = [2 ** k for k in range(4, 15)]
    mc = [(math.log2(n), math.log2(1 / math.sqrt(n))) for n in ns]
    qmc = [(math.log2(n), math.log2((math.log(n) ** 2) / n) - 2) for n in ns]
    return plot([mc, qmc], 4, 14, h=100, colors=(Gy, B), labels=[(8, -3.0, "1/√n", Gy), (8, -8.8, "(log n)²/n", B)])


# ---------------------------------------------------------------- Li Chao tree
def lichao():
    lines = [(0.6, 0.1), (-0.5, 1.0)]
    X = lambda v: 12 + v * 196; Y = lambda v: 96 - v * 80
    out = []
    for (m, c), col in zip(lines, (B, G)):
        out.append(L(X(0), Y(c), X(1), Y(m + c), color=col, w=1.8))
    out.append(L(X(0.5), 8, X(0.5), 100, color=Gy, w=1, dash=True)); out.append(lab(X(0.5), 114, "mid", Gy))
    out.append(lab(X(0.12), Y(0.1 + 0.07) - 6, "keeps node", B, anchor="start"))
    out.append(lab(X(0.97), Y(0.5) - 10, "goes right", G, anchor="end"))
    return pic(*out, h=118)


def lichao_seg():
    lv = 4; Wd = 196; x0 = 12; out = []
    sel = {(3, 1), (2, 1), (2, 2), (3, 6)}
    for d in range(lv):
        cnt = 2 ** d; bw = Wd / cnt
        for i in range(cnt):
            on = (d, i) in sel
            out.append(R(x0 + i * bw + 1, 8 + d * 22, bw - 2, 18, fill=LB if on else "white", stroke=B if on else "#bbbbbb", sw=1.4 if on else 0.6))
    out.append(L(x0 + Wd / 8, 98, x0 + 7 * Wd / 8, 98, color=B, w=2.4))
    out.append(lab(x0 + Wd / 8, 114, "l", B)); out.append(lab(x0 + 7 * Wd / 8, 114, "r", B))
    return pic(*out, h=118)


# ---------------------------------------------------------------- modular inverse (Montgomery's trick)
def mi_clock():
    # a clock with 11 hours: steps of 3 from 0 reach 1 after four steps
    cx, cy, r = 110, 74, 56
    P_ = lambda h, q=r: (cx + q * math.sin(2 * math.pi * h / 11), cy - q * math.cos(2 * math.pi * h / 11))
    walk = [0, 3, 6, 9, 1]
    assert all((a + 3) % 11 == b for a, b in zip(walk, walk[1:]))
    out = [C(cx, cy, r, fill="none", stroke="#999999", sw=1)]
    for a, b in zip(walk, walk[1:]):
        (x1, y1), (x2, y2) = P_(a, r - 14), P_(b, r - 14)
        d = math.hypot(x2 - x1, y2 - y1)
        out.append(arrow(x1, y1, x2 - (x2 - x1) / d * 5, y2 - (y2 - y1) / d * 5, B))
    for h in range(11):
        x, y = P_(h)
        col = Rd if h == 1 else B if h in walk else None
        out.append(C(x, y, 9.5, fill="white", stroke=col or "#999999", sw=1.6 if col else 0.8)); out.append(T(x, y + 4.4, str(h), size=12, color=col or Gy))
    out.append(lab(110, 154, "4 steps of 3", B))
    return pic(*out, h=160)


# ---------------------------------------------------------------- Sprague-Grundy
def sg_nim():
    heaps = [3, 5, 6]
    w = 22; x0 = 70
    out = []
    for k, hv in enumerate(heaps):
        y = 8 + k * 24
        out.append(lab(x0 - 8, y + 15, str(hv), anchor="end"))
        out.append(boxes(x0, y, list(f"{hv:03b}"), w=w, h=22, size=12))
    out.append(L(x0, 82, x0 + 3 * w, 82, color=Gy, w=1))
    x = 3 ^ 5 ^ 6
    out.append(lab(x0 - 8, 101, "xor", Rd, anchor="end")); out.append(boxes(x0, 86, list(f"{x:03b}"), w=w, h=22, size=12, hi={i: Rd for i in range(3)}))
    out.append(lab(x0 + 3 * w + 10, 101, "lose", Rd, anchor="start"))
    return pic(*out, h=114)


def sg_mex():
    out = [lab(40, 18, "moves to", anchor="middle"), boxes(70, 6, ["0", "1", "3"], w=26, h=22, size=12, hi={0: B, 1: B, 2: B})]
    out.append(boxes(70, 48, ["0", "1", "2", "3"], w=26, h=22, size=12, hi={2: Rd}, fills={0: LB, 1: LB, 3: LB}))
    out.append(lab(70 + 2.5 * 26, 92, "mex = 2", Rd))
    return pic(*out, h=98)


def sg_sum():
    vals = [("1", B), ("2", G), ("3", O)]
    out = []
    for k, (v, c) in enumerate(vals):
        out.append(boxes(30 + k * 56, 14, [v], w=34, h=26, hi={0: c}))
        if k:
            out.append(lab(30 + k * 56 - 11, 32, "⊕", Gy))
    out.append(lab(110, 72, "1 ⊕ 2 ⊕ 3 = 0", Rd)); out.append(lab(110, 92, "mover loses", Rd))
    return pic(*out, h=98)


# ---------------------------------------------------------------- heavy-light
def hld_tree():
    pts = {1: (110, 12), 2: (70, 40), 3: (160, 40), 4: (40, 70), 5: (96, 70), 6: (24, 100), 7: (58, 100), 8: (160, 70)}
    par = {2: 1, 3: 1, 4: 2, 5: 2, 6: 4, 7: 4, 8: 3}
    heavy = {2, 4, 6, 8}
    out = []
    for c, p in par.items():
        out.append(edge(*pts[p], *pts[c], r=9, color=Rd if c in heavy else "#bbbbbb", w=2.6 if c in heavy else 1, dash=c not in heavy))
    for k, (x, y) in pts.items():
        out.append(node(x, y, str(k), r=9, size=12, stroke=Rd if k in heavy or k == 1 else "black"))
    out.append(lab(206, 100, "heavy", Rd, anchor="end")); out.append(lab(206, 116, "light", Gy, anchor="end"))
    return pic(*out, h=120)


def hld_array():
    order = ["1", "2", "4", "6", "7", "5", "3", "8"]
    chains = [Rd, Rd, Rd, Rd, G, O, B, B]
    w = 24; x0 = rowx(8, w)
    out = [boxes(x0, 18, order, w=w, hi={i: c for i, c in enumerate(chains)}, sub=[str(i) for i in range(8)])]
    out.append(brace(x0, x0 + 4 * w, 16, "chain", Rd, up=True))
    return pic(*out, h=66)


# ---------------------------------------------------------------- centroid decomposition
def cd_centroid():
    pts = {"c": (110, 56), "a": (50, 26), "b": (50, 86), "d": (170, 26), "e": (170, 86), "f": (16, 26), "g": (204, 86)}
    e = [("c", "a"), ("c", "b"), ("c", "d"), ("c", "e"), ("a", "f"), ("e", "g")]
    out = [edge(*pts[x], *pts[y], r=11, color="#999999") for x, y in e]
    for k, (x, y) in pts.items():
        out.append(node(x, y, k, r=11, stroke=Rd if k == "c" else B if k in "af" else G if k in "eg" else "black"))
    out.append(lab(110, 112, "pieces ≤ 7/2", Rd))
    return pic(*out, h=118)


def cd_paths():
    out = cd_centroid().replace("pieces ≤ 7/2", "u → c → v")
    return out


# ---------------------------------------------------------------- Stern-Brocot
def sb_tree():
    pts = {"1/1": (110, 14), "1/2": (60, 46), "2/1": (160, 46), "1/3": (34, 80), "2/3": (86, 80), "3/2": (134, 80), "3/1": (186, 80)}
    out = []
    for c, p in (("1/2", "1/1"), ("2/1", "1/1"), ("1/3", "1/2"), ("2/3", "1/2"), ("3/2", "2/1"), ("3/1", "2/1")):
        out.append(edge(*pts[p], *pts[c], r=13, color=B if c in ("1/2", "2/3") else "#999999"))
    for k, (x, y) in pts.items():
        out.append(node(x, y, k, r=13, size=12, stroke=B if k in ("1/1", "1/2", "2/3") else "black"))
    out.append(lab(86, 110, Tex("$(1 + 1)/(2 + 1)$"), B))
    return pic(*out, h=116)


def sb_conv():
    x = math.pi - 3
    conv = [(0, 1), (1, 7), (15, 106), (16, 113)]
    out = inner(plot([[(k, h / q) for k, (h, q) in enumerate(conv)]], 0, 3, y0=0, y1=0.16, h=96, colors=(B,), hlines=[x],
                     dots=[(k, h / q, Rd if k % 2 else B) for k, (h, q) in enumerate(conv)]))
    return pic(out, lab(200, 14, "π − 3", Gy, anchor="end"), h=100)


# ---------------------------------------------------------------- Burnside
def bn_fixed():
    out = []
    n = 6
    for k, (r, cnt) in enumerate(((0, 64), (1, 2), (2, 4), (3, 8))):
        cx = 30 + k * 54; cy = 34; rr = 18
        cyc = gcd(n, r) if r else n
        cols = [B, Rd, G, O, Pu, Gy]
        for i in range(n):
            t = 2 * math.pi * i / n - math.pi / 2
            out.append(C(cx + rr * math.cos(t), cy + rr * math.sin(t), 4, fill=cols[i % cyc], stroke=cols[i % cyc]))
        out.append(lab(cx, 72, f"r={r}"))
        out.append(lab(cx, 90, str(cnt), B))
    return pic(*out, h=96)


def bn_cycles():
    out = []
    cx, cy, rr = 110, 54, 36
    for i in range(6):
        t = 2 * math.pi * i / 6 - math.pi / 2
        col = B if i % 2 == 0 else Rd
        out.append(C(cx + rr * math.cos(t), cy + rr * math.sin(t), 6, fill=FILL[col], stroke=col, sw=1.6))
        t2 = 2 * math.pi * (i + 2) / 6 - math.pi / 2
        out.append(L(cx + rr * math.cos(t) * 0.82, cy + rr * math.sin(t) * 0.82, cx + rr * math.cos(t2) * 0.82, cy + rr * math.sin(t2) * 0.82, color=col, w=1, arrow=True))
    out.append(lab(196, 30, "2 cycles", Gy, anchor="end"))
    return pic(*out, h=104)


# ---------------------------------------------------------------- Mo's algorithm
def mo_order():
    qs = [(1, 4), (2, 9), (0, 6), (6, 8), (5, 12), (7, 10)]
    B_ = 4
    order = sorted(qs, key=lambda q: (q[0] // B_, q[1]))
    X = lambda v: 14 + v * 15
    out = []
    for b in range(4):
        out.append(R(X(b * B_), 4, B_ * 15, 98, fill=LB if b % 2 == 0 else "white", stroke="none", sw=0))
    for k, (l, r) in enumerate(order):
        y = 14 + k * 14
        out.append(L(X(l), y, X(r), y, color=B, w=3))
        out.append(lab(X(r) + 6, y + 4, str(k + 1), Gy, anchor="start"))
    return pic(*out, h=120)


def mo_blocks():
    a = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8]
    w = 16; x0 = rowx(12, w)
    hi = {i: Rd for i in (2, 3)} | {i: Rd for i in (8, 9)}
    out = [boxes(x0, 16, [str(v) for v in a], w=w, h=22, size=12, hi=hi, fills={i: LB for i in range(4, 8)})]
    for b in range(4):
        out.append(L(x0 + b * 4 * w, 10, x0 + b * 4 * w, 44, color=Gy, w=1.2))
    out.append(lab(x0 + 6 * w, 62, "whole block", B)); out.append(lab(x0 + 3 * w, 80, "loose", Rd)); out.append(lab(x0 + 9 * w, 80, "loose", Rd))
    return pic(*out, h=86)


# ---------------------------------------------------------------- push-relabel
def prl_heights():
    pts = {"s": (20, 30, 4), "a": (80, 60, 1), "b": (140, 60, 2), "t": (200, 90, 0)}
    Y = lambda h: 100 - h * 20
    out = []
    for k, (x, _, hgt) in pts.items():
        y = Y(hgt)
        out.append(R(x - 14, y, 28, 100 - y + 4, fill="#eeeeee", stroke="#cccccc", sw=0.6))
        out.append(node(x, y, k, r=11, stroke=Rd if k == "a" else "black"))
        out.append(lab(x, 118, f"h={hgt}", Rd if k == "a" else Gy))
    out.append(arrow(32, Y(4) + 6, 70, Y(1) - 6, B)); out.append(arrow(148, Y(2) + 10, 190, Y(0) - 8, B))
    out.append(arrow(80, Y(1) - 14, 80, Y(3) + 2, Rd)); out.append(lab(94, Y(3) + 4, "relabel", Rd, anchor="start"))
    return pic(*out, h=124)


# ---------------------------------------------------------------- broken profile
def bp_profile():
    s = 22; x0, y0 = 40, 8; n, m = 5, 4
    out = []
    for i in range(m):
        for j in range(n):
            filled = i < 1 or (i == 1 and j < 2)
            out.append(R(x0 + j * s, y0 + i * s, s, s, fill="#dddddd" if filled else "white", stroke="#999999", sw=0.6))
    out.append(R(x0 + 3 * s + 2, y0 + 1 * s + 2, s - 4, 2 * s - 4, fill=LB, stroke=B, sw=1.2))
    out.append(R(x0 + 0 * s + 2, y0 + 2 * s + 2, s - 4, s - 4, fill=LB, stroke=B, sw=1.2))
    out.append(R(x0 + 2 * s, y0 + 1 * s, s, s, fill="none", stroke=Rd, sw=2))
    out.append(lab(x0 + n * s + 6, y0 + 1 * s + 15, "next", Rd, anchor="start"))
    out.append(lab(110, y0 + m * s + 16, "profile", B))
    return pic(*out, h=y0 + m * s + 22)


CUES = {
"binary-exponentiation": [
    ("intuition", bexp(), "$x^{13}$: square to $x^2, x^4, x^8$, and multiply in the powers whose bit of $13 = 1101_2$ is set, three multiplications."),
],
"poisson-disk": [
    ("growing-from-active-points", pd_annulus(), "Candidates around the active point land in the ring from $r$ to $2r$; one too close to an existing point (red) is rejected."),
    ("growing-from-active-points", pd_grid(), "Cells $r/\\sqrt2$ wide hold one point at most; a candidate (red) checks only the $5 \\times 5$ cells around it (blue).", "Checking a candidate against every point"),
],
"metropolis-hastings": [
    ("intuition", mh_accept(), "From the black point a move uphill is always accepted; one downhill is accepted with chance $p(y)/p(x)$."),
],
"wilson": [
    ("intuition", wilson_walk(), "A random walk from the blue vertex goes round a loop before reaching the tree; erasing the loop leaves the blue path, added to the tree."),
],
"low-discrepancy": [
    ("discrepancy-and-error", ld_error(), "Error against $n$, on log scales: random points fall like $1/\\sqrt n$, low-discrepancy points like $(\\log n)^2/n$."),
],
"li-chao-tree": [
    ("intuition", lichao(), "The node keeps the line that is lower at its middle (blue); the loser can only win on one side, so it goes down that one."),
    ("segments", lichao_seg(), "A segment over $[l, r]$ is stored at the few nodes whose ranges it covers fully (blue), as a range update would be.", "A segment, a line valid only"),
],
"modular-inverse": [
    ("intuition", mi_clock(), "Steps of $3$ on a clock with $11$ hours: $3$, $6$, $9$, and the fourth one ends at $1$. So $4$ undoes $3$."),
],
"sprague-grundy": [
    ("intuition", sg_nim(), "Heaps $3, 5, 6$: their binary columns xor to $000$, every column even, so the player to move loses."),
    ("grundy-values", sg_mex(), "A position with moves to values $0, 1, 3$ has Grundy value $\\text{mex} = 2$, the smallest missing.", "For any impartial game, define"),
    ("grundy-values", sg_sum(), "Three independent games with values $1, 2, 3$: the sum has value $1 \\oplus 2 \\oplus 3 = 0$.", "The useful part is sums"),
],
"heavy-light": [
    ("intuition", hld_tree(), "Each vertex's heavy edge (red) goes to its biggest subtree; the path from $7$ to the root uses one light edge."),
    ("chains-in-an-array", hld_array(), "Numbering chain by chain: the heavy chain $1, 2, 4, 6$ takes positions $0$ to $3$, so a path query is a few array ranges.", "Number the vertices chain by chain"),
],
"centroid-decomposition": [
    ("intuition", cd_centroid(), "Removing the centroid $c$ of these $7$ vertices leaves pieces of $2, 1, 1, 2$, each at most half."),
    ("paths-through-centroids", cd_paths(), "A path from the blue piece to the green one has to pass through $c$; other paths stay inside one piece.", "The key property"),
],
"stern-brocot": [
    ("intuition", sb_tree(), "Each fraction is the mediant of its nearest ancestors: between $1/2$ and $1/1$ sits $(1 + 1)/(2 + 1) = 2/3$."),
    ("continued-fractions", sb_conv(), "Convergents of $\\pi - 3$: $0, 1/7, 15/106, 16/113$, alternately below (blue) and above (red).", "The convergents"),
],
"burnside": [
    ("intuition", bn_fixed(), "Necklaces of $6$ beads in $2$ colours: rotations by $0..3$ fix $64, 2, 4, 8$ colourings; with $r = 4, 5$ the average is $84/6 = 14$."),
    ("necklaces-and-cubes", bn_cycles(), "Rotating $6$ beads by $2$ steps makes $\\gcd(6, 2) = 2$ cycles; a fixed colouring is constant on each.", "Rotating a necklace of"),
],
"mo-algorithm": [
    ("intuition", mo_order(), "Queries sorted by the block of their left end, then by right end: the window's right end sweeps forward within each block."),
    ("blocks", mo_blocks(), "Blocks of $4$: the range $[2, 9]$ is two loose elements at each end and one whole block.", "a range"),
],
"push-relabel": [
    ("intuition", prl_heights(), "Excess runs only to a lower neighbour; $a$ is full with nothing below it, so it is relabelled up."),
],
"broken-profile": [
    ("intuition", bp_profile(), "Filling in reading order: at the red cell, only which cells of the next row's worth are covered matters, the profile mask."),
],
}

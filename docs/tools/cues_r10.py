"""Detailed margin cues, part R10: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, random
from math import gcd
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import Plain, C, L, R, P, T, W, plot, Tex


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


# ---------------------------------------------------------------- Stern-Brocot Trees and Continued Fractions
def sb_between():
    # 1/5 and 1/4 with 2/9 between them, and the year
    X = lambda v: 20 + (v - 0.19) / 0.07 * 180; out = [L(14, 50, 208, 50, color=Gy, w=1.2)]
    for (p, q), col in (((1, 5), B), ((1, 4), B), ((2, 9), Rd)):
        out += [L(X(p / q), 44, X(p / q), 56, color=col, w=2), lab(X(p / q), 36, Plain(f"{p}/{q}"), col, size=14)]
    out += [arrow(X(0.2422), 82, X(0.2422), 58, "black"), lab(X(0.2422), 96, "the year", "black", anchor="middle")]
    return pic(*out, lab(X(2 / 9), 72, Plain("(1+1)/(5+4)"), Rd), h=102)


# ---------------------------------------------------------------- Learning with Errors and Homomorphic Encryption
def lwe_round():
    # the clock from 0 to 97 in four parts; 72 is where 3 belongs, 74 is what arrives
    X = lambda v: 12 + v * 2; out = [L(X(0), 50, X(97), 50, color=Gy, w=1.2)]
    for k in range(5): out.append(L(X(24 * k), 45, X(24 * k), 55, color=Gy, w=1.2))
    for k in range(4): out.append(lab(X(24 * k) + (3 if k == 0 else 0), 70, str(k), Rd if k == 3 else "black", size=14))
    out += [arrow(X(74), 26, X(74), 47, B), lab(X(74) + 4, 20, "74", B, size=14), lab(X(86), 88, Plain("up to 84"), Gy), L(X(60), 60, X(60), 80, color=Rd, w=1, dash=True), L(X(84), 60, X(84), 80, color=Rd, w=1, dash=True)]
    return pic(*out, h=94)


def lwe_add():
    out = []
    for k, (a, t, col, m) in enumerate((("12, 40", "67", B, "1"), ("55, 9", "65", B, "2"), ("67, 49", "35", Rd, "3"))):
        y = 8 + k * 30 + (6 if k == 2 else 0)
        out += [boxes(12, y, [a], w=76, h=22, size=13), boxes(92, y, [t], w=40, h=22, size=13, hi={0: col}), lab(146, y + 16, Plain("locks a " + m), col, anchor="start")]
    out.append(L(12, 65, 206, 65, color="black", w=1.4))
    return pic(*out, h=102)


# ---------------------------------------------------------------- Faces of a Planar Graph and Point Location
def pf_turn():
    # arriving from E at the corner G: three ways on, the leftmost goes to C
    g = (110, 62); out = [arrow(136, 8, 114, 48, B, w=2), lab(150, 16, Plain("from E"), B, anchor="start")]
    for (x, y), k, col in (((186, 92), "C", Rd), ((78, 112), "B", Gy), ((30, 26), "F", Gy)):
        dx, dy = x - g[0], y - g[1]; n = (dx * dx + dy * dy) ** 0.5
        out += [arrow(g[0] + dx / n * 12, g[1] + dy / n * 12, x, y, col, w=2 if col == Rd else 1.4), lab(x + dx / n * 12, y + dy / n * 12 + 5, k, col, size=14)]
    out += [node(*g, "G", r=11), lab(150, 66, "leftmost", Rd, anchor="start")]
    return pic(*out, h=132)


def pf_euler():
    out = []
    for k, (n, w, col) in enumerate((("7", "corners", "black"), ("−10", "streets", "black"), ("+5", "regions", "black"), ("= 2", "always", Rd))):
        out += [lab(30 + k * 54, 26, Plain(n), col, size=17), lab(30 + k * 54, 46, w, col if col == Rd else Gy)]
    return pic(*out, h=54)


# ---------------------------------------------------------------- Regret Matching and CFR
def rm_notes():
    # after the first round the notes say 0, 1, 2
    out = [L(20, 82, 204, 82, color="black", w=1.2)]
    for k, (n, v, p) in enumerate((("rock", 0, "0"), ("paper", 1, "1 in 3"), ("scissors", 2, "2 in 3"))):
        x = 50 + k * 60; col = [Gy, B, Rd][k]
        if v: out.append(R(x - 18, 82 - v * 28, 36, v * 28, fill=[None, LB, LR][k], stroke=col, sw=1.6))
        out += [lab(x, 98, n), lab(x, 76 - v * 28, Plain(p), col)]
    return pic(*out, h=104)


def rm_queen():
    # the queen facing a bet: king three times in four
    out = []
    for k in range(4): out += [R(14 + k * 30, 10, 24, 34, fill=LR if k < 3 else LG, stroke=Rd if k < 3 else G, sw=1.6, rx=3), lab(26 + k * 30, 32, "K" if k < 3 else "J", Rd if k < 3 else G, size=15), lab(26 + k * 30, 62, "−2" if k < 3 else "+2", Rd if k < 3 else G)]
    return pic(*out, lab(138, 26, Plain("pay: −1"), "black", anchor="start", size=13), lab(138, 50, Plain("give up: −1"), "black", anchor="start", size=13), h=70)


# ---------------------------------------------------------------- Mo's Algorithm and Square Root Decomposition
def mo_cars():
    # the four questions about nine cars, in the good order, with the steps of the window between them
    X = lambda v: 34 + v * 18; out = []
    for k, c in enumerate("rbrgbyggr"): out.append(R(X(k), 8, 18, 18, fill={"r": LR, "b": LB, "g": LG, "y": "#ffe2d9"}[c], stroke={"r": Rd, "b": B, "g": G, "y": O}[c], sw=1.4))
    for k, (n, l, r, st) in enumerate((("C", 1, 3, "5"), ("A", 0, 4, "+2"), ("B", 5, 8, "+9"), ("D", 6, 8, "+1"))):
        y = 44 + k * 22; out += [lab(14, y + 5, n, "black", size=14), L(X(l), y, X(r + 1), y, color=B, w=4), lab(214, y + 5, Plain(st), Rd, anchor="end", size=13)]
    return pic(*out, h=122)


# ---------------------------------------------------------------- Metropolis-Hastings
def mh_islands():
    # three islands with 1, 2 and 3 thousand people, and how often she goes
    p = {"A": (36, 88, 13), "B": (110, 26, 18), "C": (184, 88, 22)}; out = []
    for a, b, t, x, y in (("B", "A", "1 in 2", 52, 44), ("C", "B", "2 in 3", 170, 44), ("C", "A", "1 in 3", 106, 106)):
        (x1, y1, r1), (x2, y2, r2) = p[a], p[b]; d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
        out += [arrow(x1 + ux * (r1 + 3), y1 + uy * (r1 + 3), x2 - ux * (r2 + 3), y2 - uy * (r2 + 3), Rd), lab(x, y, t, Rd)]
    out += [node(x, y, Plain(k), r=r, stroke=B, size=15) for k, (x, y, r) in p.items()]
    return pic(*out, h=118)


CUES = {
"metropolis-hastings": [
    ("intuition", mh_islands(), "Towards the smaller island she goes only sometimes, as the red arrows say. The other way round she always goes."),
],
"regret-matching": [
    ("intuition", rm_notes(), "After one round your notes say $0$, $1$ and $2$. So you play paper once in three times and scissors twice."),
    ("kuhn-poker", rm_queen(), "I hold the queen, and you bet. On average I lose one coin either way.", "And it bluffs exactly the right amount."),
],
"planar-faces": [
    ("intuition", pf_turn(), "You come from $E$ and have three ways on. Take the one furthest to the left."),
    ("why-you-come-back", pf_euler(), "Corners minus streets plus regions is always $2$, for every map in one piece.", "Counting is a good check."),
],
"learning-with-errors": [
    ("intuition", lwe_round(), "A locked $3$ arrives as $74$ instead of $72$. That is still in its part, so you read $3$."),
    ("adding-and-the-noise-budget", lwe_add(), "Add a locked $1$ and a locked $2$, and you have a locked $3$. Nobody opened anything.", "Lock a $1$ with the first bill"),
],
"stern-brocot": [
    ("intuition", sb_between(), "Between $1/5$ and $1/4$ lies $2/9$. The year is on its right, so you go on there."),
],
"binary-exponentiation": [
    ("intuition", bexp(), "$13 = 8 + 4 + 1$, so $x^{13} = x^8 \\cdot x^4 \\cdot x$. The bits of $13$ say which squares you need."),
],
"poisson-disk": [
    ("growing-from-active-points", pd_annulus(), "Candidates around the active point land in the ring from $r$ to $2r$; one too close to an existing point (red) is rejected."),
    ("growing-from-active-points", pd_grid(), "Cells $r/\\sqrt2$ wide hold one point at most; a candidate (red) checks only the $5 \\times 5$ cells around it (blue).", "Checking a candidate against every point"),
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
"burnside": [
    ("intuition", bn_fixed(), "Necklaces of $6$ beads in $2$ colours: rotations by $0..3$ fix $64, 2, 4, 8$ colourings; with $r = 4, 5$ the average is $84/6 = 14$."),
    ("necklaces-and-cubes", bn_cycles(), "Rotating $6$ beads by $2$ steps makes $\\gcd(6, 2) = 2$ cycles; a fixed colouring is constant on each.", "Rotating a necklace of"),
],
"mo-algorithm": [
    ("intuition", mo_cars(), "Four questions about nine cars. The red numbers are how far the window moves, $17$ in all."),
    ("blocks", mo_blocks(), "Whole blocks have a label. Only the loose ends are read one by one.", "Take $16$ numbers"),
],
"push-relabel": [
    ("intuition", prl_heights(), "Excess runs only to a lower neighbour; $a$ is full with nothing below it, so it is relabelled up."),
],
"broken-profile": [
    ("intuition", bp_profile(), "Filling in reading order: at the red cell, only which cells of the next row's worth are covered matters, the profile mask."),
],
}

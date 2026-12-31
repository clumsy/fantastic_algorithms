"""Detailed margin cues, part R17: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, random
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot, Tex, Plain


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- garbled circuits
def gc_gate():
    # two passwords open one box, and in it lies the next password
    out = [boxes(14, 14, [Plain("fox0")], w=52, h=22, size=12, mono=False, hi={0: B}), boxes(14, 48, [Plain("ink0")], w=52, h=22, size=12, mono=False, hi={0: B})]
    out += [arrow(68, 25, 96, 38, Gy), arrow(68, 59, 96, 46, Gy)]
    out += [R(98, 27, 44, 30, fill=LB, stroke=B, sw=1.4), lab(120, 47, "box", B), arrow(144, 42, 162, 42, Gy)]
    out.append(boxes(164, 31, [Plain("sand")], w=48, h=22, size=12, mono=False, hi={0: Rd}))
    return pic(*out, h=80)


# ---------------------------------------------------------------- CRDTs
def crdt_merge():
    w = 30; x0 = 70
    out = [lab(x0 - 6, 23, "replica 1", anchor="end"), boxes(x0, 8, ["3", "0", "1"], w=w, hi={0: B}),
           lab(x0 - 6, 53, "replica 2", anchor="end"), boxes(x0, 38, ["2", "4", "1"], w=w, hi={1: G}),
           lab(x0 - 6, 89, "merge", Rd, anchor="end"), boxes(x0, 74, ["3", "4", "1"], w=w, hi={0: Rd, 1: Rd, 2: Rd})]
    for i, nm in enumerate("ABC"):
        out.append(lab(x0 + i * w + w / 2, 112, nm, Gy))
    out.append(lab(x0 + 3 * w + 8, 89, "sum 8", Rd, anchor="start"))
    return pic(*out, h=116)


# ---------------------------------------------------------------- Runge-Kutta
def rk_hour():
    # one hour of y' = y from 1: Euler's 2, the midpoint method's 2.5, and the truth e
    exact = [(t / 20, math.exp(t / 20)) for t in range(21)]
    return plot([exact, [(0, 1), (1, 2)], [(0, 1), (1, 2.5)]], 0, 1.35, y0=0.8, y1=2.9, h=110, colors=(Gy, Rd, B),
                dots=[(0, 1, Gy), (1, 2, Rd), (1, 2.5, B), (1, math.e, Gy)],
                labels=[(1.17, 1.93, "2", Rd), (1.17, 2.36, "2.5", B), (1.19, 2.72, "2.718", Gy)])


def rk_half():
    # the look at half-time: walk half an hour at speed 1 to 1.5, then start again at speed 1.5
    return plot([[(0, 1), (0.5, 1.5)], [(0, 1), (1, 2.5)]], 0, 1.35, y0=0.8, y1=2.8, h=110, colors=(Rd, B), dashed=(0,),
                dots=[(0, 1, Gy), (0.5, 1.5, Rd), (1, 2.5, B)],
                labels=[(0.72, 1.36, "speed 1.5", Rd), (1.17, 2.42, "2.5", B)])


def rk_stiff():
    # Euler for y' = -50 y with step 0.1: each step multiplies by -4
    ys = [1]
    for _ in range(3):
        ys.append(ys[-1] + 0.1 * -50 * ys[-1])
    assert [round(v) for v in ys] == [1, -4, 16, -64]
    return plot([[(k, v) for k, v in enumerate(ys)]], 0, 3.5, y0=-72, y1=30, h=110, colors=(Rd,), hlines=(0,),
                dots=[(k, v, Rd) for k, v in enumerate(ys)],
                labels=[(1.1, -22, Plain("\u22124"), Rd), (2, 24, "16", Rd), (2.55, -64, Plain("\u221264"), Rd)])


# ---------------------------------------------------------------- dithering
def dith_fs():
    s_ = 34; x0 = 59; y0 = 14
    cells = {(0, 1): ("0.4", Rd), (0, 2): ("7/16", B), (1, 0): ("3/16", B), (1, 1): ("5/16", B), (1, 2): ("1/16", B)}
    out = []
    for r_ in range(2):
        for c in range(3):
            t, col = cells.get((r_, c), ("", None))
            out.append(R(x0 + c * s_, y0 + r_ * s_, s_, s_, fill=FILL.get(col, "white") if col else "#f4f4f4", stroke=col or "#cccccc", sw=1.2 if col else 0.6))
            if t:
                out.append(T(x0 + c * s_ + s_ / 2, y0 + r_ * s_ + 21, t, size=12, color=col))
    out.append(lab(110, y0 + 2 * s_ + 18, "0.4 → black", Rd))
    return pic(*out, h=y0 + 2 * s_ + 24)


# ---------------------------------------------------------------- flood fill
def ff_grid():
    g = ["#######", "#..#..#", "#..#..#", "#.....#", "###.###"]
    s = 16; x0 = 50; out = []
    order = {}
    from collections import deque
    q = deque([(1, 1)]); seen = {(1, 1)}; k = 0
    while q:
        r_, c = q.popleft(); order[(r_, c)] = k; k += 1
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (r_ + dr, c + dc)
            if 0 <= n[0] < 5 and 0 <= n[1] < 7 and g[n[0]][n[1]] == "." and n not in seen:
                seen.add(n); q.append(n)
    for i, rw in enumerate(g):
        for j, ch in enumerate(rw):
            fill = "#555" if ch == "#" else (LB if (i, j) in order else "white")
            out.append(R(x0 + j * s, 8 + i * s, s, s, fill=fill, stroke="#999999", sw=0.5))
    out.append(C(x0 + 1.5 * s, 8 + 1.5 * s, 4, fill=Rd, stroke=Rd))
    out.append(lab(x0 + 3.5 * s, 8 + 5 * s + 14, f"{len(order)} cells filled", B))
    return pic(*out, h=8 + 5 * s + 18)


# ---------------------------------------------------------------- 3D hull
def h3_visible():
    pts = {"a": (30, 96), "b": (110, 110), "c": (190, 90), "d": (100, 30), "e": (150, 50)}
    out = [P([pts["a"], pts["b"], pts["d"]], color="#999999", w=1, close=True, fill="#eeeeee"), P([pts["b"], pts["c"], pts["e"]], color=Rd, w=1.2, close=True, fill=LR),
           P([pts["b"], pts["e"], pts["d"]], color=Rd, w=1.2, close=True, fill=LR)]
    p = (178, 22)
    for k in ("b", "c", "d"):
        out.append(L(*p, *pts[k], color=B, w=1.4, dash=True))
    out.append(C(*p, 4.5, fill=B, stroke=B)); out.append(lab(p[0] + 8, p[1], "p", B, anchor="start"))
    out.append(lab(130, 124, "visible faces", Rd))
    return pic(*out, h=128)


# ---------------------------------------------------------------- Lamport Clocks and Vector Clocks
def vc_two():
    # Bob's answer against Ann's question, and against Cem's bike
    out = []
    for r, (word, a, b) in enumerate((("Ann", (1, 0, 0), (1, 2, 0)), ("Cem", (0, 0, 1), (1, 2, 0)))):
        y = 26 + r * 58
        out += [lab(34, y + 15, word, anchor="end"), lab(34, y + 39, "Bob", anchor="end")]
        out += [boxes(42, y, [str(v) for v in a], w=30, h=20, hi={i: Rd for i in range(3) if a[i] > b[i]}), boxes(42, y + 24, [str(v) for v in b], w=30, h=20, hi={i: B for i in range(3) if b[i] > a[i]})]
        out.append(lab(142, y + 27, "he knew it" if all(x <= z for x, z in zip(a, b)) else "neither", B if r == 0 else Rd, anchor="start"))
    return pic(*out, h=132)


# ---------------------------------------------------------------- Discrete Cosine Transform
def dct_four():
    # 10 20 30 40, rounded to two shapes, and back
    c = lambda k, j: math.cos(math.pi * k * (2 * j + 1) / 8) * math.sqrt((1 if k == 0 else 2) / 4)
    x = [10, 20, 30, 40]; X = [sum(x[j] * c(k, j) for j in range(4)) for k in range(4)]; q = [10 * round(v / 10) for v in X]; back = [sum(q[k] * c(k, j) for k in range(4)) for j in range(4)]
    assert q == [50, -20, 0, 0] and [round(v) for v in back] == [12, 20, 30, 38]
    out = []
    for vals, x0, col, word in ((x, 14, B, "before"), (back, 122, Rd, "after")):
        for j, v in enumerate(vals): out += [R(x0 + j * 22, 78 - v * 1.4, 19, v * 1.4, fill=FILL[col], stroke=col, sw=1.2), lab(x0 + j * 22 + 9.5, 74 - v * 1.4, str(round(v)), col)]
        out.append(lab(x0 + 43, 96, word, col))
    return pic(*out, h=102)


# ---------------------------------------------------------------- Asymmetric Numeral Systems
def ans_walk():
    # aaba from 3: 4, 5, 23, 30 on a line
    X = lambda v: 14 + v * 6.2; out = [L(X(0), 62, X(32), 62, color=Gy, w=1.2)]
    pts = [3, 4, 5, 23, 30]
    for a, b in zip(pts, pts[1:]):
        col = Rd if b == 23 else B
        out.append(arc(X(a), X(b), 58, h=34 if b == 23 else 18 if b == 30 else 9, color=col, arrow=b > 5))
    for v in (3, 5, 23, 30): out += [L(X(v), 58, X(v), 66, color="black", w=1.2), lab(X(v), 82, str(v), "black", size=13)]
    out += [lab(X(14), 24, "b", Rd, size=14), lab(X(26.5), 34, "a", B, size=14), lab(X(4), 42, "a a", B, size=13)]
    return pic(*out, h=88)


# ---------------------------------------------------------------- Bootstrap: Confidence Intervals by Resampling
def bst_hat():
    # five slips, one round of drawing: 1,800 and 3,100 once, 2,200 twice, 7,000 once
    out = [lab(6, 24, "hat", "black", anchor="start"), lab(6, 78, "draw", "black", anchor="start")]
    v = ["1.8", "2.2", "2.5", "3.1", "7.0"]; X = lambda k: 56 + k * 36
    for k, t in enumerate(v): out += [R(X(k) - 15, 8, 30, 24, fill="#eeeeee" if t == "2.5" else "white", stroke=Gy if t == "2.5" else "black", rx=2), lab(X(k), 25, t, Gy if t == "2.5" else "black", size=13)]
    for k, s in enumerate((0, 1, 1, 3, 4)): out += [L(X(s), 33, X(k), 60, color=B if s == 1 else "#999999", w=1.6 if s == 1 else 1.1), R(X(k) - 15, 62, 30, 24, fill=LB if s == 1 else "white", stroke=B if s == 1 else "black", rx=2), lab(X(k), 79, v[s], B if s == 1 else "black", size=13)]
    return pic(*out, lab(X(2), 102, "middle", B), h=108)


# ---------------------------------------------------------------- Maximal Cliques by Bron-Kerbosch
def bk_pivot():
    # Bob knows A, C, D, G; only B, E, F are left to begin with
    at = {"A": (60, 18), "C": (30, 60), "D": (60, 102), "G": (110, 18), "B": (104, 60), "E": (176, 36), "F": (176, 84)}; out = []
    for k in "ACDG": out.append(edge(*at["B"], *at[k], r=12, color="#999999"))
    for k, (x, y) in at.items(): out.append(node(x, y, k, r=12, stroke=Rd if k == "B" else B if k in "EF" else Gy, fill="white" if k in "ACDG" else None))
    return pic(*out, lab(36, 126, "skip", Gy), lab(176, 118, "begin here", B), h=132)


# ---------------------------------------------------------------- Confidence Sequences: Intervals You Can Watch
def cs_money():
    # the money of the post's gambler over 11 tosses, on a scale where each step up is a factor
    v = [1.0]
    for f in "HHHTHHHHHHH": v.append(v[-1] * (1.5 if f == "H" else 0.5))
    X = lambda k: 22 + k * 16.5; Y = lambda w: 100 - math.log(w) * 25
    out = [L(X(0), Y(20), X(11) + 8, Y(20), color=Rd, w=1.2, dash=True), lab(X(0), Y(20) - 6, "20", Rd, anchor="start", size=13), L(X(0), 100, X(11) + 8, 100, color="#999999", w=1), P([(X(k), Y(w)) for k, w in enumerate(v)], color=B, w=2)]
    for k, w in enumerate(v): out.append(C(X(k), Y(w), 3.2, fill=Rd if w > 20 else B, stroke=Rd if w > 20 else B))
    return pic(*out, lab(X(4) + 4, Y(v[4]) + 18, "tails", Gy), lab(X(11), 116, "11 tosses", Gy, anchor="end"), h=122)


# ---------------------------------------------------------------- Conformal Prediction: Intervals for Any Model
def cp_line():
    # nine errors in order and the ten places where the next one can stand
    v = ["0", ".5", "1", "1.5", "2", "2.5", "3", "4", "7"]; w = 21; x0 = 16
    out = [boxes(x0, 34, v, w=w, h=24, size=12, hi={7: Rd})]
    for k in range(10):
        x = x0 + k * w; out.append(arrow(x, 12, x, 31, B if k < 8 else "#999999", w=1.6 if k < 8 else 1.2))
    out += [brace(x0, x0 + 7 * w, 70, Plain("8 of 10 places"), B)]
    return pic(*out, h=104)


# ---------------------------------------------------------------- Confidence Intervals by Counting: Medians, Rare Events, Proportions
def ci_five():
    # five people as coins: only two of 32 outcomes are bad
    out = []
    for r, (row_, col, word) in enumerate((("HHHHH", Rd, "all above"), ("TTTTT", Rd, "all below"), ("HTHHT", B, "fine"))):
        y = 18 + r * 32
        for k, c in enumerate(row_): out.append(node(16 + k * 26, y, c, r=11, stroke=col))
        out.append(lab(142, y + 5, word, col, anchor="start"))
    return pic(*out, h=98)


# ---------------------------------------------------------------- Minimum Spanning Arborescence by Chu-Liu/Edmonds
def dm_ring():
    # B and C feed each other; three ways to break in, by what they cost more
    b, c = (110, 26), (110, 96)
    out = [arc(100, 100, 60, h=1, color="none")] if False else []
    out += [arrow(104, 40, 104, 82, Rd, w=2), arrow(116, 82, 116, 40, Rd, w=2), lab(96, 66, "2", Rd, size=13), lab(125, 66, "1", Rd, size=13)]
    for y1, y2, t, col in ((10, 22, Plain("9 − 1 = 8"), Gy), (46, 32, Plain("6 − 1 = 5"), B), (96, 96, Plain("8 − 2 = 6"), Gy)):
        out += [arrow(68, y1, 95, y2, col, w=2 if col == B else 1.3), lab(64, y1 + 5, t, col, anchor="end")]
    return pic(*out, node(*b, "B", r=13, stroke=Rd), node(*c, "C", r=13, stroke=Rd), lab(140, 66, "the ring", Rd, anchor="start"), h=114)


# ---------------------------------------------------------------- Dithering
def dith_row():
    # five pixels of 40%: black white black white black, and the debts between them
    out = []; w = 38; x0 = 15
    for k, (p, d) in enumerate((("0", "40"), ("1", "−20"), ("0", "20"), ("1", "−40"), ("0", "0"))):
        x = x0 + k * w; out += [R(x, 14, w, 34, fill="black" if p == "0" else "white", stroke="black", sw=1.2)]
        if k < 4: out += [arc(x + w / 2, x + 1.5 * w, 52, h=12, color=Rd, up=False, arrow=True), lab(x + w, 82, Plain(d), Rd, size=13)]
    return pic(*out, lab(110, 102, Plain("2 of 5 = 40%"), "black"), h=108)


# ---------------------------------------------------------------- Expression Parsing: Shunting-Yard and Pratt
def ep_pile():
    # after reading 3 + 4 *: the output and the pile with + below *
    out = [lab(8, 26, "output", "black", anchor="start"), boxes(70, 10, ["3", "4"], w=26, h=24, size=14)]
    for k, (t, col) in enumerate((("*", Rd), ("+", B))): out += [R(74, 58 + k * 26, 44, 24, fill=FILL[col], stroke=col, sw=1.5), T(96, 75 + k * 26, t, size=16, color=col, mono=True)]
    return pic(*out, lab(8, 88, "waiting", "black", anchor="start"), lab(130, 76, "goes first", Rd, anchor="start"), lab(130, 101, "goes last", B, anchor="start"), h=116)


# ---------------------------------------------------------------- Flows with Lower Bounds: Circulations and Demands
def fl_lines():
    # three shifts with two lines each that must be filled, and the seventh nurse
    out = []
    for k, (n, a, col) in enumerate((("early", "11", B), ("late", "112", B), ("night", "22", B))):
        y = 12 + k * 32; out.append(lab(8, y + 16, n, "black", anchor="start"))
        for j in range(2): out += [R(58 + j * 34, y, 30, 22, fill=LB, stroke=B, sw=1.6), lab(73 + j * 34, y + 16, "T" + a[j], B)]
        if len(a) > 2: out += [R(126, y, 30, 22, fill=LG, stroke=G, sw=1.6), lab(141, y + 16, "T" + a[2], G)]
    return pic(*out, lab(166, 60, "is left", G, anchor="start"), h=106)


# ---------------------------------------------------------------- Multiplying Encrypted Bits: the GSW Scheme
def gsw_wipe():
    # the secret (1, 3) through locked bits: 1 then 1 survives, 1 then 0 is wiped out
    out = []
    for r, (m2, res, col) in enumerate((("1", "1, 3", B), ("0", "0, 0", Rd))):
        y = 14 + r * 46
        out += [boxes(6, y, ["1, 3"], w=42, h=26, size=13, hi={0: B}), arrow(50, y + 13, 66, y + 13, Gy), R(68, y, 28, 26, fill="#eeeeee", stroke="black", sw=1.4, rx=4), lab(82, y + 18, "1", "black", size=14), arrow(98, y + 13, 114, y + 13, Gy),
                R(116, y, 28, 26, fill="#eeeeee", stroke="black", sw=1.4, rx=4), lab(130, y + 18, m2, "black", size=14), arrow(146, y + 13, 162, y + 13, Gy), boxes(164, y, [res], w=48, h=26, size=13, hi={0: col})]
    return pic(*out, h=92)


# ---------------------------------------------------------------- Haar Wavelet Transform
def haar_pair():
    # 10 and 4 as 7, give or take 3; 6 and 6 as 6, give or take 0
    out = []; Y = lambda v: 96 - v * 7.4
    for x0, (a, b), txt in ((14, (10, 4), "7 and 3"), (122, (6, 6), "6 and 0")):
        m = (a + b) / 2
        for k, v in enumerate((a, b)): out += [R(x0 + k * 40, Y(v), 32, 96 - Y(v), fill=LB, stroke=B, sw=1.4), lab(x0 + 16 + k * 40, Y(v) - 5, str(v), "black", size=14)]
        out += [L(x0 - 6, Y(m), x0 + 78, Y(m), color=Rd, w=1.6, dash=True), lab(x0 + 36, 116, Plain(txt), Rd, size=15)]
    return pic(*out, h=122)


# ---------------------------------------------------------------- k-means and k-means++
def km_road():
    # houses at 1, 2, 9, 10 and the stations in three rounds
    X = lambda v: 8 + v * 20; out = []
    for k, st in enumerate(((1, 2), (1, 7), (1.5, 9.5))):
        y = 26 + k * 34; out.append(L(X(0.4), y, X(10.4), y, color="#bbbbbb", w=1.2))
        for h in (1, 2, 9, 10): near = min(st, key=lambda s: abs(s - h)); out.append(R(X(h) - 5, y - 5, 10, 10, fill=LB if near == st[0] else LG, stroke=B if near == st[0] else G, sw=1.4))
        for s, col in zip(st, (B, G)): out.append(P([(X(s) - 6, y - 19), (X(s) + 6, y - 19), (X(s), y - 9)], color=col, fill=col, close=True))
    for h in (1, 2, 9, 10): out.append(lab(X(h), 116, str(h), "black", size=13))
    return pic(*out, h=122)


# ---------------------------------------------------------------- k-d Trees
def kd_river():
    # you, a cafe at 200 m, the river at 300 m
    you = (76, 62); r = 44
    out = [R(142, 4, 16, 116, fill=LB, stroke=B, sw=1), lab(150, 134, "river", B), C(*you, r, fill="none", stroke=Rd, sw=1.4, dash=True), C(*you, 4, fill=Rd, stroke=Rd), lab(you[0] - 8, you[1] + 4, "you", Rd, anchor="end")]
    out += [C(you[0] + r * 0.6, you[1] - r * 0.8, 4.5, fill="black"), lab(you[0] + r * 0.6 + 8, you[1] - r * 0.8 - 2, "200", "black", anchor="start"), L(you[0] + 6, you[1], 140, you[1], color=Gy, w=1.2, dash=True), lab(112, you[1] + 15, "300", Gy)]
    for x, y in ((182, 24), (196, 62), (176, 98), (206, 104), (28, 18), (22, 112)): out.append(C(x, y, 3.2, fill="#999999", stroke="#999999"))
    return pic(*out, h=140)


# ---------------------------------------------------------------- Line Through a Convex Polygon in O(log n)
def lcp_hill():
    # the heights of the eight corners around the table, and the line at 16
    v = [-6, 2, 22, 34, 38, 30, 10, -2, -6]; n = [1, 2, 3, 4, 5, 6, 7, 0, 1]
    X = lambda k: 18 + k * 23; Y = lambda h: 84 - h * 1.7
    out = [L(8, Y(16), 212, Y(16), color=Rd, w=1.4, dash=True), P([(X(k), Y(h)) for k, h in enumerate(v)], color=B, w=2)]
    for k, h in enumerate(v): out += [C(X(k), Y(h), 3.6, fill=G if h in (38, -6) else B, stroke=G if h in (38, -6) else B), lab(X(k), 118, str(n[k]), Gy, size=13)]
    return pic(*out, lab(26, Y(16) - 6, "line", Rd), h=124)


# ---------------------------------------------------------------- Nelder-Mead Method
def nm_three():
    # the triangles of the first three steps for (x - 4)^2 + (y - 2)^2
    X = lambda p: (16 + p[0] * 42, 104 - p[1] * 40)
    tr = [((0, 0), (1, 0), (0, 1)), ((1, 0), (0, 1), (1.5, 1.5)), ((1, 0), (1.5, 1.5), (3.75, 0.25)), ((1.5, 1.5), (3.75, 0.25), (4.25, 1.75))]
    out = [P([X(p) for p in t], color=c, w=1.6, fill=f, close=True) for t, c, f in zip(tr, ("#999999", "#7f9cff", "#5577ff", B), ("#eeeeee", LB, LB, LB))]
    for p, col in (((0, 0), Rd), ((1.5, 1.5), B), ((3.75, 0.25), B), ((4.25, 1.75), B)): out.append(C(*X(p), 3.6, fill=col, stroke=col))
    x, y = X((4, 2)); out += [L(x - 5, y - 5, x + 5, y + 5, color=G, w=2.4), L(x - 5, y + 5, x + 5, y - 5, color=G, w=2.4), lab(x - 10, y - 2, "valley", G, anchor="end"), lab(16, 120, "start", Rd, anchor="start")]
    return pic(*out, h=126)


# ---------------------------------------------------------------- Number-Theoretic Transform
def ntt_ring():
    # 1, 4, 16, 13 on the clock of 17: always times 4
    at = {"1": (70, 20), "4": (112, 62), "16": (70, 104), "13": (28, 62)}; ks = list(at); out = []
    for k in range(4): out.append(edge(*at[ks[k]], *at[ks[(k + 1) % 4]], r=15, color=B, arrow=True))
    for k, (x, y) in at.items(): out.append(node(x, y, k, r=14, stroke=B, size=14))
    return pic(*out, lab(70, 67, Plain("× 4"), Gy, size=14), lab(140, 50, "squared:", Gy, anchor="start"), lab(140, 74, Plain("1, 16, 1, 16"), Rd, anchor="start", size=13), h=124)


# ---------------------------------------------------------------- Offline Dynamic Connectivity: Union-Find with Rollback
def od_layers():
    # the coat comes off first: roads as layers at moment 2 and what must go at moment 3
    out = []
    for k, (t, col, sub) in enumerate((("2-3", B, "until 6"), ("1-2", Rd, "until 3"))):
        q = 0 if k == 0 else 1; out += [R(14 + q * 14, 14 + q * 14, 92 - q * 28, 84 - q * 28, fill=LB if k == 0 else LR, stroke=col, sw=2, rx=8)]
    out += [lab(60, 61, "1-2", Rd, size=15), lab(60, 26, "2-3", B, size=13)]
    for k, (t, col, sub) in enumerate((("2-3", B, "until 6"), ("1-2", Rd, "until 3"))):
        q = k; out += [R(130 + (1 - q) * 14, 14 + (1 - q) * 14, 76 - (1 - q) * 28, 84 - (1 - q) * 28, fill=LB if k == 0 else "none", stroke=col, sw=2, rx=8)]
    out += [lab(168, 61, "2-3", B, size=15), lab(168, 26, "1-2", Rd, size=13)]
    return pic(*out, lab(60, 116, "hard", Gy), lab(168, 116, "easy", Gy), h=122)


# ---------------------------------------------------------------- PageRank
def pr_three():
    # A, B, C with their final shares and what flows along each link
    p = {"A": (36, 60), "B": (118, 20), "C": (184, 88)}
    out = [edge(*p["A"], *p["B"], r=17, color=B, arrow=True, label=".2", off=-10), edge(*p["A"], *p["C"], r=17, color=B, arrow=True, label=".2", off=-10), edge(*p["B"], *p["C"], r=17, color=B, arrow=True, label=".2", off=-12)]
    out += [P([(174, 103), (120, 122), (60, 112), (44, 80)], color=Rd, w=2), arrow(47, 85, 43, 78, Rd, w=2), lab(112, 114, ".4", Rd)]
    for k, (x, y) in p.items(): out.append(node(x, y, {"A": ".40", "B": ".20", "C": ".40"}[k], r=16, stroke="black", size=13)); out.append(lab(x + (0 if k != "A" else -2), y - 21 if k != "B" else y + 30, k, Gy, size=14))
    return pic(*out, h=128)


# ---------------------------------------------------------------- Pell's Equation by Continued Fractions
def pe_stones():
    # seven 3x3 squares and one stone make 8x8
    out = []; s = 7
    for k in range(7):
        x0, y0 = 8 + (k % 3) * 28, 12 + (k // 3) * 28
        for i in range(3):
            for j in range(3): out.append(R(x0 + j * s, y0 + i * s, s, s, fill=LB, stroke=B, sw=0.8))
    out += [R(8 + 2 * 28, 12 + 2 * 28, s, s, fill=Rd, stroke=Rd, sw=0.8), arrow(98, 50, 122, 50, "black")]
    q = 9.5
    for i in range(8):
        for j in range(8): out.append(R(134 + j * q, 12 + i * q, q, q, fill=Rd if i == j == 7 else LB, stroke=B, sw=0.8))
    return pic(*out, lab(48, 112, "7 × 9 + 1", Gy), lab(172, 112, "8 × 8", Gy), h=118)


# ---------------------------------------------------------------- Private Set Intersection
def psi_two():
    # Dave with both locks: 4 -> 18 -> 3 one way, 4 -> 12 -> 3 the other
    out = [node(24, 58, "4", r=15, stroke="black", size=15), node(106, 24, "18", r=15, stroke=B, size=14), node(106, 92, "12", r=15, stroke=O, size=14), node(188, 58, "3", r=15, stroke=Rd, size=15)]
    out += [arrow(37, 50, 91, 28, B, w=2), arrow(37, 66, 91, 88, O, w=2), arrow(121, 28, 174, 50, O, w=2), arrow(121, 88, 174, 66, B, w=2)]
    out += [lab(58, 26, "Alice", B), lab(58, 100, "Bob", O), lab(156, 26, "Bob", O), lab(156, 100, "Alice", B), lab(24, 90, "Dave", "black")]
    return pic(*out, h=114)


# ---------------------------------------------------------------- Raft Consensus
def raft_share():
    # five people: three wrote, three voted, one did both
    out = []
    for k, n in enumerate("ABCDE"):
        x = 26 + k * 42; out.append(node(x, 58, n, r=14, stroke=Rd if n == "C" else "black", size=15))
    out += [P([(8, 36), (128, 36), (128, 30), (8, 30)], color=B, fill=LB, close=True, w=1.6), lab(68, 22, "wrote it down", B), P([(92, 84), (212, 84), (212, 90), (92, 90)], color=G, fill=LG, close=True, w=1.6), lab(152, 108, "voted", G)]
    return pic(*out, h=116)


# ---------------------------------------------------------------- Rotating Calipers: Width and Bounding Rectangles
def rc_cheese():
    # the 3-4-5 triangle lying on the 5 (height 2.4) and standing on the 3 (height 4)
    k = 22; y = 100; out = [L(8, y, 212, y, color="black", w=1.4)]
    x = 14; out += [P([(x, y), (x + 5 * k, y), (x + 1.8 * k, y - 2.4 * k)], color="black", w=1.6, fill="#ffe2d9", close=True), L(x + 1.8 * k, y, x + 1.8 * k, y - 2.4 * k, color=Rd, w=1.8, dash=True), lab(x + 1.8 * k + 8, y - 16, "2.4", Rd, anchor="start", size=14), lab(x + 2.5 * k, y + 17, "5", Gy, size=14)]
    x = 142; out += [P([(x, y), (x + 3 * k, y), (x, y - 4 * k)], color="black", w=1.6, fill="#ffe2d9", close=True), lab(x - 9, y - 40, "4", Rd, size=14), lab(x + 1.5 * k, y + 17, "3", Gy, size=14)]
    return pic(*out, h=124)


# ---------------------------------------------------------------- Seam Carving
def seam_three():
    # two people, sky between them, and a line that wiggles through the sky
    out = [R(10, 10, 200, 96, fill=LB, stroke=B, sw=1.2), R(10, 88, 200, 18, fill=LG, stroke="none", sw=0)]
    for x in (52, 168): out += [C(x, 48, 10, fill="white", stroke="black", sw=1.4), L(x, 58, x, 82, color="black", w=2), L(x - 11, 68, x + 11, 68, color="black", w=2), L(x, 82, x - 8, 98, color="black", w=2), L(x, 82, x + 8, 98, color="black", w=2)]
    pts = [(104, 10), (110, 20), (104, 32), (112, 44), (120, 54), (113, 66), (108, 78), (114, 90), (110, 106)]
    return pic(*out, P(pts, color=Rd, w=2.6), h=114)


# ---------------------------------------------------------------- Square Roots Modulo a Prime
def sq_pairs():
    # the clock with 13 hours: 6 and 7 both square to 10
    cx, cy, q = 76, 66, 52; out = [C(cx, cy, q, fill="none", stroke="#cccccc", sw=1.2)]; at = {}
    for k in range(13): a = 2 * math.pi * k / 13; at[k] = (cx + q * math.sin(a), cy - q * math.cos(a))
    out += [L(*at[6], *at[7], color=B, w=2), L(*at[5], *at[8], color="#bbbbbb", w=1.2), L(*at[4], *at[9], color="#bbbbbb", w=1.2)]
    for k, (x, y) in at.items(): out.append(node(x, y, k, r=9, size=12, stroke=B if k in (6, 7) else Rd if k == 10 else "black"))
    return pic(*out, lab(146, 52, Plain("6 × 6 = 10"), B, anchor="start"), lab(146, 76, Plain("7 × 7 = 10"), B, anchor="start"), h=132)


# ---------------------------------------------------------------- Trapezoidal Map: Vertical Decomposition and Point Location
def tm_first():
    # the first fence alone: four pieces, three questions
    out = [P([(10, 10), (210, 10), (210, 112), (10, 112)], color="black", w=1, close=True)]
    for x in (54, 150): out.append(L(x, 10, x, 112, color="#999999", w=1, dash=True))
    out.append(L(54, 72, 150, 50, color="black", w=2.4)); out += [C(54, 72, 3, fill="black"), C(150, 50, 3, fill="black")]
    out += [lab(32, 66, "1", B, size=15), lab(102, 40, "2", B, size=15), lab(102, 92, "3", B, size=15), lab(180, 66, "4", B, size=15)]
    return pic(*out, h=122)


# ---------------------------------------------------------------- Unions of Intervals
def ui_door():
    # Ann 10 to 13, Bob 11 to 15, Cleo 17 to 18, and the counter below
    X = lambda v: 12 + (v - 9) * 19; out = []; v = [("Ann", 10, 13), ("Bob", 11, 15), ("Cleo", 17, 18)]
    for k, (who, a, b) in enumerate(v):
        y = (24, 44, 24)[k]; out += [L(X(a), y, X(b), y, color=B, w=3.4), lab((X(a) + X(b)) / 2, y - 6, who, B)]
    c = 0; pts = [(X(9), 104)]
    for x, d in sorted([(a, 1) for _, a, _ in v] + [(b, -1) for _, _, b in v]): pts.append((X(x), 104 - c * 20)); c += d; pts.append((X(x), 104 - c * 20))
    out += [L(X(9), 104, X(19), 104, color="#999999", w=1), P(pts + [(X(19), 104)], color=Rd, w=2)]
    out += [lab(X(x), 120, str(x), Gy) for x in (10, 13, 15, 17)] + [lab(X(12), 78, "2", Rd, anchor="middle")]
    return pic(*out, h=124)


def ui_guard():
    # the first round when Ann leaves, the second when Cleo does
    X = lambda v: 12 + (v - 9) * 19; out = []
    for x in (13, 18): out.append(L(X(x), 12, X(x), 92, color=Rd, w=1.6, dash=True))
    for who, a, b, y in (("Ann", 10, 13, 32), ("Bob", 11, 15, 58), ("Cleo", 17, 18, 84)): out += [L(X(a), y, X(b), y, color=B, w=3.4), lab(X(a) - 4, y + 5, who, B, anchor="end")]
    return pic(*out, lab(X(13), 110, "round 1", Rd), lab(X(18), 110, "round 2", Rd), h=114)


# ---------------------------------------------------------------- Virtual Trees: A Tree Compressed to k Vertices
def vt_neighbours():
    # each village and the next bring one junction
    p = {"R": (110, 20), "P": (62, 58), "Q": (158, 58), "A": (34, 104), "B": (86, 104), "C": (134, 104), "D": (186, 104)}; out = []
    for a, b in (("R", "P"), ("R", "Q"), ("P", "A"), ("P", "B"), ("Q", "C"), ("Q", "D")): out.append(edge(*p[a], *p[b], r=13, color="black", w=1.4))
    for k, (x, y) in p.items(): out.append(node(x, y, Plain(k), r=13, stroke=B if k in "ABCD" else Rd, size=14))
    return pic(*out, h=124)


# ---------------------------------------------------------------- XOR Basis: Gaussian Elimination over GF(2)
def xb_lamps():
    # what is kept of the four switches: one combination for each lamp it begins with
    out = [lab(96 + 32 * i, 16, Plain(c), Gy) for i, c in enumerate("ABCD")]
    for r, (first, on) in enumerate((("A", "AD"), ("B", "BD"), ("C", "CD"))):
        y = 40 + r * 32; out.append(lab(70, y + 5, Plain("for " + first), anchor="end"))
        out += [C(96 + 32 * i, y, 10, fill=B if c == first else LB if c in on else "white", stroke=B if c in on else "#999999") for i, c in enumerate("ABCD")]
    return pic(*out, h=120)


def xb_press():
    # one press in Lights Out: the lamp itself and its neighbours
    out = []; w = 22; x0, y0 = 55, 6
    for r in range(5):
        for c in range(5):
            d = abs(r - 2) + abs(c - 1); out.append(R(x0 + c * w + 1, y0 + r * w + 1, w - 2, w - 2, fill=LB if d < 2 else "white", stroke=Rd if d == 0 else B if d < 2 else "#999999", sw=2.4 if d == 0 else 1, rx=2))
    return pic(*out, h=122)


# ---------------------------------------------------------------- Zero-Knowledge Proofs and Schnorr Signatures
def zk_luck():
    # the chance to get through by luck, halved in each round
    out = [L(20, 100, 204, 100, color="#999999", w=1)]
    for k in range(6):
        h = 84 / 2 ** k; out.append(R(26 + k * 30, 100 - h, 22, h, fill=LR, stroke=Rd))
        out.append(lab(37 + k * 30, 116, str(k), Gy))
    return pic(*out, lab(204, 26, "by luck", Rd, anchor="end"), h=122)


def zk_two():
    # two answers after the same first message give the secret away
    out = [lab(66, 18, "question 3", Gy), lab(154, 18, "question 4", Gy)]
    out += [boxes(48, 26, ["4"], w=36, h=26, size=15, hi={0: B}), boxes(136, 26, ["0"], w=36, h=26, size=15, hi={0: B})]
    out += [arrow(70, 56, 98, 74, Gy), arrow(150, 56, 122, 74, Gy), boxes(92, 78, ["7"], w=36, h=26, size=15, hi={0: Rd})]
    return pic(*out, lab(136, 97, "the secret", Rd, anchor="start"), h=112)


# ---------------------------------------------------------------- Edge Colouring: Vizing's Theorem by Misra-Gries
def ec_chain():
    # Cleo and Dan have no common round until Dan and Eva move from round 1 to round 2
    out = []
    for y, a, b in ((34, "1", None), (92, "2", "1")):
        for i, n in enumerate(("Cleo", "Dan", "Eva")):
            x = 34 + i * 76
            if i: out.append(L(x - 55, y, x - 21, y, color=(B if b else Gy) if i == 1 else (O if not b else B), w=2.2, dash=i == 1 and not b))
            out += [C(x, y, 20), lab(x, y + 5, n, "black")]
        out += [lab(148, y - 8, a, O if not b else B, size=14), lab(72, y - 8, b or "?", B if b else Gy, size=14)]
    return pic(*out, h=118)


CUES = {
"edge-colouring": [
    ("intuition", ec_chain(), "Above, Dan is busy in round $1$, the only one in which Cleo is free. Below, he plays Eva in round $2$, and it fits."),
],
"zero-knowledge": [
    ("intuition", zk_luck(), "The chance to get through by luck, after each round. It is halved every time, and after twenty it is one in a million."),
    ("why-it-convinces", zk_two(), "Whoever can answer two questions after the same first message can calculate the secret.", "So whoever can answer two different questions"),
],
"xor-basis": [
    ("intuition", xb_lamps(), "What is kept of the four switches. Each row begins with a lamp of its own (dark), so none can replace another."),
    ("lights-out", xb_press(), "Press the lamp with the thick border, and these five change.", "There is a game with $25$ lamps in a square."),
],
"virtual-tree": [
    ("intuition", vt_neighbours(), "The walk comes past $A$, $B$, $C$, $D$. $A$ and $B$ part at $P$, $B$ and $C$ at $R$, $C$ and $D$ at $Q$. That's all."),
],
"union-of-intervals": [
    ("intuition", ui_door(), "Three visits, and the counter at the door below them. Above zero, somebody is there."),
    ("the-fewest-stabbing-points", ui_guard(), "Each round is just before somebody leaves who hasn't been seen yet. Two are enough.", "At $13$ she sees Ann and Bob."),
],
"trapezoidal-map": [
    ("intuition", tm_first(), "One fence makes four pieces. Left of it, above it, below it, right of it. The next one adds three more."),
],
"square-roots-mod-p": [
    ("intuition", sq_pairs(), "A clock with $13$ hours. $6$ forward and $6$ back have the same square."),
],
"seam-carving": [
    ("intuition", seam_three(), "The line goes where the least is going on. Take it out, and the two people move closer together."),
],
"rotating-calipers": [
    ("intuition", rc_cheese(), "The same piece of cheese on its longest and on its shortest side. The lowest it can be is $2.4$."),
],
"raft": [
    ("intuition", raft_share(), "Three wrote it down and three voted. With only five people, somebody (red) did both."),
],
"private-set-intersection": [
    ("intuition", psi_two(), "Dave's number $4$ gets both locks, once in this order and once in the other. It is $3$ both times."),
],
"pell-equation": [
    ("intuition", pe_stones(), "Seven small terraces and one more stone (red) make a square of $8 \\times 8$."),
],
"pagerank": [
    ("intuition", pr_three(), "Three pages in the end. What flows in is what flows out, so nothing changes any more."),
],
"offline-dynamic-connectivity": [
    ("intuition", od_layers(), "Road $1$-$2$ must go first. If it is the inner layer, that is hard. Put it on last, and it is easy."),
],
"number-theoretic-transform": [
    ("intuition", ntt_ring(), "Always times $4$ on a clock with $17$ hours. After four steps you are back, and the squares make a ring of only two."),
],
"nelder-mead": [
    ("intuition", nm_three(), "The first three steps. The triangle gets longer while the slope is even."),
],
"line-convex-polygon": [
    ("intuition", lcp_hill(), "Once round the table, beginning at corner $1$. The height goes up once and down once."),
],
"kd-tree": [
    ("intuition", kd_river(), "Everything beyond the river is further than $300$ metres, and you have a café at $200$."),
],
"k-means": [
    ("intuition", km_road(), "Four houses along a road, and two stations (the triangles) in three rounds."),
],
"haar-wavelet": [
    ("intuition", haar_pair(), "The red line is the average. On the right there is nothing to give or take."),
],
"gsw-homomorphic": [
    ("intuition", gsw_wipe(), "The secret goes through two locked bits. It survives only if both are $1$."),
],
"flows-with-lower-bounds": [
    ("intuition", fl_lines(), "The blue places must be filled first. One nurse of team $2$ is left, and the late shift has room."),
],
"expression-parsing": [
    ("intuition", ep_pile(), "After 3 + 4 *, both signs wait. The times came last and goes first."),
],
"directed-mst": [
    ("intuition", dm_ring(), "Three ways into the ring. Each saves the red pipe that it replaces, so the one for $5$ is the best."),
],
"counting-intervals": [
    ("intuition", ci_five(), "Heads means that a person sleeps more than the middle. Only two of $32$ results put the middle outside."),
],
"conformal-prediction": [
    ("intuition", cp_line(), "The next error can stand in any of ten places. In eight of them it is at most $4$."),
],
"confidence-sequences": [
    ("intuition", cs_money(), "Heads makes your euro $1.5$ times as large, tails halves it. After $11$ tosses you have more than $20$, and you no longer believe that the coin is fair."),
],
"bron-kerbosch": [
    ("intuition", bk_pivot(), "Bob knows four of the others. A group of only those four could always take him in, so begin with Bob, Eve and Finn."),
],
"bootstrap": [
    ("intuition", bst_hat(), "One round, in thousands of euros. $2.2$ came twice, $2.5$ never. The middle is now $2.2$."),
],
"asymmetric-numeral-systems": [
    ("intuition", ans_walk(), "The message $aaba$ walks from $3$ to $30$. Each $a$ is a small step, and the $b$ is a jump."),
],
"discrete-cosine-transform": [
    ("intuition", dct_four(), "The four pixels, and what comes back from only two numbers."),
],
"vector-clocks": [
    ("intuition", vc_two(), "Bob's answer beside the messages of the two others. Whoever is ahead is coloured."),
],
"garbled-circuits": [
    ("intuition", gc_gate(), "One password from Alice and one from Bob open one box. What lies in it is again a password."),
],
"crdts": [
    ("intuition", crdt_merge(), "Three doors, and the larger number for each. Whoever calls whom, the sum is $8$."),
],
"runge-kutta": [
    ("intuition", rk_hour(), "One hour from $1$ gram. The first speed leads to $2$, the speed at half-time to $2.5$. The truth is the grey curve."),
    ("one-hour-in-one-step", rk_half(), "Walk half an hour (dashed) and read the speed there, $1.5$. Then go back and use it for the whole hour.", "A speed from the middle of the hour"),
    ("when-it-goes-wrong", rk_stiff(), "Each step should bring the number closer to $0$. Instead it jumps to the other side, four times as far away.", "Something dies out quickly"),
],
"dithering": [
    ("intuition", dith_row(), "Five pixels that should be $40\\%$ white. The red numbers are what each one hands to the next."),
    ("floyd-steinberg", dith_fs(), "This pixel owes $40\\%$. The four that come after it share the debt, in sixteenths."),
],
"flood-fill": [
    ("intuition", ff_grid(), "From the red pixel the paint comes to every open pixel that touches it, and stops at the walls."),
],
"convex-hull-3d": [
    ("intuition", h3_visible(), "The lamp $p$ lights two faces (red). They go, and new faces run from the rim to $p$."),
],
}

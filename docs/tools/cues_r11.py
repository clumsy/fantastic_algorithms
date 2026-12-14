"""Detailed margin cues, part R11: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, heapq
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- half-plane intersection
def hp_region():
    X = lambda p: (14 + p[0] * 192, 8 + (1 - p[1]) * 100)
    lines = [((0, 0.15), (1, 0.3), B), ((0.15, 0), (0.1, 1), G), ((1, 0.05), (0.75, 1), O), ((0, 0.9), (1, 0.7), Pu), ((0, 0.55), (0.6, 1), Rd)]
    out = []
    poly = [(0.13, 0.17), (0.86, 0.28), (0.78, 0.72), (0.39, 0.82), (0.11, 0.63)]
    out.append(P([X(p) for p in poly], color="none", w=0, fill="#eeeeee", close=True))
    for a, b, c in lines:
        out.append(L(*X(a), *X(b), color=c, w=1.6))
    out.append(lab(110, 60, "kept", Gy))
    return pic(*out, h=112)


def hp_box():
    X = lambda p: (24 + p[0] * 172, 8 + (1 - p[1]) * 96)
    out = [f'<rect x="24" y="8" width="172" height="96" fill="none" stroke="gray" stroke-width="1.2" stroke-dasharray="5 3"/>']
    out.append(P([X((0.3, 0)), X((0.5, 0.6)), X((0.7, 0))], color="none", w=0, fill=LB, close=True))
    out.append(L(*X((0.3, 0)), *X((0.5, 0.6)), color=B, w=1.6)); out.append(L(*X((0.5, 0.6)), *X((0.7, 0)), color=B, w=1.6))
    out.append(lab(110, 118, "box closes it", Gy))
    return pic(*out, h=122)


# ---------------------------------------------------------------- Gray code
def gray_list():
    codes = [i ^ (i >> 1) for i in range(8)]
    out = []
    for i, g in enumerate(codes):
        y = 4 + i * 14
        prev = codes[i - 1] if i else None
        flip = (prev ^ g).bit_length() - 1 if i else None
        for k, ch in enumerate(f"{g:03b}"):
            hit = flip is not None and 2 - k == flip
            out.append(T(90 + k * 16, y + 11, ch, size=12, mono=True, color=Rd if hit else None))
        out.append(T(72, y + 11, str(i), size=12, color=Gy, anchor="end"))
    out.append(L(84, 4 + 4 * 14 + 1, 144, 4 + 4 * 14 + 1, color=B, w=1, dash=True)); out.append(lab(150, 4 + 4 * 14 + 3, "mirror", B, anchor="start"))
    return pic(*out, h=4 + 8 * 14 + 4)


def gray_flip():
    flips = [0, 1, 0, 2, 0, 1, 0, 3]
    return vbars([f + 1 for f in flips], hi={3: O, 7: Rd}, labels=[str(i + 1) for i in range(8)], h=96, show=False, top=4)


# ---------------------------------------------------------------- Josephus
def jos_circle():
    n = 7; order = []; people = list(range(n)); i = 0
    while len(people) > 1:
        i = (i + 1) % len(people); order.append(people.pop(i))
    cx, cy, r = 110, 62, 38; out = []
    for k in range(n):
        t = 2 * math.pi * k / n - math.pi / 2
        x, y = cx + r * math.cos(t), cy + r * math.sin(t)
        surv = k == people[0]
        out.append(node(x, y, str(k), r=11, stroke=B if surv else "black"))
        if not surv:
            out.append(lab(cx + (r + 22) * math.cos(t), cy + (r + 20) * math.sin(t) + 4, f"#{order.index(k) + 1}", Rd))
    return pic(*out, h=126)


def jos_halve():
    w = 22; x0 = rowx(8, w)
    out = [boxes(x0, 12, [str(i) for i in range(8)], w=w, hi={i: Rd for i in range(1, 8, 2)}, fills={i: LB for i in range(0, 8, 2)})]
    out.append(lab(110, 56, "J(8) = 2·J(4)", B))
    return pic(*out, h=62)


# ---------------------------------------------------------------- Prüfer code
def pruf_tree():
    pts = {1: (30, 30), 2: (30, 90), 3: (90, 60), 4: (150, 60), 5: (200, 30), 6: (200, 90)}
    e = [(1, 3), (2, 3), (3, 4), (4, 5), (4, 6)]
    out = [edge(*pts[a], *pts[b], r=11, color="#999999") for a, b in e]
    order = {1: "#1", 2: "#2", 3: "#3", 5: "#4"}
    for k, (x, y) in pts.items():
        out.append(node(x, y, str(k), r=11, stroke=Rd if k in order else "black"))
        if k in order:
            out.append(lab(x, y - 15 if y < 60 else y + 24, order[k], Rd))
    out.append(lab(110, 118, "code: 3 3 4 4", B))
    return pic(*out, h=122)


def pruf_decode():
    code = [3, 3, 4, 4]
    w = 26; x0 = 70
    deg = [code.count(v) + 1 for v in range(1, 7)]
    out = [lab(x0 - 6, 21, "vertex", anchor="end"), boxes(x0, 6, [str(v) for v in range(1, 7)], w=w, stroke="#ffffff"),
           lab(x0 - 6, 47, "degree", anchor="end"), boxes(x0, 32, [str(d) for d in deg], w=w, hi={i: G for i, d in enumerate(deg) if d == 1})]
    out.append(lab(110, 80, "leaves: 1 2 5 6", G))
    return pic(*out, h=86)


# ---------------------------------------------------------------- Johnson
def js_gantt():
    jobs = {"A": (3, 6), "B": (5, 2), "C": (1, 2), "D": (6, 6), "E": (7, 5)}
    first = sorted([j for j, (a, b) in jobs.items() if a < b], key=lambda j: jobs[j][0])
    last = sorted([j for j, (a, b) in jobs.items() if a >= b], key=lambda j: -jobs[j][1])
    order = first + last
    s = 7.2; x0 = 30; out = []
    cols = {"A": B, "B": G, "C": O, "D": Pu, "E": Rd}
    t1 = t2 = 0
    for j in order:
        a, b = jobs[j]
        out.append(R(x0 + t1 * s, 14, a * s, 20, fill=FILL[cols[j]], stroke=cols[j], sw=1)); out.append(T(x0 + (t1 + a / 2) * s, 28, j, size=12, color=cols[j]))
        t1 += a; t2 = max(t2, t1) + b
        out.append(R(x0 + (t2 - b) * s, 44, b * s, 20, fill=FILL[cols[j]], stroke=cols[j], sw=1)); out.append(T(x0 + (t2 - b / 2) * s, 58, j, size=12, color=cols[j]))
    out.append(lab(x0 - 4, 28, "M1", anchor="end")); out.append(lab(x0 - 4, 58, "M2", anchor="end"))
    out.append(lab(x0 + t2 * s, 80, str(t2), Rd, anchor="end"))
    return pic(*out, h=86)


def js_swap():
    out = []
    rows_ = [("i", "4", "1", Rd), ("j", "2", "5", B)]
    w = 30; x0 = 90
    out.append(lab(x0 + 0.5 * w, 12, "a")); out.append(lab(x0 + 1.5 * w, 12, "b"))
    for k, (n, a, b, c) in enumerate(rows_):
        out.append(lab(x0 - 8, 33 + k * 24, n, c, anchor="end")); out.append(boxes(x0, 18 + k * 24, [a, b], w=w, hi={0: c, 1: c}))
    out.append(lab(110, 86, "swap: j first", B))
    return pic(*out, h=92)


# ---------------------------------------------------------------- fifteen puzzle
def fifteen():
    s = 22; x0 = 66; out = []
    tiles = list(range(1, 14)) + [15, 14, 0]
    for k, v in enumerate(tiles):
        r_, c = divmod(k, 4)
        hi = v in (14, 15)
        out.append(R(x0 + c * s, 6 + r_ * s, s, s, fill=LR if hi else ("white" if v else "#eeeeee"), stroke=Rd if hi else "#999999", sw=1.4 if hi else 0.6))
        if v:
            out.append(T(x0 + c * s + s / 2, 6 + r_ * s + 15, str(v), size=12, color=Rd if hi else None))
    out.append(lab(110, 112, "odd: unsolvable", Rd))
    return pic(*out, h=118)


# ---------------------------------------------------------------- Minkowski sum
def mk_sum():
    P1 = [(0, 0), (2, 0), (1, 1.5)]
    Q = [(0, 0), (1, 0), (1, 1), (0, 1)]
    def hull(pts):
        pts = sorted(set(pts))
        def cr(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
        lo, up = [], []
        for p in pts:
            while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
            lo.append(p)
        for p in reversed(pts):
            while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
            up.append(p)
        return lo[:-1] + up[:-1]
    S = hull([(a[0] + b[0], a[1] + b[1]) for a in P1 for b in Q])
    s = 26
    X = lambda p, ox, oy: (ox + p[0] * s, oy - p[1] * s)
    out = [P([X(p, 10, 100) for p in P1], color=B, w=1.6, close=True, fill=LB), P([X(p, 72, 100) for p in Q], color=G, w=1.6, close=True, fill=LG)]
    out.append(lab(36, 116, "P", B)); out.append(lab(85, 116, "Q", G))
    out.append(P([X(p, 120, 100) for p in S], color=Rd, w=1.6, close=True, fill=LR))
    for k in range(len(S)):
        a, b = S[k], S[(k + 1) % len(S)]
        d = (round(b[0] - a[0], 3), round(b[1] - a[1], 3))
        col = G if d in ((1, 0), (0, 1), (-1, 0), (0, -1)) else B
        out.append(L(*X(a, 120, 100), *X(b, 120, 100), color=col, w=2.2))
    out.append(lab(160, 116, "P ⊕ Q", Rd))
    return pic(*out, h=120)


def mk_collide():
    out = [L(110, 6, 110, 110, color="#dddddd", w=1), L(14, 58, 206, 58, color="#dddddd", w=1)]
    poly = [(70, 30), (150, 26), (170, 80), (96, 96)]
    out.append(P(poly, color=Rd, w=1.6, close=True, fill=LR))
    out.append(C(110, 58, 4, fill="black", stroke="black")); out.append(lab(116, 54, "0", anchor="start"))
    out.append(lab(170, 104, "P ⊕ (−Q)", Rd))
    return pic(*out, h=112)


# ---------------------------------------------------------------- point in convex polygon
def pcp_fan():
    poly = [(30, 90), (90, 100), (170, 80), (196, 30), (120, 10), (50, 30)]
    out = [P(poly, color="black", w=1.4, close=True)]
    for p in poly[2:-1]:
        out.append(L(*poly[0], *p, color="#bbbbbb", w=1, dash=True))
    q = (140, 50)
    out.append(P([poly[0], poly[2], poly[3]], color="none", w=0, fill=LB, close=True))
    out.append(C(*q, 4, fill=Rd, stroke=Rd)); out.append(lab(q[0] + 6, q[1] - 6, "q", Rd, anchor="start"))
    out.append(C(*poly[0], 4, fill=B, stroke=B)); out.append(lab(poly[0][0] - 6, poly[0][1] + 4, "P₀", B, anchor="end"))
    return pic(*out, h=112)


def pcp_edge():
    a, b, c = (30, 96), (180, 80), (150, 16)
    out = [P([a, b, c], color="black", w=1.4, close=True, fill=LB)]
    q = (165, 48)
    out.append(C(*q, 4.5, fill=Rd, stroke=Rd)); out.append(lab(q[0] + 8, q[1] + 4, "×=0", Rd, anchor="start"))
    return pic(*out, h=108)


# ---------------------------------------------------------------- Knuth optimisation
def ko_piles():
    p = [3, 4, 2, 5]
    w = 36; x0 = rowx(4, w)
    out = [boxes(x0, 8, [str(v) for v in p], w=w)]
    out.append(brace(x0, x0 + 2 * w, 34, "7", B)); out.append(brace(x0 + 2 * w, x0 + 4 * w, 34, "7", G))
    out.append(lab(110, 82, "then 14", Gy))
    return pic(*out, h=88)


def ko_split():
    w = 22; x0 = 50; out = []
    rows_ = [(0, 4, 2), (0, 5, 2), (1, 5, 3)]
    for k, (i, j, s_) in enumerate(rows_):
        y = 8 + k * 26
        out.append(lab(x0 - 6, y + 15, f"[{i},{j})", anchor="end"))
        out.append(boxes(x0 + i * w, y, [""] * (j - i), w=w, h=20))
        out.append(L(x0 + s_ * w, y - 3, x0 + s_ * w, y + 23, color=Rd, w=2.4))
    out.append(lab(x0 + 2.5 * w, 98, "split ≥ 2", Rd))
    return pic(*out, h=104)


# ---------------------------------------------------------------- lattice points
def lp_floor():
    n, a, b, m = 6, 2, 1, 5   # sum_{x<6} floor((2x+1)/5)
    s = 26; ox, oy = 20, 100
    out = []
    for x in range(n):
        cnt = (a * x + b) // m
        for y in range(1, cnt + 1):
            out.append(C(ox + x * s, oy - y * s, 3.4, fill=B, stroke=B))
        out.append(lab(ox + x * s, oy + 14, str(cnt), B))
    out.append(L(ox, oy - b / m * s, ox + 6.5 * s, oy - (a * 6.5 + b) / m * s, color=Rd, w=1.6))
    out.append(L(ox - 4, oy, ox + 6.4 * s, oy, color="#999999", w=1))
    return pic(*out, h=oy + 18)


def lp_pick():
    poly = [(0, 0), (4, 0), (4, 3), (1, 3)]
    s = 24; ox, oy = 50, 92
    X = lambda p: (ox + p[0] * s, oy - p[1] * s)
    def on_seg(p, a, b):
        cr = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
        return cr == 0 and min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])
    def inside(p):
        n = len(poly); sgn = [((poly[(i + 1) % n][0] - poly[i][0]) * (p[1] - poly[i][1]) - (poly[(i + 1) % n][1] - poly[i][1]) * (p[0] - poly[i][0])) for i in range(n)]
        return all(v > 0 for v in sgn)
    out = [P([X(p) for p in poly], color="black", w=1.4, close=True, fill="#eeeeee")]
    I = Bc = 0
    for x in range(5):
        for y in range(4):
            q = (x, y)
            if any(on_seg(q, poly[i], poly[(i + 1) % 4]) for i in range(4)):
                Bc += 1; out.append(C(*X(q), 3.2, fill=Rd, stroke=Rd))
            elif inside(q):
                I += 1; out.append(C(*X(q), 3.2, fill=B, stroke=B))
    out.append(lab(212, 30, f"I = {I}", B, anchor="end")); out.append(lab(212, 48, f"B = {Bc}", Rd, anchor="end"))
    out.append(lab(212, 66, f"A = {I + Bc / 2 - 1:g}", anchor="end"))
    return pic(*out, h=100)


# ---------------------------------------------------------------- Ukkonen
def uk_tree():
    n = {"r": (110, 14), "ab": (60, 52), "b": (160, 52)}
    out = [edge(110, 14, 60, 52, r=8, color="#999999", label="ab", off=-10), edge(110, 14, 160, 52, r=8, color="#999999", label="b"),
           edge(110, 14, 110, 70, r=8, r2=4, color="#999999", label="$")]
    for (x, y) in n.values():
        out.append(C(x, y, 6, fill="white", stroke="black", sw=1.2))
    leaves = [((60, 52), (34, 96), "ab$", "0"), ((60, 52), (78, 96), "$", "2"), ((160, 52), (142, 96), "ab$", "1"), ((160, 52), (186, 96), "$", "3")]
    for a, b, t, k in leaves:
        out.append(edge(*a, *b, r=6, r2=4, color=B, label=t, lcol=B, off=10 if b[0] < a[0] else -10))
        out.append(C(*b, 4, fill=B, stroke=B)); out.append(lab(b[0], b[1] + 16, k, B))
    out.append(C(110, 70, 4, fill=B, stroke=B)); out.append(lab(110, 86, "4", B))
    return pic(*out, h=118)


def uk_leaves():
    w = 22; x0 = rowx(6, w)
    out = [boxes(x0, 10, list("abab$"), w=w)]
    out.append(L(x0 + 2 * w, 50, x0 + 5 * w, 50, color=B, w=2.4, arrow=True)); out.append(lab(x0 + 2 * w, 66, "[2, end]", B, anchor="start"))
    return pic(*out, h=72)


# ---------------------------------------------------------------- Main-Lorentz
def ml_square():
    s = "xabcabcy"
    w = 24; x0 = rowx(8, w)
    out = [boxes(x0, 18, list(s), w=w, hi={1: B, 2: B, 3: B, 4: Rd, 5: Rd, 6: Rd})]
    out.append(L(x0 + 4 * w, 8, x0 + 4 * w, 50, color=Gy, w=1.4, dash=True)); out.append(lab(x0 + 4 * w, 64, "cut", Gy))
    out.append(brace(x0 + w, x0 + 4 * w, 44, "u", B)); out.append(brace(x0 + 4 * w, x0 + 7 * w, 44, "u", Rd))
    return pic(*out, h=70)


# ---------------------------------------------------------------- stable roommates
def sr_phase1():
    prefs = {"A": "BCD", "B": "CAD", "C": "ABD", "D": "ABC"}
    out = []
    for k, (p, lst) in enumerate(prefs.items()):
        y = 8 + k * 24
        out.append(lab(30, y + 15, p, B, anchor="end"))
        hi = {0: B}
        out.append(boxes(40, y, list(lst), w=24, h=20, size=12, hi=hi))
    out.append(lab(170, 20, "A→B", B)); out.append(lab(170, 44, "B→C", B)); out.append(lab(170, 68, "C→A", B)); out.append(lab(170, 92, "D→A ✗", Rd))
    return pic(*out, h=8 + 4 * 24 + 4)


# ---------------------------------------------------------------- auction
def auc_bid():
    vals = [("x", 9, 4), ("y", 7, 1), ("z", 3, 0)]
    out = [lab(14, 14, "buyer i", anchor="start"), lab(110, 14, "value − price")]
    for k, (o, v, pr) in enumerate(vals):
        y = 24 + k * 24
        net_ = v - pr
        out.append(lab(30, y + 15, o, anchor="middle"))
        out.append(R(50, y, net_ * 14, 18, fill=LB if k == 1 else "#eeeeee", stroke=B if k == 1 else "#999999", sw=1))
        out.append(lab(54 + net_ * 14, y + 14, f"{v}−{pr} = {net_}", B if k == 1 else Gy, anchor="start"))
    out.append(lab(110, 110, "y: +1 + ε", B))
    return pic(*out, h=116)


def auc_eps():
    return hbars([("held", 4.8, B), ("best", 5.0, Gy)], fmt=lambda v: f"{v:g}", line=5.0)


# ---------------------------------------------------------------- Tutte matrix
def tutte():
    out = []
    p = {1: (24, 24), 2: (74, 24), 3: (74, 74), 4: (24, 74)}
    for a, b in ((1, 2), (2, 3), (3, 4), (4, 1)):
        out.append(edge(*p[a], *p[b], r=10, color="#999999"))
    for k, (x, y) in p.items():
        out.append(node(x, y, str(k), r=10))
    M = [["0", "x₁₂", "0", "x₁₄"], ["−x₁₂", "0", "x₂₃", "0"], ["0", "−x₂₃", "0", "x₃₄"], ["−x₁₄", "0", "−x₃₄", "0"]]
    w = 28; x0 = 104
    for i, r_ in enumerate(M):
        out.append(boxes(x0, 6 + i * 22, r_, w=w, h=22, size=12, mono=False, hi={j: B for j, v in enumerate(r_) if v != "0"}))
    return pic(*out, h=98)


def tutte_sz():
    f = lambda x: (x - 0.2) * (x - 0.55) * (x - 0.9) * 10
    out = inner(plot([f], 0, 1, h=90, colors=(B,), dots=[(0.2, 0, Rd), (0.55, 0, Rd), (0.9, 0, Rd), (0.7, f(0.7), G)]))
    return pic(out, lab(150, 104, "random: nonzero", G), h=108)


CUES = {
"half-plane-intersection": [
    ("intuition", hp_region(), "Five half-planes, each a line keeping one side; what all of them keep is the convex region (gray)."),
    ("unbounded-and-empty", hp_box(), "Two half-planes alone leave an open wedge; the four sides of a large box (dashed) close it.", "If the region is unbounded"),
],
"gray-code": [
    ("intuition", gray_list(), "The $3$-bit Gray code: the second half mirrors the first with a $1$ in front, so each step flips one bit (red)."),
    ("the-bit-that-flips", gray_flip(), "The bit that flips at step $i$ is the lowest set bit of $i$: $0, 1, 0, 2, 0, 1, 0, 3$, the ruler sequence.", "Going from"),
],
"josephus": [
    ("intuition", jos_circle(), "$n = 7$, every second person: the order of removal is $1, 3, 5, 0, 4, 2$, and $6$ survives (blue)."),
    ("every-second-person", jos_halve(), "With $8$ people the first pass removes the odd ones; the even survivors are the $4$-person puzzle doubled.", "the first pass round the circle removes every odd"),
],
"prufer-code": [
    ("intuition", pruf_tree(), "Snip the smallest leaf and write its neighbour: $1 \\to 3$, $2 \\to 3$, $3 \\to 4$, $5 \\to 4$; the code is $3, 3, 4, 4$."),
    ("decoding", pruf_decode(), "From $3, 3, 4, 4$: each degree is one more than the count, so $1, 2, 5, 6$ are the leaves, and $1$ went first.", "The code says how many times each vertex appears"),
],
"johnson-scheduling": [
    ("intuition", js_gantt(), "Jobs with $a < b$ go first by increasing $a$ ($C, A$), the rest last by decreasing $b$ ($D, E, B$): the second machine rarely waits."),
    ("why-it-is-optimal", js_swap(), "$\\min(a_j, b_i) = 1 < \\min(a_i, b_j) = 4$ breaks the rule; swapping $i$ and $j$ never lengthens the schedule.", "Take any order and two neighbouring jobs"),
],
"fifteen-puzzle": [
    ("intuition", fifteen(), "Sam Loyd's $14$-$15$ puzzle: one pair out of order, with the blank home, so the parity is odd and it cannot be solved."),
],
"minkowski-sum": [
    ("intuition", mk_sum(), "A triangle plus a square: the sum's edges are the triangle's (blue) and the square's (green), merged by angle."),
    ("collisions", mk_collide(), "$P$ and $Q$ overlap exactly when the origin lies in $P \\oplus (-Q)$: one sum and one point test.", "share a point exactly when"),
],
"point-in-convex-polygon": [
    ("intuition", pcp_fan(), "Rays from $P_0$ cut the polygon into a fan of triangles; a binary search finds $q$'s wedge (blue), then one cross product decides."),
    ("the-boundary", pcp_edge(), "A point on the wedge's far edge has cross product exactly $0$, which counts as on the boundary.", "With integer coordinates every test"),
],
"knuth-optimization": [
    ("intuition", ko_split(), "The best split of $[0, 4)$ is at most that of $[0, 5)$, which is at most that of $[1, 5)$: each search runs over a short range."),
    ("merging-piles", ko_piles(), "Piles $3, 4, 2, 5$: merge $3 + 4 = 7$ and $2 + 5 = 7$, then $14$; the cost is $7 + 7 + 14 = 28$.", "A row of"),
],
"lattice-points": [
    ("intuition", lp_floor(), "Points under $y = (2x + 1)/5$ column by column: $\\sum_{x < 6} \\lfloor (2x+1)/5 \\rfloor = 0 + 0 + 1 + 1 + 1 + 2 = 5$."),
    ("pick-and-ehrhart", lp_pick(), "A lattice trapezoid: $I$ interior points (blue) and $B$ boundary points (red) give its area $A = I + B/2 - 1$.", "For a polygon with integer corners"),
],
"ukkonen": [
    ("intuition", uk_tree(), "The suffix tree of $abab\\$$: every suffix is a path from the root, and its leaf records where it starts."),
    ("ukkonens-tricks", uk_leaves(), "A leaf edge is stored as $[2, \\text{end}]$, so every leaf grows with each new character for free.", "Adding the character"),
],
"main-lorentz": [
    ("intuition", ml_square(), "The square $abc \\cdot abc$ straddles the cut; it is found by matching across it, from both sides."),
],
"stable-roommates": [
    ("phase-1-proposals", sr_phase1(), "Each proposes to the head of their list; $A$ holds $C$, so $D$'s proposal to $A$ is rejected and $D$ moves on.", "Everyone proposes to the first person"),
],
"auction-algorithm": [
    ("introduction", auc_bid(), "Buyer $i$ values $x, y, z$ at $9, 7, 3$; at prices $4, 1, 0$ the net values are $5, 6, 3$, so $i$ bids for $y$ and raises its price by $6 - 5 + \\varepsilon$."),
    ("why-it-is-optimal", auc_eps(), "At the end each buyer holds an object worth within $\\varepsilon$ of its best: the total is within $n\\varepsilon$ of the optimum.", "When the auction stops"),
],
"tutte-matrix": [
    ("intuition", tutte(), "The $4$-cycle and its Tutte matrix: one variable per edge, $+$ above the diagonal, $-$ below; the determinant is $(x_{12}x_{34} + x_{14}x_{23})^2$."),
    ("random-substitution", tutte_sz(), "A nonzero polynomial of degree $d$ has at most $d$ roots (red); a random point (green) misses them with chance $\\ge 1 - d/p$.", "Expanding the determinant symbolically"),
],
}

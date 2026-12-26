"""Detailed margin cues, part R8: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, random
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot, Plain


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- counting inversions
def ci_kinds():
    # the wrong pairs of the queue 5 2 8 7 1 6, inside the halves and across the middle
    q, w, x0, y = [5, 2, 8, 7, 1, 6], 30, 20, 82
    X = lambda i: x0 + i * w + w / 2
    pairs = [(i, j) for i in range(6) for j in range(i + 1, 6) if q[i] > q[j]]
    kind = lambda i, j: B if j < 3 else G if i > 2 else Rd
    assert [sum(kind(i, j) == c for i, j in pairs) for c in (B, G, Rd)] == [1, 2, 5]
    out = [arc(X(i), X(j), y - 2, h=10 + (j - i) * 17, color=kind(i, j)) for i, j in pairs]
    out.append(boxes(x0, y, [str(v) for v in q], w=w)); out.append(L(110, y - 6, 110, y + 30, color="black", w=2))
    out += [lab(110, 14, "5 across", Rd), lab(65, y + 40, "1 inside", B), lab(155, y + 40, "2 inside", G)]
    return pic(*out, h=128)


# ---------------------------------------------------------------- Pareto front
PF = [(0.1, 0.9), (0.25, 0.6), (0.3, 0.8), (0.45, 0.5), (0.55, 0.65), (0.6, 0.3), (0.7, 0.45), (0.8, 0.2), (0.9, 0.35), (0.4, 0.25)]


def pf_points(note=True):
    X = lambda p: (24 + p[0] * 180, 104 - p[1] * 92)
    front = [p for p in PF if not any(q != p and q[0] >= p[0] and q[1] >= p[1] for q in PF)]
    front.sort()
    out = [L(20, 108, 210, 108, color="#999999", w=1), L(20, 108, 20, 6, color="#999999", w=1)]
    pts = [X(p) for p in front]
    stair = []
    for i, (x, y) in enumerate(pts):
        stair.append((x, y))
        if i + 1 < len(pts):
            stair.append((x, pts[i + 1][1]))
    out.append(P(stair, color=Rd, w=1.4, dash=True))
    for p in PF:
        on = p in front
        out.append(C(*X(p), 3.6 if on else 2.8, fill=Rd if on else Gy, stroke=Rd if on else Gy))
    return out, front, X


def pf_intuition():
    out, front, X = pf_points()
    out.append(lab(210, 122, "speed →", anchor="end")); out.append(lab(26, 14, "battery", anchor="start"))
    return pic(*out, h=126)


def pf_sweep():
    out, front, X = pf_points()
    p = (0.55, 0.65); x, y = X(p)
    out.append(L(x, y, 210, y, color=B, w=1.2, dash=True)); out.append(lab(206, y - 4, "best y", B, anchor="end"))
    out.append(arrow(200, 120, 40, 120, Gy)); out.append(lab(110, 116, "", Gy))
    return pic(*out, h=124)


def pf_size():
    return hbars([("2D", 11.5, B), ("H(n)", 12.1, Gy)], fmt=lambda v: f"{v:g}")


# ---------------------------------------------------------------- Morris traversal
def morris_thread():
    pts = {"4": (110, 16), "2": (60, 50), "6": (160, 50), "1": (34, 86), "3": (86, 86)}
    out = []
    for a, b in (("4", "2"), ("4", "6"), ("2", "1"), ("2", "3")):
        out.append(edge(*pts[a], *pts[b], r=11, color="#999999"))
    out.append(f'<path d="M{pts["3"][0] + 10:.0f},{pts["3"][1] - 6:.0f} C120,80 125,40 {pts["4"][0] + 2:.0f},{pts["4"][1] + 12:.0f}" fill="none" stroke="red" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#cue-ar-red)"/>')
    for k, (x, y) in pts.items():
        out.append(node(x, y, k, r=11, stroke=Rd if k in "34" else "black"))
    out.append(lab(132, 92, "thread", Rd, anchor="start"))
    return pic(*out, h=104)


def morris_twice():
    pts = {"8": (150, 14), "4": (90, 44), "5": (118, 72), "6": (140, 100), "7": (162, 128)}
    out = []
    for a, b in (("8", "4"), ("4", "5"), ("5", "6"), ("6", "7")):
        out.append(edge(*pts[a], *pts[b], r=10, color=B if a != "8" else "#999999"))
    for k, (x, y) in pts.items():
        out.append(node(x, y, k, r=10, stroke=B if k in "567" else "black"))
    out.append(lab(30, 80, "walked 2×", B, anchor="start"))
    return pic(*out, h=142)


# ---------------------------------------------------------------- A*
def astar_grid():
    n = 9; s = 20; x0, y0 = 20, 6
    S, Gl = (1, 4), (7, 1)
    out = []
    for i in range(5):
        for j in range(n):
            g = abs(i - S[1]) + abs(j - S[0]); h = abs(i - Gl[1]) + abs(j - Gl[0])
            on_path = (i, j) in {(4, 1), (3, 1), (3, 2), (3, 3), (2, 3), (2, 4), (2, 5), (1, 5), (1, 6), (1, 7)}
            fill = LB if g + h <= 9 else "white"
            out.append(R(x0 + j * s, y0 + i * s, s, s, fill=fill, stroke="#cccccc", sw=0.6))
    out.append(R(x0 + S[0] * s, y0 + S[1] * s, s, s, fill=LG, stroke=G, sw=1.6)); out.append(T(x0 + S[0] * s + 10, y0 + S[1] * s + 14, "s", size=12, color=G))
    out.append(R(x0 + Gl[0] * s, y0 + Gl[1] * s, s, s, fill=LR, stroke=Rd, sw=1.6)); out.append(T(x0 + Gl[0] * s + 10, y0 + Gl[1] * s + 14, "t", size=12, color=Rd))
    j, i = 4, 2
    out.append(T(x0 + j * s + 10, y0 + i * s + 14, "9", size=12, color=B))
    out.append(lab(110, 122, "f = g + h ≤ 9", B))
    return pic(*out, h=126)


# ---------------------------------------------------------------- optimal BST
def obst_tree():
    keys = [("a", 2), ("b", 8), ("c", 1), ("d", 5)]
    pts = {"b": (90, 18), "a": (46, 56), "d": (150, 56), "c": (120, 94)}
    out = []
    for a, b in (("b", "a"), ("b", "d"), ("d", "c")):
        out.append(edge(*pts[a], *pts[b], r=12, color="#999999"))
    fr = dict(keys)
    for k, (x, y) in pts.items():
        out.append(node(x, y, k, r=12, stroke=B if fr[k] >= 5 else "black"))
        out.append(lab(x + 16, y + 4, f"×{fr[k]}", B if fr[k] >= 5 else Gy, anchor="start"))
    cost = 8 * 1 + 2 * 2 + 5 * 2 + 1 * 3
    out.append(lab(16, 112, f"cost {cost}", B, anchor="start"))
    return pic(*out, h=118)


def obst_root():
    keys = ["a", "b", "c", "d", "e"]
    w = 30; x0 = rowx(5, w)
    out = [boxes(x0, 30, keys, w=w, hi={2: Rd}, fills={0: LB, 1: LB, 3: LG, 4: LG})]
    out.append(brace(x0, x0 + 2 * w, 56, "C(0, 2)", B)); out.append(brace(x0 + 3 * w, x0 + 5 * w, 56, "C(3, 5)", G))
    out.append(lab(x0 + 2.5 * w, 22, "root", Rd))
    out.append(lab(110, 100, "+ W(0, 5)", Gy))
    return pic(*out, h=106)


def obst_knuth():
    w = 22; x0 = 40; out = []
    rows_ = [(0, 3, 1), (0, 4, 2), (1, 4, 2)]
    for k, (i, j, r) in enumerate(rows_):
        y = 8 + k * 28
        out.append(lab(x0 - 6, y + 15, f"({i},{j})", anchor="end"))
        out.append(boxes(x0 + i * w, y, [""] * (j - i), w=w, h=20, fills={r - i: LR}, hi={r - i: Rd}))
    out.append(lab(x0 + 7 * w, 50, "root moves", Rd, anchor="end")); out.append(lab(x0 + 7 * w, 66, "only right", Rd, anchor="end"))
    return pic(*out, h=92)


# ---------------------------------------------------------------- interval tree
def it_stab():
    ivs = [(1, 6), (2, 9), (4, 7), (5, 12), (8, 11)]
    X = lambda v: 12 + v * 15
    q = 5
    out = [L(X(6.5), 4, X(6.5), 96, color=Gy, w=1, dash=True), lab(X(6.5) + 4, 12, "centre", Gy, anchor="start")]
    for k, (a, b) in enumerate(ivs):
        y = 22 + k * 15
        hit = a <= q <= b
        out.append(L(X(a), y, X(b), y, color=Rd if hit else "#999999", w=3 if hit else 2))
    out.append(L(X(q), 16, X(q), 96, color=B, w=1.6)); out.append(lab(X(q), 110, "x = 5", B))
    return pic(*out, h=114)


def it_scan():
    starts = ["1", "2", "4", "7", "8"]
    w = 32; x0 = rowx(5, w)
    out = [lab(110, 12, "by left end"), boxes(x0, 18, starts, w=w, hi={0: B, 1: B, 2: B, 3: Rd}, fills={4: "#eeeeee"})]
    out.append(L(x0 + 3 * w, 12, x0 + 3 * w, 46, color=Rd, w=2))
    out.append(lab(x0 + 1.5 * w, 64, "≤ x = 5", B)); out.append(lab(x0 + 3.5 * w, 64, "stop", Rd))
    return pic(*out, h=70)


# ---------------------------------------------------------------- Countdown
def cd_subsets():
    out = [lab(110, 14, "numbers 2, 3, 7")]
    rows_ = [("{2, 3}", "5 6 1"), ("{7}", "7"), ("{2,3}+{7}", "12 35 42 …")]
    for k, (s, v) in enumerate(rows_):
        y = 26 + k * 24
        out.append(lab(84, y + 14, s, B if k < 2 else Rd, anchor="end"))
        out.append(lab(92, y + 14, v, B if k < 2 else Rd, anchor="start"))
    out.append(lab(110, 112, "6 × 7 = 42", Rd))
    return pic(*out, h=118)


def cd_prune():
    rows_ = [("3 − 7", "−4", Rd), ("7 ÷ 2", "3.5", Rd), ("7 − 3", "4", B), ("6 ÷ 3", "2", B)]
    out = []
    for k, (e, v, c) in enumerate(rows_):
        y = 8 + k * 22
        out.append(lab(80, y + 14, e, c, anchor="end")); out.append(lab(96, y + 14, v, c, anchor="start"))
        out.append(lab(150, y + 14, "✗" if c == Rd else "keep", c, anchor="start"))
    return pic(*out, h=8 + 4 * 22 + 4)


# ---------------------------------------------------------------- sliding window
def sw_window():
    x = list("aabcbbad")
    w = 24; x0 = rowx(8, w)
    out = [boxes(x0, 24, x, w=w, fills={i: LB for i in range(2, 6)}, hi={i: B for i in range(2, 6)}, sub=[str(i) for i in range(8)])]
    out.append(arrow(x0 + 2 * w, 8, x0 + 2 * w, 22, G)); out.append(lab(x0 + 2 * w - 4, 12, "left", G, anchor="end"))
    out.append(arrow(x0 + 6 * w, 8, x0 + 6 * w, 22, Rd)); out.append(lab(x0 + 6 * w + 4, 12, "right", Rd, anchor="start"))
    out.append(lab(110, 80, "k = 2: {b, c}", B))
    return pic(*out, h=86)


# ---------------------------------------------------------------- Bloom filter
def bloom_bits():
    m = 12
    bits = [0] * m
    xs = {"x": [1, 5, 9], "y": [3, 5, 10]}
    for v in xs.values():
        for b in v:
            bits[b] = 1
    w = 17; x0 = rowx(m, w)
    out = [boxes(x0, 30, [str(b) for b in bits], w=w, h=20, size=12, hi={i: B for i in range(m) if bits[i]}, sub=[str(i) if i % 2 == 0 else None for i in range(m)])]
    for b in xs["x"]:
        out.append(arrow(40, 8, x0 + b * w + w / 2, 28, B))
    out.append(lab(30, 12, "x", B, anchor="end"))
    for b in (1, 3, 10):
        out.append(arrow(190, 8, x0 + b * w + w / 2, 28, Rd))
    out.append(lab(200, 12, "z", Rd, anchor="start"))
    out.append(lab(110, 82, "false positive", Rd))
    return pic(*out, h=88)


def bloom_delete():
    w = 26; x0 = rowx(6, w)
    out = [boxes(x0, 24, ["0", "1", "0", "1", "1", "0"], w=w, hi={1: B, 3: Rd, 4: G})]
    out.append(lab(x0 + 2 * w, 14, "x", B)); out.append(lab(x0 + 4 * w, 14, "y", G))
    out.append(arc(x0 + 1.5 * w, x0 + 3.5 * w, 24, h=10, color=B)); out.append(arc(x0 + 3.5 * w, x0 + 4.5 * w, 24, h=10, color=G))
    out.append(lab(x0 + 3.5 * w, 66, "shared", Rd))
    return pic(*out, h=72)


def bloom_or():
    w = 18; x0 = 60
    a = list("10010100"); b = list("01010001"); c = ["1" if p == "1" or q == "1" else "0" for p, q in zip(a, b)]
    out = [lab(x0 - 6, 21, "A", anchor="end"), boxes(x0, 8, a, w=w, h=20, size=12, hi={i: B for i in range(8) if a[i] == "1"}),
           lab(x0 - 6, 45, "B", anchor="end"), boxes(x0, 32, b, w=w, h=20, size=12, hi={i: G for i in range(8) if b[i] == "1"}),
           lab(x0 - 6, 75, "A or B", anchor="end"), boxes(x0, 62, c, w=w, h=20, size=12, hi={i: Pu for i in range(8) if c[i] == "1"})]
    return pic(*out, h=88)


# ---------------------------------------------------------------- HyperLogLog
def hll_zeros():
    out = [lab(10, 18, "h(x)", anchor="start"), boxes(48, 6, list("0000011010"), w=16, h=20, size=12, hi={i: Rd for i in range(5)})]
    out.append(lab(48 + 2.5 * 16, 44, "5 zeros", Rd))
    out.append(lab(110, 72, "seen 1 in 2⁶", Gy))
    out.append(lab(110, 90, "≈ 64 distinct", B))
    return pic(*out, h=96)


def hll_registers():
    regs = [2, 1, 4, 2, 1, 4, 1, 6]
    return vbars(regs, hi={7: Rd}, labels=[str(i) for i in range(8)], h=100, top=6)


def hll_error():
    return hbars([("m = 64", 13.0, Gy), ("m = 256", 6.5, B), ("m = 1024", 3.25, G)], fmt=lambda v: f"{v:g}%")


def hll_small():
    w = 22; x0 = rowx(8, w)
    regs = ["0", "1", "0", "0", "2", "0", "1", "0"]
    out = [boxes(x0, 10, regs, w=w, hi={i: Rd for i, r in enumerate(regs) if r == "0"})]
    out.append(lab(110, 54, "V = 5 empty", Rd)); out.append(lab(110, 72, "8 ln(8/5) ≈ 3.8", B))
    return pic(*out, h=78)


# ---------------------------------------------------------------- skip list
def sl_lanes():
    keys = [3, 9, 12, 17, 21, 25]
    height = [1, 4, 2, 3, 1, 2]
    w = 30; x0 = 34; bw, bh = 22, 16
    Y = lambda lv: 92 - lv * 22
    out = [R(6, Y(3) - bh / 2, 20, Y(0) - Y(3) + bh, fill="#eeeeee", stroke="#999999", sw=0.8), lab(16, 116, "head")]
    for i, (k, hgt) in enumerate(zip(keys, height)):
        x = x0 + i * w
        for lv in range(hgt):
            out.append(R(x, Y(lv) - bh / 2, bw, bh, fill="white", stroke="#999999", sw=0.8))
        out.append(lab(x + bw / 2, 116, str(k), Rd if k == 21 else None))
    cx = lambda i: x0 + i * w + bw / 2
    path = [(16, Y(3)), (cx(1), Y(3)), (cx(1), Y(2)), (cx(3), Y(2)), (cx(3), Y(0)), (cx(4), Y(0))]
    out.append(P(path, color=Rd, w=1.8))
    for x, y in path[1:]:
        out.append(C(x, y, 2.6, fill=Rd, stroke=Rd))
    out.append(lab(212, 14, "find 21", Rd, anchor="end"))
    return pic(*out, h=122)


def sl_back():
    out = []
    pts = [(190, 100), (160, 100), (160, 70), (120, 70), (120, 40), (70, 40), (70, 14)]
    for a, b in zip(pts, pts[1:]):
        col = B if a[1] != b[1] else Gy
        out.append(L(*a, *b, color=col, w=1.8, arrow=True))
    out.append(lab(178, 116, "target", Rd)); out.append(lab(40, 70, "up: ½", B, anchor="start")); out.append(lab(140, 120, "left: ½", Gy, anchor="end"))
    return pic(*out, h=124)


def sl_pointers():
    return hbars([("p = 1/2", 2.0, B), ("p = 1/4", 4 / 3, G)], fmt=lambda v: f"{v:.3g}n")


# ---------------------------------------------------------------- union-find
def uf_fast():
    return hbars([("neither", 5251, Gy), ("rank", 1.47, B), ("compress", 2.58, G), ("both", 0.83, Rd)], fmt=lambda v: f"{v:g}", unit=0.02)


# ---------------------------------------------------------------- suffix automaton
def sam_states():
    s = "abb"
    nodes = {"0": (20, 56, "0"), "1": (80, 24, "1"), "2": (140, 24, "2"), "3": (200, 24, "3"), "4": (140, 92, "4")}
    out = []
    for a, b, c, col in (("0", "1", "a", Gy), ("1", "2", "b", Gy), ("2", "3", "b", Gy), ("0", "4", "b", B), ("4", "3", "b", B)):
        out.append(edge(*nodes[a][:2], *nodes[b][:2], r=11, color=col if col != Gy else "#999999", label=c, arrow=True))
    for k, (x, y, t) in nodes.items():
        out.append(node(x, y, t, r=11, stroke=B if k == "4" else "black"))
    out.append(lab(140, 120, Plain("b, ab"), B))
    return pic(*out, h=124)


# ---------------------------------------------------------------- approximation
def apx_cover():
    p = {"a": (20, 30), "b": (80, 30), "c": (140, 30), "d": (200, 30), "e": (50, 90), "f": (110, 90), "g": (170, 90)}
    e = [("a", "b"), ("b", "c"), ("c", "d"), ("a", "e"), ("b", "f"), ("c", "g"), ("e", "f"), ("f", "g")]
    match = [("a", "b"), ("c", "d"), ("f", "g")]
    out = []
    for a, b in e:
        m = (a, b) in match
        out.append(edge(*p[a], *p[b], r=11, color=Rd if m else "#999999", w=2.4 if m else 1.2))
    cover = {v for ab in match for v in ab}
    for k, (x, y) in p.items():
        out.append(node(x, y, k, r=11, stroke=B if k in cover else "black"))
    out.append(lab(110, 120, "6 ≤ 2 × best", B))
    return pic(*out, h=124)


CUES = {
"counting-inversions": [
    ("counting-while-merging", ci_kinds(), "The eight wrong pairs: one inside the front half, two inside the back half, five across the middle.", "Cut the queue in the middle"),
],
"pareto-front": [
    ("intuition", pf_intuition(), "Ten laptops by speed and battery: the red ones are beaten by no other in both, the Pareto front."),
    ("one-sweep", pf_sweep(), "Sweeping from the fastest down, a point joins the front when its $y$ beats the best $y$ so far (blue).", "Sort the points by decreasing"),
    ("how-big-is-the-front", pf_size(), "Fronts of $100{,}000$ random points: $11.5$ on average in 2D, against $H_n = 12.1$.", "the expected size of the front"),
],
"morris-traversal": [
    ("intuition", morris_thread(), "Before going left from $4$, its predecessor $3$ gets a thread back to $4$ in its empty right link."),
    ("why-its-linear", morris_twice(), "The chain of right links from $4$ to its predecessor $7$ belongs to $4$ alone and is walked twice: once to thread, once to unthread.", "The search for the predecessor looks expensive"),
],
"a-star": [
    ("intuition", astar_grid(), "On an open grid with Manhattan $h$, only cells with $g + h$ at most the true distance $9$ are expanded (blue): a band from $s$ to $t$."),
],
"optimal-bst": [
    ("intuition", obst_tree(), "Keys $a..d$ searched $2, 8, 1, 5$ times: the frequent $b$ at the root, cost $8 \\cdot 1 + (2 + 5) \\cdot 2 + 1 \\cdot 3 = 25$."),
    ("choosing-the-root", obst_root(), "Root $c$ for keys $a..e$: $C(0, 5) = C(0, 2) + C(3, 5) + W(0, 5)$, every key one level deeper.", "Whatever the root of a range"),
    ("knuths-speed-up", obst_knuth(), "$\\text{root}(0, 3) \\le \\text{root}(0, 4) \\le \\text{root}(1, 4)$: each search runs only between its neighbours' roots.", "Knuth proved in 1971"),
],
"interval-tree": [
    ("intuition", it_stab(), "The point $x = 5$ stabs the four red intervals; the three that cross the centre $6.5$ are the ones stored at the root."),
    ("stabbing", it_scan(), "Left of the centre, scan the crossing intervals by left end: $1, 2, 4$ start at or before $5$, and the scan stops at $7$.", "To find the intervals that contain"),
],
"countdown": [
    ("intuition", cd_subsets(), "Values for $\\{2, 3\\}$ and for $\\{7\\}$ combine into values for $\\{2, 3, 7\\}$, such as $6 \\times 7 = 42$."),
    ("pruning", cd_prune(), "Negative and fractional results are dropped at once; only positive differences and exact quotients survive.", "The rules prune the search by themselves"),
],
"sliding-window": [
    ("intuition", sw_window(), "With $k = 2$ the window $[2, 6)$ holds $b, c$; adding $a$ would make three values, so the left end moves on."),
],
"bloom-filter": [
    ("intuition", bloom_bits(), "$x$ and $y$ set bits $1, 5, 9$ and $3, 5, 10$; $z$ was never added but hashes to $1, 3, 10$, all on: a false positive."),
    ("deletion", bloom_delete(), "$x$ and $y$ share bit $3$; clearing $x$ would clear it and make the filter deny $y$.", "Clearing an element's bits"),
    ("deletion", bloom_or(), "Same size, same hashes: the bitwise OR of two filters is the filter of the union.", "Two filters with the same"),
],
"hyperloglog": [
    ("intuition", hll_zeros(), "A hash starting with five zeros turns up about once in $2^6$ distinct items."),
    ("the-estimate", hll_registers(), "The post's $8$ registers: the harmonic mean of $2^{M_j}$ is ruled by the small values, so the lucky $6$ barely moves $E \\approx 19.0$.", "corrects a systematic bias"),
    ("the-estimate", hll_error(), "Standard error $1.04/\\sqrt m$: four times the registers, half the error.", "The standard error is"),
    ("small-counts", hll_small(), "With $V = 5$ of $m = 8$ registers still empty, linear counting gives $8 \\ln(8/5) \\approx 3.8$.", "When the count is small compared"),
],
"skip-list": [
    ("intuition", sl_lanes(), "Searching for $21$: along the top lane to $9$, down a level to $17$, then down to the bottom lane and one step to $21$."),
    ("why-log-n", sl_back(), "Read backwards from the target, the path goes up with chance $\\frac12$ and left otherwise: about $2$ steps per level.", "The neat argument runs the search path backwards"),
    ("why-log-n", sl_pointers(), "Pointers per element: $2$ with $p = \\frac12$, $\\frac43$ with $p = \\frac14$, as in Redis.", "The expected number of pointers"),
],
"union-find": [
    ("find-and-union", "move:img/forest.svg", "find walks to the root; union links one root under the other."),
    ("union-by-rank", "move:img/rank.svg", "Attach the shorter tree under the taller: height stays O(log n)."),
    ("how-fast", uf_fast(), "Pointer hops per find over $400{,}000$ random operations: $5{,}251$ with neither heuristic, $0.83$ with both.", "The practical difference is large"),
],
"suffix-automaton": [
    ("intuition", sam_states(), "The automaton of $abb$: $b$ and $ab$ both end at positions $1$ and $2$, so they share state $4$."),
],
"approximation-algorithms": [
    ("vertex-cover-from-a-matching", apx_cover(), "A maximal matching of $3$ edges (red) gives a cover of $6$ vertices (blue); any cover needs one end of each, so $6 \\le 2 \\cdot$ best.", "Go through the edges, and whenever"),
],
}

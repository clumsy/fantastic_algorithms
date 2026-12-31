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


# ---------------------------------------------------------------- optimal BST
def obst_knuth():
    w = 22; x0 = 40; out = []
    rows_ = [(0, 3, 1), (0, 4, 2), (1, 4, 2)]
    for k, (i, j, r) in enumerate(rows_):
        y = 8 + k * 28
        out.append(lab(x0 - 6, y + 15, f"({i},{j})", anchor="end"))
        out.append(boxes(x0 + i * w, y, [""] * (j - i), w=w, h=20, fills={r - i: LR}, hi={r - i: Rd}))
    out.append(lab(x0 + 7 * w, 50, "root moves", Rd, anchor="end")); out.append(lab(x0 + 7 * w, 66, "only right", Rd, anchor="end"))
    return pic(*out, h=92)


# ---------------------------------------------------------------- sliding window
def sw_window():
    x = list("aabcbbad")
    w = 24; x0 = rowx(8, w)
    out = [boxes(x0, 24, x, w=w, fills={i: LB for i in range(2, 6)}, hi={i: B for i in range(2, 6)}, sub=[str(i) for i in range(8)])]
    out.append(arrow(x0 + 2 * w, 8, x0 + 2 * w, 22, G)); out.append(lab(x0 + 2 * w - 4, 12, "left", G, anchor="end"))
    out.append(arrow(x0 + 6 * w, 8, x0 + 6 * w, 22, Rd)); out.append(lab(x0 + 6 * w + 4, 12, "right", Rd, anchor="start"))
    out.append(lab(110, 80, "k = 2: {b, c}", B))
    return pic(*out, h=86)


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


# ---------------------------------------------------------------- Optimal Binary Search Trees
def obst_two():
    # a ten times, b and c once: the balanced tree and the chain
    out = []
    for x0, at, edges, col, word in ((6, {"b": (50, 20), "a": (22, 58), "c": (78, 58)}, ("ba", "bc"), Gy, "23 steps"), (112, {"a": (22, 20), "b": (50, 54), "c": (78, 88)}, ("ab", "bc"), B, "15 steps")):
        q = {k: (x0 + x, y) for k, (x, y) in at.items()}
        out += [edge(*q[u], *q[v], r=13, color="#999999") for u, v in edges] + [node(*q[k], k, r=13, stroke=Rd if k == "a" else "black") for k in q]
        out.append(lab(x0 + (50 if x0 == 6 else 26), 118, word, col, anchor="middle"))
    assert 10 * 2 + 1 + 2 == 23 and 10 + 2 + 3 == 15
    return pic(*out, h=124)


# ---------------------------------------------------------------- Set Cover and Vertex Cover Approximations
def apx_double():
    # three red corridors that share no corner: any plan needs one guard each, ours has two
    out = []
    for k in range(3):
        x = 40 + k * 70
        out += [edge(x, 22, x, 78, r=11, color=Rd, w=3), node(x, 22, "", r=11, stroke=B), node(x, 78, "", r=11, stroke=B)]
    return pic(*out, lab(110, 112, Plain("best: at least 3"), Rd), lab(110, 130, Plain("ours: 6"), B), h=136)


def apx_bill():
    # what the upper row pays: 4 x 1/8, 2 x 1/4, 1/2
    out = []; x = 14
    for n, p, col in ((4, "1/8", B), (2, "1/4", G), (1, "1/2", O)):
        w = {"1/8": 16, "1/4": 32, "1/2": 64}[p]
        for _ in range(n): out.append(R(x, 14, w, 24, fill=FILL[col], stroke=col, sw=1.4)); x += w
        out.append(lab(x - n * w / 2, 54, f"{n} × {p}" if n > 1 else p, col))
    out += [L(14, 66, 14 + 128, 66, color=Rd, w=3), lab(78, 82, Plain("North costs 1"), Rd)]
    return pic(*out, h=88)


# ---------------------------------------------------------------- Union-Find
def uf_ask():
    # D to C to A, and B to A: the same capital; F leads to E
    p = {"A": (60, 20), "B": (24, 66), "C": (96, 66), "D": (96, 112), "E": (180, 40), "F": (180, 92)}; out = []
    for a, b in (("D", "C"), ("C", "A"), ("B", "A"), ("F", "E")): out.append(edge(*p[a], *p[b], r=13, color="#999999" if a == "F" else Rd, arrow=True, w=2))
    for k, (x, y) in p.items(): out.append(node(x, y, Plain(k), r=12, stroke=B if k in "AE" else "black", size=14))
    return pic(*out, h=128)


# ---------------------------------------------------------------- Bloom Filters
def bloom_ask():
    # owl has one dark lamp, yak finds all three on
    out = []
    for r, (w, ps, on, ans, col) in enumerate((("owl", "0 5 10", (1, 1, 0), "no", B), ("yak", "4 9 15", (1, 1, 1), "perhaps", Rd))):
        y = 24 + r * 56; out.append(lab(38, y + 6, w, "black", anchor="end", size=15))
        for i, (p, v) in enumerate(zip(ps.split(), on)): out += [C(60 + i * 30, y, 11, fill=LB if v else "white", stroke=B if v else "black", sw=1.4 if v else 2.6), lab(60 + i * 30, y + 26, p, Gy)]
        out.append(lab(144, y + 6, ans, col, anchor="start", size=15))
    return pic(*out, h=112)


def bloom_share():
    # dog and yak both want lamp 9
    out = [lab(50, 24, "dog", "black", size=15), lab(170, 24, "yak", "black", size=15)]
    for x, p in ((20, "0"), (65, "7"), (110, "9"), (155, "4"), (200, "15")): out += [C(x, 78, 12, fill=LB, stroke=Rd if p == "9" else B, sw=2.6 if p == "9" else 1.4), lab(x, 106, p, Rd if p == "9" else Gy)]
    for x, t in ((50, (20, 65, 110)), (170, (110, 155, 200))): out += [L(x, 32, q, 64, color=Rd if q == 110 else "#999999", w=1.6 if q == 110 else 1.2) for q in t]
    return pic(*out, h=112)


# ---------------------------------------------------------------- A* Search
def as_rome():
    # Paris, Brussels and Lyon: driven in black, the straight line to Rome dashed
    p = {"Paris": (70, 48), "Brussels": (106, 16), "Lyon": (98, 74), "Rome": (188, 124)}
    out = [L(*p["Brussels"], *p["Rome"], color="#999999", w=1.6, dash=True), L(*p["Lyon"], *p["Rome"], color=B, w=2, dash=True), L(*p["Paris"], *p["Brussels"], w=2, color=Gy), L(*p["Paris"], *p["Lyon"], w=3, color=B)]
    out += [C(*q, 4.5, fill=B if k != "Brussels" else "white", stroke=B if k != "Brussels" else Gy) for k, q in p.items()]
    return pic(*out, lab(60, 53, "Paris", "black", anchor="end"), lab(114, 15, "Brussels", Gy, anchor="start"), lab(90, 90, "Lyon", B, anchor="end"), lab(178, 136, "Rome", "black", anchor="end"), lab(186, 66, "1488", Gy, size=14), lab(112, 112, "1214", B, size=14), h=142)


# ---------------------------------------------------------------- Countdown Numbers Game
def cd_join():
    # 2 and 5 make 7, and 7 times 3 is 21
    out = [L(36, 90, 66, 60, color=Gy), L(98, 90, 70, 60, color=Gy), L(70, 46, 112, 22, color=Gy), L(162, 46, 124, 22, color=Gy)]
    for x, y, t in ((32, 96, "2"), (102, 96, "5"), (166, 54, "3")): out += [C(x, y, 14, fill=LB, stroke=B), lab(x, y + 5, t, B, size=15)]
    out += [R(52, 40, 34, 26), lab(69, 58, "7", "black", size=16), R(98, 4, 40, 26, stroke=B, sw=1.8), lab(118, 22, "21", "black", size=16)]
    return pic(*out, h=114)


# ---------------------------------------------------------------- HyperLogLog
def hll_flips():
    # of eight guests about four are done after one flip, two after two, one after three
    out = []
    for i, (n, k) in enumerate(((4, 1), (2, 2), (1, 3))):
        y = 18 + i * 32
        for j in range(k): out += [C(20 + j * 25, y, 10, fill="#ffe2d9" if j == k - 1 else "white", stroke=O if j == k - 1 else "#999999", sw=1.4), lab(20 + j * 25, y + 5, Plain("1" if j == k - 1 else "0"), O if j == k - 1 else Gy, size=14)]
        for j in range(n): out += [C(118 + j * 24, y - 6, 5, fill=B, stroke=B), R(118 + j * 24 - 6, y + 1, 12, 11, fill=B, stroke=B, rx=4)]
    return pic(*out, h=102)


# ---------------------------------------------------------------- Interval Trees
def it_reach():
    # bars that all reach the dashed line: for an earlier time only their beginnings matter
    out = [L(172, 6, 172, 98, color=B, w=1.8, dash=True), L(84, 6, 84, 98, color=O, w=2.2)]
    for i, (a, b) in enumerate(((22, 190), (56, 206), (112, 184), (140, 212))):
        on = a < 84; out.append(R(a, 12 + i * 22, b - a, 13, fill="#ffe2d9" if on else "#eeeeee", stroke=O if on else "#999999", sw=1.4))
    return pic(*out, h=104)


# ---------------------------------------------------------------- Morris Tree Traversal
def mo_hook():
    # the rope is tied before you go: from the last chamber on the left back up to you
    out = [L(120, 20, 60, 56, color=Gy, w=1.8), L(60, 56, 104, 90, color=Gy, w=1.8), P([(116, 82), (138, 62), (134, 44), (124, 33)], color=O, w=2.2, dash=True)]
    for x, y, n, c in ((120, 20, "4", B), (60, 56, "2", "black"), (104, 90, "3", "black")): out += [C(x, y, 13, fill="white", stroke=c, sw=2 if c == B else 1.4), lab(x, y + 5, n, c, size=15)]
    return pic(*out, lab(150, 66, "a rope", O, anchor="start", size=14), h=108)


# ---------------------------------------------------------------- Pareto Fronts
def pf_beaten():
    # one laptop beats everything in the rectangle below and to the left of it
    out = [L(20, 92, 208, 92, color=Gy, w=1.4), L(20, 92, 20, 6, color=Gy, w=1.4), R(20, 34, 112, 58, fill=LB, stroke="none", sw=0)]
    for x, y in ((60, 58), (98, 76), (112, 48)): out.append(C(x, y, 6, fill="white", stroke="#999999"))
    for x, y in ((52, 16), (178, 66)): out.append(C(x, y, 6, fill=B, stroke=B))
    return pic(*out, C(132, 34, 7, fill=B, stroke=B), h=100)


CUES = {
"pareto-front": [
    ("intuition", pf_beaten(), "Whatever lies in the rectangle is slower and lasts less long. The other two blue ones each have something better."),
],
"morris-traversal": [
    ("intuition", mo_hook(), "You are at 4. The last one on the left is 3, so the rope goes from there back up to you."),
],
"interval-tree": [
    ("intuition", it_reach(), "All four reach the dashed line. So for an earlier time you only look at where they begin, and stop at the third."),
],
"hyperloglog": [
    ("intuition", hll_flips(), "Of eight people about four are done after one flip, two after two and one after three. A long row means a large crowd."),
],
"countdown": [
    ("intuition", cd_join(), "From $2$ and $5$ you can make $7$. It doesn’t matter how. With the $3$ that gives $21$."),
],
"a-star": [
    ("intuition", as_rome(), "Driven so far, plus the straight line to Rome. Through Brussels it is at least $1488$ kilometres, through Lyon $1214$."),
],
"bloom-filter": [
    ("intuition", bloom_ask(), "A single dark lamp is enough for a sure no. If all of them are on, it may still be an accident."),
    ("deletion", bloom_share(), "Suppose yak had been put in too. If you switch off the lamps of dog, lamp $9$ goes dark and yak is gone as well.", "That isn't possible."),
],
"union-find": [
    ("intuition", uf_ask(), "From $D$ and from $B$ the signs lead to $A$, so they belong together. From $F$ they lead to $E$."),
],
"approximation-algorithms": [
    ("intuition", apx_double(), "The red corridors share no corner. So the best plan needs at least one guard for each, and we have two."),
    ("how-bad-can-greedy-be", apx_bill(), "The upper row pays $1.5$ coins for the greedy masts. North alone would have cost one.", "Now add up what the upper row pays."),
],
"counting-inversions": [
    ("counting-while-merging", ci_kinds(), "The eight wrong pairs: one inside the front half, two inside the back half, five across the middle.", "Cut the queue in the middle"),
],
"optimal-bst": [
    ("intuition", obst_two(), "$a$ is wanted ten times as often as the others. On the right it is at the top."),
    ("knuths-speed-up", obst_knuth(), "The best root of the longer row lies between those of the two shorter ones.", "The best root moves only one way."),
],
"sliding-window": [
    ("intuition", sw_window(), "With $k = 2$ the window $[2, 6)$ holds $b, c$; adding $a$ would make three values, so the left end moves on."),
],
"skip-list": [
    ("intuition", sl_lanes(), "Searching for $21$: along the top lane to $9$, down a level to $17$, then down to the bottom lane and one step to $21$."),
    ("why-log-n", sl_back(), "Read backwards from the target, the path goes up with chance $\\frac12$ and left otherwise: about $2$ steps per level.", "The neat argument runs the search path backwards"),
    ("why-log-n", sl_pointers(), "Pointers per element: $2$ with $p = \\frac12$, $\\frac43$ with $p = \\frac14$, as in Redis.", "The expected number of pointers"),
],
"suffix-automaton": [
    ("intuition", sam_states(), "The automaton of $abb$: $b$ and $ab$ both end at positions $1$ and $2$, so they share state $4$."),
],
}

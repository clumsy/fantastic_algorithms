"""Detailed margin cues, part R11: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, heapq
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import Plain, C, L, R, P, T, W, plot


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- half-plane intersection
def hp_box():
    X = lambda p: (24 + p[0] * 172, 8 + (1 - p[1]) * 96)
    out = [f'<rect x="24" y="8" width="172" height="96" fill="none" stroke="gray" stroke-width="1.2" stroke-dasharray="5 3"/>']
    out.append(P([X((0.3, 0)), X((0.5, 0.6)), X((0.7, 0))], color="none", w=0, fill=LB, close=True))
    out.append(L(*X((0.3, 0)), *X((0.5, 0.6)), color=B, w=1.6)); out.append(L(*X((0.5, 0.6)), *X((0.7, 0)), color=B, w=1.6))
    out.append(lab(110, 118, "box closes it", Gy))
    return pic(*out, h=122)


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


# ---------------------------------------------------------------- Which 15 Puzzles Can Be Solved
def fifteen_jump():
    # the 12 goes down: read in order, it jumps over 13, 14 and 15
    out = []; w = 36; x0 = 38
    for r, row_ in enumerate((("12", "13", "14", "15"), ("13", "14", "15", "12"))):
        y = 18 + r * 58
        for k, t in enumerate(row_):
            hot = t == "12"; out += [R(x0 + k * w + 2, y, w - 4, 28, fill=LR if hot else "white", stroke=Rd if hot else "#999999", sw=1.6 if hot else 1, rx=3), lab(x0 + k * w + w / 2, y + 19, t, Rd if hot else "black", size=14)]
    out.append(P([(x0 + w / 2, 48), (x0 + w / 2, 60), (x0 + 3.5 * w, 60)], color=Rd, w=1.6)); out.append(arrow(x0 + 3.5 * w, 60, x0 + 3.5 * w, 74, Rd, w=1.6))
    return pic(*out, lab(110, 124, Plain("3 more wrong"), Rd), h=130)


# ---------------------------------------------------------------- Counting Lattice Points: Floor Sums, Pick and Ehrhart
def lp_days():
    # five days of 11x/8: the certain part (blue) and the rest (red)
    s = 17; ox, oy = 40, 100; out = []
    for x in range(5):
        h = 11 * x // 8
        for y in range(1, h + 1): out.append(C(ox + x * 34, oy - y * s, 5, fill=B if y <= x else Rd, stroke=B if y <= x else Rd))
        out.append(lab(ox + x * 34, oy + 18, str(h), "black", size=14))
    return pic(*out, L(ox - 14, oy, ox + 4.4 * 34, oy, color="#999999", w=1), L(ox, oy, ox + 4.2 * 34, oy - 11 / 8 * 4.2 * s, color=Gy, w=1.4), h=124)


def lp_tri():
    # the triangle (0,0), (4,0), (4,3): 8 points on the border, 3 inside
    s = 34; ox, oy = 38, 112; X = lambda x, y: (ox + x * s, oy - y * s)
    out = [P([X(0, 0), X(4, 0), X(4, 3)], color="black", w=1.4, close=True, fill="#eeeeee")]
    for x in range(5):
        for y in range(4):
            if 4 * y <= 3 * x:
                on = y == 0 or x == 4 or 4 * y == 3 * x; out.append(C(*X(x, y), 4.6, fill=Rd if on else B, stroke=Rd if on else B))
    return pic(*out, lab(58, 40, "border 8", Rd), lab(58, 60, "inside 3", B), h=122)


# ---------------------------------------------------------------- Matching by Random Matrices
def tutte_star():
    # three who know only Ann: one couple, two sit out
    p = {"Ann": (110, 24), "Bob": (40, 92), "Cleo": (110, 92), "Dan": (180, 92)}; out = []
    for k in ("Bob", "Cleo", "Dan"): out.append(edge(*p["Ann"], *p[k], r=19, color=Rd if k == "Bob" else "#999999", w=2.4 if k == "Bob" else 1.2))
    for k, (x, y) in p.items(): out.append(node(x, y, k, r=18, stroke=Rd if k in ("Ann", "Bob") else "#999999", size=13))
    return pic(*out, h=116)


def tutte_luck():
    # drawing a number for Cleo and Dan: only one of them spoils it
    f = lambda x: (x - 0.3) * 4
    out = inner(plot([f], 0, 1, h=92, colors=(B,), dots=[(0.3, 0, Rd), (0.8, f(0.8), G)]))
    return pic(out, lab(66, 88, "bad luck", Rd, anchor="start"), h=108)


# ---------------------------------------------------------------- Point in a Convex Polygon in O(log n)
def pcp_look():
    # from one post: the sheep is to the right of post 4, so only the right half is left
    p = [(2, 0), (7, 0), (10, 3), (10, 6), (7, 9), (3, 9), (0, 6), (0, 3)]; X = lambda v: 46 + v[0] * 13; Y = lambda v: 116 - v[1] * 11
    xy = [(X(v), Y(v)) for v in p]
    out = [P(xy[:5], color="none", w=0, fill=LB, close=True), P(xy, color="black", w=1.4, close=True), L(*xy[0], *xy[4], color=Gy, w=1.6, dash=True), C(*xy[0], 4, fill="black"), C(X((8, 6)), Y((8, 6)), 4.5, fill=O, stroke=O)]
    return pic(*out, lab(xy[4][0] + 8, xy[4][1] - 1, "4", Gy, size=14), lab(xy[0][0] - 12, xy[0][1] + 5, "0", "black", size=14), lab(190, 116, Plain("still here"), B), h=124)


# ---------------------------------------------------------------- Bertsekas' Auction Algorithm
def auc_lead():
    # Ann: large 100, balcony 80; she can go up by the lead of 20
    y, u = 104, 0.86
    out = [R(34, y - 100 * u, 54, 100 * u, fill="white", stroke=B), R(34, y - 100 * u, 54, 20 * u, fill=LB, stroke=B, sw=1.8), R(118, y - 80 * u, 54, 80 * u, fill="white", stroke=Gy), L(26, y - 80 * u, 180, y - 80 * u, color=Gy, dash=True)]
    out += [lab(61, y - 100 * u + 13, "20", B), lab(61, y - 34, "100", "black", size=15), lab(145, y - 34, "80", "black", size=15), lab(61, 120, "large", B), lab(145, 120, "balcony", Gy)]
    return pic(*out, h=126)


# ---------------------------------------------------------------- Broken Profile DP and Domino Tilings
def bp_same():
    # two different beginnings with the same border
    s = 26; out = []
    for x0, tiles in ((20, [(0, 0, 2, 1), (0, 1, 2, 1), (2, 0, 1, 2)]), (122, [(0, 0, 1, 2), (1, 0, 1, 2), (2, 0, 1, 2)])):
        out += [R(x0 + x * s + 1.5, 12 + y * s + 1.5, w * s - 3, h * s - 3, fill="#eeeeee", stroke=Gy) for x, y, w, h in tiles]
        out.append(L(x0 - 6, 12 + 2 * s, x0 + 3 * s + 6, 12 + 2 * s, color=B, w=2.6))
    return pic(*out, lab(110, 88, Plain("same border"), B), h=96)


# ---------------------------------------------------------------- Gray Codes
def gray_mirror():
    # the list for one lamp, then backwards: 0 1 | 1 0, with 0 and 1 in front
    out = []
    for i, (a, b) in enumerate((("0", "0"), ("0", "1"), ("1", "1"), ("1", "0"))):
        y = 6 + i * 25 + (8 if i > 1 else 0)
        out += [R(74, y, 26, 23, fill=LB if i > 1 else "white", stroke=B if i > 1 else "#999999"), lab(87, y + 17, a, B if i > 1 else Gy, size=15), R(104, y, 26, 23, stroke="#999999"), lab(117, y + 17, b, "black", size=15)]
    return pic(*out, L(60, 60, 146, 60, color=O, w=1.8, dash=True), lab(152, 65, "mirror", O, anchor="start"), h=118)


# ---------------------------------------------------------------- Half-Plane Intersection
def hp_cut():
    # the corner (4, 0) falls away when x + y at most 3 comes
    X = lambda x: 40 + x * 32; Y = lambda y: 104 - y * 26
    out = [P([(X(0), Y(0)), (X(3), Y(0)), (X(0), Y(3))], color="none", w=0, fill=LB, close=True), L(X(-0.6), Y(0), X(5), Y(0), w=1.8), L(X(4), Y(-0.2), X(4), Y(3.6), color=Gy, w=1.8, dash=True), L(X(-0.4), Y(3.4), X(3.3), Y(-0.3), color=B, w=2.4), C(X(4), Y(0), 5, fill=O, stroke=O)]
    return pic(*out, lab(X(4) - 8, Y(2.7), Plain("no longer needed"), Gy, anchor="end"), h=114)


# ---------------------------------------------------------------- Johnson's Rule for Two-Machine Scheduling
def js_overlap():
    # two loads: what is washed while the other one dries is saved
    out = []
    for k, (a, b, c, d) in enumerate(((60, 20, 30, 60), (30, 60, 60, 20))):
        y = 8 + k * 52; u = 1.2; x0 = 14; e = max(a + b, a + c) + d; col = "#dde6ff", "#ffe2d9"; f, g = (0, 1) if k == 0 else (1, 0)
        out += [R(x0, y, a * u, 15, fill=col[f], stroke=Gy), R(x0 + a * u, y, c * u, 15, fill=col[g], stroke=Gy),
                R(x0 + a * u, y + 18, b * u, 15, fill=col[f], stroke=Gy), R(x0 + (e - d) * u, y + 18, d * u, 15, fill=col[g], stroke=Gy),
                R(x0 + a * u, y - 2, min(b, c) * u, 37, fill="none", stroke=B, sw=2.2), L(x0 + e * u, y - 4, x0 + e * u, y + 38, color=O, w=2.2, dash=True)]
    return pic(*out, h=100)


# ---------------------------------------------------------------- Josephus Problem
def jos_steps():
    # the winner's place moves three on with every further child, and begins again in front
    out = []
    for i, (n, w) in enumerate(((3, 2), (4, 1), (5, 4))):
        y = 10 + i * 32
        for p in range(1, n + 1): out += [C(34 + p * 30, y + 8, 11, fill=LB if p == w else "white", stroke=B if p == w else "#999999", sw=2 if p == w else 1.2), lab(34 + p * 30, y + 13, str(p), B if p == w else Gy, size=14)]
        out.append(lab(12, y + 13, Plain(f"{n}:"), "black", anchor="start", size=14))
    return pic(*out, h=98)


# ---------------------------------------------------------------- Knuth's Optimisation
def ko_between():
    # the best cuts of the two shorter rows, and the short stretch between them that is left to try
    out = [R(20 + 2 * 30, 8, 60, 84, fill="#ffe2d9", stroke="none", sw=0)]
    for y, a, b, cut in ((14, 0, 5, 2), (42, 1, 6, 4)):
        for i in range(a, b): out.append(R(20 + i * 30, y, 30, 16, fill="white", stroke="#999999"))
        out.append(L(20 + cut * 30, y - 5, 20 + cut * 30, y + 21, color=B, w=3))
    for i in range(6): out.append(R(20 + i * 30, 70, 30, 16, fill="white", stroke="black"))
    for c in (2, 3, 4): out.append(L(20 + c * 30, 65, 20 + c * 30, 91, color=O, w=2.4, dash=True))
    return pic(*out, h=98)


# ---------------------------------------------------------------- Main-Lorentz: Finding All Squares
def ml_strips():
    # two strips, moved by two letters: where two in a row agree, there is an echo
    t = "TOMATO"; t = "BANANA"; out = []
    for r, dx in ((0, 0), (1, 2)):
        for i, ch in enumerate(t):
            if i + dx > 7: continue
            x = 8 + (i + dx) * 25; on = (r == 0 and i >= 3 and t[i] == t[i - 2]) or (r == 1 and i < 4 and i >= 1 and t[i] == t[i + 2])
            out += [R(x, 10 + r * 32, 25, 26, fill="#ffe2d9" if on else "white", stroke=O if on else "#999999", sw=1.6 if on else 1), lab(x + 12.5, 29 + r * 32, Plain(ch), "black", size=15)]
    return pic(*out, lab(120, 92, Plain("AN-AN, NA-NA"), O, size=14), h=100)


# ---------------------------------------------------------------- Minkowski Sums of Convex Polygons
def mk_boxes():
    # a table of 3 by 1 and a box of 1 by 2: the dot of the box has to stay off a table of 4 by 3
    u = 26; x0, y0 = 30, 92
    return pic(R(x0, y0 - 3 * u, 4 * u, 3 * u, fill="white", stroke=Gy, sw=1.6), R(x0, y0 - u, 3 * u, u, fill=LB, stroke=B, sw=2),
               R(x0 + 4 * u, y0 - 2.4 * u, 0, 0, fill="none", stroke="none", sw=0), R(x0 + 4.7 * u, y0 - 2 * u, u, 2 * u, fill="#ffe2d9", stroke=O, sw=2), C(x0 + 5.7 * u, y0 - 2 * u, 4.5, fill="black"),
               R(x0 + 2 * u, y0 - 3 * u, u, 2 * u, fill="none", stroke=O, sw=1.6), C(x0 + 3 * u, y0 - 3 * u, 4.5, fill="black"), h=100)


CUES = {
"minkowski-sum": [
    ("intuition", mk_boxes(), "A table of 3 by 1 and a box of 1 by 2. Its dot has to stay off the large table of 4 by 3."),
],
"main-lorentz": [
    ("intuition", ml_strips(), "BANANA, moved by two. Three letters in a row agree, one more than two. So there are two echoes."),
],
"knuth-optimization": [
    ("intuition", ko_between(), "Two rows with one pile less, and their best cuts in blue. For the long row only the orange ones between them are left."),
],
"josephus": [
    ("intuition", jos_steps(), "Three, four and five children. The place of the winner moves on by three each time, and past the end it begins in front again."),
],
"johnson-scheduling": [
    ("intuition", js_overlap(), "Washing above, drying below. In the frame both machines run at once, and the wider it is, the sooner you are done."),
],
"gray-code": [
    ("intuition", gray_mirror(), "Below the line the list $0, 1$ comes once more backwards. In front of it stands the new lamp, first off and then on."),
],
"broken-profile": [
    ("intuition", bp_same(), "Two beginnings that look different. But below the blue line both floors are equally open, so they are counted together."),
],
"auction-algorithm": [
    ("intuition", auc_lead(), "The large room is $20$ better for Ann than the balcony. So she can go up by $20$, and it is still as good."),
],
"point-in-convex-polygon": [
    ("intuition", pcp_look(), "The sheep is to the right of post $4$. So the left half of the meadow is done with, after one look."),
],
"tutte-matrix": [
    ("intuition", tutte_star(), "Bob, Cleo and Dan know nobody but Ann. One couple dances, and two sit out."),
    ("random-substitution", tutte_luck(), "Only one number in the whole range spoils it. Drawn at random, you almost never hit it.", "That happens only if the numbers fit each other exactly."),
],
"lattice-points": [
    ("intuition", lp_days(), "What you get on five days. The blue points are certain, one row more each day. Only the two red ones are left to count."),
    ("pick-and-ehrhart", lp_tri(), "The area is $6$, and $6 - 8/2 + 1 = 3$."),
],
"fifteen-puzzle": [
    ("intuition", fifteen_jump(), "The $12$ slides down. In the order of reading it jumps over three tiles."),
],
"half-plane-intersection": [
    ("intuition", hp_cut(), "The blue cut takes the orange corner away. So the dashed line is of no use any more."),
    ("what-to-watch-out-for", hp_box(), "Two cuts alone leave an area that is open below. A very large frame closes it.", "The area may be open"),
],
"prufer-code": [
    ("intuition", pruf_tree(), "Snip the smallest leaf and write its neighbour: $1 \\to 3$, $2 \\to 3$, $3 \\to 4$, $5 \\to 4$; the code is $3, 3, 4, 4$."),
    ("decoding", pruf_decode(), "From $3, 3, 4, 4$: each degree is one more than the count, so $1, 2, 5, 6$ are the leaves, and $1$ went first.", "The code says how many times each vertex appears"),
],
"ukkonen": [
    ("intuition", uk_tree(), "The suffix tree of $abab\\$$: every suffix is a path from the root, and its leaf records where it starts."),
    ("ukkonens-tricks", uk_leaves(), "A leaf edge is stored as $[2, \\text{end}]$, so every leaf grows with each new character for free.", "Adding the character"),
],
"stable-roommates": [
    ("phase-1-proposals", sr_phase1(), "Each proposes to the head of their list; $A$ holds $C$, so $D$'s proposal to $A$ is rejected and $D$ moves on.", "Everyone proposes to the first person"),
],
}

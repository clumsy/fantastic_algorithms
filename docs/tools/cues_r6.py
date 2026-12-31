"""Detailed margin cues, part R6: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, random
from richlib import (pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import Plain, C, L, R, P, T, W, plot


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


def graph_(nodes, edges, h, r=12, extra=()):
    return pic(inner(net(nodes, edges, h, r=r)), *extra, h=h)


# ---------------------------------------------------------------- 2-SAT
def twosat_impl():
    p = {"¬a": (30, 24), "b": (110, 24), "¬b": (110, 92), "a": (190, 92)}
    out = [edge(*p["¬a"], *p["b"], r=13, color=B, arrow=True), edge(*p["¬b"], *p["a"], r=13, color=B, arrow=True)]
    for k, (x, y) in p.items():
        out.append(node(x, y, k, r=13, size=12))
    out.append(lab(110, 60, "a ∨ b", Rd))
    return pic(*out, h=112)


def twosat_order():
    comps = [("{¬x, y}", Gy), ("{x, ¬y}", B)]
    out = []
    xs = [50, 170]
    for k, ((t, col), x) in enumerate(zip(comps, xs)):
        wd = len(t) * 7.6 + 10
        out.append(R(x - wd / 2, 24, wd, 26, fill=FILL.get(col, "white") if col == B else "#eeeeee", stroke=col, sw=1.2, rx=6))
        out.append(T(x, 42, t, size=12, color=col))
        if k:
            out.append(arrow(xs[k - 1] + 36, 37, x - wd / 2 - 2, 37, Gy))
    out.append(lab(110, 76, "topo order →", Gy))
    out.append(lab(110, 96, "x true", B))
    return pic(*out, h=102)


# ---------------------------------------------------------------- partition refinement
def pr_slices():
    a = ["a", "b", "c", "d", "e", "f", "g"]
    S = {"c", "e", "g"}
    w = 26; x0 = rowx(7, w)
    out = [lab(110, 12, "S = {c, e, g}", Rd), boxes(x0, 20, a, w=w, hi={i: Rd for i, v in enumerate(a) if v in S})]
    after = ["c", "a", "b", "e", "g", "d", "f"]
    cls = [(0, 3), (3, 7)]
    out.append(boxes(x0, 70, after, w=w, hi={i: Rd for i, v in enumerate(after) if v in S}))
    out.append(L(x0 + 3 * w, 14, x0 + 3 * w, 48, color=Gy, w=2)); out.append(L(x0 + 3 * w, 64, x0 + 3 * w, 98, color=Gy, w=2))
    out.append(L(x0 + 1 * w, 66, x0 + 1 * w, 96, color=B, w=2)); out.append(L(x0 + 5 * w, 66, x0 + 5 * w, 96, color=B, w=2))
    out.append(lab(110, 116, "4 classes", B))
    return pic(*out, h=120)


def pr_intro():
    return pr_slices()


# ---------------------------------------------------------------- shortest cycle
def sc_bfs():
    p = {"s": (110, 16), "a": (60, 50), "b": (160, 50), "c": (40, 88), "d": (90, 88), "e": (150, 88)}
    out = []
    for a, b in (("s", "a"), ("s", "b"), ("a", "c"), ("a", "d"), ("b", "e")):
        out.append(edge(*p[a], *p[b], r=11, color="#999999"))
    out.append(edge(*p["d"], *p["e"], r=11, color=Rd, w=2.4))
    dist = {"s": 0, "a": 1, "b": 1, "c": 2, "d": 2, "e": 2}
    for k, (x, y) in p.items():
        out.append(node(x, y, str(dist[k]), r=11, stroke=Rd if k in "de" else "black"))
    out.append(lab(120, 112, "2 + 2 + 1 = 5", Rd))
    return pic(*out, h=118)


# ---------------------------------------------------------------- 0-1 BFS
def zob_deque():
    w = 34; x0 = rowx(5, w)
    out = [boxes(x0, 34, ["2", "2", "3", "3", "3"], w=w, fills={0: LB, 1: LB}, sub=["a", "b", "c", "d", "e"])]
    out.append(arrow(x0 - 6, 16, x0 + w / 2, 32, B)); out.append(lab(x0 - 6, 12, "w = 0", B, anchor="start"))
    out.append(arrow(x0 + 5 * w + 6, 16, x0 + 4.5 * w, 32, O)); out.append(lab(x0 + 5 * w + 6, 12, "w = 1", O, anchor="end"))
    out.append(lab(x0, 88, "front", anchor="start")); out.append(lab(x0 + 5 * w, 88, "back", anchor="end"))
    return pic(*out, h=94)


# ---------------------------------------------------------------- closest pair
def cp_strip():
    rnd = random.Random(8)
    pts = [(rnd.random(), rnd.random()) for _ in range(22)]
    X = lambda p: (14 + p[0] * 192, 8 + p[1] * 96)
    d = 0.13
    out = [R(X((0.5 - d, 0))[0], 8, 2 * d * 192, 96, fill=LB, stroke="none", sw=0)]
    out.append(L(X((0.5, 0))[0], 6, X((0.5, 0))[0], 106, color=Gy, w=1.2, dash=True))
    best = min(((a, b) for i, a in enumerate(pts) for b in pts[i + 1:]), key=lambda ab: math.dist(*ab))
    for p in pts:
        col = B if abs(p[0] - 0.5) < d else "black"
        out.append(C(*X(p), 2.8, fill=col, stroke=col))
    out.append(L(*X(best[0]), *X(best[1]), color=Rd, w=2))
    out.append(brace(X((0.5 - d, 0))[0], X((0.5 + d, 0))[0], 108, "2d", B))
    return pic(*out, h=128)


# ---------------------------------------------------------------- convex hull
def ch_calipers():
    hull = [(0.1, 0.4), (0.3, 0.1), (0.75, 0.15), (0.92, 0.5), (0.7, 0.9), (0.25, 0.85)]
    X = lambda p: (20 + p[0] * 180, 8 + p[1] * 100)
    out = [P([X(p) for p in hull], color="black", w=1.5, close=True)]
    a, b = X(hull[1]), X(hull[2])
    dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy); ux, uy = dx / n, dy / n
    out.append(L(a[0] - ux * 30, a[1] - uy * 30, b[0] + ux * 40, b[1] + uy * 40, color=B, w=1.6))
    c = X(hull[4])
    out.append(L(c[0] - ux * 80, c[1] - uy * 80, c[0] + ux * 40, c[1] + uy * 40, color=B, w=1.6))
    out.append(L(*X(hull[0]), *X(hull[3]), color=Rd, w=1.6, dash=True))
    for p in hull:
        out.append(C(*X(p), 3, fill="black", stroke="black"))
    out.append(C(*c, 4.5, fill=B, stroke=B))
    out.append(lab(110, 58, "diameter", Rd))
    return pic(*out, h=118)


# ---------------------------------------------------------------- Convex Hull by Monotone Chain
def ch_right():
    # the turn at C is to the right when the way goes on to E: C lies above the line from B to E
    X = lambda p: (24 + p[0] * 34, 92 - p[1] * 40); p = {"B": X((0, 0)), "C": X((2.2, 1.4)), "E": X((5, 0.1))}
    out = [L(*p["B"], *p["C"], color="#999999", w=1.6), L(*p["C"], *p["E"], color="#999999", w=1.6), L(*p["B"], *p["E"], color=B, w=2.4)]
    out += [C(*q, 4, fill=Rd if k == "C" else "black", stroke=Rd if k == "C" else "black") for k, q in p.items()]
    out += [lab(p["B"][0] - 4, p["B"][1] + 20, Plain("B"), "black", size=14), lab(p["E"][0] + 4, p["E"][1] + 20, Plain("E"), "black", size=14), lab(p["C"][0], p["C"][1] - 9, "C goes", Rd)]
    return pic(*out, h=118)


# ---------------------------------------------------------------- Dinic's Maximum Flow
def dinic_back():
    # the tiny network: first s A B t (red), then s B, back, A t (blue)
    p = {"s": (24, 60), "A": (110, 20), "B": (110, 100), "t": (196, 60)}; out = []
    for a, b, col in (("s", "A", Rd), ("A", "B", Rd), ("B", "t", Rd), ("s", "B", B), ("A", "t", B)): out.append(edge(*p[a], *p[b], r=14, color=col, arrow=True, w=2))
    out.append(L(122, 82, 122, 40, color=B, w=2, dash=True, arrow=True)); out.append(lab(132, 65, "back", B, anchor="start"))
    out += [node(x, y, Plain(k), r=13, size=14) for k, (x, y) in p.items()]
    return pic(*out, h=120)


def dinic_line():
    # s and B can still be reached; two full pipes lead out of them, 10 and 9
    p = {"s": (34, 28), "B": (34, 92), "A": (150, 28), "D": (150, 92)}; out = [R(8, 6, 52, 110, fill=LB, stroke=B, sw=1.4, rx=16)]
    out += [edge(*p["s"], *p["A"], r=14, color=Rd, arrow=True, w=2.2), edge(*p["B"], *p["D"], r=14, color=Rd, arrow=True, w=2.2), edge(*p["s"], *p["B"], r=14, color="#999999", arrow=True)]
    out += [node(x, y, Plain(k), r=13, size=14) for k, (x, y) in p.items()]
    return pic(*out, lab(96, 21, "10", Rd, size=14), lab(96, 85, "9", Rd, size=14), lab(180, 65, "19", Rd, anchor="start", size=16), h=122)


# ---------------------------------------------------------------- Eulerian Tours
def euler_in_out():
    # a corner with 4 lines: in, out, in, out; one with 3: in, out, in, stuck
    out = []
    for cx, dirs, col, t in ((56, ((-1, 0, 1), (0, -1, 0), (1, 0, 1), (0, 1, 0)), B, "4 lines"), (164, ((-1, 0, 1), (0.7, -0.8, 0), (0.7, 0.8, 1)), Rd, "3 lines")):
        for dx, dy, inn in dirs:
            a, b = (cx + dx * 40, 52 + dy * 40), (cx + dx * 13, 52 + dy * 13); a, b = (a, b) if inn else (b, a); out.append(L(*a, *b, color=col, w=2, arrow=True))
        out += [C(cx, 52, 10, fill="white", stroke="black"), lab(cx, 112, t, col)]
    return pic(*out, lab(164, 128, "stuck", Rd), lab(56, 128, "in and out", B), h=134)


# ---------------------------------------------------------------- Gale-Shapley Stable Matching
def gs_better():
    # City gets better and better: Bob, then Cleo, then Ann
    out = []
    for k, (who, col) in enumerate((("Bob", None), ("Cleo", None), ("Ann", B))):
        x = 12 + k * 72; out += [R(x, 60 - k * 18, 52, 28, fill=LB if col else "white", stroke=col or "#999999", rx=6), lab(x + 26, 79 - k * 18, who, col or Gy, size=15)]
        if k: out.append(arrow(x - 16, 74 - (k - 1) * 18 - 6, x - 3, 74 - k * 18 + 2, "#999999"))
    return pic(*out, lab(110, 114, "never worse", B), h=120)


# ---------------------------------------------------------------- Held-Karp
def hk_same():
    # home-A-B-C and home-B-A-C end at the same door; only the shorter one is kept
    X = lambda x: 14 + (x - 4.2) * 24; Y = lambda y: 96 - (y - 1) * 20
    p = {"h": (5, 1), "A": (8, 2), "B": (12, 5), "C": (5, 5)}; q = {k: (X(x), Y(y)) for k, (x, y) in p.items()}
    way = lambda t, col, dash, o: [L(q[a][0] + o, q[a][1] + o, q[b][0] + o, q[b][1] + o, color=col, w=2.2, dash=dash) for a, b in zip(t, t[1:])]
    out = way("hBAC", "#999999", True, 2) + way("hABC", B, False, -1.5)
    out += [C(*q[k], 11, fill="white") for k in "ABC"] + [lab(q[k][0], q[k][1] + 5, k, "black", size=14) for k in "ABC"] + [C(*q["h"], 6, fill=Rd, stroke=Rd)]
    return pic(*out, lab(108, 116, "15 minutes", B), lab(196, 78, "17", Gy), h=122)


# ---------------------------------------------------------------- Bridges and Biconnected Components
def bcc_back():
    # 1-2-3 with a way back from 3 to 1, then 4: nobody gets back past the dashed road
    p = [(26, 60), (80, 60), (134, 60), (194, 60)]
    out = [L(*p[0], *p[1], w=1.8), L(*p[1], *p[2], w=1.8), L(*p[2], *p[3], w=2.4, dash=True, color=O), P([(134 - 108 * t, 60 - 150 * t * (1 - t)) for t in [k / 16 for k in range(17)]], color=B, w=1.8)]
    out += [C(*q, 12) for q in p] + [lab(x, y + 5, Plain(str(k + 1)), "black", size=14) for k, (x, y) in enumerate(p)]
    return pic(*out, lab(80, 14, "a way back", B), lab(164, 92, "only one road", O), h=100)


# ---------------------------------------------------------------- Closest Pair of Points
def cp_four():
    # a square with sides d cut into four: one point fits into each small square, no more
    x, y, s = 60, 8, 42
    out = [R(x, y, 2 * s, 2 * s, fill=LB, stroke=B, sw=1.8), L(x + s, y, x + s, y + 2 * s, color=B, dash=True), L(x, y + s, x + 2 * s, y + s, color=B, dash=True)]
    out += [C(px, py, 4.5, fill="black") for px, py in ((x + 1, y + 1), (x + 2 * s - 1, y + 1), (x + 1, y + 2 * s - 1), (x + 2 * s - 1, y + 2 * s - 1))]
    return pic(*out, lab(x + s, y + 2 * s + 20, "3.6", B, size=14), lab(x + 2 * s + 12, y + s + 5, "3.6", B, size=14, anchor="start"), h=118)


# ---------------------------------------------------------------- Dilworth's Theorem
def dil_save():
    # three deliveries: one lorry each, then D follows A, and two are enough
    out = []
    for x0, rows in ((14, (("A",), ("D",), ("G",))), (124, (("A", "D"), ("G",)))):
        for k, r in enumerate(rows):
            y = 26 + k * 32
            for i, v in enumerate(r):
                x = x0 + 14 + i * 46
                if i: out.append(L(x - 34, y, x - 12, y, color=B, w=2))
                out += [C(x, y, 12, fill=LB if len(r) > 1 else "white", stroke=B if len(r) > 1 else "black"), lab(x, y + 5, v, B if len(r) > 1 else "black", size=14)]
    return pic(*out, arrow(62, 58, 100, 58), lab(28, 120, Plain("3 lorries"), Gy), lab(160, 120, Plain("2 lorries"), B), h=126)


# ---------------------------------------------------------------- Horn-SAT
def horn_wait():
    # rules with their conditions as lamps: a rule applies when all its lamps are on
    out = []
    for i, (lamps, head, on) in enumerate((((1,), "wet road", True), ((1, 1), "ice", True), ((1, 0), "walk", False))):
        y = 20 + i * 34
        for j, k in enumerate(lamps): out.append(C(22 + j * 26, y, 9, fill=B if k else "white", stroke=B if k else Gy, sw=1.6))
        out += [L(74, y, 104, y, color=B if on else Gy, w=1.6, arrow=True, dash=not on), R(112, y - 13, 84, 26, fill=LB if on else "white", stroke=B if on else Gy, sw=1.4, rx=5), lab(154, y + 5, head, B if on else Gy, size=14)]
    return pic(*out, h=108)


# ---------------------------------------------------------------- Karp's Minimum Mean Cycle
def mmc_twice():
    # three stops in a row of four places: one of them must come twice
    out = []
    for i, n in enumerate("BCBC"):
        x = 26 + i * 56; on = i in (1, 3)
        if i: out.append(L(x - 43, 40, x - 14, 40, color=O if i > 1 else "black", w=2.4 if i > 1 else 1.6, arrow=True))
        out += [C(x, 40, 13, fill="#ffe2d9" if on else "white", stroke=O if on else "black", sw=1.8), lab(x, 46, n, O if on else "black", size=16)]
    out += [P([(82, 62), (82, 76), (194, 76), (194, 62)], color=O, w=1.6), lab(138, 94, "round trip", O, size=14)]
    return pic(*out, h=102)


CUES = {
"min-mean-cycle": [
    ("intuition", mmc_twice(), "Three stretches, four stops, but only three different ones. So one comes up twice, and there is a round trip."),
],
"horn-sat": [
    ("intuition", horn_wait(), "Each rule has a lamp for every condition. When all its lamps are on, it applies. The last one still waits."),
],
"dilworth": [
    ("intuition", dil_save(), "If D can follow A, one lorry does both. Each such pair saves a lorry."),
],
"biconnected-components": [
    ("intuition", bcc_back(), "From $3$ there is a second way back to $1$. From $4$ there is none, so everything there depends on one road."),
],
"held-karp": [
    ("intuition", hk_same(), "Home, A, B, C in blue takes $15$ minutes, and home, B, A, C in grey takes $17$. From C on both are the same, so forget the grey one."),
],
"gale-shapley": [
    ("intuition", gs_better(), "Whoever is asked can only get somebody better. City begins with Bob and ends with Ann."),
],
"eulerian-tour": [
    ("intuition", euler_in_out(), "With four lines you come in and go out twice. With three you come in the second time and can't leave."),
],
"dinic": [
    ("intuition", dinic_back(), "First red, then blue. $B$ gets its water from $s$ now, so $A$ keeps what went across and sends it on itself."),
    ("the-narrowest-place", dinic_line(), "Two pipes lead out of $s$ and $B$, and both are full. So more than $19$ is impossible.", "Now draw a line round these two."),
],
"two-sat": [
    ("intuition", twosat_impl(), "The clause $a \\lor b$ is two arrows: $\\lnot a \\to b$ and $\\lnot b \\to a$."),
    ("choosing-values", twosat_order(), "Components $\\{\\lnot x, y\\}$ then $\\{x, \\lnot y\\}$ in topological order: the later one is made true, so $x$ is true and $y$ false.", "Otherwise, an assignment comes from"),
],
"partition-refinement": [
    ("classes-as-slices", pr_slices(), "Two classes $\\{a, b, c\\}$, $\\{d, e, f, g\\}$ refined by $S = \\{c, e, g\\}$: swaps move $S$ to the front of each slice, giving four classes.", "Keep all elements in one array"),
],
"shortest-cycle": [
    ("intuition", sc_bfs(), "BFS from $s$ in rings $0, 1, 2$: the first edge joining two explored vertices, $d$-$e$, closes a cycle of $2 + 2 + 1 = 5$."),
],
"zero-one-bfs": [
    ("intuition", zob_deque(), "The deque stays sorted: a $0$-edge reaches the same distance and goes to the front, a $1$-edge to the back."),
],
"closest-pair": [
    ("the-strip", cp_four(), "If all ships are at least $3.6$ apart, only four fit into this square, one in each small square.", "But look closer"),
    ("intuition", cp_strip(), "Both halves are done. Only the points near the line, in blue, can still form a closer pair."),
],
"convex-hull": [
    ("intuition", ch_right(), "At $C$ you would turn right. So $C$ lies above the straight way from $B$ to $E$, and the rubber band runs below it."),
    ("rotating-calipers", ch_calipers(), "Two rulers, one along a side and one through the point farthest from it. Turn them round once, and the red pair turns up.", "And even those you needn't compare"),
],
}

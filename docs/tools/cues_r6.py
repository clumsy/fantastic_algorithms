"""Detailed margin cues, part R6: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, random
from richlib import (pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import Plain, C, L, R, P, T, W, plot


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


def graph_(nodes, edges, h, r=12, extra=()):
    return pic(inner(net(nodes, edges, h, r=r)), *extra, h=h)


# ---------------------------------------------------------------- biconnected components
def bcc_intuition():
    n = {"a": (20, 24, "a"), "b": (20, 88, "b"), "c": (70, 56, "c", Rd), "d": (140, 56, "d", Rd), "e": (196, 24, "e"), "f": (196, 88, "f")}
    e = [("a", "b"), ("a", "c"), ("b", "c"), ("c", "d", None, Rd), ("d", "e"), ("d", "f"), ("e", "f")]
    return graph_(n, e, 112, extra=[lab(105, 48, "bridge", Rd), lab(70, 86, "cut", Rd), lab(140, 86, "cut", Rd)])


def bcc_low():
    pts = {"1": (110, 14), "2": (110, 48), "3": (70, 82), "4": (150, 82), "5": (150, 116)}
    lows = {"1": 1, "2": 1, "3": 1, "4": 4, "5": 5}
    out = []
    for a, b in (("1", "2"), ("2", "3"), ("2", "4"), ("4", "5")):
        out.append(edge(*pts[a], *pts[b], r=11, color="black"))
    out.append(f'<path d="M{pts["3"][0] - 10:.0f},{pts["3"][1] - 6:.0f} C40,50 60,16 {pts["1"][0] - 12:.0f},{pts["1"][1]:.0f}" fill="none" stroke="blue" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#cue-ar-blue)"/>')
    for k, (x, y) in pts.items():
        col = Rd if k in "45" else B if lows[k] == 1 and k != "1" else "black"
        out.append(node(x, y, k, r=11, stroke=col))
        out.append(lab(x + 16, y + 4, f"low {lows[k]}", col if col != "black" else Gy, anchor="start"))
    out.append(lab(28, 116, "2-4 bridge", Rd, anchor="start"))
    return pic(*out, h=132)


# ---------------------------------------------------------------- min mean cycle
def mmc_shift():
    w1 = [3, 1, 5]; mu = 3
    out = []
    for k, (ws, col, y, title) in enumerate(((w1, Gy, 10, "weights"), ([v - mu for v in w1], B, 60, "minus μ = 3"))):
        out.append(lab(8, y + 12, title, col, anchor="start"))
        out.append(boxes(120, y, [str(v) if v <= 0 or k == 0 else f"+{v}" for v in ws], w=28, h=22, size=12, hi={i: col for i in range(3)} if k else {}))
    out.append(lab(162, 100, "sum 0", B))
    return pic(*out, h=106)


# ---------------------------------------------------------------- Gale-Shapley
def gs_rounds():
    out = []
    P_ = [(30, 20 + k * 34) for k in range(3)]; A_ = [(190, 20 + k * 34) for k in range(3)]
    props = [(0, 0, Gy, "-"), (1, 0, B, ""), (2, 1, B, ""), (0, 2, B, "")]
    for i, j, col, fl in props:
        out.append(edge(*P_[i], *A_[j], r=11, color=col, dash="-" in fl, arrow=True))
    for k in range(3):
        out.append(node(*P_[k], "pqr"[k], r=11)); out.append(node(*A_[k], "xyz"[k], r=11, stroke=O))
    out.append(lab(110, 18, "✗", Rd))
    out.append(lab(30, 122, "propose", Gy)); out.append(lab(190, 122, "hold best", O))
    return pic(*out, h=126)


# ---------------------------------------------------------------- Dilworth
def dil_chains():
    pts = {"1": (30, 100), "2": (80, 100), "3": (130, 100), "4": (30, 60), "6": (80, 60), "12": (80, 20), "9": (130, 60)}
    order = [("1", "2"), ("1", "3"), ("2", "4"), ("2", "6"), ("3", "6"), ("3", "9"), ("4", "12"), ("6", "12"), ("1", "4")]
    chains = [("1", "4"), ("4", "12"), ("2", "6"), ("3", "9")]
    out = []
    for a, b in order:
        out.append(edge(*pts[a], *pts[b], r=11, color=B if (a, b) in chains else "#cccccc", w=2.2 if (a, b) in chains else 1))
    anti = {"4", "6", "9"}
    for k, (x, y) in pts.items():
        out.append(node(x, y, k, r=11, size=12, stroke=Rd if k in anti else "black"))
    out.append(lab(160, 64, "4, 6, 9", Rd, anchor="start")); out.append(lab(160, 100, "3 chains", B, anchor="start"))
    return pic(*out, h=116)


def dil_match():
    L_ = [(40, 16 + k * 26) for k in range(4)]; R_ = [(180, 16 + k * 26) for k in range(4)]
    names = ["1", "2", "3", "6"]
    rel = [(0, 1), (0, 2), (0, 3), (1, 3), (2, 3)]
    m = {(0, 1), (1, 3)}
    out = []
    for i, j in rel:
        out.append(edge(*L_[i], *R_[j], r=10, color=B if (i, j) in m else "#bbbbbb", w=2.2 if (i, j) in m else 1))
    for k in range(4):
        out.append(node(*L_[k], names[k], r=10, size=12)); out.append(node(*R_[k], names[k], r=10, size=12))
    out.append(lab(110, 120, "2 chains", B))
    return pic(*out, h=124)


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


# ---------------------------------------------------------------- Horn-SAT
def horn_fire():
    rules = [("→ a", 0, B), ("a → b", 0, B), ("a ∧ b → c", 0, B), ("c ∧ d → e", 1, Gy)]
    out = []
    for k, (t, cnt, col) in enumerate(rules):
        y = 8 + k * 24
        out.append(R(14, y, 120, 20, fill=FILL.get(col, "white") if col == B else "white", stroke=col, sw=1.2))
        out.append(T(74, y + 15, t, size=12, color=col if col == B else None))
        out.append(lab(150, y + 15, f"left {cnt}", col, anchor="start"))
    return pic(*out, h=8 + 4 * 24 + 4)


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


# ---------------------------------------------------------------- Held-Karp
def hk_table():
    out = [lab(14, 14, "dp[{a,b,d}][d]", anchor="start")]
    out.append(boxes(20, 24, ["a", "b", "c", "d"], w=30, hi={0: B, 1: B, 3: Rd}, fills={2: "white"}))
    for k, (via, cost, col) in enumerate((("…a→b→d", "7", Gy), ("…b→a→d", "5", B))):
        out.append(lab(20, 72 + k * 20, via, col, anchor="start")); out.append(lab(150, 72 + k * 20, cost, col, anchor="end"))
    out.append(lab(190, 92, "keep", B, anchor="middle"))
    return pic(*out, h=100)


def hk_ham():
    p = [(110 + 40 * math.cos(2 * math.pi * k / 5 - math.pi / 2), 56 + 40 * math.sin(2 * math.pi * k / 5 - math.pi / 2)) for k in range(5)]
    out = []
    for i in range(5):
        out.append(edge(*p[i], *p[(i + 1) % 5], r=10, color=Rd, label="1"))
    out.append(edge(*p[0], *p[2], r=10, color="#bbbbbb", label="1"))
    for i, (x, y) in enumerate(p):
        out.append(node(x, y, "abcde"[i], r=10))
    out.append(lab(206, 112, "length 5 = n", Rd, anchor="end"))
    return pic(*out, h=116)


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


def cp_cells():
    d = 40; x0, y0 = 70, 10
    out = []
    for i in range(2):
        for j in range(4):
            out.append(R(x0 + j * d / 2, y0 + i * d / 2, d / 2, d / 2, fill="white", stroke="#bbbbbb", sw=0.8))
    out.append(L(x0 + d, y0 - 4, x0 + d, y0 + d + 4, color=Gy, w=1.4, dash=True))
    out.append(C(x0 + d - 8, y0 + d, 4, fill=Rd, stroke=Rd))
    for x, y in ((x0 + 6, y0 + 8), (x0 + 30, y0 + 12), (x0 + 52, y0 + 6), (x0 + 72, y0 + 26)):
        out.append(C(x, y, 3, fill=B, stroke=B))
    out.append(lab(x0 + d, y0 + d + 22, "2d × d: 8 cells", Gy))
    out.append(lab(x0 - 6, y0 + d / 2 + 4, "d", anchor="end"))
    return pic(*out, h=y0 + d + 28)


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


CUES = {
"eulerian-tour": [
    ("intuition", euler_in_out(), "With four lines you come in and go out twice. With three you come in the second time and can't leave."),
],
"dinic": [
    ("intuition", dinic_back(), "First red, then blue. $B$ gets its water from $s$ now, so $A$ keeps what went across and sends it on itself."),
    ("the-narrowest-place", dinic_line(), "Two pipes lead out of $s$ and $B$, and both are full. So more than $19$ is impossible.", "Now draw a line round these two."),
],
"biconnected-components": [
    ("intuition", bcc_intuition(), "Two triangles joined by the edge $c$-$d$: it is a bridge, and $c$ and $d$ are cut vertices."),
    ("low-links", bcc_low(), "The back edge from $3$ lifts the low of $3$ and $2$ to $1$; nothing below $4$ climbs above $4$, so $2$-$4$ is a bridge, and so is $4$-$5$.", "Run a depth-first search"),
],
"min-mean-cycle": [
    ("walks-of-exactly-k-edges", "move:img/graph.svg", "$D_k(v)$: the lightest walk of exactly $k$ edges ending at $v$."),
    ("why-it-works", mmc_shift(), "A cycle with weights $3, 1, 5$ has mean $3$; minus $3$ from every edge, its weights sum to $0$.", "Subtracting the same constant"),
],
"gale-shapley": [
    ("intuition", gs_rounds(), "$p$ and $q$ both propose to $x$, who holds $q$ and rejects $p$; $p$ moves on to $z$. Acceptors only trade up."),
],
"dilworth": [
    ("intuition", dil_chains(), "Divisibility on $1, 2, 3, 4, 6, 9, 12$: the three chains (blue) match the antichain $4, 6, 9$ (red)."),
    ("matching", dil_match(), "On $1, 2, 3, 6$: matching $1 \\to 2$ and $2 \\to 6$ stitches the chain $1, 2, 6$; $4$ elements minus $2$ matches leave $2$ chains.", "Make a bipartite graph with a left"),
],
"two-sat": [
    ("intuition", twosat_impl(), "The clause $a \\lor b$ is two arrows: $\\lnot a \\to b$ and $\\lnot b \\to a$."),
    ("choosing-values", twosat_order(), "Components $\\{\\lnot x, y\\}$ then $\\{x, \\lnot y\\}$ in topological order: the later one is made true, so $x$ is true and $y$ false.", "Otherwise, an assignment comes from"),
],
"horn-sat": [
    ("intuition", horn_fire(), "Start with the fact $a$: rules whose premises are all true fire in turn, $a \\to b$, then $a \\land b \\to c$; the last still waits on $d$."),
],
"partition-refinement": [
    ("classes-as-slices", pr_slices(), "Two classes $\\{a, b, c\\}$, $\\{d, e, f, g\\}$ refined by $S = \\{c, e, g\\}$: swaps move $S$ to the front of each slice, giving four classes.", "Keep all elements in one array"),
],
"held-karp": [
    ("intuition", hk_table(), "Both orders end at $d$ having visited $\\{a, b, d\\}$; only the cheaper, $5$, is kept."),
    ("hamiltonian-cycles", hk_ham(), "With length $1$ per edge, a cycle of length $n = 5$ through all vertices exists exactly when the table finds one.", "With distances $1$ for edges"),
],
"shortest-cycle": [
    ("intuition", sc_bfs(), "BFS from $s$ in rings $0, 1, 2$: the first edge joining two explored vertices, $d$-$e$, closes a cycle of $2 + 2 + 1 = 5$."),
],
"zero-one-bfs": [
    ("intuition", zob_deque(), "The deque stays sorted: a $0$-edge reaches the same distance and goes to the front, a $1$-edge to the back."),
],
"closest-pair": [
    ("intuition", cp_strip(), "After solving each half, only the points within $d$ of the middle line (blue) can form a closer pair."),
    ("the-strip", cp_cells(), "A point needs only the $2d \\times d$ box above it, whose eight $d/2$ cells hold at most one point each.", "The strip can still hold every point"),
],
"convex-hull": [
    ("intuition", ch_right(), "At $C$ you would turn right. So $C$ lies above the straight way from $B$ to $E$, and the rubber band runs below it."),
    ("rotating-calipers", ch_calipers(), "Two rulers, one along a side and one through the point farthest from it. Turn them round once, and the red pair turns up.", "And even those you needn't compare"),
],
}

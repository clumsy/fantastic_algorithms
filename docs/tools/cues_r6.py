"""Detailed margin cues, part R6: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, random
from richlib import (pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot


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


# ---------------------------------------------------------------- Eulerian tour
def euler_splice():
    p = {"a": (24, 60), "b": (80, 20), "c": (80, 100), "d": (150, 60), "e": (206, 20), "f": (206, 100)}
    out = []
    for a, b, col in (("a", "b", B), ("b", "d", B), ("d", "c", B), ("c", "a", B), ("d", "e", Rd), ("e", "f", Rd), ("f", "d", Rd)):
        out.append(edge(*p[a], *p[b], r=11, color=col, arrow=True))
    for k, (x, y) in p.items():
        out.append(node(x, y, k, r=11, stroke=O if k == "d" else "black"))
    out.append(lab(150, 92, "splice", O)); out.append(lab(46, 116, "loop 1", B)); out.append(lab(178, 122, "loop 2", Rd))
    return pic(*out, h=126)


def euler_degree():
    p = {"a": (30, 30), "b": (110, 20), "c": (190, 30), "d": (70, 90), "e": (150, 90)}
    e = [("a", "b"), ("b", "d"), ("d", "a"), ("b", "c"), ("c", "e"), ("e", "b")]
    deg = {k: sum(k in x for x in e) for k in p}
    out = [edge(*p[a], *p[b], r=11, color="#999999") for a, b in e]
    for k, (x, y) in p.items():
        out.append(node(x, y, str(deg[k]), r=11, stroke=B if deg[k] % 2 == 0 else Rd))
    out.append(lab(110, 118, "all even", B))
    return pic(*out, h=122)


# ---------------------------------------------------------------- min mean cycle
def mmc_shift():
    w1 = [3, 1, 5]; mu = 3
    out = []
    for k, (ws, col, y, title) in enumerate(((w1, Gy, 10, "weights"), ([v - mu for v in w1], B, 60, "minus μ = 3"))):
        out.append(lab(8, y + 12, title, col, anchor="start"))
        out.append(boxes(120, y, [str(v) if v <= 0 or k == 0 else f"+{v}" for v in ws], w=28, h=22, size=12, hi={i: col for i in range(3)} if k else {}))
    out.append(lab(162, 100, "sum 0", B))
    return pic(*out, h=106)


# ---------------------------------------------------------------- Dinic
def dinic_levels():
    lv = {"s": (16, 60, "s", None, "0"), "1": (70, 24, "1", None, "1"), "2": (70, 96, "2", None, "1"), "3": (130, 24, "3", None, "2"),
          "4": (130, 96, "4", None, "2"), "t": (196, 60, "t", None, "3")}
    e = [("s", "1", None, B, "d"), ("s", "2", None, B, "d"), ("1", "3", None, B, "d"), ("2", "4", None, B, "d"), ("3", "t", None, B, "d"),
         ("4", "3", None, "#999999", "d-"), ("1", "4", None, B, "d")]
    g = net(lv, e, 0)
    out = [inner(g)]
    return pic(*out, h=112)


def dinic_phase():
    out = [lab(110, 14, "phase 2", B)]
    path = ["s", "2", "4", "3", "t"]
    w = 34; x0 = rowx(5, w)
    for i, v in enumerate(path):
        out.append(node(x0 + i * w + w / 2, 44, v, r=12, stroke=B))
        if i:
            out.append(edge(x0 + (i - 1) * w + w / 2, 44, x0 + i * w + w / 2, 44, r=12, color=B, arrow=True))
    out.append(lab(110, 80, "length 4, +5", B))
    return pic(*out, h=86)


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


CUES = {
"biconnected-components": [
    ("intuition", bcc_intuition(), "Two triangles joined by the edge $c$-$d$: it is a bridge, and $c$ and $d$ are cut vertices."),
    ("low-links", bcc_low(), "The back edge from $3$ lifts the low of $3$ and $2$ to $1$; nothing below $4$ climbs above $4$, so $2$-$4$ is a bridge, and so is $4$-$5$.", "Run a depth-first search"),
],
"eulerian-tour": [
    ("intuition", euler_splice(), "The first loop $a, b, d, c$ misses three edges; backing up to $d$, which has spare edges, splices in $d, e, f$."),
    ("the-degree-condition", euler_degree(), "Each degree here is even, so a closed tour exists: every visit enters and leaves.", "A closed tour enters and leaves"),
],
"min-mean-cycle": [
    ("walks-of-exactly-k-edges", "move:img/graph.svg", "$D_k(v)$: the lightest walk of exactly $k$ edges ending at $v$."),
    ("why-it-works", mmc_shift(), "A cycle with weights $3, 1, 5$ has mean $3$; minus $3$ from every edge, its weights sum to $0$.", "Subtracting the same constant"),
],
"dinic": [
    ("intuition", dinic_levels(), "BFS levels $0..3$: the blocking flow uses only edges that step one level on (blue); $4 \\to 3$ stays in its level and waits."),
    ("phases", dinic_phase(), "In the second phase the shortest path is $s, 2, 4, 3, t$, of length $4$; it carries $5$ more units.", "After a blocking flow"),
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
    ("rotating-calipers", ch_calipers(), "A line along one hull edge and a parallel one through the farthest vertex (blue): the pairs found this way include the diameter (red)."),
],
}

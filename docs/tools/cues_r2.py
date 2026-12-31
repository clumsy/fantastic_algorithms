"""Detailed margin cues, part R2: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math
from richlib import (pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot, Tex


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- cuckoo hashing
def cuckoo_buckets():
    w, h = 22, 20; out = []
    for t, (x0, fill) in enumerate(((20, ["a", "b", None, None]), (124, ["c", "d", "e", "f"]))):
        out.append(lab(x0 + 2 * w, 14, f"h{'₁₂'[t]}(x)"))
        out.append(boxes(x0, 20, [s or "" for s in fill], w=w, h=h, hi={i: B for i, s in enumerate(fill) if s}, size=12))
    out.append(boxes(20 + 2 * w, 20, ["x"], w=w, h=h, hi={0: Rd}, size=12))
    out.append(lab(110, 64, "free: no kick", Rd))
    out.append(lab(20, 88, "b = 1: 50%", Gy, anchor="start")); out.append(lab(200, 88, "b = 4: 95%", B, anchor="end"))
    return pic(*out, h=94)


# ---------------------------------------------------------------- Karger
def karger_contract():
    a = {"a": (24, 26, "a"), "b": (24, 86, "b"), "c": (80, 56, "c", Rd), "d": (140, 56, "d", Rd), "e": (196, 26, "e"), "f": (196, 86, "f")}
    e = [("a", "b"), ("a", "c"), ("b", "c"), ("c", "d", None, Rd), ("d", "e"), ("d", "f"), ("e", "f")]
    g = net(a, e, 0, r=11)
    out = [inner(g), lab(110, 42, "merge", Rd), lab(110, 112, Tex("cut c-d: $k = 1$"), B)]
    return pic(*out, h=118)


def karger_bound():
    return vbars([2, 2, 3, 3, 2, 2], hi={2: Rd, 3: Rd}, labels=["a", "b", "c", "d", "e", "f"], h=96, top=3, line=1, linecol=B)


# ---------------------------------------------------------------- cycle detection
def rho(cx=166, cy=56, r=34, tail=4, loop=6, tort=None, hare=None):
    pts = []
    for i in range(tail):
        pts.append((16 + i * 28, cy))
    for k in range(loop):
        t = math.pi - 2 * math.pi * k / loop
        pts.append((cx + r * math.cos(t), cy - r * math.sin(t)))
    out = []
    n = tail + loop
    for i in range(n - 1):
        out.append(edge(*pts[i], *pts[i + 1], r=10, arrow=True, color="#999999", w=1.2))
    out.append(edge(*pts[n - 1], *pts[tail], r=10, arrow=True, color="#999999", w=1.2))
    for i, (x, y) in enumerate(pts):
        col = Rd if i == tort else B if i == hare else G if i == tail else "black"
        out.append(node(x, y, str(i), stroke=col, r=10, size=12))
    return out, pts


def cyc_pollard():
    # f(x) = x^2 + 1 mod 8051 = 83 * 97; modulo 97 the walk 2, 5, 26, 677, ... cycles
    xs = [2, 5, 26, 677, 7474, 2839, 871]
    w = 30; x0 = 8
    out = [lab(x0, 14, "x mod 97", anchor="start")]
    out.append(boxes(x0, 20, [str(x % 97) for x in xs], w=w, h=22, size=12, hi={1: Rd, 4: Rd}, fills={2: LB, 3: LB, 5: LB, 6: LB}))
    out.append(arc(x0 + 4.5 * w, x0 + 1.5 * w, 42, h=18, color=Rd, up=False, arrow=True))
    out.append(lab(x0 + 3 * w, 80, "period 3", Rd)); out.append(lab(212, 80, "gcd = 97", B, anchor="end"))
    return pic(*out, h=88)


# ---------------------------------------------------------------- treap
def treap_intuition():
    # keys a..g with priorities; a max-heap on priority
    nodes = {"d": (110, 18, "d", None, "9"), "b": (56, 56, "b", None, "7"), "f": (164, 56, "f", None, "8"),
             "a": (28, 94, "a", None, "2"), "c": (84, 94, "c", None, "5"), "e": (136, 94, "e", None, "3"), "g": (192, 94, "g", None, "1")}
    out = []
    for p, c in (("d", "b"), ("d", "f"), ("b", "a"), ("b", "c"), ("f", "e"), ("f", "g")):
        out.append(edge(*nodes[p][:2], *nodes[c][:2], r=12, color="#999999"))
    for k, (x, y, t, _, pr) in nodes.items():
        out.append(node(x, y, t, r=12)); out.append(lab(x + 15, y - 6, pr, B, anchor="start"))
    out.append(L(20, 118, 200, 118, color=Gy, w=1, arrow=True)); out.append(lab(20, 132, "key a → g", anchor="start"))
    out.append(lab(200, 132, "blue: priority", B, anchor="end"))
    return pic(*out, h=136)


def treap_implicit():
    vals = ["h", "e", "l", "l", "o"]
    w = 28; x0 = rowx(5, w)
    out = [boxes(x0, 8, vals, w=w, sub=["0", "1", "2", "3", "4"]), lab(110, 70, "split at 2", Rd)]
    out.append(L(x0 + 2 * w, 2, x0 + 2 * w, 36, color=Rd, w=2))
    out.append(boxes(x0 - 14, 80, vals[:2], w=w, hi={0: B, 1: B}))
    out.append(boxes(x0 + 2 * w + 14, 80, vals[2:], w=w, hi={0: G, 1: G, 2: G}))
    return pic(*out, h=108)


# ---------------------------------------------------------------- xor filter
def xor_threshold():
    pts = [(x / 100, 1 / (1 + math.exp(-(x / 100 - 1.222) * 120))) for x in range(110, 136)]
    out = plot([pts], 1.10, 1.35, y0=0, y1=1, h=96, colors=(B,), vlines=[1.222, 1.23], labels=[(1.16, 0.8, "fails", Rd), (1.30, 0.3, "peels", B)])
    o = inner(out)
    X = lambda v: 12 + (v - 1.10) / 0.25 * 196
    return pic(o, lab(X(1.222) - 2, 110, "1.222", Gy, anchor="end"), lab(X(1.23) + 2, 110, "1.23", Rd, anchor="start"), h=114)


# ---------------------------------------------------------------- Hungarian
def hung_reduce():
    m = [[4, 2, 3], [2, 0, 5], [3, 2, 1]]
    r1 = [[v - min(r) for v in r] for r in m]
    cm = [min(r1[i][j] for i in range(3)) for j in range(3)]
    red = [[r1[i][j] - cm[j] for j in range(3)] for i in range(3)]
    pick = {(0, 0), (1, 1), (2, 2)}
    assert all(red[i][j] == 0 for i, j in pick)
    w, h = 30, 24; x0 = 18; x1 = 122
    out = [lab(x0 + 1.5 * w, 12, "costs"), lab(x1 + 1.5 * w, 12, "reduced", B)]
    for i in range(3):
        out.append(boxes(x0, 18 + i * h, [str(v) for v in m[i]], w=w, h=h, size=12, hi={j: Rd for j in range(3) if (i, j) in pick}, fills={j: "white" for j in range(3)}))
        out.append(boxes(x1, 18 + i * h, [str(v) for v in red[i]], w=w, h=h, size=12, hi={j: Rd for j in range(3) if (i, j) in pick}))
    out.append(arrow(x0 + 3 * w + 4, 54, x1 - 4, 54, Gy))
    out.append(lab(x0 + 1.5 * w, 108, "4 + 0 + 1 = 5", Rd))
    return pic(*out, h=114)


def hung_delta():
    red = [["0", "3", "1"], ["0", "2", "4"], ["4", "0", "1"]]
    w, h, x0 = 32, 24, 62
    out = []
    reached_r, reached_c = {0, 1}, {0}
    for i, r in enumerate(red):
        fills = {0: LB} if i in reached_r else {}
        out.append(boxes(x0, 10 + i * h, r, w=w, h=h, size=12, hi={2: Rd} if i == 0 else {}, fills=fills))
        out.append(lab(x0 - 6, 10 + i * h + 16, "+δ" if i in reached_r else "", B, anchor="end"))
    out.append(lab(x0 + 0.5 * w, 10 + 3 * h + 16, "−δ", B))
    out.append(lab(x0 + 3 * w + 6, 26, "δ = 1", Rd, anchor="start"))
    return pic(*out, h=10 + 3 * h + 22)


# ---------------------------------------------------------------- suffix array
def sa_table():
    s = "banana"; sa = sorted(range(6), key=lambda i: s[i:])
    out = []
    for r, i in enumerate(sa):
        y = 8 + r * 19; hit = s[i:].startswith("ana")
        out.append(lab(30, y + 13, str(i), Rd if hit else Gy, anchor="end"))
        for k, ch in enumerate(s[i:]):
            col = Rd if hit and k < 3 else None
            out.append(R(38 + k * 18, y, 18, 18, fill=LR if col else "white", stroke=Rd if col else "#cccccc", sw=1.2 if col else 0.6))
            out.append(T(38 + k * 18 + 9, y + 13, ch, size=12, color=col, mono=True))
    out.append(lab(30, 4 + 6 * 19 + 18, "SA", Gy, anchor="end"))
    out.append(lab(190, 8 + 2.5 * 19, "ana", Rd))
    return pic(*out, h=8 + 6 * 19 + 18)


def sa_doubling():
    s = "banana"
    r1 = {c: k for k, c in enumerate(sorted(set(s)))}
    rk = [r1[c] for c in s]
    pairs = [(rk[i], rk[i + 1] if i + 1 < 6 else -1) for i in range(6)]
    w = 30; x0 = 34
    out = [lab(x0 - 6, 23, "s", anchor="end"), boxes(x0, 8, list(s), w=w),
           lab(x0 - 6, 53, "r₁", anchor="end"), boxes(x0, 38, [str(v) for v in rk], w=w, size=12),
           lab(x0 - 6, 83, "pair", anchor="end"), boxes(x0, 68, [f"{a},{b if b >= 0 else '-'}" for a, b in pairs], w=w, size=12, hi={1: B, 3: B}, mono=False)]
    out.append(lab(110, 112, "(0,2) tie", B))
    return pic(*out, h=118)


# ---------------------------------------------------------------- perfect hashing
def ph_levels():
    # the post's figure: 8 keys; level sizes 12, 8, 6, 6; a settled key shows its index
    levels = [(12, {6: "0", 9: "1", 11: "2"}), (8, {5: "3"}), (6, {}), (6, {0: "4", 1: "5", 3: "6", 4: "7"})]
    w = 15; x0 = 30; out = []
    for k, (n, got) in enumerate(levels):
        y = 6 + k * 26
        out.append(lab(x0 - 5, y + 15, f"L{k}", anchor="end"))
        out.append(boxes(x0, y, [got.get(i, "·") for i in range(n)], w=w, h=20, size=12, hi={i: B for i in got}, mono=False))
    out.append(lab(x0 + 8 * w + 8, 26 + 21, "eel", B, anchor="start"))
    out.append(lab(x0 + 6 * w + 8, 2 * 26 + 21, "all collide", Rd, anchor="start"))
    out.append(lab(x0 + 6 * w + 8, 3 * 26 + 21, "bee…hen", B, anchor="start"))
    return pic(*out, h=6 + 4 * 26)


# ---------------------------------------------------------------- van Emde Boas
def veb_split():
    out = [lab(110, 14, "x = 5 = 01|01")]
    w = 46; x0 = 18
    clusters = [["2", "3"], ["5"], [], ["14"]]
    for c, items in enumerate(clusters):
        col = Rd if c == 1 else B if c == 3 else None
        out.append(R(x0 + c * w, 24, w - 6, 30, fill=FILL.get(col, "white") if col else "white", stroke=col or "#999999", sw=1.6 if col else 0.8))
        out.append(T(x0 + c * w + (w - 6) / 2, 44, " ".join(items) or "–", size=12, color=col))
        out.append(lab(x0 + c * w + (w - 6) / 2, 68, f"c{c}"))
    out.append(lab(30, 96, "summary", anchor="start"))
    out.append(boxes(100, 84, ["1", "1", "0", "1"], w=24, h=20, size=12, hi={3: B, 1: Rd}))
    return pic(*out, h=108)


# ---------------------------------------------------------------- Fenwick tree
def fen_chunks():
    w = 18; x0 = 18; out = []
    out.append(boxes(x0, 8, [str(i) for i in range(1, 12)], w=w, h=20, size=12, stroke="#cccccc", mono=False))
    for (a, b), col, nm in (((1, 8), B, "T[8]"), ((9, 10), G, "T[10]"), ((11, 11), Rd, "11")):
        y = 34
        out.append(R(x0 + (a - 1) * w + 1, y, (b - a + 1) * w - 2, 18, fill=FILL[col], stroke=col, sw=1.4))
        out.append(T(x0 + ((a - 1 + b) / 2) * w, y + 13, nm, size=12, color=col))
    out.append(lab(110, 74, "1011₂ = 8+2+1"))
    return pic(*out, h=80)


def fen_tradeoff():
    a = [3, 1, 4, 1, 5, 9]; pre = [3, 4, 8, 9, 14, 23]
    w = 24; x0 = 62
    out = [lab(x0 - 6, 23, "a", anchor="end"), boxes(x0, 8, [str(v) for v in a], w=w, hi={0: Rd, 1: Rd, 2: Rd, 3: Rd}),
           lab(x0 - 6, 67, "prefix", anchor="end"), boxes(x0, 52, [str(v) for v in pre], w=w, hi={i: B for i in range(2, 6)})]
    out.append(lab(x0, 46, "sum(4): 4 reads", Rd, anchor="start"))
    out.append(lab(x0, 92, "a₃+=1: 4 writes", B, anchor="start"))
    return pic(*out, h=98)


# ---------------------------------------------------------------- Floyd's and Brent's Cycle Detection
def cyc_behind():
    # the circle 19 16 21 8 5 10 at step 3: the tortoise in 19, the hare in 8, three rooms behind
    rooms = ["19", "16", "21", "8", "5", "10"]; cx, cy, q = 110, 66, 46
    at = [(cx + q * 1.35 * math.sin(math.pi / 3 * k), cy - q * math.cos(math.pi / 3 * k)) for k in range(6)]; out = []
    for k in range(6): out.append(edge(*at[k], *at[(k + 1) % 6], r=13, color=Rd if k >= 3 else "#999999", arrow=True))
    for k, (x, y) in enumerate(at): out.append(node(x, y, rooms[k], r=12, stroke=B if k == 0 else Rd if k == 3 else "black"))
    return pic(*out, lab(130, 20, "tortoise", B, anchor="start"), lab(130, 124, "hare", Rd, anchor="start"), lab(110, 70, "3 behind", Rd), h=132)


CUES = {
"cuckoo-hashing": [
    ("the-cuckoo-graph", "move:img/graph.svg", "Cells are vertices, keys are edges: inserts fail only on two cycles."),
    ("buckets-and-filters", cuckoo_buckets(), "With buckets of $b = 4$, key $x$ finds a free slot in $h_1(x)$'s bucket; tables reach about $95\\%$ load.", "The $50\\%$ limit is the main weakness"),
],
"karger-min-cut": [
    ("intuition", karger_contract(), "Two triangles joined by one edge: of $7$ edges only $c$-$d$ is in the cut, so a random merge spares it with chance $6/7$."),
    ("why-it-often-works", karger_bound(), "Degrees in the graph above: each is at least $k = 1$ (dashed), as one vertex alone is a cut; so $m \\ge nk/2$ and a random edge is in the cut with chance $\\le 2/n$.", "Fix one minimum cut"),
],
"cycle-detection": [
    ("intuition", cyc_behind(), "Step $3$ in the building with nine rooms. The hare is three rooms behind the tortoise, then two, then one."),
    ("pollard-rho", cyc_pollard(), "The same walk, seen modulo $97$. It goes $5, 26, 95$ over and over.", "We can't see it"),
],
"treap": [
    ("intuition", treap_intuition(), "Keys $a..g$ in order left to right, priorities (blue) decreasing downwards: only one tree does both."),
    ("implicit-treaps", treap_implicit(), "Positions instead of keys: splitting $hello$ at $2$ gives $he$ and $llo$ in $O(\\log n)$.", "The keys don't have to be stored"),
],
"xor-filter": [
    ("why-1-23", xor_threshold(), "Chance that peeling succeeds against $m/n$: it jumps at $1.222$, and the filter uses $1.23$."),
],
"hungarian": [
    ("intuition", hung_reduce(), "Subtract each row's minimum, then each column's: the red zeros pick one cell per row and column, the cheapest assignment, $4 + 0 + 1 = 5$."),
    ("the-algorithm", hung_delta(), "Rows $0$ and $1$ are reached, only column $0$ is: the smallest cost from reached rows to the rest is $\\delta = 1$.", "If no such path exists"),
],
"suffix-array": [
    ("intuition", sa_table(), "The sorted suffixes of $banana$: the two starting with $ana$ sit together, at $SA$ entries $3$ and $1$."),
    ("building-sa", sa_doubling(), "Ranks by $1$ character, then pairs $(r_i, r_{i+1})$ rank by $2$; each round doubles the length.", "Comparing suffixes directly costs"),
],
"perfect-hashing": [
    ("intuition", ph_levels(), "Each level keeps the keys that landed alone; a key's index is the count of set bits before it: $fox, gnu, ant = 0, 1, 2$, $eel = 3$."),
],
"van-emde-boas": [
    ("intuition", veb_split(), "$x = 5$ is cluster $1$, offset $1$; nothing follows in cluster $1$, so the summary points to cluster $3$ and its minimum $14$."),
],
"fenwick-tree": [
    ("intuition", fen_chunks(), "The prefix of $11 = 1011_2$ is three stored chunks of $8$, $2$ and $1$."),
    ("the-trade-off", fen_tradeoff(), "Plain values: a sum reads every entry; prefix sums: an update rewrites every later entry.", "There are two obvious ways"),
],
}

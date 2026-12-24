"""Detailed margin cues, part R5: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, random
from math import gcd
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot, Tex


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- Gomory-Hu (Gusfield)
def gh_star():
    pos0 = {"0": (110, 20)}
    kids = ["1", "2", "3", "4", "5"]
    out = []
    for k, c in enumerate(kids):
        x, y = 22 + k * 44, 84
        out.append(edge(110, 20, x, y, r=11, color=Rd if c == "1" else "#999999", label="5" if c == "1" else None))
        out.append(node(x, y, c, r=11, stroke=Rd if c == "1" else "black"))
    out.append(node(110, 20, "0", r=11, stroke=B))
    out.append(lab(212, 20, "parent 0", B, anchor="end"))
    return pic(*out, h=102)


# ---------------------------------------------------------------- Booth
def booth_rot():
    s = "baacaa"; ss = s + s
    w = 16; x0 = rowx(12, w)
    out = [boxes(x0, 8, list(ss), w=w, h=20, size=12, sub=[str(i) if i < 6 else None for i in range(12)])]
    out.append(boxes(x0 + 1 * w, 46, list(ss[1:7]), w=w, h=20, size=12, hi={2: Rd}, fills={0: LB, 1: LB}))
    out.append(boxes(x0 + 4 * w, 72, list(ss[4:10]), w=w, h=20, size=12, hi={2: B}, fills={0: LB, 1: LB}))
    out.append(lab(x0 + 1 * w - 4, 61, "1", Rd, anchor="end")); out.append(lab(x0 + 4 * w - 4, 87, "4", B, anchor="end"))
    out.append(lab(212, 108, "b < c: 4 wins", B, anchor="end"))
    return pic(*out, h=112)


# ---------------------------------------------------------------- eertree
def eer_tree():
    nodes = {"-1": (60, 16, "−1"), "0": (160, 16, "0"), "e": (30, 56, "e"), "r": (70, 56, "r"), "t": (110, 56, "t"),
             "ee": (160, 56, "ee"), "rtr": (110, 92, "rtr"), "ertre": (96, 128, "ertre"), "eertree": (176, 128, "eertree")}
    out = []
    for a, b, c in (("-1", "e", "e"), ("-1", "r", "r"), ("-1", "t", "t"), ("0", "ee", "e"), ("t", "rtr", "r"), ("rtr", "ertre", "e")):
        out.append(edge(*nodes[a][:2], *nodes[b][:2], r=11, color="#999999", label=c, lcol=Gy))
    out.append(edge(*nodes["ertre"][:2], *nodes["eertree"][:2], r=11, r2=26, color=B, label="e", lcol=B))
    out.append(edge(*nodes["eertree"][:2], *nodes["ee"][:2], r=11, color=Rd, dash=True, arrow=True))
    for k, (x, y, t) in nodes.items():
        if len(t) <= 2:
            out.append(node(x, y, t, r=11, size=12, stroke=B if k == "eertree" else "black"))
        else:
            wd = len(t) * 7.4 + 8
            col = B if k == "eertree" else "black"
            out.append(R(x - wd / 2, y - 11, wd, 22, fill=LB if k == "eertree" else "white", stroke=col, sw=1.2, rx=11))
            out.append(T(x, y + 4.5, t, size=12, mono=True, color=col if col != "black" else None))
    out.append(lab(196, 92, "link", Rd))
    return pic(*out, h=144)


def eer_counts():
    w = 46; x0 = 40
    names = ["ee", "e", "r", "t", "rtr"]
    own = [1, 2, 1, 1, 1]
    out = [lab(x0 - 6, 23, "own", anchor="end")]
    out.append(boxes(x0, 8, [f"{n}:{c}" for n, c in zip(names[:4], own[:4])], w=w, h=22, size=12, mono=False))
    out.append(lab(x0 - 6, 75, "total", B, anchor="end"))
    out.append(boxes(x0, 60, ["ee:1", "e:3", "r:1", "t:1"], w=w, h=22, size=12, mono=False, hi={1: B}))
    out.append(arc(x0 + 0.5 * w, x0 + 1.5 * w, 32, h=-18, color=Rd, arrow=True, up=True))
    out.append(lab(x0 + w, 50, "+1", Rd))
    return pic(*out, h=90)


# ---------------------------------------------------------------- Freivalds
def frei_vec():
    w = 22
    out = [lab(16, 12, Tex("$AB$"), anchor="start"), lab(110, 12, "C", anchor="middle")]
    AB = [["2", "1"], ["4", "3"]]; Cm = [["2", "1"], ["4", "5"]]
    for i in range(2):
        out.append(boxes(10, 18 + i * w, AB[i], w=w, h=w, size=12))
        out.append(boxes(88, 18 + i * w, Cm[i], w=w, h=w, size=12, hi={1: Rd} if i == 1 else {}))
    out.append(lab(178, 12, "x", B))
    out.append(boxes(167, 18, ["0"], w=w, h=w, size=12, hi={0: B})); out.append(boxes(167, 18 + w, ["1"], w=w, h=w, size=12, hi={0: B}))
    out.append(lab(10, 90, Tex("$ABx = (1, 3)$"), anchor="start")); out.append(lab(212, 90, Tex("$Cx = (1, 5)$"), Rd, anchor="end"))
    return pic(*out, h=98)


def frei_half():
    out = []
    xs = [("0", "0"), ("1", "0"), ("0", "1"), ("1", "1")]
    for k, (a, b) in enumerate(xs):
        x0 = 14 + k * 52
        caught = b == "1"
        out.append(boxes(x0, 10, [a, b], w=20, h=20, size=12, hi={1: Rd if caught else Gy}))
        out.append(lab(x0 + 20, 48, "caught" if caught else "missed", Rd if caught else Gy))
    out.append(lab(110, 74, "2 of 4 caught", Rd))
    return pic(*out, h=80)


# ---------------------------------------------------------------- Pollard rho (n = 8383 = 83 * 101)
def pr_walk(n=8383, p=83, k=11):
    x = 2; xs = []
    for _ in range(k):
        xs.append(x); x = (x * x + 1) % n
    return xs


def pr_rho():
    xs = pr_walk(); m = [v % 83 for v in xs]
    tail, per = 4, 5
    pts = [(14 + i * 27, 58) for i in range(tail)]
    cx, cy, r = 166, 58, 42
    for k in range(per):
        t = math.pi - 2 * math.pi * k / per
        pts.append((cx + r * math.cos(t), cy - r * math.sin(t)))
    out = []
    for i in range(tail + per - 1):
        out.append(edge(*pts[i], *pts[i + 1], r=11, arrow=True, color="#999999", w=1.2))
    out.append(edge(*pts[-1], *pts[tail], r=11, arrow=True, color=Rd, w=1.4))
    for i, (x, y) in enumerate(pts):
        out.append(node(x, y, str(m[i]), r=12, size=12, stroke=Rd if i == tail else "black"))
    out.append(lab(14, 86, "x₀")); out.append(lab(pts[tail][0] - 14, 86, "x₄ ≡ x₉", Rd, anchor="end"))
    return pic(*out, h=112)


def pr_floyd():
    xs = pr_walk(k=11)
    w = 36; x0 = 40; out = []
    out.append(lab(x0 - 6, 14, "i", anchor="end"))
    for i in range(1, 6):
        g = gcd(abs(xs[i] - xs[2 * i]), 8383)
        col = Rd if g > 1 else None
        out.append(lab(x0 + (i - 1) * w + w / 2, 14, str(i)))
        out.append(boxes(x0 + (i - 1) * w, 20, [str(g)], w=w, h=22, size=12, hi={0: Rd} if g > 1 else {}))
    out.append(lab(x0 - 6, 36, "gcd", anchor="end"))
    out.append(lab(110, 66, "x₅ vs x₁₀: 83", Rd))
    return pic(*out, h=72)


# ---------------------------------------------------------------- power of two choices
def p2_bins():
    rnd = random.Random(3); n = 12
    one = [0] * n; two = [0] * n
    for _ in range(n):
        one[rnd.randrange(n)] += 1
        a, b = rnd.randrange(n), rnd.randrange(n)
        two[a if two[a] <= two[b] else b] += 1
    out = []
    bw = 8
    for k, (arr, col, x0) in enumerate(((one, Gy, 10), (two, B, 116))):
        for i, v in enumerate(arr):
            for j in range(v):
                out.append(R(x0 + i * bw, 80 - (j + 1) * 12, bw - 1, 11, fill=FILL.get(col, "#dddddd") if col != Gy else "#dddddd", stroke=col, sw=0.8))
        out.append(L(x0 - 2, 80, x0 + n * bw, 80, color="#999999", w=1))
        out.append(lab(x0 + n * bw / 2, 96, f"max {max(arr)}", col))
    out.append(lab(10 + n * bw / 2, 14, "one choice", Gy)); out.append(lab(116 + n * bw / 2, 14, "two", B))
    return pic(*out, h=100)


def p2_square():
    vals = [1 / 4, 1 / 16, 1 / 256, 1 / 65536]
    out = []
    labels = ["1/4", "1/16", "1/256", "1/65536"]
    for k, (v, t) in enumerate(zip(vals, labels)):
        y = 10 + k * 24
        wdt = max(2, 140 * (v * 4))
        out.append(R(30, y, wdt, 16, fill=LB, stroke=B, sw=1))
        out.append(lab(26, y + 13, f"β{'₂₃₄₅'[k]}", anchor="end"))
        out.append(lab(36 + wdt, y + 13, t, B, anchor="start"))
    return pic(*out, h=104)


# ---------------------------------------------------------------- count sketch
def cs_signs():
    items = [("a", 5, +1), ("b", 3, -1), ("c", 2, +1), ("d", 4, -1)]
    w = 32; x0 = 40; out = []
    out.append(lab(x0 - 6, 23, "f", anchor="end")); out.append(boxes(x0, 8, [str(f) for _, f, _ in items], w=w, sub=[n for n, _, _ in items]))
    out.append(lab(x0 - 6, 67, "s", anchor="end"))
    out.append(boxes(x0, 52, ["+" if s > 0 else "−" for _, _, s in items], w=w, hi={i: (B if s > 0 else Rd) for i, (_, _, s) in enumerate(items)}))
    Z = sum(f * s for _, f, s in items)
    out.append(lab(110, 96, f"Z = 5−3+2−4 = {Z}"))
    return pic(*out, h=102)


def cs_square():
    out = [lab(110, 16, "s(a)·Z = f_a + noise")]
    terms = [("f_a", "5", B), ("−3·s_a s_b", "", Gy)]
    vals = [5, -3, 2, -4]
    xs = [30, 80, 130, 180]
    for x, v, nm in zip(xs, vals, "abcd"):
        col = B if nm == "a" else Gy
        h = abs(v) * 8
        y0 = 70
        out.append(R(x - 10, y0 - h if v > 0 else y0, 20, h, fill=FILL.get(col, "#dddddd") if col == B else "#dddddd", stroke=col, sw=1))
        out.append(lab(x, y0 + 50 if v > 0 else y0 + h + 14, "", col))
        out.append(lab(x, 116, nm, col))
    out.append(L(10, 70, 210, 70, color="#999999", w=1))
    return pic(*out, h=120)


# ---------------------------------------------------------------- priority sampling
def ps_threshold():
    items = [("a", 8, 0.5), ("b", 1, 0.25), ("c", 3, 0.9), ("d", 2, 0.4), ("e", 1, 0.7)]
    pr = [(n, w, w / u) for n, w, u in items]
    order = sorted(pr, key=lambda t: -t[2])
    k = 2; tau = order[k][2]
    out = []
    w = 36; x0 = 20
    for i, (n, wt, q) in enumerate(order):
        col = B if i < k else Rd if i == k else Gy
        out.append(boxes(x0 + i * w, 22, [n], w=w, h=22, hi={0: col}))
        out.append(lab(x0 + i * w + w / 2, 14, f"{q:.3g}", col))
        out.append(lab(x0 + i * w + w / 2, 60, Tex(f"$w{{=}}{wt}$"), Gy))
    out.append(lab(x0 + 2.5 * w, 82, f"τ = {tau:g}", Rd))
    return pic(*out, h=88)


# ---------------------------------------------------------------- Floyd-Rivest
def fr_bracket():
    rnd = random.Random(5)
    xs = [rnd.random() for _ in range(60)]
    X = lambda v: 12 + v * 196
    out = [L(12, 40, 208, 40, color="#999999", w=1)]
    lo, hi = 0.44, 0.56
    out.append(R(X(lo), 26, X(hi) - X(lo), 28, fill=LB, stroke=B, sw=1))
    for v in xs:
        col = B if lo <= v <= hi else Gy
        out.append(C(X(v), 40, 2.2, fill=col, stroke=col))
    out.append(lab(X(lo), 20, "u", B)); out.append(lab(X(hi), 20, "v", B))
    out.append(L(X(0.5), 56, X(0.5), 64, color=Rd, w=2)); out.append(lab(X(0.5), 78, "median", Rd))
    return pic(*out, h=84)


def fr_compare():
    return hbars([("Floyd-Rivest", 1.65, B), ("quickselect", 2.67, Gy)], fmt=lambda v: f"{v}n")


# ---------------------------------------------------------------- ziggurat
def zig_reject():
    f = lambda x: math.exp(-x * x / 2)
    rnd = random.Random(2)
    X = lambda v: 12 + v / 3 * 196; Y = lambda v: 96 - v * 80
    out = [inner(plot([f], 0, 3, y0=0, y1=1.2, h=110, colors=("black",), axis=False))]
    out.append(R(X(0), Y(1), X(3) - X(0), Y(0) - Y(1), fill="none", stroke=Gy, sw=1))
    for _ in range(40):
        x, y = rnd.random() * 3, rnd.random()
        col = B if y < f(x) else Rd
        out.append(C(X(x), Y(y), 2.2, fill=col, stroke=col))
    out.append(lab(150, 24, "rejected", Rd)); out.append(lab(40, 86, "kept", B))
    return pic(*out, h=110)


def zig_flaw():
    w = 12; x0 = rowx(16, w) + 10
    bits = list("1011001110100110")
    out = [boxes(x0, 18, bits, w=w, h=20, size=12, hi={i: (Rd if i >= 9 else B) for i in range(16)})]
    out.append(brace(x0, x0 + 16 * w, 46, "position", B))
    out.append(brace(x0 + 9 * w, x0 + 16 * w, 16, "layer", Rd, up=True))
    out.append(lab(110, 90, "one word, reused", Rd))
    return pic(*out, h=96)


# ---------------------------------------------------------------- Welzl
def welzl_why():
    rnd = random.Random(4)
    pts = [(0.25, 0.3), (0.78, 0.36), (0.5, 0.8)] + [(0.35 + rnd.random() * 0.3, 0.38 + rnd.random() * 0.3) for _ in range(7)]
    X = lambda p: (40 + p[0] * 140, 104 - p[1] * 96)
    out = [C(*X((0.51, 0.47)), 0.335 * 140, fill="none", stroke=B, sw=1.5)]
    for i, p in enumerate(pts):
        col = Rd if i < 3 else "black"
        out.append(C(*X(p), 3.4 if i < 3 else 2.6, fill=col, stroke=col))
    out.append(lab(200, 22, "3 of i", Rd, anchor="end"))
    return pic(*out, h=110)


# ---------------------------------------------------------------- Aho-Corasick
AC_POS = {"": (110, 12), "h": (50, 44), "s": (170, 44), "he": (26, 78), "hi": (74, 78), "sh": (170, 78),
          "her": (26, 112), "his": (74, 112), "she": (170, 112), "hers": (26, 146)}
AC_PAT = {"he", "she", "his", "hers"}


def ac_trie(fail=(), out_links=(), h=160, hi=()):
    o = []
    for k in AC_POS:
        if k:
            o.append(edge(*AC_POS[k[:-1]], *AC_POS[k], r=10, color="#999999", label=k[-1], lcol=Gy, off=8))
    for a, b, col in fail:
        o.append(edge(*AC_POS[a], *AC_POS[b], r=10, color=col, dash=True, arrow=True, w=1.4))
    for k, (x, y) in AC_POS.items():
        o.append(node(x, y, "", r=10, stroke=Rd if k in hi else B if k in AC_PAT else "black"))
    return o


def ac_intuition():
    o = ac_trie(fail=[("sh", "h", Rd), ("she", "he", Rd)], hi={"she"})
    o.append(lab(200, 126, "she", Rd, anchor="start") if False else "")
    o.append(lab(170, 140, "she", Rd)); o.append(lab(26, 172, "hers", B)); o.append(lab(74, 140, "his", B))
    o.append(lab(13, 82, "he", B, anchor="end"))
    return pic(*o, h=176)


def ac_output():
    w = 22; x0 = rowx(4, w)
    out = [boxes(x0, 10, list("ushe"), w=w, hi={1: Rd, 2: Rd, 3: Rd})]
    out.append(brace(x0 + w, x0 + 4 * w, 36, "she", Rd)); out.append(brace(x0 + 2 * w, x0 + 4 * w, 62, "he", B))
    return pic(*out, h=86)


# ---------------------------------------------------------------- Rabin-Karp
def rk_roll():
    t = "31415"; w = 28; x0 = rowx(5, w)
    out = [boxes(x0, 18, list(t), w=w, hi={0: Rd, 3: B}, fills={1: LG, 2: LG})]
    out.append(brace(x0, x0 + 3 * w, 16, "314", Gy, up=True)); out.append(brace(x0 + w, x0 + 4 * w, 44, "141", G))
    out.append(lab(110, 86, "14·10 + 1 = 141", G))
    return pic(*out, h=92)


def rk_poly():
    f = lambda b: (b - 0.15) * (b - 0.5) * (b - 0.85) * 8
    out = inner(plot([f], 0, 1, h=90, colors=(B,), dots=[(0.15, 0, Rd), (0.5, 0, Rd), (0.85, 0, Rd)]))
    return pic(out, lab(110, 102, "< m roots in q", Rd), h=106)


def rk_repeat():
    s = "banana"; L_ = 3
    w = 26; x0 = rowx(6, w)
    out = [boxes(x0, 8, list(s), w=w)]
    out.append(brace(x0 + w, x0 + 4 * w, 34, "ana", B)); out.append(brace(x0 + 3 * w, x0 + 6 * w, 58, "ana", Rd))
    out.append(lab(110, 96, "same hash", Rd))
    return pic(*out, h=100)


# ---------------------------------------------------------------- predictive text
def pt_t9():
    keys = [("4", "ghi"), ("6", "mno"), ("6", "mno"), ("3", "def")]
    w = 40; x0 = rowx(4, w)
    out = [boxes(x0, 10, [k for k, _ in keys], w=w, h=24, hi={i: B for i in range(4)})]
    for i, (_, l) in enumerate(keys):
        out.append(lab(x0 + i * w + w / 2, 50, l, Gy))
    out.append(lab(x0 + 0.5 * w, 76, "good", Rd, anchor="start")); out.append(lab(x0 + 4 * w, 76, "home", G, anchor="end"))
    return pic(*out, h=82)


def pt_top3():
    out = [node(110, 16, "", r=10, sub=None), lab(128, 20, "th", anchor="start")]
    lst = [("the", "1"), ("that", "2"), ("this", "3")]
    for k, (wd, r) in enumerate(lst):
        out.append(boxes(70, 36 + k * 22, [wd], w=80, h=20, size=12, hi={0: B if k == 0 else Gy}))
        out.append(lab(64, 50 + k * 22, r, Gy, anchor="end"))
    return pic(*out, h=104)


CUES = {
"gomory-hu": [
    ("the-tree", "move:img/tree.svg", "n − 1 maximum flows build the tree; each edge weight is one cut."),
    ("gusfield", gh_star(), "Gusfield starts with every vertex hanging off $0$; the first cut, between $1$ and $0$, weighs $5$ and moves the rest under $1$.", "Start with every vertex hanging"),
],
"booth-rotation": [
    ("intuition", booth_rot(), "In $baacaa \\cdot baacaa$, shifts $1$ and $4$ share $aa$ and part at the third letter: $b < c$, so shift $4$ is the least rotation."),
],
"eertree": [
    ("intuition", eer_tree(), "The eertree of $eertree$: $rtr$ grows from $t$, $ertre$ from $rtr$, $eertree$ from $ertre$; its suffix link goes to $ee$."),
],
"freivalds": [
    ("intuition", frei_vec(), "$C$ is wrong in one entry; the vector $x = (0, 1)$ gives $ABx = (1, 3)$ but $Cx = (1, 5)$, so the check fails in $O(n^2)$."),
    ("why-one-half", frei_half(), "With one wrong entry in column $2$, whichever $x_1$ is drawn, exactly one choice of $x_2$ exposes it.", "Let $D = AB - C$"),
],
"pollard-rho": [
    ("intuition", pr_rho(), "$x \\mapsto x^2 + 1$ on $n = 8383 = 83 \\cdot 101$, shown modulo $83$: a tail of $4$, then a cycle of $5$, $x_9 \\equiv x_4$."),
    ("seeing-the-collision", pr_floyd(), "$\\gcd(|x_i - x_{2i}|, 8383)$ for $i = 1..5$: the first one above $1$ is $83$, at $i = 5$.", "Comparing all pairs would need memory"),
],
"power-of-two-choices": [
    ("intuition", p2_bins(), "Twelve balls into twelve bins: one random bin piles some up; the emptier of two random bins keeps them level."),
    ("why-two-is-enough", p2_square(), "The share of bins with load $\\ge k$ squares at each step: $\\frac14, \\frac1{16}, \\frac1{256}, \\frac1{65536}$.", "A ball lands in a bin with at least"),
],
"count-sketch": [
    ("intuition", cs_signs(), "Counts $5, 3, 2, 4$ with signs $+, -, +, -$ share one counter $Z = 0$; $s(a) Z$ is $f_a$ plus noise from the others."),
],
"priority-sampling": [
    ("intuition", ps_threshold(), "Priorities $w / u$: keep the top $k = 2$, $a$ and $d$; the first one left out, $b$, sets $\\tau = 4$, and a kept item counts as $\\max(w, \\tau)$."),
],
"floyd-rivest": [
    ("intuition", fr_bracket(), "Two sample elements $u, v$ bracket the median; only the few points between them (blue) are kept for the final selection."),
    ("the-classic-implementation", fr_compare(), "Comparisons per element to find the median of $10^6$ numbers: $1.65n$ against $2.67n$.", "On $10^6$ random numbers"),
],
"ziggurat": [
    ("rejection-sampling", zig_reject(), "Uniform points in the box: those under $e^{-x^2/2}$ (blue) are kept, the rest thrown away."),
    ("a-subtle-flaw", zig_flaw(), "The layer index was the low $7$ bits of the same $32$-bit word that gave the position, so the two were not independent.", "Marsaglia and Tsang's code took"),
],
"welzl": [
    ("intuition", welzl_why(), "Three points (red) pin the smallest circle; a new point inside it costs nothing."),
    ("why-random-order", "", ""),
],
"aho-corasick": [
    ("intuition", ac_intuition(), "The trie of $he, she, his, hers$; after $sh$ fails, the link jumps to $h$, and from $she$ to $he$, the longest suffix in the trie."),
    ("output-links", ac_output(), "After reading $ushe$ the walk is at $she$, and $he$ ended at the same position too.", "One state can end several patterns"),
],
"rabin-karp": [
    ("intuition", rk_roll(), "Sliding from $314$ to $141$: drop the $3$, shift, add the $1$, a constant amount of work per step."),
    ("choosing-the-base", rk_poly(), "Two different strings collide only at roots of a polynomial of degree $< m$, at most $m - 1$ of the $q$ bases.", "With a large prime"),
    ("beyond-one-pattern", rk_repeat(), "Hash every window of length $3$ in $banana$ once: $ana$ comes up twice, at $1$ and $3$.", "Because a window's hash does not depend"),
],
"predictive-text": [
    ("t9", pt_t9(), "$good$ and $home$ are both $4663$; the node keeps the more frequent first."),
    ("more-than-one", pt_top3(), "A node keeps a short list of its best words, here three under $th$.", "Phones usually show three suggestions"),
],
}
CUES["welzl"] = CUES["welzl"][:1]

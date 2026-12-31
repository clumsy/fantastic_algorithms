"""Detailed margin cues, part R5: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, random
from math import gcd
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import Plain, C, L, R, P, T, W, plot, Tex


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- eertree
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


# ---------------------------------------------------------------- Predictive Text
def pt_note():
    # they, 30, goes along t and th, where the has 50, and gets only the note at they
    out = []
    for i, (b, n) in enumerate((("t", "the"), ("th", "the"), ("the", "the"), ("they", "they"))):
        x = 6 + i * 54; on = i == 3
        out += [R(x, 12, 42, 26, rx=7, stroke=B if on else "black"), lab(x + 21, 30, Plain(b), B if on else "black", size=15), R(x + 3, 48, 36, 22, fill=LB if on else "#eeeeee", stroke=B if on else "#999999"), lab(x + 21, 64, n, B if on else Gy, size=13)]
        if i: out.append(arrow(x - 12, 25, x - 1, 25))
    return pic(*out, lab(100, 90, Plain("the has 50"), Gy), lab(188, 90, Plain("30"), B), h=98)


# ---------------------------------------------------------------- Aho-Corasick
def ac_jump():
    # she ends with he: the last two letters stay
    out = []
    for i, c in enumerate("she"): out += [R(30 + i * 30, 10, 30, 30, fill=LB if i else "white", stroke=B if i else "#999999"), lab(45 + i * 30, 31, c, B if i else Gy, size=17)]
    for i, c in enumerate("her"): out += [R(60 + i * 30, 66, 30, 30, fill=LB if i < 2 else "white", stroke=B if i < 2 else O), lab(75 + i * 30, 87, c, B if i < 2 else O, size=17)]
    out += [L(75, 42, 75, 64, color=B, w=1.6, dash=True), L(105, 42, 105, 64, color=B, w=1.6, dash=True)]
    return pic(*out, lab(150, 30, "no r here", Gy, anchor="start"), lab(166, 86, "goes on", O, anchor="start"), h=104)


# ---------------------------------------------------------------- Booth's Least Rotation
def booth_ring():
    # the beads of BANANA in a ring, with the best beginning in blue
    out = []
    for i, c in enumerate("BANANA"):
        a = -math.pi / 2 + i * math.pi / 3; x, y = 78 + 42 * math.cos(a), 62 + 42 * math.sin(a); on = i == 5
        out += [C(x, y, 14, fill=LB if on else "white", stroke=B if on else "black", sw=2 if on else 1.2), lab(x, y + 5, c, B if on else "black", size=15)]
    return pic(C(78, 62, 42, fill="none", stroke="#dddddd"), *out, lab(136, 44, Plain("begin here:"), B, anchor="start"), lab(136, 66, Plain("ABANAN"), "black", anchor="start", size=14), h=124)


# ---------------------------------------------------------------- AMS and Count Sketch
def cs_rope():
    # five pull at a rope, three to the right and two to the left: only one is felt
    out = [L(16, 46, 204, 46, color="#999999", w=2.4)]
    for i, d in enumerate((1, -1, 1, 1, -1)):
        x = 34 + i * 38; out.append(arrow(x - 13 * d, 26 if d > 0 else 66, x + 13 * d, 26 if d > 0 else 66, B if d > 0 else O, w=2.2))
    return pic(*out, lab(110, 96, Plain("3 − 2 = 1"), "black", size=15), h=106)


# ---------------------------------------------------------------- Eertrees
def eer_wrap():
    # t, then r on both sides, then e on both sides
    out = []
    for k, w in enumerate(("t", "rtr", "ertre")):
        x0 = 110 - len(w) * 14; y = 8 + k * 36
        for i, c in enumerate(w):
            end = len(w) > 1 and i in (0, len(w) - 1); out += [R(x0 + i * 28, y, 28, 28, fill=LB if end else "white", stroke=B if end else "#999999"), lab(x0 + i * 28 + 14, y + 20, c, B if end else "black", size=16)]
    return pic(*out, h=116)


# ---------------------------------------------------------------- Freivalds' Algorithm
def frei_coin():
    # a coin for each shop: 1 and 3 take part, and the mistake in shop 3 shows
    out = []
    for i, (on, v) in enumerate(((True, "8"), (False, "11"), (True, "10"))):
        x = 24 + i * 60
        out += [R(x, 40, 46, 30, fill=LB if on else "white", stroke=B if on else "#999999", sw=1.8 if on else 1), lab(x + 23, 61, Plain(v), (O if i == 2 else B) if on else Gy, size=17), lab(x + 23, 28, Plain(f"shop {i + 1}"), B if on else Gy)]
    return pic(*out, lab(107, 96, Plain("8 + 10 = 18"), "black", size=15), lab(107, 116, Plain("should be 17"), O, size=13), h=122)


# ---------------------------------------------------------------- Gomory-Hu Trees
def gh_way():
    # from A to D in the tree: 5, 8, 7; the smallest decides
    out = []; xs = (18, 78, 142, 202)
    for i, (n, c) in enumerate((("5", B), ("8", Gy), ("7", Gy))):
        out += [L(xs[i], 46, xs[i + 1], 46, color=c, w=4 if i == 0 else 2.4 if i == 2 else 5, dash=False), lab((xs[i] + xs[i + 1]) / 2, 34, n, c, size=16)]
    out += [x for k, v in enumerate("ABCD") for x in (C(xs[k], 46, 12), lab(xs[k], 51, v, "black", size=14))]
    return pic(*out, lab(48, 84, Plain("the smallest"), B), h=92)


CUES = {
"gomory-hu": [
    ("intuition", gh_way(), "From A to D you pass $5$, $8$ and $7$. So $5$ cables have to break to separate them."),
],
"freivalds": [
    ("intuition", frei_coin(), "Bob’s row, and the coins chose shops $1$ and $3$. From the prices he would pay $17$ there, so something is wrong."),
],
"eertree": [
    ("intuition", eer_wrap(), "Put the same letter on both sides, and a palindrome becomes a longer one. That is how all of them grow."),
],
"count-sketch": [
    ("intuition", cs_rope(), "Five people pull, three to the right and two to the left. What you feel is the strength of a single one."),
],
"booth-rotation": [
    ("intuition", booth_ring(), "Clockwise from the blue bead you read ABANAN. No other bead gives a word that comes earlier in the dictionary."),
],
"aho-corasick": [
    ("intuition", ac_jump(), "After “she” no r can follow. But “she” ends with “he”, and from there it goes on to “her”."),
],
"predictive-text": [
    ("intuition", pt_note(), "“They” with $30$ goes past three notes that say “the” with $50$. Only on the last one does it write its own name."),
],
"pollard-rho": [
    ("intuition", pr_rho(), "$x \\mapsto x^2 + 1$ on $n = 8383 = 83 \\cdot 101$, shown modulo $83$: a tail of $4$, then a cycle of $5$, $x_9 \\equiv x_4$."),
    ("seeing-the-collision", pr_floyd(), "$\\gcd(|x_i - x_{2i}|, 8383)$ for $i = 1..5$: the first one above $1$ is $83$, at $i = 5$.", "Comparing all pairs would need memory"),
],
"power-of-two-choices": [
    ("intuition", p2_bins(), "Twelve balls into twelve bins: one random bin piles some up; the emptier of two random bins keeps them level."),
    ("why-two-is-enough", p2_square(), "The share of bins with load $\\ge k$ squares at each step: $\\frac14, \\frac1{16}, \\frac1{256}, \\frac1{65536}$.", "A ball lands in a bin with at least"),
],
"priority-sampling": [
    ("intuition", ps_threshold(), "Priorities $w / u$: keep the top $k = 2$, $a$ and $d$; the first one left out, $b$, sets $\\tau = 4$, and a kept item counts as $\\max(w, \\tau)$."),
],
"floyd-rivest": [
    ("intuition", fr_bracket(), "Two of those you asked lie just below and just above the middle. Only the few points between them, in blue, are looked at again."),
    ("the-classic-implementation", fr_compare(), "Comparisons per number for the middle of a million. With a survey it is hardly more than the least that is possible.", "With plain numbers"),
],
"ziggurat": [
    ("rejection-sampling", zig_reject(), "Uniform points in the box: those under $e^{-x^2/2}$ (blue) are kept, the rest thrown away."),
    ("a-subtle-flaw", zig_flaw(), "The layer index was the low $7$ bits of the same $32$-bit word that gave the position, so the two were not independent.", "Marsaglia and Tsang's code took"),
],
"welzl": [
    ("intuition", welzl_why(), "Three points (red) pin the smallest circle; a new point inside it costs nothing."),
    ("why-random-order", "", ""),
],
"rabin-karp": [
    ("intuition", rk_roll(), "Sliding from $314$ to $141$: drop the $3$, shift, add the $1$, a constant amount of work per step."),
    ("choosing-the-base", rk_poly(), "Two different strings collide only at roots of a polynomial of degree $< m$, at most $m - 1$ of the $q$ bases.", "With a large prime"),
    ("beyond-one-pattern", rk_repeat(), "Hash every window of length $3$ in $banana$ once: $ana$ comes up twice, at $1$ and $3$.", "Because a window's hash does not depend"),
],
}
CUES["welzl"] = CUES["welzl"][:1]

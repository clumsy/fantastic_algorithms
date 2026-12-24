"""More detailed margin cues, part X1: sections the first pass left without a picture (see cues.py, richlib.py)."""
import math, random
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot, Tex


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- Floyd sampling
def fs_obvious():
    return hbars([("shuffle", 1000, Gy), ("retry", 14, O), ("Floyd", 10, B)], fmt=lambda v: f"{v:g}", unit=0.11)


def fs_uniform():
    # each 2-subset of 1..4 by Floyd's algorithm (k = 2, n = 4): j = 3 then j = 4
    from itertools import combinations
    counts = {}
    for t1 in range(1, 4):
        S = {t1}
        for t2 in range(1, 5):
            S2 = S | ({4} if t2 in S else {t2})
            key = "".join(map(str, sorted(S2))); counts[key] = counts.get(key, 0) + 1
    keys = sorted(counts)
    return vbars([counts[k] for k in keys], labels=keys, h=96, hi={i: B for i in range(len(keys))}, top=3)


def fs_order():
    w = 26; x0 = 30
    rows_ = [("t = 2", ["2"], {0: B}), ("t = 2 again", ["2", "4"], {1: Rd}), ("t = 1", ["1", "2", "4"], {0: B})]
    out = []
    for k, (nm, items, hi) in enumerate(rows_):
        y = 8 + k * 28
        out.append(lab(x0 + 3 * w + 70, y + 15, nm, Gy, anchor="end")); out.append(boxes(x0, y, items, w=w, hi=hi))
    return pic(*out, h=8 + 3 * 28)


# ---------------------------------------------------------------- cuckoo hashing
def ck_kick():
    w = 26; x0 = 30
    out = [lab(x0 - 6, 23, "T₁", anchor="end"), boxes(x0, 8, ["", "a", "", "b", ""], w=w, hi={1: Rd}),
           lab(x0 - 6, 75, "T₂", anchor="end"), boxes(x0, 60, ["c", "", "", "", "a"], w=w, hi={4: B})]
    out.append(arrow(x0 + 6.6 * w, 20, x0 + 2 * w + 2, 20, Rd)); out.append(lab(x0 + 6.6 * w + 4, 24, "x", Rd, anchor="start"))
    out.append(arrow(x0 + 1.5 * w, 34, x0 + 4.5 * w, 58, B)); out.append(lab(x0 + 3.5 * w, 48, "a moves", B, anchor="start"))
    return pic(*out, h=92)


# ---------------------------------------------------------------- xor filter
def xf_three():
    w = 22; x0 = rowx(8, w)
    vals = ["5", "3", "9", "1", "4", "0", "7", "2"]
    out = [boxes(x0, 30, vals, w=w, hi={1: B, 4: B, 6: B}, sub=[str(i) for i in range(8)])]
    for i in (1, 4, 6):
        out.append(arrow(110, 8, x0 + i * w + w / 2, 28, B))
    out.append(lab(110, 82, "3 ⊕ 4 ⊕ 7 = 0", B)); out.append(lab(110, 98, "= fp(x)?", Rd))
    return pic(*out, h=104)


def xf_bloom():
    return hbars([("Bloom", 11.5, Gy), ("xor", 9.84, B)], fmt=lambda v: f"{v:g} bits")


# ---------------------------------------------------------------- suffix array
SA_S = "banana"


def sa_rows(hi_rows=(), show_lcp=False):
    sa = sorted(range(6), key=lambda i: SA_S[i:])
    def common(a, b):
        k = 0
        while k < min(len(a), len(b)) and a[k] == b[k]:
            k += 1
        return k
    lc = [0] + [common(SA_S[sa[r]:], SA_S[sa[r - 1]:]) for r in range(1, 6)]
    out = []
    for r, i in enumerate(sa):
        y = 6 + r * 18
        out.append(lab(26, y + 13, str(i), Gy, anchor="end"))
        for k, ch in enumerate(SA_S[i:]):
            on = r in hi_rows and k < 3
            out.append(R(32 + k * 16, y, 16, 16, fill=LR if on else "white", stroke=Rd if on else "#cccccc", sw=1 if on else 0.5))
            out.append(T(40 + k * 16, y + 12, ch, size=12, mono=True, color=Rd if on else None))
        if show_lcp:
            out.append(lab(150, y + 13, str(lc[r]), Rd if lc[r] == 3 else B))
    return out, lc


def sa_search():
    out, _ = sa_rows(hi_rows=(1, 2))
    out.append(L(140, 6 + 1 * 18, 140, 6 + 3 * 18, color=Rd, w=2)); out.append(lab(146, 6 + 2 * 18 + 4, "ana", Rd, anchor="start"))
    return pic(*out, h=6 + 6 * 18 + 4)


def sa_kasai():
    out, lc = sa_rows(show_lcp=True)
    out.append(lab(180, 64, "lcp", B))
    return pic(*out, h=6 + 6 * 18 + 4)


def sa_apps():
    out, lc = sa_rows(hi_rows=(1, 2), show_lcp=True)
    n = 6; distinct = n * (n + 1) // 2 - sum(lc)
    out.append(lab(212, 48, "max 3", Rd, anchor="end")); out.append(lab(212, 88, Tex(f"$21 - {sum(lc)}$"), B, anchor="end")); out.append(lab(212, 106, Tex(f"$= {distinct}$"), B, anchor="end"))
    return pic(*out, h=6 + 6 * 18 + 4)


# ---------------------------------------------------------------- perfect hashing
def ph_goal():
    keys = ["ant", "bee", "cat", "dog"]
    out = []
    for k, key in enumerate(keys):
        y = 8 + k * 24
        out.append(lab(40, y + 15, key, mono=True)); out.append(arrow(64, y + 11, 120, y + 11, B))
        out.append(boxes(124, y, [str([2, 0, 3, 1][k])], w=28, h=20, hi={0: B}))
    out.append(lab(190, 54, "0..n−1", B))
    return pic(*out, h=8 + 4 * 24 + 2)


def ph_lookup():
    bits = ["0", "1", "1", "0", "1", "0", "1", "1"]
    w = 22; x0 = rowx(8, w)
    out = [boxes(x0, 24, bits, w=w, hi={6: Rd}, fills={1: LB, 2: LB, 4: LB}, sub=[str(i) for i in range(8)])]
    out.append(arrow(x0 + 6.5 * w, 6, x0 + 6.5 * w, 22, Rd)); out.append(lab(x0 + 6.5 * w - 6, 10, "h(x)", Rd, anchor="end"))
    out.append(lab(110, 80, "rank 3", B))
    return pic(*out, h=86)


# ---------------------------------------------------------------- van Emde Boas
def veb_succ():
    out = [lab(110, 12, "succ(5)")]
    steps = [("5 = (1, 1)", Gy), ("max(c1) = 5: no", Rd), ("summary → c3", B), ("min(c3) = 14", G)]
    for k, (t, c) in enumerate(steps):
        out.append(lab(110, 34 + k * 20, t, c))
    return pic(*out, h=34 + 4 * 20 - 6)


def veb_min():
    out = [boxes(20, 14, ["min 2"], w=70, h=24, size=12, mono=False, hi={0: Rd})]
    w = 40
    for c, items in enumerate((["3"], ["5"], [], ["14"])):
        out.append(boxes(20 + c * (w + 6), 56, [" ".join(items) or "–"], w=w, h=24, size=12, mono=False))
    out.append(lab(150, 30, "not in c0", Rd, anchor="start"))
    return pic(*out, h=92)


def veb_space():
    out = [R(14, 14, 192, 22, fill=LR, stroke=Rd, sw=1), lab(110, 29, "full: 2³² cells", Rd)]
    out.append(R(14, 52, 40, 22, fill=LB, stroke=B, sw=1)); out.append(lab(60, 67, "n log log U", B, anchor="start"))
    return pic(*out, h=82)


# ---------------------------------------------------------------- Myers
def my_diffs():
    col = [4, 4, 3, 2, 1, 2, 3]
    d = [col[i + 1] - col[i] for i in range(6)]
    w = 26; x0 = 30
    out = [lab(x0 + w / 2, 12, "D"), lab(x0 + 2 * w, 12, "Δ"), lab(x0 + 3.5 * w + 10, 12, "Pv", B), lab(x0 + 4.5 * w + 16, 12, "Mv", Rd)]
    for i, v in enumerate(col):
        out.append(boxes(x0, 18 + i * 14, [str(v)], w=w, h=14, size=12))
    for i, v in enumerate(d):
        y = 18 + i * 14 + 21
        out.append(lab(x0 + 2 * w, y, f"{v:+d}" if v else "0", B if v > 0 else Rd if v < 0 else Gy))
        out.append(lab(x0 + 3.5 * w + 10, y, "1" if v > 0 else "0", B)); out.append(lab(x0 + 4.5 * w + 16, y, "1" if v < 0 else "0", Rd))
    return pic(*out, h=18 + 7 * 14 + 4)


def my_search():
    s = [3, 2, 1, 2, 1, 0, 1, 2]
    return pic(inner(vbars(s, hi={5: Rd, 2: O, 4: O}, labels=list("abcabdab"), h=96, line=1, linecol=Rd)), h=96)


# ---------------------------------------------------------------- Lyndon (Duval on mississippi)
def ly_duval():
    s = "mississippi"
    facs = ["m", "iss", "iss", "ipp", "i"]
    cols = [B, G, G, O, Pu]
    w = 18; x0 = rowx(11, w); out = []; k = 0
    for f, c in zip(facs, cols):
        out.append(boxes(x0 + k * w, 20, list(f), w=w, h=20, size=12, hi={i: c for i in range(len(f))})); k += len(f)
    out.append(lab(110, 62, "non-increasing"))
    return pic(*out, h=68)


def ly_linear():
    return pic(inner(plot([[(n, 4 * n) for n in (0, 100)], [(n, 2.2 * n + 3 * math.sin(n / 6)) for n in range(101)]], 0, 100, h=90, colors=(Rd, B),
                          labels=[(78, 360, "4n", Rd), (84, 160, "measured", B)])), h=90)


# ---------------------------------------------------------------- dancing links
def dlx_unlink():
    xs = [30, 90, 150]
    out = []
    for k, x in enumerate(xs):
        out.append(node(x, 40, "ABC"[k], r=12, stroke=Rd if k == 1 else "black", dash=k == 1))
    out.append(arc(42, 138, 34, h=24, color=B, arrow=True)); out.append(arc(138, 42, 46, h=24, color=B, arrow=True, up=False))
    out.append(L(102, 40, 138, 40, color=Gy, w=1, dash=True)); out.append(L(42, 40, 78, 40, color=Gy, w=1, dash=True))
    out.append(lab(90, 84, "B keeps both", Rd)); out.append(lab(90, 100, "neighbours", Rd))
    return pic(*out, h=106)


# ---------------------------------------------------------------- weighted reservoir
def wr_target():
    wts = [("A", 5), ("B", 3), ("C", 2)]
    out = []
    for k, (n, wv) in enumerate(wts):
        out.append(R(20 + sum(w_ for _, w_ in wts[:k]) * 18, 14, wv * 18, 22, fill=FILL[[B, G, O][k]], stroke=[B, G, O][k], sw=1))
        out.append(T(20 + (sum(w_ for _, w_ in wts[:k]) + wv / 2) * 18, 29, f"{n} {wv}", size=12, color=[B, G, O][k]))
    for k, (n, wv) in enumerate(wts[1:]):
        x = 20 + 5 * 18 + sum(w_ for _, w_ in wts[1:k + 1]) * 18
    out.append(R(20, 58, 3 / 5 * 180, 22, fill=LG, stroke=G, sw=1)); out.append(T(20 + 54, 73, "B 3/5", size=12, color=G))
    out.append(R(20 + 108, 58, 2 / 5 * 180, 22, fill="#ffe2d9", stroke=O, sw=1)); out.append(T(20 + 108 + 36, 73, "C 2/5", size=12, color=O))
    out.append(lab(110, 100, "after A", Gy))
    return pic(*out, h=104)


def wr_skip():
    w = 16; x0 = rowx(12, w)
    out = [boxes(x0, 24, [""] * 12, w=w, h=20, fills={i: "#eeeeee" for i in range(12)} | {9: LB}, hi={9: B})]
    out.append(brace(x0, x0 + 9 * w, 50, "skipped weight X", Gy)); out.append(lab(x0 + 9.5 * w, 16, "enters", B))
    return pic(*out, h=74)


# ---------------------------------------------------------------- patience sorting
def ps_lis():
    piles = [[5, 2, 1], [8, 3], [9, 6], [7]]
    lis = {2, 3, 6, 7}
    w, h, x0 = 34, 20, 24; out = []
    for j, p_ in enumerate(piles):
        for k, c in enumerate(p_):
            on = c in lis
            out.append(R(x0 + j * (w + 12), 14 + k * h, w, h, fill=LR if on else "white", stroke=Rd if on else "#999999", sw=1.4 if on else 0.6))
            out.append(T(x0 + j * (w + 12) + w / 2, 28 + k * h, str(c), size=12, color=Rd if on else None))
    out.append(lab(110, 96, "2 → 3 → 6 → 7", Rd))
    return pic(*out, h=102)


def ps_merge():
    w = 22; x0 = 40
    tops = [("1", B), ("3", G), ("6", O), ("7", Pu)]
    out = [lab(x0 - 6, 23, "tops", anchor="end"), boxes(x0, 8, [t for t, _ in tops], w=w, hi={0: Rd})]
    out.append(lab(x0 - 6, 63, "out", anchor="end"))
    out.append(boxes(x0, 48, ["1", "2", "3", "5", "6", "7", "8", "9"], w=w))
    out.append(lab(110, 96, "heap of 4 piles", Gy))
    return pic(*out, h=100)


# ---------------------------------------------------------------- ternary search
def ts_intuition():
    f = lambda x: -(x - 0.66) ** 2
    out = inner(plot([f], 0, 1, h=90, colors=("black",), vlines=[1 / 3, 2 / 3], fill=None, axis=False))
    X = lambda v: 12 + v * 196
    return pic(R(X(0), 6, X(1 / 3) - X(0), 74, fill="#eeeeee", stroke="none", sw=0), out, lab(X(1 / 6), 104, "dropped", Gy), lab(X(0.55), 104, "f(m₁) < f(m₂)", B), h=108)


# ---------------------------------------------------------------- quotient filter
def qf_split():
    out = [boxes(30, 20, list("101"), w=24, h=22, hi={0: B, 1: B, 2: B}), boxes(30 + 3 * 24 + 8, 20, list("0110"), w=24, h=22, hi={i: Rd for i in range(4)})]
    out.append(brace(30, 30 + 3 * 24, 46, "q: slot 5", B)); out.append(brace(30 + 3 * 24 + 8, 30 + 7 * 24 + 8, 46, "r: stored", Rd))
    out.append(lab(110, 98, Tex(r"false + $\approx \alpha / 2^r$"), Gy))
    return pic(*out, h=104)


def qf_lookup():
    w = 22; x0 = rowx(8, w)
    homes = [None, 1, 1, 1, 3, 3, 4, 6]
    out = [boxes(x0, 24, [str(h) if h else "" for h in homes], w=w, hi={6: Rd, 1: B, 4: B}, mono=False, sub=[str(i) for i in range(8)])]
    out.append(arc(x0 + 6.5 * w, x0 + 1.5 * w, 24, h=16, color=Gy, arrow=True, w=1.1)); out.append(lab(x0 + 4 * w, 10, "back to start", Gy))
    out.append(lab(110, 80, "runs at 1, 4, 6", B))
    return pic(*out, h=86)


def qf_matters():
    return hbars([("measured", 0.29, B), ("α/256", 0.29, Gy)], fmt=lambda v: f"{v:g}%")


# ---------------------------------------------------------------- t-digest
def td_clusters():
    rnd = random.Random(1)
    sizes = [1, 2, 4, 8, 14, 20, 22, 20, 14, 8, 4, 2, 1]
    out = []
    x = 12
    for s in sizes:
        wd = s * 1.3 + 2
        out.append(R(x, 30, wd - 1, 26, fill=LB, stroke=B, sw=0.8)); x += wd
    out.append(lab(16, 78, "tail", Rd, anchor="start")); out.append(lab(110, 78, "middle: big", B)); out.append(lab(206, 78, "tail", Rd, anchor="end"))
    return pic(*out, h=84)


def td_merge():
    return hbars([("centroids", 60, B), ("points", 100000, Gy)], fmt=lambda v: f"{v:,}", unit=0.0009)


# ---------------------------------------------------------------- link-cut tree
def lc_paths():
    pts = {1: (110, 12), 2: (70, 40), 3: (150, 40), 4: (50, 70), 5: (90, 70), 6: (150, 70), 8: (50, 100)}
    par = {2: 1, 3: 1, 4: 2, 5: 2, 6: 3, 8: 4}
    pref = {2, 4, 8, 6}
    out = []
    for c, p_ in par.items():
        out.append(edge(*pts[p_], *pts[c], r=10, color=Rd if c in pref and c != 6 else B if c == 6 else "#bbbbbb", w=2.4 if c in pref else 1, dash=c not in pref))
    for k, (x, y) in pts.items():
        out.append(node(x, y, str(k), r=10, size=12, stroke=Rd if k in (1, 2, 4, 8) else "black"))
    out.append(lab(206, 100, "3 paths", Gy, anchor="end"))
    return pic(*out, h=116)


def lc_access():
    out = []
    steps = [("splay v", B), ("cut below v", Gy), ("splay w, join", B), ("…to the root", Rd)]
    for k, (t, c) in enumerate(steps):
        out.append(boxes(30, 8 + k * 24, [t], w=160, h=20, size=12, mono=False, hi={0: c}))
    return pic(*out, h=8 + 4 * 24)


# ---------------------------------------------------------------- Bloomier filter
def bl_cells():
    w = 22; x0 = rowx(8, w)
    C_ = [42, 50, 99, 53, 0, 0, 0, 0]
    out = [boxes(x0, 24, [str(v) for v in C_], w=w, size=12, hi={0: B, 4: B, 7: B}, sub=[str(i) for i in range(8)])]
    out.append(lab(110, 14, "bob: 0, 4, 7", B))
    out.append(lab(110, 80, "42 ⊕ 0 ⊕ 0 = 42", B))
    return pic(*out, h=86)


def bl_construction():
    steps = [("cy", "1", Rd), ("di", "2", O), ("ann", "3", G), ("bob", "0", B)]
    out = [lab(60, 12, "peel", Gy), lab(160, 12, "assign", Gy)]
    for k, (n, c, col) in enumerate(steps):
        y = 20 + k * 22
        out.append(lab(40, y + 14, n, col, anchor="end", mono=True)); out.append(boxes(48, y, [c], w=24, h=20, size=12, hi={0: col}))
        out.append(lab(150, 20 + (3 - k) * 22 + 14, n, col, mono=True))
    out.append(arrow(110, 30, 110, 96, Gy))
    return pic(*out, h=110)


def bl_update():
    out = [lab(14, 18, "owner bits", anchor="start")]
    out.append(boxes(14, 26, ["0", "2", "1", "0", "1", "2", "0", "1"], w=22, h=20, size=12))
    out.append(lab(14, 70, "values: private", anchor="start"))
    out.append(boxes(14, 78, ["42", "7", "99", "31"], w=40, h=20, size=12, hi={1: B}))
    return pic(*out, h=104)


CUES = {
"floyd-sampling": [
    ("the-obvious-approaches", fs_obvious(), "Memory or draws for $k = 10$ of $n = 1000$: shuffling stores all $1000$, retrying draws about $14$ times at random, Floyd exactly $10$."),
    ("why-its-uniform", fs_uniform(), "All $3 \\times 4$ draws for $k = 2$ of $1..4$: each of the six $2$-subsets comes out exactly twice.", "Assume it holds for"),
    ("a-random-order-too", fs_order(), "The ordered variant: a repeated $t$ puts $j = 4$ right after it, a new one goes to the front."),
],
"cuckoo-hashing": [
    ("intuition", ck_kick(), "Inserting $x$ where $a$ lives: $x$ takes the slot and $a$ moves to its other home in $T_2$."),
],
"xor-filter": [
    ("intuition", xf_three(), "A key's three cells XOR to its fingerprint: $3 \\oplus 4 \\oplus 7 = 0$ here; a lookup reads just those three."),
    ("compared-with-bloom", xf_bloom(), "Bits per key at $\\varepsilon = 1/256$: $9.84$ for the xor filter, $11.5$ for a Bloom filter, about $15\\%$ less."),
],
"suffix-array": [
    ("searching", sa_search(), "Searching $banana$ for $ana$: the matching suffixes form one block of $SA$, at entries $3$ and $1$."),
    ("kasai", sa_kasai(), "The LCP of each suffix with the one above it: $0, 1, 3, 0, 0, 2$; in text order it drops by at most one each step."),
    ("applications", sa_apps(), "The largest LCP, $3$, is the longest repeat $ana$; distinct substrings are $21 - 6 = 15$."),
],
"perfect-hashing": [
    ("the-goal", ph_goal(), "A minimal perfect hash: each of the $n$ keys gets its own number in $0..n-1$, no gaps and no collisions."),
    ("lookup", ph_lookup(), "A key hashing to bit $6$ has index $3$: the count of ones before it.", "To find a key's index"),
],
"van-emde-boas": [
    ("successor", veb_succ(), "$\\text{succ}(5)$: its cluster $1$ has nothing larger, so ask the summary for the next non-empty cluster, $3$, and take its minimum $14$.", "If $x$ is less than the minimum"),
    ("the-min-trick", veb_min(), "The minimum $2$ lives only in the root's min field, not in cluster $0$, so an empty cluster takes a key in $O(1)$.", "The fix is that a node's minimum"),
    ("space-and-practice", veb_space(), "A full table for $32$-bit keys has $2^{32}$ cells; clusters made on demand cut it to $O(n \\log\\log U)$."),
],
"myers-bit-parallel": [
    ("differences-not-values", my_diffs(), "The column $4, 4, 3, 2, 1, 2, 3$ as differences; $P_v$ marks the $+1$s and $M_v$ the $-1$s.", "The blue column above"),
    ("approximate-search", my_search(), "With a free top row, the last-row score drops to $k = 1$ or below (dashed) wherever a near match ends."),
],
"lyndon-factorization": [
    ("duval", ly_duval(), "Duval on $mississippi$: $m \\cdot iss \\cdot iss \\cdot ipp \\cdot i$, non-increasing Lyndon words.", "On mississippi"),
    ("why-its-linear", ly_linear(), "Character comparisons against $n$: always under $4n$."),
],
"dancing-links": [
    ("intuition", dlx_unlink(), "Unlinking $B$: $A$ and $C$ now point past it, but $B$ still remembers both, so putting it back is two writes."),
],
"weighted-reservoir": [
    ("the-target", wr_target(), "Weights $5, 3, 2$: draw $A$ with chance $\\frac{5}{10}$, then $B$ or $C$ from what is left, $\\frac35$ and $\\frac25$."),
    ("skipping", wr_skip(), "A-ExpJ draws how much weight will pass before the next item enters, and skips everything until then."),
],
"patience-sorting": [
    ("why-piles-count-the-lis", ps_lis(), "Four piles, and following the pointers back from $7$ gives $2, 3, 6, 7$, one card from each pile.", "So the longest increasing subsequence"),
    ("finishing-the-sort", ps_merge(), "The pile tops are sorted stacks: a heap of four tops merges them into the sorted sequence."),
],
"ternary-search": [
    ("intuition", ts_intuition(), "With $f(m_1) < f(m_2)$ the peak cannot be left of $m_1$, so that third is dropped."),
],
"quotient-filter": [
    ("quotient-and-remainder", qf_split(), "Fingerprint $101\\,0110$: the quotient picks slot $5$, only the remainder is stored, and false positives run about $\\alpha/2^r$."),
    ("lookup", qf_lookup(), "Home $4$: walk back from slot $4$ to the cluster start, then count runs; the third run, at slot $6$, is home $4$'s.", "For home $4$ above"),
    ("why-it-matters", qf_matters(), "At $73\\%$ load with $8$-bit remainders the measured false-positive rate matched $\\alpha / 256 = 0.29\\%$.", "Clusters grow quickly"),
],
"t-digest": [
    ("intuition", td_clusters(), "Cluster sizes across the quantiles: tiny at both tails, where accuracy matters, large in the middle."),
    ("merging", td_merge(), "$100{,}000$ points summarised by about $60$ centroids, with rank error $0.002$.", "On $100{,}000$ points"),
],
"link-cut-tree": [
    ("intuition", lc_paths(), "The tree split into vertical paths: the red one from the root to $8$, and two more; each is kept in its own splay tree."),
    ("access", lc_access(), "access$(v)$: splay $v$, cut off what is below it, then splice its path into the parent path, up to the root.", "Every operation starts with"),
],
"bloomier-filter": [
    ("intuition", bl_cells(), "bob's value is $C[0] \\oplus C[4] \\oplus C[7] = 42$; a lookup never sees the key itself."),
    ("construction", bl_construction(), "Peel $cy, di, ann, bob$ by their private cells $1, 2, 3, 0$, then assign in reverse order.", "The construction is the peeling process"),
    ("updating-values", bl_update(), "The cells only record which of its three cells each key owns, $2$ bits; the values sit in a separate array and can change."),
],
}

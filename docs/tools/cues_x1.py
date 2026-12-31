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


CUES = {
"floyd-sampling": [
    ("the-obvious-approaches", fs_obvious(), "Memory or draws for $k = 10$ of $n = 1000$: shuffling stores all $1000$, retrying draws about $14$ times at random, Floyd exactly $10$."),
    ("why-its-uniform", fs_uniform(), "All $3 \\times 4$ draws for $k = 2$ of $1..4$: each of the six $2$-subsets comes out exactly twice.", "Assume it holds for"),
    ("a-random-order-too", fs_order(), "The ordered variant: a repeated $t$ puts $j = 4$ right after it, a new one goes to the front."),
],
"lyndon-factorization": [
    ("duval", ly_duval(), "Duval on $mississippi$: $m \\cdot iss \\cdot iss \\cdot ipp \\cdot i$, non-increasing Lyndon words.", "On mississippi"),
    ("why-its-linear", ly_linear(), "Character comparisons against $n$: always under $4n$."),
],
}

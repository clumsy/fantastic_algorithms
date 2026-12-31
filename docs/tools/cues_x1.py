"""More detailed margin cues, part X1: sections the first pass left without a picture (see cues.py, richlib.py)."""
import math, random
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot, Tex


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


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


CUES = {
}

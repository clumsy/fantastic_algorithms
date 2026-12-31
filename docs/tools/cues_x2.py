"""More detailed margin cues, part X2: sections the first pass left without a picture (see cues.py, richlib.py)."""
import math, random
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import Plain, C, L, R, P, T, W, plot, Tex


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- Burrows / misc helpers
def chain(words, y=20, w=None, cols=None):
    out = []; x = 10
    for k, wd in enumerate(words):
        wdt = len(wd) * 7.6 + 12
        c = (cols or [B] * len(words))[k]
        out.append(R(x, y, wdt, 22, fill=FILL.get(c, "white"), stroke=c, sw=1.2, rx=4)); out.append(T(x + wdt / 2, y + 15, wd, size=12, color=c, mono=True))
        x += wdt + 6
    return out


# ---------------------------------------------------------------- counting inversions
def ci_jump():
    # the halves 2 5 8 and 1 6 7: the 1 goes first
    w = 28
    out = [boxes(20, 46, ["2", "5", "8"], w=w, hi={0: Rd, 1: Rd, 2: Rd}), boxes(126, 46, ["1", "6", "7"], w=w, hi={0: B})]
    out.append(arc(126 + w / 2, 10, 44, h=40, color=B, arrow=True)); out.append(lab(76, 10, "1 goes first", B))
    out.append(lab(20 + 1.5 * w, 86, "front half")); out.append(lab(126 + 1.5 * w, 86, "back half"))
    out.append(lab(110, 108, "+3 wrong pairs", Rd))
    return pic(*out, h=114)


# ---------------------------------------------------------------- modular inverse
def mi_euclid():
    out = [lab(110, 12, "3x + 11y = 1")]
    rows_ = [("11", "0", "1"), ("3", "1", "0"), ("2", "−3", "1"), ("1", "4", "−1")]
    for k, (r, x, y) in enumerate(rows_):
        yy = 20 + k * 18
        col = Rd if k == 3 else None
        out.append(T(60, yy + 13, r, size=12, color=col)); out.append(T(110, yy + 13, x, size=12, color=B if k == 3 else None)); out.append(T(160, yy + 13, y, size=12, color=col))
    out.append(lab(110, 110, "3⁻¹ ≡ 4 (mod 11)", B))
    return pic(*out, h=116)


def mi_all():
    p = 11; inv = [0, 1]
    for i in range(2, p):
        inv.append((-(p // i) * inv[p % i]) % p)
    w = 18; x0 = 34
    out = [lab(x0 - 6, 23, "i", anchor="end"), boxes(x0, 8, [str(i) for i in range(1, p)], w=w, stroke="#ffffff", hi={2: G, 3: B}),
           lab(x0 - 6, 53, "i⁻¹", anchor="end"), boxes(x0, 38, [str(v) for v in inv[1:]], w=w, hi={2: G, 3: B})]
    out.append(lab(110, 82, "3 known, 4 next", B))
    return pic(*out, h=88)


# ---------------------------------------------------------------- Largest Rectangle in a Histogram
def lr_wait():
    # 3, 5 and 6 wait; the 1 comes, and the banner of the 5 ends on both sides at a lower house
    H, w, f = [3, 5, 6, 1], 34, 13; X = lambda i: 42 + i * w; out = []
    for i, v in enumerate(H): out += [R(X(i), 88 - v * f, w, v * f, fill="#eeeeee" if v != 1 else "#ffe2d9", stroke="#999999" if v != 1 else O), lab(X(i) + w / 2, 104, Plain(str(v)), O if v == 1 else Gy, size=14)]
    out += [R(X(1) + 1.5, 88 - 5 * f + 1.5, 2 * w - 3, 5 * f - 3, fill=LB, stroke=B, sw=2), lab(X(2), 62, "5 × 2", B, size=15)]
    return pic(*out, h=110)


CUES = {
"largest-rectangle": [
    ("intuition", lr_wait(), "The $1$ comes, and the $5$ is done. Its banner ends here on the right, and on the left at the $3$ that waits before it."),
],
"counting-inversions": [
    ("intuition", ci_jump(), "The $1$ jumps ahead of the three people still waiting in the front half. All three are larger."),
],
"modular-inverse": [
    ("one-inverse", mi_euclid(), "The same steps in a table: every row is $3x + 11y$. In the last one it is $1$, so $x = 4$ is the inverse of $3$.", "Euclid's way"),
    ("all-inverses-up-to-n", mi_all(), "All inverses on the clock with $11$ hours. The one of $4$ comes from the one of $3$, since $11 = 2 \\cdot 4 + 3$.", "Take $4$ on the clock"),
],
}

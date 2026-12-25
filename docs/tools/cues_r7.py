"""Detailed margin cues, part R7: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, heapq, itertools
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot, Plain


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- polygon area
def pa_ray():
    poly = [(0.1, 0.2), (0.9, 0.1), (0.7, 0.5), (0.95, 0.9), (0.3, 0.75), (0.45, 0.45)]
    X = lambda p: (14 + p[0] * 170, 8 + p[1] * 100)
    out = [P([X(p) for p in poly], color="black", w=1.5, close=True, fill="#eeeeee")]
    q = (0.2, 0.6); qx, qy = X(q)
    out.append(L(qx, qy, 212, qy, color=Rd, w=1.4, arrow=True))
    xs = []
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]
        if (a[1] > q[1]) != (b[1] > q[1]):
            t = (q[1] - a[1]) / (b[1] - a[1]); x = a[0] + t * (b[0] - a[0])
            if x > q[0]:
                xs.append(x)
    for x in xs:
        out.append(C(*X((x, q[1])), 3.4, fill=Rd, stroke=Rd))
    out.append(C(qx, qy, 3.5, fill=B, stroke=B))
    out.append(lab(qx - 6, qy + 4, "q", B, anchor="end")); out.append(lab(212, qy - 8, f"{len(xs)}: {'in' if len(xs) % 2 else 'out'}", Rd, anchor="end"))
    return pic(*out, h=116)


def pa_shoelace():
    poly = [(1, 0), (4, 1), (3, 4), (0, 3)]
    A2 = sum(poly[i][0] * poly[(i + 1) % 4][1] - poly[(i + 1) % 4][0] * poly[i][1] for i in range(4))
    s = 22; ox, oy = 56, 104
    X = lambda p: (ox + p[0] * s, oy - p[1] * s)
    out = []
    for i in range(5):
        out.append(L(ox, oy - i * s, ox + 4 * s, oy - i * s, color="#eeeeee", w=1)); out.append(L(ox + i * s, oy, ox + i * s, oy - 4 * s, color="#eeeeee", w=1))
    cols = [B, G, O, Pu]
    for i in range(4):
        a, b = poly[i], poly[(i + 1) % 4]
        out.append(P([X((0, 0)), X(a), X(b)], color=cols[i], w=1, fill=FILL[cols[i]], close=True))
    out.append(P([X(p) for p in poly], color="black", w=1.6, close=True))
    out.append(C(*X((0, 0)), 3, fill="black", stroke="black")); out.append(lab(ox - 5, oy + 1, "O", anchor="end"))
    for p in poly:
        x, y = X(p)
        out.append(lab(x + (8 if p[0] >= 2 else -8), y + (12 if p[1] < 2 else -4), f"({p[0]},{p[1]})", Gy, anchor="start" if p[0] >= 2 else "end"))
    out.append(lab(200, 30, f"A = {A2 / 2:g}", B, anchor="end"))
    return pic(*out, h=118)


# ---------------------------------------------------------------- rectangle union
def ru_tree():
    ys = [0, 1, 3, 4, 6]
    w = 40; x0 = 44
    out = [lab(x0 - 6, 22, "cover", anchor="end"), boxes(x0, 8, ["1", "0", "1", "0"], w=w, hi={0: B, 2: B}, sub=["0-1", "1-3", "3-4", "4-6"])]
    out.append(lab(x0, 74, "covered length", anchor="start")); out.append(lab(x0 + 4 * w, 74, "2", B, anchor="end"))
    out.append(brace(x0, x0 + 2 * w, 84, "node 0-3: 1", Gy))
    return pic(*out, h=106)


# ---------------------------------------------------------------- largest rectangle
def lr_grid():
    g = ["1011", "1111", "0111"]
    heights = [[0] * 4 for _ in range(3)]
    for i in range(3):
        for j in range(4):
            heights[i][j] = (heights[i - 1][j] + 1 if i else 1) if g[i][j] == "1" else 0
    s = 22; x0 = 22; out = []
    for i in range(3):
        for j in range(4):
            on = g[i][j] == "1"
            best = i in (1, 2) and j in (1, 2, 3)
            out.append(R(x0 + j * s, 10 + i * s, s, s, fill=LR if best else LB if on else "white", stroke=Rd if best else "#999999", sw=1.2 if best else 0.6))
            out.append(T(x0 + j * s + s / 2, 10 + i * s + 15, g[i][j], size=12, color=Rd if best else None))
    out.append(lab(x0 + 2 * s, 92, "grid"))
    hv = heights[2]
    bw = 22; hx = 130
    for j, v in enumerate(hv):
        col = Rd if j else Gy
        out.append(R(hx + j * bw, 76 - v * 20, bw - 3, v * 20, fill=LR if col == Rd else "#dddddd", stroke=col, sw=1))
        out.append(lab(hx + j * bw + (bw - 3) / 2, 90, str(v)))
    out.append(lab(hx + 2 * bw, 106, "row 3", Gy)); out.append(lab(x0 + 2 * s, 106, "area 6", Rd))
    return pic(*out, h=110)


# ---------------------------------------------------------------- Karatsuba
def kara_three():
    out = [lab(110, 14, "12 × 34")]
    rows_ = [("a·c", "1·3 = 3", B), ("b·d", "2·4 = 8", G), ("(a+b)(c+d)", "3·7 = 21", O)]
    for k, (n, v, c) in enumerate(rows_):
        y = 26 + k * 22
        out.append(lab(90, y + 14, n, c, anchor="end")); out.append(lab(100, y + 14, v, c, anchor="start"))
    out.append(lab(110, 108, "21 − 3 − 8 = 10", O))
    out.append(lab(110, 126, "300 + 100 + 8", Gy))
    return pic(*out, h=132)


# ---------------------------------------------------------------- FFT
def fft_roots():
    cx, cy, r = 60, 58, 42
    out = [C(cx, cy, r, fill="none", stroke="#cccccc", sw=1)]
    for k in range(8):
        t = 2 * math.pi * k / 8
        x, y = cx + r * math.cos(t), cy - r * math.sin(t)
        out.append(C(x, y, 4, fill=B, stroke=B))
        out.append(lab(cx + (r + 12) * math.cos(t), cy - (r + 12) * math.sin(t) + 4, str(k), B))
    cx2 = 180; r2 = 30
    out.append(C(cx2, cy, r2, fill="none", stroke="#cccccc", sw=1))
    for k in range(4):
        t = 2 * math.pi * k / 4
        out.append(C(cx2 + r2 * math.cos(t), cy - r2 * math.sin(t), 4, fill=Rd, stroke=Rd))
    out.append(arrow(118, 58, 144, 58, Gy)); out.append(lab(131, 50, "x²", Gy))
    out.append(lab(cx2, 106, "each twice", Rd))
    return pic(*out, h=122)


# ---------------------------------------------------------------- linear sieve
def ls_owner():
    n = 30; spf = [0] * (n + 1); primes = []
    for i in range(2, n + 1):
        if spf[i] == 0:
            spf[i] = i; primes.append(i)
        for p in primes:
            if p > spf[i] or i * p > n:
                break
            spf[i * p] = p
    cols = {2: B, 3: G, 5: O}
    w = 20; out = []
    for k, v in enumerate(range(2, 30)):
        r, c = divmod(k, 10)
        x, y = 10 + c * w, 8 + r * 24
        prime = spf[v] == v
        col = Rd if prime else cols.get(spf[v], Pu)
        out.append(R(x, y, w, 22, fill="white" if prime else FILL.get(col, "white"), stroke=Rd if prime else "#cccccc", sw=1.2 if prime else 0.6))
        out.append(T(x + w / 2, y + 15, str(v), size=12, color=Rd if prime else col))
    out.append(lab(10, 94, "2", B, anchor="start")); out.append(lab(30, 94, "3", G, anchor="start")); out.append(lab(50, 94, "5", O, anchor="start"))
    out.append(lab(212, 94, "primes", Rd, anchor="end"))
    return pic(*out, h=100)


# ---------------------------------------------------------------- Gauss-Jordan
def gj_identity():
    stages = [["2 1 5", "1 3 10"], ["1 .5 2.5", "0 2.5 7.5"], ["1 0 1", "0 1 3"]]
    out = []
    xs = [8, 80, 152]
    for k, (st, x) in enumerate(zip(stages, xs)):
        for i, rw in enumerate(st):
            items = rw.split()
            hi = {}
            if k == 2:
                hi = {i: B}
            out.append(boxes(x, 16 + i * 22, items, w=20, h=22, size=12, hi=hi, mono=False))
        if k:
            out.append(arrow(x - 10, 38, x - 2, 38, Gy))
    out.append(lab(182, 88, "x=1, y=3", B))
    return pic(*out, h=94)


def gj_pivot():
    m = [["1", "2", "1"], ["2", "1", "3"], ["−3", "1", "2"]]
    w = 28; x0 = 70; out = []
    for i, r in enumerate(m):
        out.append(lab(x0 - 8, 22 + i * 24, f"row {i}", Rd if i == 2 else Gy, anchor="end"))
        out.append(boxes(x0, 8 + i * 24, r, w=w, h=22, size=12, hi={0: Rd} if i == 2 else {}, mono=False))
    out.append(lab(x0 + 3 * w + 6, 74, "largest", Rd, anchor="start"))
    return pic(*out, h=84)


# ---------------------------------------------------------------- permutation rank
def prank():
    perm = [2, 0, 3, 1]
    used = []; digits = []
    for v in perm:
        digits.append(sum(1 for u in range(v) if u not in used)); used.append(v)
    facts = [6, 2, 1, 1]
    w = 34; x0 = 60
    out = [lab(x0 - 6, 23, "perm", anchor="end"), boxes(x0, 8, [str(v) for v in perm], w=w),
           lab(x0 - 6, 53, "smaller", anchor="end"), boxes(x0, 38, [str(d) for d in digits], w=w, hi={0: B, 2: B, 1: B}),
           lab(x0 - 6, 83, "× k!", anchor="end"), boxes(x0, 68, [str(f) for f in facts], w=w, size=12, stroke="#dddddd")]
    rank = sum(d * f for d, f in zip(digits, facts))
    out.append(lab(110, 112, f"rank {rank}", B))
    return pic(*out, h=118)


# ---------------------------------------------------------------- next permutation
def nextperm():
    a = [1, 3, 5, 4, 2]
    w = 30; x0 = rowx(5, w)
    out = [boxes(x0, 10, [str(v) for v in a], w=w, hi={1: Rd, 3: B}, fills={2: LG, 3: LB, 4: LG})]
    out.append(brace(x0 + 2 * w, x0 + 5 * w, 36, "falling", G))
    out.append(arc(x0 + 1.5 * w, x0 + 3.5 * w, 10, h=14, color=Rd, arrow=False))
    b = [1, 4, 2, 3, 5]
    out.append(boxes(x0, 70, [str(v) for v in b], w=w, hi={1: B}, fills={2: LG, 3: LG, 4: LG}))
    out.append(lab(x0 + 3.5 * w, 108, "reversed", G))
    return pic(*out, h=112)


# ---------------------------------------------------------------- meet in the middle
def mitm_halves():
    A = [3, 5]; Bv = [7, 2]
    sa = sorted({sum(c) for k in range(3) for c in itertools.combinations(A, k)})
    sb = sorted({sum(c) for k in range(3) for c in itertools.combinations(Bv, k)})
    t = 12
    w = 26; out = []
    out.append(lab(8, 23, "{3,5}", anchor="start")); out.append(boxes(60, 8, [str(v) for v in sa], w=w, hi={sa.index(3): B}))
    out.append(lab(8, 61, "{7,2}", anchor="start")); out.append(boxes(60, 46, [str(v) for v in sb], w=w, hi={sb.index(9): B}))
    out.append(lab(110, 96, "3 + 9 = 12", B))
    return pic(*out, h=102)


def mitm_pointers():
    A = [0, 3, 5, 8]; Bv = [9, 7, 2, 0]
    w = 28; x0 = 50
    out = [lab(x0 - 6, 31, "A ↑", anchor="end"), boxes(x0, 16, [str(v) for v in A], w=w, hi={1: B}),
           lab(x0 - 6, 69, "B ↓", anchor="end"), boxes(x0, 54, [str(v) for v in Bv], w=w, hi={1: B})]
    out.append(arrow(x0 + 1.5 * w, 8, x0 + 2.5 * w, 8, B)); out.append(arrow(x0 + 1.5 * w, 88, x0 + 2.5 * w, 88, B))
    out.append(lab(x0 + 4 * w + 6, 50, "≤ 11", Rd, anchor="start"))
    return pic(*out, h=96)


# ---------------------------------------------------------------- three partition
def tp_sums():
    nums = [3, 1, 1, 2, 2, 3]
    g = [B, B, G, O, O, G]
    w = 26; x0 = rowx(6, w)
    out = [boxes(x0, 10, [str(v) for v in nums], w=w, hi={i: g[i] for i in range(6)})]
    out.append(lab(40, 62, "4", B)); out.append(lab(110, 62, "4", G)); out.append(lab(180, 62, "4", O))
    out.append(lab(40, 78, "s₁", B)); out.append(lab(110, 78, "s₂", G)); out.append(lab(180, 78, "rest", O))
    return pic(*out, h=86)


# ---------------------------------------------------------------- LCA
def lca_lift():
    pts = [(110, 12), (80, 34), (140, 34), (64, 58), (96, 58), (48, 82), (80, 82), (36, 106), (60, 106)]
    par = {1: 0, 2: 0, 3: 1, 4: 1, 5: 3, 6: 3, 7: 5, 8: 5}
    out = []
    for c, p in par.items():
        out.append(edge(*pts[p], *pts[c], r=8, color="#999999"))
    for i, (x, y) in enumerate(pts):
        col = Rd if i in (7, 4) else B if i == 1 else "black"
        out.append(node(x, y, "", r=8, stroke=col))
    out.append(f'<path d="M{pts[7][0] + 9:.0f},{pts[7][1]:.0f} C110,100 110,70 {pts[3][0] + 9:.0f},{pts[3][1] + 4:.0f}" fill="none" stroke="red" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#cue-ar-red)"/>')
    out.append(lab(118, 92, "jump 2", Rd, anchor="start"))
    out.append(lab(pts[7][0] - 12, pts[7][1] + 4, "u", Rd, anchor="end")); out.append(lab(pts[4][0] + 12, pts[4][1] + 4, "v", Rd, anchor="start"))
    out.append(lab(pts[1][0] - 12, pts[1][1] - 2, "lca", B, anchor="end"))
    return pic(*out, h=118)


# ---------------------------------------------------------------- Huffman
def huff_merge():
    freq = {"a": 5, "b": 2, "r": 2, "c": 1, "d": 1}
    out = []
    steps = [(Plain("c1 d1 → 2"), Rd), (Plain("b2 r2 → 4"), Rd), ("2 4 → 6", Rd), (Plain("a5 6 → 11"), Rd)]
    out.append(boxes(rowx(5, 34), 8, ["a 5", "b 2", "r 2", "c 1", "d 1"], w=34, size=12, mono=False, hi={3: Rd, 4: Rd}))
    for k, (t, c) in enumerate(steps):
        out.append(lab(110, 52 + k * 17, t, c if k == 0 else Gy))
    return pic(*out, h=52 + 3 * 17 + 8)


def huff_entropy():
    return hbars([("H", 2.04, B), ("Huffman", 2.09, Rd)], line=3.04)


# ---------------------------------------------------------------- segment tree
def seg_blocks():
    n = 8; out = []
    W_ = 196; x0 = 12
    sel = {(3, 1), (2, 1), (2, 2), (3, 6)}
    for lv in range(4):
        cnt = 2 ** lv; bw = W_ / cnt
        for i in range(cnt):
            on = (lv, i) in sel
            out.append(R(x0 + i * bw + 1, 8 + lv * 24, bw - 2, 20, fill=LR if on else "white", stroke=Rd if on else "#bbbbbb", sw=1.4 if on else 0.6))
            if lv == 3:
                out.append(T(x0 + i * bw + bw / 2, 8 + lv * 24 + 15, str(i), size=12, color=Rd if on else Gy))
    out.append(lab(110, 116, "4 blocks", Rd))
    return pic(*out, h=120)


CUES = {
"polygon-area": [
    ("inside-or-outside", pa_ray(), "A ray from $q$ to the right crosses the boundary twice: even, so $q$, in the notch, is outside."),
    ("the-shoelace-formula", pa_shoelace(), "Triangles from the origin to each edge of $(1,0), (4,1), (3,4), (0,3)$; their signed areas add up to $A = 10$.", "For vertices"),
],
"rectangle-union": [
    ("the-covered-length", ru_tree(), "Elementary intervals $0$-$1$, $1$-$3$, $3$-$4$, $4$-$6$ with cover counts $1, 0, 1, 0$: the covered length is $1 + 1 = 2$."),
],
"largest-rectangle": [
    ("grids", lr_grid(), "At row $3$ the column heights are $0, 2, 3, 3$; that histogram's largest rectangle, $2 \\times 3 = 6$, is the all-ones block (red)."),
],
"karatsuba": [
    ("intuition", kara_three(), "$12 \\times 34$ with $a, b = 1, 2$ and $c, d = 3, 4$: three products, and the middle term $ad + bc = 21 - 3 - 8 = 10$."),
],
"fft": [
    ("values-instead-of-coefficients", fft_roots(), "Squaring the $8$th roots of unity gives the $4$th roots, each twice: two half-size problems."),
],
"linear-sieve": [
    ("intuition", ls_owner(), "Each composite in $2..29$ is coloured by its smallest prime factor, the one product that crosses it out; primes in red."),
],
"gauss-jordan": [
    ("intuition", gj_identity(), "$2x + y = 5$, $x + 3y = 10$: divide by the pivot, clear its column, repeat, until $x = 1$, $y = 3$ can be read off."),
    ("pivoting-and-rank", gj_pivot(), "Partial pivoting: in the first column row $2$ has the largest $|{-3}|$, so it becomes the pivot row.", "In floating point, dividing by a tiny pivot"),
],
"permutation-rank": [
    ("intuition", prank(), "$2, 0, 3, 1$: count unused smaller values at each place, $2, 0, 1, 0$, and weight them by $3!, 2!, 1!, 0!$: rank $13$."),
],
"next-permutation": [
    ("intuition", nextperm(), "$1, 3, 5, 4, 2$: the tail $5, 4, 2$ falls; swap the $3$ with $4$, the next larger in the tail, and reverse the tail: $1, 4, 2, 3, 5$."),
],
"meet-in-the-middle": [
    ("intuition", mitm_halves(), "Target $12$ from $3, 5, 7, 2$: the halves' subset sums are $0, 3, 5, 8$ and $0, 2, 7, 9$, and $3 + 9 = 12$."),
    ("variants", mitm_pointers(), "Closest to $11$ without going over: one pointer climbs $A$, the other descends $B$.", "Sorting both lists turns"),
],
"three-partition": [
    ("intuition", tp_sums(), "$3, 1, 1, 2, 2, 3$ into three groups of $4$: the table tracks only the pair $(s_1, s_2)$, and the third group is whatever is left."),
],
"lowest-common-ancestor": [
    ("intuition", lca_lift(), "$u$ is two levels deeper than $v$: a jump of $2$ brings them level, then both climb together to the LCA (blue)."),
],
"huffman-coding": [
    ("intuition", huff_merge(), "The letters of $abracadabra$: merge $c$ and $d$, then $b$ and $r$, then those two, then $a$; frequent $a$ stays near the root."),
    ("how-close-to-the-entropy", huff_entropy(), "For $abracadabra$: $H = 2.04$ bits per symbol, Huffman $2.09$, within one bit (dashed).", "Shannon's entropy"),
],
"segment-tree": [
    ("intuition", seg_blocks(), "The range $[1, 6]$ of $8$ elements is four stored blocks: $[1]$, $[2, 3]$, $[4, 5]$, $[6]$, at most two per level."),
],
}

"""Detailed margin cues, part R1: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, random
from richlib import (pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import C, L, R, P, T, W, plot, Tex


def zarr(s):
    n = len(s); z = [0] * n; z[0] = n; l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z


# ---------------------------------------------------------------- dynamic programming
def dp_fib():
    # the call tree of f(5), with the repeated f(3) and f(2) marked, and the table that answers each once
    nodes = {"5": (110, 16, "f5"), "4": (62, 50, "f4"), "3a": (158, 50, "f3", Rd), "3b": (34, 84, "f3", Rd),
             "2a": (90, 84, "f2", B), "2b": (136, 84, "f2", B), "1": (184, 84, "f1")}
    e = [("5", "4", None, "#999999"), ("5", "3a", None, "#999999"), ("4", "3b", None, "#999999"), ("4", "2a", None, "#999999"),
         ("3a", "2b", None, "#999999"), ("3a", "1", None, "#999999")]
    tbl, x0, w = row(108, ["1", "1", "2", "3", "5"], w=30, hi={2: Rd, 1: B}, sub=["f1", "f2", "f3", "f4", "f5"])
    g = net(nodes, e, 0, r=13)
    inner = g[g.index(">") + 1:g.rindex("</svg>")]
    return pic(inner, tbl, h=146)


def dp_robber():
    a = [2, 7, 9, 3, 1]; dp = []
    for i, v in enumerate(a):
        dp.append(max(dp[i - 1] if i else 0, (dp[i - 2] if i > 1 else 0) + v))
    w = 32; x0 = rowx(5, w) + 10
    out = [boxes(x0, 6, [str(v) for v in a], w=w, hi={2: B}), boxes(x0, 46, [str(v) for v in dp], w=w, hi={2: Rd, 1: Gy, 0: Gy}, fills={2: LR})]
    out.append(lab(x0 - 6, 21, "a", anchor="end")); out.append(lab(x0 - 6, 61, "dp", anchor="end"))
    out.append(arrow(x0 + 2.5 * w, 28, x0 + 2.5 * w, 44, B))
    out.append(arc(x0 + 0.5 * w, x0 + 2.4 * w, 68, h=16, color=G, up=False, arrow=True))
    out.append(arc(x0 + 1.5 * w, x0 + 2.6 * w, 68, h=8, color=Gy, up=False))
    out.append(lab(x0 + 0.9 * w, 98, "2 + 9", G)); out.append(lab(x0 + 3.3 * w, 98, "skip: 7", Gy))
    return pic(*out, h=104)


def dp_mask():
    out = [boxes(rowx(4, 34), 20, ["1", "0", "1", "1"], w=34, hi={0: B, 2: B, 3: Rd}, sub=["d", "c", "b", "a"])]
    out.append(lab(110, 12, "mask = 1011"))
    out.append(lab(110, 82, "done: a, b, d", B)); out.append(lab(110, 98, Tex("now at $a$"), Rd))
    return pic(*out, h=104)


def dp_digits():
    w = 30; x0 = 50
    out = [lab(x0 - 8, 21, "N", anchor="end"), boxes(x0, 6, ["3", "5", "2"], w=w),
           lab(x0 - 8, 55, "tight", Rd, anchor="end"), boxes(x0, 40, ["3", "5", "≤2"], w=w, hi={2: Rd}),
           lab(x0 - 8, 89, "free", B, anchor="end"), boxes(x0, 74, ["3", "4", "0-9"], w=w, hi={2: B}),
           lab(x0 + 3 * w + 8, 55, "capped", Rd, anchor="start"), lab(x0 + 3 * w + 8, 89, "any digit", B, anchor="start")]
    return pic(*out, h=102)


# ---------------------------------------------------------------- alias method
def alias_columns():
    cols = [[("a", .4, B), ("d", .6, Rd)], [("b", .8, G), ("c", .2, O)], [("c", 1.0, O)], [("d", 1.0, Rd)]]
    cwid, x0, top, H = 40, 22, 10, 90
    out = []
    for j, col in enumerate(cols):
        y = top + H
        for name, v, c in col:
            hgt = H * v; y -= hgt
            out.append(R(x0 + j * (cwid + 6), y, cwid, hgt, fill=FILL[c], stroke=c, sw=1.2))
            out.append(T(x0 + j * (cwid + 6) + cwid / 2, y + hgt / 2 + 5, f"{name} {v:g}".replace("0.", "."), size=12, color=c))
    out.append(L(x0 - 4, top, x0 + 4 * (cwid + 6) - 2, top, color=Gy, w=1, dash=True)); out.append(lab(x0 - 6, top + 4, "1", anchor="end"))
    return pic(*out, h=top + H + 8)


def alias_cumulative():
    cum = [0, .1, .3, .6, 1.0]; names = "abcd"; cols = [B, G, O, Rd]
    X = lambda v: 14 + v * 192
    out = []
    for i in range(4):
        out.append(R(X(cum[i]), 26, X(cum[i + 1]) - X(cum[i]), 22, fill=FILL[cols[i]], stroke=cols[i], sw=1.2))
        out.append(T((X(cum[i]) + X(cum[i + 1])) / 2, 41, names[i], size=12, color=cols[i]))
        out.append(lab(X(cum[i + 1]), 64, f"{cum[i + 1]:g}".replace("0.", ".")))
    out.append(lab(X(0), 64, "0"))
    out.append(arrow(X(.47), 8, X(.47), 24, Rd)); out.append(lab(X(.47) + 4, 12, "u = .47", Rd, anchor="start"))
    return pic(*out, h=72)


# ---------------------------------------------------------------- majority vote
def mv_intuition():
    votes = "ABACAAB"; cand = None; cnt = 0; cs = []
    for v in votes:
        if cnt == 0:
            cand, cnt = v, 1
        elif v == cand:
            cnt += 1
        else:
            cnt -= 1
        cs.append((cand if cnt else "·", cnt))
    w = 24; x0 = 50
    col = {"A": B, "B": Rd, "C": G}
    out = [boxes(x0, 8, list(votes), w=w, hi={i: col[v] for i, v in enumerate(votes)}),
           boxes(x0, 40, [f"{c}{n}" if n else "0" for c, n in cs], w=w, size=12, hi={i: col[c] for i, (c, n) in enumerate(cs) if n})]
    out.append(lab(x0 - 4, 24, "vote", anchor="end")); out.append(lab(x0 - 4, 56, "cand", anchor="end"))
    out.append(lab(x0 + 7 * w, 84, "A wins", B, anchor="end"))
    return pic(*out, h=88)


def mv_guarantee():
    seq = list("abcbaaebab")   # the post's example: k = 3, two counters
    k = 3; cnt = {}
    for x in seq:
        if x in cnt:
            cnt[x] += 1
        elif len(cnt) < k - 1:
            cnt[x] = 1
        else:
            for y in list(cnt):
                cnt[y] -= 1
                if cnt[y] == 0:
                    del cnt[y]
    vals, labs, hi = [], [], {}
    for c in "abc":
        vals += [seq.count(c), cnt.get(c, 0)]; labs += [c, ""]; hi[len(vals) - 1] = B
    return vbars(vals, hi=hi, labels=labs, h=100, top=4)


# ---------------------------------------------------------------- Morris counter
def morris_intuition():
    w = 30; x0 = 66
    C_ = ["0", "1", "2", "3", "4"]
    out = [lab(x0 - 6, 23, "C", anchor="end"), boxes(x0, 8, C_, w=w, hi={3: B}),
           lab(x0 - 6, 51, "bump", anchor="end"), boxes(x0, 36, ["1", "1/2", "1/4", "1/8", "1/16"], w=w, size=12, mono=False, hi={3: Rd}, stroke="#dddddd"),
           lab(x0 - 6, 79, "2ᶜ − 1", anchor="end"), boxes(x0, 64, ["0", "1", "3", "7", "15"], w=w, size=12, hi={3: B}, stroke="#dddddd")]
    return pic(*out, h=92)


def morris_bits():
    out = [lab(4, 20, "10⁹", anchor="start"), boxes(36, 8, [""] * 30, w=6, h=16, fills={i: LB for i in range(30)}), lab(214, 40, "30 bits", B, anchor="end"),
           lab(4, 70, "C = 30", anchor="start"), boxes(62, 56, list("11110"), w=20, h=20, hi={i: Rd for i in range(5)}), lab(214, 90, "5 bits", Rd, anchor="end")]
    return pic(*out, h=96)


def morris_runs():
    rnd = random.Random(7); runs = []
    for k in range(4):
        c, pts = 0, []
        for n in range(0, 61):
            if n and rnd.random() < 2 ** -c:
                c += 1
            pts.append((n, 2 ** c - 1))
        runs.append(pts)
    return plot(runs + [lambda n: n], 0, 60, y0=0, y1=70, colors=(Gy, Gy, Gy, Gy, Rd), h=96, labels=[(50, 40, "E = n", Rd)])


# ---------------------------------------------------------------- sparse set
def sparse_intuition():
    w = 20; x0 = 52
    sp = ["4", "6", "1", "1", "3", "0", "9", "2"]
    out = [lab(x0 - 4, 25, "sparse", anchor="end")]
    out.append(boxes(x0, 10, sp, w=w, hi={5: B, 2: B, 7: B, 3: Rd}, fills={0: "#eeeeee", 1: "#eeeeee", 4: "#eeeeee", 6: "#eeeeee"}, sub=[str(i) for i in range(8)]))
    d0 = rowx(3, w)
    out.append(boxes(d0, 74, ["5", "2", "7"], w=w, hi={0: B, 1: B, 2: B}, sub=["0", "1", "2"]))
    for x, i in ((5, 0), (2, 1), (7, 2)):
        out.append(L(x0 + x * w + w / 2, 47, d0 + i * w + w / 2, 72, color=B, w=1.2))
    out.append(L(x0 + 3 * w + w / 2, 47, d0 + 1 * w + w / 2 - 4, 72, color=Rd, w=1.2, dash=True))
    out.append(lab(d0 - 4, 89, "dense", anchor="end")); out.append(lab(d0 + 3 * w + 6, 89, "n = 3", anchor="start"))
    return pic(*out, h=110)


def sparse_bits():
    bits = [0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0]
    out = [boxes(rowx(16, 13), 10, [str(b) for b in bits], w=13, h=20, size=12, hi={i: B for i, b in enumerate(bits) if b})]
    out.append(lab(110, 50, "3 members", B)); out.append(lab(110, 66, "clear: 16 writes", Rd))
    return pic(*out, h=72)


# ---------------------------------------------------------------- rendezvous hashing
def rv_intuition():
    return vbars([71, 93, 40, 58], hi={1: Rd, 0: B}, labels=["A", "B", "C", "D"], h=110, top=100)


def rv_mod():
    w = 14; x0 = 46
    a = [str(k % 4) for k in range(12)]; b = [str(k % 3) for k in range(12)]
    moved = {k: Rd for k in range(12) if k % 4 != k % 3}
    out = [lab(x0 - 3, 23, "key", anchor="end"), boxes(x0, 10, [str(k) for k in range(12)], w=w, h=18, size=12, stroke="#ffffff", mono=False),
           lab(x0 - 3, 47, "mod 4", anchor="end"), boxes(x0, 34, a, w=w, h=18, size=12),
           lab(x0 - 3, 69, "mod 3", anchor="end"), boxes(x0, 56, b, w=w, h=18, size=12, hi=moved),
           lab(110, 94, f"{len(moved)} of 12 move", Rd)]
    return pic(*out, h=100)


def rv_ring():
    cx, cy, r = 110, 56, 40
    out = [C(cx, cy, r, fill="none", stroke="#999999", sw=1.2)]
    for name, t, col in (("A", -60, B), ("B", 60, "black"), ("C", 180, "black")):
        x, y = cx + r * math.cos(math.radians(t)), cy + r * math.sin(math.radians(t))
        out.append(node(x, y, name, stroke=col, r=10, size=12))
    kx, ky = cx + r * math.cos(math.radians(-130)), cy + r * math.sin(math.radians(-130))
    out.append(C(kx, ky, 4, fill=Rd, stroke=Rd)); out.append(lab(kx - 8, ky - 4, "k", Rd, anchor="end"))
    out.append(f'<path d="M{kx:.1f},{ky:.1f} A{r + 8},{r + 8} 0 0 1 {cx + (r + 8) * math.cos(math.radians(-68)):.1f},{cy + (r + 8) * math.sin(math.radians(-68)):.1f}" fill="none" stroke="red" stroke-width="1.5" marker-end="url(#cue-ar-red)"/>')
    return pic(*out, h=106)


# ---------------------------------------------------------------- bitap
def bitap_states():
    p, t = "abc", "ababc"; m = len(p)
    mask = {ch: sum(1 << j for j in range(m) if p[j] == ch) for ch in set(t)}
    D, cols = 0, []
    for ch in t:
        D = ((D << 1) | 1) & mask.get(ch, 0); cols.append(D)
    w, h, x0, y0 = 28, 22, 62, 22
    out = [lab(x0 - 30, 14, "text", anchor="middle")]
    for i, ch in enumerate(t):
        out.append(T(x0 + i * w + w / 2, 15, ch, size=13, mono=True))
    for j in range(m):
        out.append(T(x0 - 30, y0 + j * h + 15, p[:j + 1], size=12, color=Gy, mono=True))
        for i in range(len(t)):
            on = cols[i] >> j & 1
            full = on and j == m - 1
            out.append(R(x0 + i * w, y0 + j * h, w, h, fill=LR if full else LB if on else "white", stroke=Rd if full else B if on else "#cccccc", sw=1.6 if on else 0.6))
            out.append(T(x0 + i * w + w / 2, y0 + j * h + 15, str(on), size=12, color=Rd if full else B if on else Gy, mono=True))
    out.append(lab(x0 + 4.5 * w, y0 + 3 * h + 16, "match", Rd))
    return pic(*out, h=y0 + 3 * h + 22)


# ---------------------------------------------------------------- Sattolo
def _ring_perm(cx, cy, perm, r=34, col=B):
    n = len(perm); out = []
    pos = [(cx + r * math.cos(2 * math.pi * k / n - math.pi / 2), cy + r * math.sin(2 * math.pi * k / n - math.pi / 2)) for k in range(n)]
    for i, j in enumerate(perm):
        if i == j:
            x, y = pos[i]
            out.append(f'<circle cx="{x:.1f}" cy="{y - 15:.1f}" r="6" fill="none" stroke="red" stroke-width="1.5"/>')
        else:
            out.append(edge(*pos[i], *pos[j], r=10, color=col, arrow=True, w=1.4))
    for i, (x, y) in enumerate(pos):
        out.append(node(x, y, str(i), r=10, size=12, stroke=Rd if perm[i] == i else "black"))
    return "".join(out)


def sattolo_pair():
    fy = [2, 1, 0, 4, 3]          # a Fisher-Yates outcome: a fixed point and two swaps
    sat = [3, 4, 0, 1, 2]         # Sattolo: one cycle 0 -> 3 -> 1 -> 4 -> 2 -> 0
    return pic(_ring_perm(55, 56, fy, col=Gy), _ring_perm(165, 56, sat), lab(55, 116, "Fisher-Yates"), lab(165, 116, "Sattolo", B), h=122)


# ---------------------------------------------------------------- Floyd sampling
def floyd_rows():
    w = 17; x0 = 36; out = []
    steps = [(8, 5, None), (9, 5, 9), (10, 2, None)]
    chosen = set()
    for k, (j, t, alt) in enumerate(steps):
        y = 8 + k * 34
        hi, fills = {}, {}
        for c in chosen:
            fills[c - 1] = "#eeeeee"
        if alt:
            hi[t - 1] = Rd; hi[alt - 1] = G
        else:
            hi[t - 1] = B
        out.append(lab(x0 - 4, y + 15, Tex(f"$j{{=}}{j}$"), anchor="end"))
        out.append(boxes(x0, y, [str(v) for v in range(1, j + 1)], w=w, h=20, size=12, hi=hi, fills=fills))
        chosen.add(alt or t)
    
    return pic(*out, h=8 + 3 * 34)


# ---------------------------------------------------------------- Welford
def welford_run():
    xs = [4, 7, 13, 16]; means = [4, 5.5, 8, 10]
    X = lambda i: 40 + i * 48; Y = lambda v: 100 - v * 5.2
    out = [L(20, Y(0), 210, Y(0), color="#999999", w=1)]
    for i, (x, m) in enumerate(zip(xs, means)):
        out.append(C(X(i), Y(x), 4, fill="black", stroke="black")); out.append(lab(X(i) - 8, Y(x) + 4, str(x), "black", anchor="end"))
        out.append(L(X(i) - 14, Y(m), X(i) + 14, Y(m), color=Rd, w=2.2)); out.append(lab(X(i) + 4, Y(m) + 15, f"{m:g}", Rd, anchor="start"))
        if i:
            out.append(L(X(i - 1) + 14, Y(means[i - 1]), X(i) - 14, Y(m), color=Rd, w=1, dash=True))
    out.append(lab(16, 16, "M₂ = 90", B, anchor="start"))
    return pic(*out, h=106)


def welford_merge():
    X = lambda v: 14 + (v - 2) * 12.5
    out = [L(10, 50, 212, 50, color="#999999", w=1)]
    for v, c in ((4, B), (7, B), (13, G), (16, G)):
        out.append(C(X(v), 50, 4.5, fill=c, stroke=c)); out.append(lab(X(v), 68, str(v)))
    for m, c in ((5.5, B), (14.5, G)):
        out.append(L(X(m), 36, X(m), 58, color=c, w=2)); out.append(lab(X(m), 30, f"{m:g}", c))
    out.append(arrow(X(5.5) + 2, 16, X(14.5) - 2, 16, Rd)); out.append(lab(X(10), 12, "δ = 9", Rd))
    out.append(lab(X(5.5), 88, "M₂ = 4.5", B)); out.append(lab(X(14.5), 88, "M₂ = 4.5", G))
    return pic(*out, h=94)


# ---------------------------------------------------------------- timing wheels
def tw_wheels():
    w = 20; x0 = 54
    out = [lab(x0 - 4, 33, "level 0", anchor="end"), boxes(x0, 18, [str(i) for i in range(8)], w=w, h=22, size=12, hi={4: B, 5: Rd}, fills={4: LB, 5: "white"}),
           lab(x0 - 4, 89, "level 1", anchor="end"), boxes(x0, 74, [str(i) for i in range(8)], w=w, h=22, size=12, hi={2: B, 3: Rd})]
    out.append(arrow(x0 + 4.5 * w, 4, x0 + 4.5 * w, 16, B)); out.append(lab(x0 + 4.5 * w - 6, 11, "now 20", B, anchor="end"))
    out.append(lab(x0 + 3.5 * w, 112, "B: 29", Rd))
    out.append(arrow(x0 + 3.5 * w, 72, x0 + 5.4 * w, 43, Rd)); out.append(lab(x0 + 5.2 * w, 62, "at 24", Rd, anchor="start"))
    return pic(*out, h=118)


def tw_cancelled():
    out = [L(14, 60, 206, 60, color="#999999", w=1)]
    xs = [(30, 1), (52, 0), (70, 0), (92, 0), (118, 1), (140, 0), (166, 0), (190, 0)]
    for x, fire in xs:
        out.append(L(x, 60, x, 34, color=Rd if fire else "#999999", w=1.6))
        out.append(lab(x, 28, "fire" if fire else "✗", Rd if fire else Gy, size=12))
    out.append(lab(110, 80, "time →")); out.append(lab(110, 12, "6 of 8 cancelled", Gy))
    return pic(*out, h=86)


# ---------------------------------------------------------------- count-min
def cm_grid():
    rows_ = [[3, 7, 0, 2, 5, 1], [5, 1, 4, 0, 2, 6], [0, 2, 9, 3, 1, 4]]
    at = [1, 0, 2]
    w, h, x0, y0 = 26, 22, 42, 8
    out = []
    for r, vals in enumerate(rows_):
        out.append(lab(x0 - 6, y0 + r * h + 15, f"h{'₁₂₃'[r]}", anchor="end"))
        hi = {at[r]: Rd if vals[at[r]] == 5 else B}
        out.append(boxes(x0, y0 + r * h, [str(v) for v in vals], w=w, h=h, size=12, hi=hi))
    out.append(lab(x0 + 3 * w, y0 + 3 * h + 18, "min(7,5,9) = 5", Rd))
    return pic(*out, h=y0 + 3 * h + 24)


def cm_conservative():
    w = 30; x0 = 84
    out = [lab(x0 - 8, 23, "before", anchor="end"), boxes(x0, 8, ["3", "5", "4"], w=w),
           lab(x0 - 8, 57, "plain +2", anchor="end"), boxes(x0, 42, ["5", "7", "6"], w=w, hi={1: Gy, 2: Gy}),
           lab(x0 - 8, 91, "conserv.", B, anchor="end"), boxes(x0, 76, ["5", "5", "5"], w=w, hi={0: B, 1: B, 2: B})]
    return pic(*out, h=104)


# ---------------------------------------------------------------- Z-Algorithm
def z_copy():
    # five letters agree from place 3 on: place 4 is like place 1
    out = [boxes(12, 34, list("abcabcabd"), w=22, h=24, size=14, mono=False, hi={k: B for k in range(3, 8)})]
    out += [lab(12 + 22 * k + 11, 74, str(k), Gy) for k in range(9)]
    out += [arc(12 + 22 * 4 + 11, 12 + 22 * 1 + 11, 32, h=20, color=Rd, arrow=True), lab(12 + 22 * 5.5, 96, "the copy", B)]
    return pic(*out, h=102)


def z_word():
    # abc in front of xabcab: 3 at place 5
    w = 20; out = [boxes(10, 14, list("abc$xabcab"), w=w, h=24, size=14, mono=False, hi={5: Rd, 6: Rd, 7: Rd})]
    out += [boxes(10, 46, ["", "0", "0", "0", "0", "3", "0", "0", "2", "0"], w=w, h=24, size=13, mono=False, hi={5: Rd})]
    return pic(*out, lab(120, 90, "found", Rd), h=96)


# ---------------------------------------------------------------- Knuth-Morris-Pratt
def kmp_too_far():
    # keep three, not one: pushed by four the word is jumped over
    out = []; w = 21; x0 = 14
    for y, sh, keep, col, t in ((36, 2, 3, B, "keep 3"), (70, 4, 1, Rd, "keep 1")):
        for j, ch in enumerate("ananas"): out += [R(x0 + (sh + j) * w, y, w, 24, fill=(LB if col == B else LR) if j < keep else "white", stroke=col if j < keep else "#999999"), lab(x0 + (sh + j) * w + w / 2, y + 17, ch, "black" if sh + j < 8 else Gy, size=14)]
    out += [R(x0 + j * w, 6, w, 24, fill="white", stroke="black") for j in range(8)] + [lab(x0 + j * w + w / 2, 23, ch, "black", size=14) for j, ch in enumerate("anananas")]
    return pic(*out, lab(66, 116, "by two: found", B), lab(166, 116, "by four: too far", Rd), h=122)


def kmp_self():
    # the word below itself, one place to the right: from anan to anana
    out = []; w = 28; x0 = 26
    out += [boxes(x0, 10, list("anana"), w=w, h=26, size=15, mono=False, hi={2: B, 3: B, 4: Rd}), boxes(x0 + 2 * w, 44, list("ana"), w=w, h=26, size=15, mono=False, hi={0: B, 1: B, 2: Rd})]
    return pic(*out, lab(x0 + 3 * w, 92, "2 fit, now 3", B), h=98)


# ---------------------------------------------------------------- Reservoir Sampling
def res_die():
    # number 5 with three chairs: a die with five sides, three of them lead to a chair
    out = [boxes(40, 14, ["1", "2", "3", "4", "5"], w=28, h=26, size=15, mono=False, hi={0: B, 1: B, 2: B})]
    out.append(lab(110, 60, "five sides", Gy))
    out += [boxes(54, 76, ["a", "d", "c"], w=34, h=26, size=15, mono=False), lab(166, 94, "chairs", Gy, anchor="start")]
    return pic(*out, h=108)


CUES = {
"reservoir-sampling": [
    ("intuition", res_die(), "The fifth person rolls. With $1$, $2$ or $3$ she takes that chair, with $4$ or $5$ she has to go."),
],
"kmp": [
    ("intuition", kmp_too_far(), "Pushed by two, the word is found. Pushed by four, a letter still fits, but you have jumped over it."),
    ("computing-pi", kmp_self(), "The word below itself. After anan two letters fit, and with the next a it is three.", "For anan you know that two letters are kept"),
],
"z-algorithm": [
    ("intuition", z_copy(), "The blue letters are a copy of the beginning. So place $4$ is like place $1$, and you needn't look."),
    ("pattern-search", z_word(), "The word stands in front. Where the number is $3$, all of its letters agree.", "At each place where three letters agree"),
],
"dynamic-programming": [
    ("intuition", dp_fib(), "The calls for $f(5)$ ask for $f(3)$ twice and $f(2)$ three times; the table answers each once."),
    ("the-recipe", dp_robber(), "Houses $2, 7, 9, 3, 1$: the state $dp_i$ is the best total so far, $dp_i = \\max(dp_{i-1},\\ dp_{i-2} + a_i)$.", "The first question is the hard one"),
    ("subsets-and-digits", dp_mask(), "$dp[\\text{mask}][v]$: which cities are done, and where we stand; not the order.", "Bitmask DP."),
    ("subsets-and-digits", dp_digits(), "Counting up to $N = 352$: a prefix equal to $N$'s caps the next digit; one below it frees the rest.", "Digit DP."),
],
"alias-method": [
    ("intuition", alias_columns(), "$p = (.1, .2, .3, .4)$ scaled by $4$: every column of height $1$ holds at most two outcomes."),
    ("the-problem", alias_cumulative(), "Cumulative sums: $u = .47$ falls in $c$'s interval, found by binary search in $O(\\log n)$.", "The usual approach builds"),
],
"majority-vote": [
    ("intuition", mv_intuition(), "One candidate and a counter: each differing vote cancels one, and $A$ is what survives."),
    ("guarantees", mv_guarantee(), "On $abcbaaebab$ with $k = 3$: gray the true counts, blue the counters; each falls short by at most the number of decrement steps, here $2 \\le n/k$.", "Each decrement step throws away"),
],
"morris-counter": [
    ("intuition", morris_intuition(), "Store only $C$; bump it with chance $2^{-C}$; the estimate is $2^C - 1$."),
    ("counting-the-exponent", morris_bits(), "A billion needs $30$ bits; its exponent $30 = 11110_2$ needs $5$.", "An exact counter that reaches"),
    ("why-its-unbiased", morris_runs(), "Four runs of $2^{C_n} - 1$ against $n$: each is jumpy, their expectation is the red line.", "Each event adds exactly"),
],
"sparse-set": [
    ("intuition", sparse_intuition(), "$x$ is a member when $dense[sparse[x]] = x$; the garbage at $3$ points at slot $1$, which holds $2$, so $3$ is not."),
    ("bit-vectors", sparse_bits(), "A bit vector of $U = 16$ holds three members, but clearing it touches all $16$ bits.", "The usual set of small integers"),
],
"rendezvous-hashing": [
    ("intuition", rv_intuition(), "Scores $h(\\text{server}, k)$ for one key: $B$ wins with $93$; if $B$ leaves, $A$ takes over and no other key moves."),
    ("the-problem", rv_mod(), "Keys $0..11$ under $h \\bmod 4$ and then $h \\bmod 3$: the red ones move.", "The trouble starts when"),
    ("compared-with-consistent-hashing", rv_ring(), "Consistent hashing: key $k$ walks clockwise round the ring to server $A$.", "Consistent hashing places servers"),
],
"bitap": [
    ("intuition", bitap_states(), "Pattern $abc$ over text $ababc$: bit $j$ of a column says the last $j + 1$ characters match $p_0..p_j$; one shift and one AND per column."),
],
"sattolo": [
    ("intuition", sattolo_pair(), "Fisher-Yates may leave $1$ in place and split into cycles; Sattolo's $0 \\to 3 \\to 1 \\to 4 \\to 2 \\to 0$ is always one cycle."),
],
"floyd-sampling": [
    ("intuition", floyd_rows(), "$k = 3$ from $1..10$: at $j = 9$ the draw $5$ is taken, so the newest number, $9$, goes in instead."),
],
"welford": [
    ("intuition", welford_run(), "Values $4, 7, 13, 16$: the mean steps $4, 5.5, 8, 10$ and $M_2$ grows by $(x - \\bar x_{\\text{old}})(x - \\bar x_{\\text{new}})$."),
    ("merging", welford_merge(), "$M_2 = 4.5 + 4.5 + \\delta^2 n_a n_b / n = 90$: the spread within each group plus the spread between them.", "The last term is the spread"),
],
"timing-wheels": [
    ("intuition", tw_wheels(), "Now $20 = (2, 4)_8$; timer B, due at $29 = (3, 5)_8$, waits in level-1 slot $3$ and drops to level-0 slot $5$ at $24$."),
    ("the-problem", tw_cancelled(), "Most timers are cancelled before they fire, so adding and cancelling must be $O(1)$.", "A network server may have"),
],
"count-min": [
    ("intuition", cm_grid(), "Item $x$ reads one counter per row, $7, 5, 9$; collisions only add, so the minimum $5$ is closest to its count."),
    ("conservative-update", cm_conservative(), "Adding $2$ to counters $3, 5, 4$: a plain update gives $5, 7, 6$; a conservative one raises them only to $\\min + 2 = 5$.", "A cheap improvement"),
],
}

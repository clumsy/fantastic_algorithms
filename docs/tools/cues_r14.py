"""Detailed margin cues, part R14: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, random
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import Plain, C, L, R, P, T, W, plot, Tex


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- Lamport
def lam_sign():
    bits = "1011"
    w = 30; x0 = 60
    out = [lab(x0 - 6, 23, "bit", anchor="end"), boxes(x0, 8, list(bits), w=w)]
    for row_, nm in ((0, "s⁰"), (1, "s¹")):
        y = 40 + row_ * 26
        out.append(lab(x0 - 6, y + 15, nm, anchor="end"))
        out.append(boxes(x0, y, ["" for _ in bits], w=w, h=22, fills={i: (LB if int(b) == row_ else "#eeeeee") for i, b in enumerate(bits)},
                         hi={i: B for i, b in enumerate(bits) if int(b) == row_}))
    out.append(lab(110, 108, "reveal blue", B))
    return pic(*out, h=112)


def lam_merkle():
    out = []
    for k in range(4):
        x = 30 + k * 50
        col = Rd if k == 2 else "#999999"
        out.append(R(x - 14, 76, 28, 18, fill=LR if k == 2 else "white", stroke=col, sw=1.2)); out.append(lab(x, 108, f"pk{k}", Rd if k == 2 else Gy))
    for k in range(2):
        x = 55 + k * 100
        out.append(R(x - 14, 42, 28, 18, fill=LB if k == 0 else "white", stroke=B if k == 0 else Rd, sw=1.2))
    out.append(R(91, 8, 28, 18, fill="white", stroke=Rd, sw=1.4)); out.append(lab(126, 22, "root", Rd, anchor="start"))
    for a, b in (((30, 76), (55, 60)), ((80, 76), (55, 60)), ((130, 76), (155, 60)), ((180, 76), (155, 60)), ((55, 42), (105, 26)), ((155, 42), (105, 26))):
        out.append(L(*a, *b, color="#bbbbbb", w=1))
    out.append(R(166, 76, 28, 18, fill=LB, stroke=B, sw=1.2))
    return pic(*out, h=112)


# ---------------------------------------------------------------- Diffie-Hellman
def dh_mitm():
    p = {"A": (20, 50), "M": (110, 50), "B": (200, 50)}
    out = [arrow(32, 44, 98, 44, B), arrow(98, 56, 32, 56, Rd), arrow(122, 44, 188, 44, Rd), arrow(188, 56, 122, 56, G)]
    for k, (x, y) in p.items():
        out.append(node(x, y, k, r=12, stroke=Rd if k == "M" else "black"))
    out.append(lab(65, 80, "key 1", Rd)); out.append(lab(155, 80, "key 2", Rd))
    return pic(*out, h=88)


# ---------------------------------------------------------------- RSA
def rsa_there():
    n, e, d, m = 33, 3, 7, 4; c = pow(m, e, n); assert (c, pow(c, d, n)) == (31, 4)
    out = [boxes(20, 36, [str(m)], w=40, h=24, hi={0: B}), boxes(160, 36, [str(c)], w=44, h=24, hi={0: Rd})]
    out += [arc(40, 182, 36, h=22, color=Rd, arrow=True), lab(110, 38, Plain("power 3"), Rd)]
    out += [arc(182, 40, 60, h=22, color=B, arrow=True, up=False), lab(110, 68, Plain("power 7"), B)]
    return pic(*out, h=90)


def rsa_rounds():
    # divided by 3 the powers of 2 come round every 2 steps, divided by 11 every 10
    assert [k for k in range(1, 11) if pow(2, k, 3) == 1] == [2, 4, 6, 8, 10] and [k for k in range(1, 11) if pow(2, k, 11) == 1] == [10]
    x0, s, y, out = 15, 19, 46, []
    out.append(lab(110, 14, Plain("divided by 3"), B))
    out += [arc(x0 + k * s, x0 + (k + 2) * s, y - 4, h=20, color=B, arrow=True) for k in range(0, 10, 2)]
    out += [C(x0 + k * s, y, 2.5, fill="black", stroke="none") for k in range(11)]
    out += [arc(x0, x0 + 10 * s, y + 4, h=30, color=G, arrow=True, up=False), lab(110, 92, Plain("divided by 11"), G)]
    return pic(*out, h=98)


def rsa_halves():
    assert (31 % 3, 31 % 11, pow(31 % 3, 7, 3), pow(31 % 11, 7, 11), 4 % 3, 4 % 11) == (1, 9, 1, 4, 1, 4)
    out = [boxes(4, 40, ["31"], w=34, h=24, hi={0: Rd}), boxes(182, 40, ["4"], w=34, h=24, hi={0: B})]
    for y, a, b, col in ((18, "1", "1", B), (62, "9", "4", G)):
        out += [boxes(68, y, [a], w=26, h=24, hi={0: col}), boxes(126, y, [b], w=26, h=24, hi={0: col})]
        out += [arrow(40, 52, 65, y + 12), arrow(96, y + 12, 123, y + 12, col), arrow(154, y + 12, 179, 52)]
    out += [lab(110, 11, Plain("divided by 3"), B), lab(110, 101, Plain("divided by 11"), G)]
    return pic(*out, h=107)


# ---------------------------------------------------------------- Shamir
def sh_line():
    f = lambda x: 5 + 3 * x
    out = inner(plot([f], 0, 4, y0=0, y1=18, h=104, colors=(B,), dots=[(0, 5, Rd), (1, 8, B), (2, 11, B), (3, 14, B)]))
    X = lambda v: 12 + v / 4 * 196; Y = lambda v: 94 - v / 18 * 84
    return pic(out, lab(X(0) + 2, Y(5) + 17, "secret 5", Rd, anchor="start"), lab(X(1) + 4, Y(8) + 16, "(1,8)", B, anchor="start"),
               lab(X(3) - 6, Y(14) - 6, "(3,14)", B, anchor="end"), h=108)


def sh_one():
    # Ann's 8 at place 1 on the clock with 11 hours: one step for every secret
    w, x0 = 17, 30
    out = [lab(110, 12, "secret"), boxes(x0, 18, [str(s) for s in range(11)], w=w, h=20, size=12, hi={5: Rd}),
           lab(110, 56, "step of the line"), boxes(x0, 62, [str((8 - s) % 11) for s in range(11)], w=w, h=20, size=12, hi={5: Rd})]
    out.append(lab(110, 100, "all fit Ann's 8", B))
    return pic(*out, h=106)


def sh_rule():
    # the parabola that is 1 at place 1 and 0 at places 2 and 3 starts at 3
    f = lambda x: (x - 2) * (x - 3) / 2
    out = inner(plot([f], 0, 3.6, y0=-0.6, y1=3.4, h=104, colors=(B,), dots=[(0, 3, Rd), (1, 1, B), (2, 0, B), (3, 0, B)]))
    X = lambda v: 12 + v / 3.6 * 196; Y = lambda v: 94 - (v + 0.6) / 4 * 84
    return pic(out, lab(X(0) + 8, Y(3) + 4, "starts at 3", Rd, anchor="start"), lab(X(1) + 7, Y(1) - 2, "1", B, anchor="start"),
               lab(X(2), Y(0) - 8, "0", B), lab(X(3), Y(0) - 8, "0", B), h=108)


# ---------------------------------------------------------------- X25519
def x_ladder():
    bits = "1101"
    out = [lab(110, 12, "k = 13 = 1101₂")]
    r0, r1 = 1, 2
    steps = []
    for b in bits[1:]:
        if b == "1":
            r0, r1 = r0 + r1, 2 * r1
        else:
            r0, r1 = 2 * r0, r0 + r1
        steps.append((b, r0, r1))
    w = 46; x0 = 40
    out.append(lab(x0 - 3, 37, Tex("$R_0,\\!R_1$"), anchor="end")); out.append(boxes(x0, 22, ["1,2"] + [f"{a},{c}" for _, a, c in steps], w=w, h=22, size=12, mono=False, hi={3: B}))
    for i, (b, _, _) in enumerate(steps):
        out.append(lab(x0 + (i + 1) * w + w / 2, 62, f"bit {b}", Gy))
    out.append(lab(110, 84, "add + double", B))
    return pic(*out, h=90)


def x_curve():
    A = -1.0
    f = lambda x: x ** 3 - 1.2 * x + 1.1
    xs = [i / 100 for i in range(-140, 160)]
    up = [(x, math.sqrt(f(x)) if f(x) >= 0 else None) for x in xs]; dn = [(x, -math.sqrt(f(x)) if f(x) >= 0 else None) for x in xs]
    out = inner(plot([up, dn], -1.5, 1.6, y0=-2.2, y1=2.2, h=110, colors=(B, B), axis=False))
    return pic(out, lab(200, 20, "y² = x³ + …", B, anchor="end"), h=110)


# ---------------------------------------------------------------- ChaCha20
def cc_state():
    labels = [["c", "c", "c", "c"], ["k", "k", "k", "k"], ["k", "k", "k", "k"], ["#", "n", "n", "n"]]
    cols = {"c": Gy, "k": B, "#": O, "n": G}
    s = 26; x0, y0 = 20, 8; out = []
    for i in range(4):
        for j in range(4):
            t = labels[i][j]
            out.append(R(x0 + j * s, y0 + i * s, s, s, fill=FILL.get(cols[t], "white"), stroke=cols[t], sw=1))
            out.append(T(x0 + j * s + s / 2, y0 + i * s + 17, t, size=12, color=cols[t]))
    for k, (nm, col) in enumerate((("const", Gy), ("key", B), ("counter", O), ("nonce", G))):
        out.append(lab(x0 + 4 * s + 14, y0 + 16 + k * 22, nm, col, anchor="start"))
    return pic(*out, h=y0 + 4 * s + 6)


def cc_rounds():
    s = 22; out = []
    for k, (title, idx) in enumerate((("column", [0, 4, 8, 12]), ("diagonal", [0, 5, 10, 15]))):
        x0 = 14 + k * 108; y0 = 8
        for i in range(16):
            r_, c = divmod(i, 4)
            on = i in idx
            out.append(R(x0 + c * s, y0 + r_ * s, s, s, fill=LR if on else "white", stroke=Rd if on else "#cccccc", sw=1.2 if on else 0.6))
        out.append(lab(x0 + 2 * s, y0 + 4 * s + 16, title, Rd))
    return pic(*out, h=8 + 4 * 22 + 22)


def cc_nonce():
    w = 15; x0 = 77
    a = "01101001"; b = "11000111"
    x = "".join("1" if p != q else "0" for p, q in zip(a, b))
    out = [lab(x0 - 6, 21, "c₁ = p₁⊕K", anchor="end"), boxes(x0, 8, list(a), w=w, h=20, size=12),
           lab(x0 - 6, 45, "c₂ = p₂⊕K", anchor="end"), boxes(x0, 32, list(b), w=w, h=20, size=12),
           lab(x0 - 6, 75, "c₁⊕c₂", Rd, anchor="end"), boxes(x0, 62, list(x), w=w, h=20, size=12, hi={i: Rd for i in range(8)})]
    out.append(lab(110, 100, "= p₁ ⊕ p₂", Rd))
    return pic(*out, h=106)


# ---------------------------------------------------------------- binary search
def bs_versions():
    # twelve versions: 0 to 4 work, 5 to 11 crash
    w = 17; x0 = rowx(12, w)
    out = [boxes(x0, 12, [str(i) for i in range(12)], w=w, h=22, size=12, hi={i: B if i < 5 else Rd for i in range(12)})]
    out += [lab(x0 + 2.5 * w, 54, "work", B), lab(x0 + 8.5 * w, 54, "crash", Rd)]
    return pic(*out, h=60)


def bs_borders():
    # after the tests of 6 and 3: lo = 4, hi = 6, and 4 and 5 are open
    w = 17; x0 = rowx(12, w); lo, hi = 0, 12
    for mid in (6, 3):
        assert mid == lo + (hi - lo) // 2
        if mid >= 5: hi = mid
        else: lo = mid + 1
    assert (lo, hi) == (4, 6)
    out = [boxes(x0, 10, [str(i) for i in range(12)], w=w, h=22, size=12, hi={i: B if i < lo else Rd for i in range(12) if i < lo or i >= hi})]
    out += [arrow(x0 + lo * w, 50, x0 + lo * w, 35, B), arrow(x0 + hi * w, 50, x0 + hi * w, 35, Rd)]
    out += [lab(x0 + lo * w + 4, 64, Plain("lo = 4"), B, anchor="end"), lab(x0 + hi * w - 4, 64, Plain("hi = 6"), Rd, anchor="start")]
    return pic(*out, h=70)


def bs_bounds():
    # the places 4 to 8 of the post's list: 7 begins at 5 and is over at 8
    a = [1, 2, 4, 4, 6, 7, 7, 7, 9, 11, 12, 15]
    lower, upper = sum(v < 7 for v in a), sum(v <= 7 for v in a); assert (lower, upper) == (5, 8)
    w = 30; x0 = rowx(5, w)
    out = [boxes(x0, 26, [str(v) for v in a[4:9]], w=w, hi={1: B, 2: B, 3: B}, sub=[str(i) for i in range(4, 9)])]
    out += [arrow(x0 + 1.5 * w, 8, x0 + 1.5 * w, 24, B), lab(x0 + 1.5 * w - 6, 14, "lower 5", B, anchor="end")]
    out += [arrow(x0 + 4.5 * w, 8, x0 + 4.5 * w, 24, Rd), lab(x0 + 4.5 * w - 6, 14, "upper 8", Rd, anchor="end")]
    return pic(*out, h=70)


def bs_answer():
    w8 = [3, 2, 2, 4, 1, 4, 7, 2, 5, 1]
    def days(c):
        d, load = 1, 0
        for w in w8:
            if load + w > c: d += 1; load = 0
            load += w
        return d
    caps = list(range(8, 16)); w = 24; x0 = rowx(8, w)
    assert [days(c) <= 3 for c in caps] == [c >= 12 for c in caps]
    out = [lab(110, 12, "truck size"), boxes(x0, 18, [str(c) for c in caps], w=w, hi={i: (Rd if c >= 12 else B) for i, c in enumerate(caps)}),
           boxes(x0, 44, [str(days(c)) for c in caps], w=w, size=12)]
    out.append(lab(110, 88, "days it takes", Gy))
    return pic(*out, h=94)


# ---------------------------------------------------------------- AVL tree
def avl_sizes():
    pos = {"4": (110, 14, 7), "2": (60, 50, 3), "6": (160, 50, 3), "1": (36, 86, 1), "3": (84, 86, 1), "5": (136, 86, 1), "7": (184, 86, 1)}
    out = []
    for c, p_ in (("2", "4"), ("6", "4"), ("1", "2"), ("3", "2"), ("5", "6"), ("7", "6")):
        out.append(edge(*pos[p_][:2], *pos[c][:2], r=11, color=Rd if c in ("6", "5") else "#999999"))
    for k, (x, y, sz) in pos.items():
        out.append(node(x, y, k, r=11, stroke=Rd if k in "465" else "black")); out.append(lab(x + 15, y - 6, str(sz), G, anchor="start"))
    out.append(lab(110, 116, "5th: skip 3 + 1", Rd))
    return pic(*out, h=120)


# ---------------------------------------------------------------- amortised analysis
def am_doubling():
    costs = [1 + (i if i and (i & (i - 1)) == 0 else 0) for i in range(1, 17)]
    costs = []
    for i in range(1, 17):
        c = 1 + ((i - 1) if (i - 1) and ((i - 1) & (i - 2)) == 0 else 0)
        costs.append(c)
    hi = {i: Rd for i, c in enumerate(costs) if c > 1}
    return pic(inner(vbars(costs, hi=hi, h=96, show=False, line=3, linecol=B)), lab(212, 14, "average ≤ 3", B, anchor="end"), h=96)


def am_thrash():
    out = []
    w = 26; x0 = 40
    ops = [("push", "copy 8", Rd), ("pop", "copy 8", Rd), ("push", "copy 8", Rd)]
    for k, (o, c, col) in enumerate(ops):
        y = 10 + k * 26
        out.append(lab(x0, y + 14, o, anchor="start")); out.append(lab(x0 + 90, y + 14, c, col, anchor="start"))
    out.append(lab(110, 96, "size 8 ↔ 9", Gy))
    return pic(*out, h=102)


# ---------------------------------------------------------------- master theorem
def mt_tree():
    # the first firm: a job of 8, two of 4, four of 2, eight of 1
    out = []
    for lv in range(4):
        cnt = 2 ** lv; bw = 200 / cnt
        for i in range(cnt):
            out.append(R(10 + i * bw + 1, 6 + lv * 24, bw - 2, 19, fill=LB, stroke=B, sw=0.8))
            out.append(T(10 + (i + 0.5) * bw, 20 + lv * 24, str(8 // cnt), size=12, color=B))
    out.append(lab(110, 116, "8 hours a level", B))
    return pic(*out, h=122)


def mt_harmonic():
    vals = [1 / i for i in range(1, 9)]
    return vbars([round(v, 2) for v in vals], hi={0: B}, labels=[str(i) for i in range(1, 9)], h=96, show=False)


def mt_bits():
    out = []
    for k, m in enumerate((32, 16, 8, 4, 2, 1)):
        out.append(R(20, 6 + k * 20, m * 5, 14, fill=LB, stroke=B, sw=1)); out.append(lab(26 + m * 5, 18 + k * 20, f"{m}", B, anchor="start"))
    return pic(*out, h=6 + 6 * 20 + 2)


def mt_factor():
    # the second firm: each level takes 1.5 times as long as the one above
    v, w, x0 = [8, 12, 18, 27], 34, 18
    assert all(2 * b == 3 * a for a, b in zip(v, v[1:]))
    X = lambda i: x0 + i * 50
    out = [boxes(X(i), 40, [str(x)], w=w, hi={0: Rd if i == 3 else B}) for i, x in enumerate(v)]
    for i in range(3):
        out.append(arc(X(i) + w / 2, X(i + 1) + w / 2, 38, h=20, color=Gy, arrow=True)); out.append(lab(X(i) + w / 2 + 25, 16, "× 1.5"))
    out += [lab(X(0) + w / 2, 80, "boss"), lab(X(3) + w / 2, 80, "bottom", Rd)]
    return pic(*out, h=86)


# ---------------------------------------------------------------- greedy exchange
def ge_coins():
    out = [lab(110, 14, "make 6")]
    out.append(lab(60, 40, "greedy", Rd)); out.append(boxes(100, 28, ["4", "1", "1"], w=26, h=22, hi={0: Rd, 1: Rd, 2: Rd}))
    out.append(lab(60, 74, "best", B)); out.append(boxes(100, 62, ["3", "3"], w=26, h=22, hi={0: B, 1: B}))
    return pic(*out, h=92)


# ---------------------------------------------------------------- LP duality
def lp_meet():
    xs = list(range(9))
    primal = [(t, 5 - 4 * 0.6 ** t) for t in xs]; dual = [(t, 5 + 4 * 0.6 ** t) for t in xs]
    return plot([primal, dual], 0, 8, y0=0, y1=10, h=96, colors=(B, Rd), hlines=[5], labels=[(6.4, 3.4, "plans", B), (6.4, 6.8, "bounds", Rd)])


def lp_game():
    M = [["0", "−1", "1"], ["1", "0", "−1"], ["−1", "1", "0"]]
    w = 30; x0 = 70; out = []
    for i, r_ in enumerate(M):
        out.append(lab(x0 - 6, 23 + i * 24, "⅓", B, anchor="end"))
        out.append(boxes(x0, 8 + i * 24, r_, w=w, h=22, size=12, mono=False))
    for j in range(3):
        out.append(lab(x0 + j * w + w / 2, 96, "⅓", Rd))
    out.append(lab(x0 + 3 * w + 8, 44, "value 0", Gy, anchor="start"))
    return pic(*out, h=102)


# ---------------------------------------------------------------- Monte Carlo
def mc_cauchy():
    rnd = random.Random(3); s = 0; pts = []
    for n in range(1, 401):
        s += math.tan(math.pi * (rnd.random() - 0.5)); pts.append((n, max(-6, min(6, s / n))))
    return plot([pts], 1, 400, y0=-6, y1=6, h=96, colors=(Rd,), hlines=[0], labels=[(300, 4.5, "Cauchy", Rd)])


# ---------------------------------------------------------------- Breadth-First and Depth-First Search
def bd_orders():
    # the order in which the nine rooms of the post's maze are entered, both ways
    E = "sa sb ac bc bd ce de df eg fg gh ab".split(); adj = {v: [] for v in "sabcdefgh"}
    for u, v in E: adj[u].append(v); adj[v].append(u)
    wide, seen = ["s"], {"s"}
    for u in wide:
        for v in adj[u]:
            if v not in seen: seen.add(v); wide.append(v)
    deep = []
    def go(u):
        deep.append(u)
        for v in adj[u]:
            if v not in deep: go(v)
    go("s"); assert "".join(wide) == "sabcdefgh" and "".join(deep) == "sacbdegfh"
    w = 22; x0 = rowx(9, w)
    return pic(lab(x0, 14, "with helpers", B, anchor="start"), boxes(x0, 20, wide, w=w, hi={i: B for i in range(9)}),
               lab(x0, 66, "alone", Rd, anchor="start"), boxes(x0, 72, deep, w=w, hi={i: Rd for i in range(9)}), h=100)


def bd_dress():
    p = {"trousers": (46, 26), "belt": (168, 26), "socks": (46, 84), "shoes": (168, 84)}; out = []
    for v, (x, y) in p.items():
        out += [R(x - 34, y - 12, 68, 24, fill="white", stroke=B, sw=1.2), lab(x, y + 5, v, "black", size=13)]
    out += [arrow(82, 26, 132, 26, B), arrow(82, 84, 132, 84, B), arrow(74, 40, 138, 71, B)]
    return pic(*out, h=104)


# ---------------------------------------------------------------- Prefix Sums and Difference Arrays
def ps_week():
    a = [3, 5, 2, 6, 4, 7]; p = [0]
    for v in a: p.append(p[-1] + v)
    assert p[5] - p[1] == sum(a[1:5]) == 17
    w = 28; x0 = rowx(7, w)
    out = [boxes(x0 + w / 2, 8, [str(v) for v in a], w=w, h=24, hi={i: Rd for i in range(1, 5)}), boxes(x0, 44, [str(v) for v in p], w=w, h=24, hi={1: B, 5: B})]
    out.append(lab(110, 90, Plain("20 − 3 = 17"), B))
    return pic(*out, h=96)


def ps_hotel():
    # five guests from night 1 to 3, two from 3 to 6
    w = 25; x0 = 14; out = []
    guests = [5 * (1 <= i <= 3) + 2 * (3 <= i <= 6) for i in range(8)]; assert guests == [0, 5, 5, 7, 2, 2, 2, 0]
    out += [R(x0 + w, 8, 3 * w, 20, fill=LB, stroke=B, sw=1.2), lab(x0 + 2.5 * w, 23, "5 guests", B), R(x0 + 3 * w, 34, 4 * w, 20, fill=LG, stroke=G, sw=1.2), lab(x0 + 5 * w, 49, "2 guests", G)]
    out.append(boxes(x0, 62, [str(g) for g in guests], w=w, h=24, hi={3: Rd}, sub=[str(i) for i in range(8)]))
    return pic(*out, h=106)


def ps_ten():
    p = [0, 3, 8, 10, 16, 20, 27]; w = 28; x0 = rowx(7, w); at = lambda i: x0 + i * w + w / 2
    assert [(i, j) for i in range(7) for j in range(i + 1, 7) if p[j] - p[i] == 10] == [(0, 3), (3, 5)]
    out = [boxes(x0, 38, [str(v) for v in p], w=w, h=24, hi={0: B, 3: B, 5: B}), arc(at(0), at(3), 36, h=24, color=Rd), arc(at(3), at(5), 36, h=24, color=Rd)]
    out += [lab((at(0) + at(3)) / 2, 13, Plain("10"), Rd), lab((at(3) + at(5)) / 2, 13, Plain("10"), Rd)]
    return pic(*out, h=68)


# ---------------------------------------------------------------- Monte Carlo Estimation and the 1/√n Law
def mc_margins():
    return hbars([("100", 10, B), ("400", 5, B), ("2,500", 2, B), ("10,000", 1, Rd)], fmt=lambda v: f"{v:g}%")


def mc_pair():
    # e^x at 0.2 and 0.8, and their average beside the true one
    a, b = math.exp(0.2), math.exp(0.8); assert round((a + b) / 2, 2) == 1.72 == round(math.e - 1, 2)
    out = inner(plot([math.exp], 0, 1, y0=0.6, y1=3, h=108, colors=(Gy,), hlines=[math.e - 1], dots=[(0.2, a, B), (0.8, b, B)]))
    X = lambda v: 12 + v * 196; Y = lambda v: 98 - (v - 0.6) / 2.4 * 88
    return pic(out, lab(X(0.2), Y(a) + 20, Plain("0.2"), B), lab(X(0.8) + 4, Y(b) + 20, Plain("0.8"), B, anchor="start"), lab(X(0.02), Y(math.e - 1) - 6, Plain("average"), Rd, anchor="start"), h=112)


# ---------------------------------------------------------------- Greedy Algorithms and Exchange Arguments
def ge_copier():
    # 1 page and 100 pages, in both orders: how long the second one waits
    out = []
    for k, (a, b, word, col) in enumerate((("100", "1", "waits 100", Rd), ("1", "100", "waits 1", B))):
        y = 10 + k * 44; x = 14
        for t in (a, b):
            w = 96 if t == "100" else 16; out += [R(x, y, w, 24, fill=LB if t == "1" else "#eeeeee", stroke=B if t == "1" else Gy, sw=1.2), lab(x + w / 2, y + 16, t, B if t == "1" else "black", size=13)]; x += w + 3
        out.append(lab(136, y + 16, word, col, anchor="start"))
    return pic(*out, h=86)


def ge_neighbours():
    # C and B change places, A stays where it is
    J = {"A": (1, 1), "B": (2, 3), "C": (3, 4)}; out = []; cost = []
    for k, o in enumerate(("CBA", "BCA")):
        y = 10 + k * 44; t = c = 0
        for j in o:
            w = J[j][0] * 26; col = Gy if j == "A" else B if j == "B" else G
            out += [R(12 + t * 26, y, w - 3, 24, fill=FILL.get(col, "#eeeeee"), stroke=col, sw=1.2), lab(12 + t * 26 + w / 2 - 1, y + 16, j, col, size=13)]; t += J[j][0]; c += t * J[j][1]
        cost.append(c); out.append(lab(176, y + 17, str(c), Rd if k else Gy, anchor="start", size=14))
    assert cost == [33, 32]
    return pic(*out, h=86)


# ---------------------------------------------------------------- AVL Trees
def avl_lift():
    # 1, 2, 3 in order: the 2 goes up
    a, b = {"1": (20, 24), "2": (48, 56), "3": (76, 88)}, {"2": (164, 34), "1": (134, 72), "3": (194, 72)}
    out = [edge(*a["1"], *a["2"], color="#999999"), edge(*a["2"], *a["3"], color="#999999"), edge(*b["2"], *b["1"], color="#999999"), edge(*b["2"], *b["3"], color="#999999"), arrow(90, 52, 116, 52, Gy)]
    out += [node(x, y, k, stroke=B if k == "2" else "black") for p in (a, b) for k, (x, y) in p.items()]
    return pic(*out, h=106)


def avl_inside():
    # 1, 3, 2: first the 2 above the 3, then above the 1
    P = [{"1": (12, 24), "3": (48, 56), "2": (24, 88)}, {"1": (86, 24), "2": (110, 56), "3": (132, 88)}, {"2": (184, 34), "1": (162, 74), "3": (206, 74)}]
    E = [("13", "32"), ("12", "23"), ("21", "23")]; out = []
    for p, es in zip(P, E):
        out += [edge(*p[a], *p[b], r=11, color="#999999") for a, b in es] + [node(x, y, k, r=11, stroke=B if k == "2" else "black") for k, (x, y) in p.items()]
    return pic(*out, arrow(62, 40, 76, 40, Gy), arrow(136, 40, 156, 40, Gy), h=106)


# ---------------------------------------------------------------- Linear Programming Duality
def lp_adding():
    # twice the days and once the seats
    out = []
    for r, (word, l, rr, col) in enumerate((("2 × days", "2x + 2y", "8", B), ("1 × seats", "x", "3", B), ("earn", "3x + 2y", "11", Rd))):
        y = 22 + r * 28 + (6 if r == 2 else 0)
        out += [lab(8, y, Plain(word), Gy, anchor="start"), lab(146, y, Plain(l), col, anchor="end", size=14), lab(166, y, "≤", col, size=14), lab(200, y, rr, col, anchor="end", size=14)]
    out.append(L(74, 60, 206, 60, color=Gy, w=1.2))
    return pic(*out, h=94)


# ---------------------------------------------------------------- Diffie-Hellman Key Exchange
def dh_both():
    g, p, a, b = 4, 23, 3, 7; A, B_ = pow(g, a, p), pow(g, b, p); s = pow(B_, a, p); assert (A, B_, s) == (18, 8, 6) and s == pow(A, b, p) == pow(g, 21, p)
    out = [node(110, 18, "4", r=13), node(40, 56, str(A), r=13, stroke=B), node(180, 56, str(B_), r=13, stroke=G), node(110, 96, str(s), r=13, stroke=Rd)]
    out += [edge(110, 18, 40, 56, r=14, color=B, arrow=True), edge(110, 18, 180, 56, r=14, color=G, arrow=True), edge(40, 56, 110, 96, r=14, color=G, arrow=True), edge(180, 56, 110, 96, r=14, color=B, arrow=True)]
    out += [lab(62, 26, "3", B, size=14), lab(158, 26, "7", G, size=14), lab(62, 92, "7", G, size=14), lab(158, 92, "3", B, size=14)]
    return pic(*out, h=114)


def dh_jump():
    # the powers 0..7 of 4 modulo 23: the first four are written down, and from 8 one jump of four leads to 18
    v = [pow(4, k, 23) for k in range(8)]; assert v == [1, 4, 16, 18, 3, 12, 2, 8]; w = 26; x0 = rowx(8, w); at = lambda i: x0 + i * w + w / 2
    return pic(boxes(x0, 38, [str(x) for x in v], w=w, h=24, hi={0: B, 1: B, 2: B, 3: Rd, 7: Rd}, sub=[str(k) for k in range(8)]), arc(at(7), at(3), 36, h=26, color=Rd, arrow=True), h=80)


# ---------------------------------------------------------------- Polygon Area and Point in Polygon
def pa_triangle():
    # the small triangle and what each edge adds: 11 and then -3 and -2
    X = lambda x: 40 + x * 34; Y = lambda y: 118 - y * 32; a, b, c = (1, 1), (4, 1), (1, 3)
    pt = lambda p: (X(p[0]), Y(p[1])); o = pt((0, 0))
    out = [P([o, pt(b), pt(c)], color=B, w=1, fill=LB, close=True), P([o, pt(a), pt(b)], color=Rd, w=1, fill=LR, close=True), P([o, pt(c), pt(a)], color=Rd, w=1, fill=LR, close=True)]
    out += [P([pt(a), pt(b), pt(c)], color="black", w=2, close=True), lab(X(2.0), Y(1.62), Plain("+11"), B), lab(X(2.3), Y(0.6), Plain("−3"), Rd), lab(X(0.66), Y(1.5), Plain("−2"), Rd)]
    return pic(*out, h=124)


def pa_fences():
    out = [P([(20, 14), (150, 14), (150, 40), (84, 52), (150, 66), (150, 98), (20, 98)], color="black", w=1.6, fill="#eeeeee", close=True)]
    out += [L(44, 28, 208, 28, color=B, w=1.6, arrow=True), C(44, 28, 4, fill=B, stroke=B), C(150, 28, 3.5, fill="white", stroke=B), lab(186, 22, "1: in", B)]
    out += [L(122, 53, 208, 53, color=Rd, w=1.6, arrow=True), C(122, 53, 4, fill=Rd, stroke=Rd), lab(186, 47, "0: out", Rd)]
    return pic(*out, h=104)


# ---------------------------------------------------------------- Pigeonhole Principle and the Birthday Paradox
def ph_totals():
    # the seven totals of 4 9 1 7 5 3 modulo 6 in six holes
    t, tot = 0, [0]
    for v in (4, 9, 1, 7, 5, 3): t += v; tot.append(t)
    w = 34; x0 = rowx(6, w); out = []; n = [0] * 6
    for v in tot:
        k = v % 6; out.append(lab(x0 + k * w + w / 2, 58 - n[k] * 20, str(v), Rd if k == 2 else "black", size=14)); n[k] += 1
    assert n == [1, 1, 2, 1, 1, 1]
    for k in range(6):
        out += [P([(x0 + k * w + 3, 26), (x0 + k * w + 3, 66), (x0 + (k + 1) * w - 3, 66), (x0 + (k + 1) * w - 3, 26)], color=Rd if k == 2 else Gy, w=1.4), lab(x0 + k * w + w / 2, 84, str(k), Rd if k == 2 else Gy)]
    return pic(*out, h=90)


def ph_files():
    out = []
    for r, (word, n, col) in enumerate((("3 bits", 8, Rd), ("shorter", 7, B))):
        y = 10 + r * 34; out.append(lab(56, y + 15, word, col, anchor="end")); out += [R(64 + i * 18, y, 15, 20, fill=LR if col == Rd else LB, stroke=col, sw=1.2) for i in range(n)]
    assert 4 + 2 + 1 == 7
    return pic(*out, h=72)


def ph_pairs():
    pts = [(110 + 44 * math.cos(2 * math.pi * k / 23), 52 + 44 * math.sin(2 * math.pi * k / 23)) for k in range(23)]
    out = [L(*pts[i], *pts[j], color="#9db2ff", w=0.4) for i in range(23) for j in range(i)]; assert len(out) == 253
    return pic(*out, *[C(x, y, 2.4, fill="black", stroke="none") for x, y in pts], h=104)


CUES = {
"pigeonhole": [
    ("intuition", ph_totals(), "Seven totals go into six holes, by what they leave when divided by $6$. $14$ and $26$ share one."),
    ("what-it-proves", ph_files(), "Eight files with three bits, and only seven that are shorter.", "No program can make every file smaller."),
    ("the-birthday-paradox", ph_pairs(), "$23$ people and their $253$ pairs.", "Count the pairs"),
],
"polygon-area": [
    ("intuition", pa_triangle(), "The small triangle. Red lies outside, and it is taken away from blue."),
    ("inside-or-outside", pa_fences(), "The blue point climbs one fence, the red one in the dent none.", "A program does the same."),
],
"prefix-sums": [
    ("intuition", ps_week(), "Sales above, totals below. The four red days together are the difference of the two blue totals."),
    ("difference-arrays", ps_hotel(), "Two bookings and the guests of each night. On night $3$ they overlap.", "You could go through all the nights"),
    ("counting-with-a-hash-map", ps_ten(), "The totals of the week. Two pairs differ by $10$.", "So there are two answers"),
],
"bfs-dfs": [
    ("intuition", bd_orders(), "The same maze twice, and the order in which the rooms are entered."),
    ("getting-dressed", bd_dress(), "An arrow says that one thing comes before the other.", "Search depth first."),
],
"lamport-signatures": [
    ("intuition", lam_sign(), "Two secrets per hash bit; to sign the bits $1011$, reveal $s^1, s^0, s^1, s^1$ (blue) and keep the others."),
    ("merkle-signatures", lam_merkle(), "Signature $2$ carries one-time key $pk_2$ and the sibling hashes (blue) from it up to the published root."),
],
"diffie-hellman": [
    ("intuition", dh_both(), "First the power $3$ and then $7$, or the other way round. Both ways end at $6$."),
    ("what-eve-can-do", dh_jump(), "The powers of $4$. Eve has written down the first four. One jump back from the $8$, and she is among them.", "She can be smarter."),
    ("who-is-there", dh_mitm(), "Mallory has one secret with Alice and another one with Bob.", "You have a secret with somebody."),
],
"rsa": [
    ("intuition", rsa_there(), "The message $4$ becomes $31$ and then $4$ again. Always divide by $33$, and keep what is left."),
    ("where-the-ten-comes-from", rsa_rounds(), "Divided by $3$, powers come round every $2$ steps, and divided by $11$ every $10$. After $10$ steps both are back.", "Put them together"),
    ("decrypting-in-two-halves", rsa_halves(), "Each half works with a small number. The $1$ and the $4$ together give the message, $4$.", "Decrypt each part alone"),
],
"shamir-secret-sharing": [
    ("intuition", sh_line(), "The secret is $5$, where the line starts. Any two of the points give the line back."),
    ("on-a-clock", sh_one(), "For every secret there is exactly one step of the line that leads to Ann's $8$. She can't tell which.", "One share says nothing"),
    ("finding-the-start", sh_rule(), "The parabola that is $1$ at place $1$ and $0$ at places $2$ and $3$. Its start is the first number of the rule.", "Where do they come from"),
],
"x25519": [
    ("intuition", x_curve(), "A curve $y^2 = x^3 + \\cdots$; points add by a geometric rule, and $k \\cdot P$ is fast to compute but hard to undo."),
    ("the-montgomery-ladder", x_ladder(), "$13 \\cdot P$ on the ladder: $(R_0, R_1)$ goes $(1, 2), (3, 4), (6, 7), (13, 14)$ times $P$, one add and one double per bit.", "Curves of this form"),
],
"chacha20": [
    ("intuition", cc_state(), "The $4 \\times 4$ words of state: constants, eight key words, the block counter and the nonce."),
    ("quarter-rounds", cc_rounds(), "Quarter rounds run on the four columns, then the four diagonals, ten times each.", "The only mixing step is the quarter round"),
    ("quarter-rounds", cc_nonce(), "The same nonce twice: XORing the ciphertexts cancels the keystream and leaves $p_1 \\oplus p_2$.", "A nonce must never be used twice"),
],
"binary-search": [
    ("intuition", bs_versions(), "Versions $0$ to $4$ work, and from $5$ on they crash. Binary search finds the $5$."),
    ("two-borders", bs_borders(), "After the tests of $6$ and $3$. Blue works, red crashes, and $4$ and $5$ are open.", "nothing is known, so"),
    ("lower-and-upper-bounds", bs_bounds(), "The places $4$ to $8$ of the list. The first $7$ is at place $5$, and at $8$ they are over.", "Ask another question"),
    ("searching-on-the-answer", bs_answer(), "Up to $11$ the truck needs four days or more. From $12$ on three days are enough.", "A larger truck never does worse"),
],
"avl-tree": [
    ("intuition", avl_lift(), "$1$, $2$ and $3$ came in order. The right side of the $1$ is two levels taller, so the $2$ goes up."),
    ("the-key-in-the-middle", avl_inside(), "$1$, $3$, $2$. The $2$ is on the inside, so it goes up twice.", "First bring it to the outside."),
    ("more-than-a-set", avl_sizes(), "How many keys are below each one, itself included (green). The $5$th key is the first one on the right side.", "A key can remember more than its levels."),
],
"amortised-analysis": [
    ("intuition", am_doubling(), "What each of the $16$ items costs. The copies are red, at the items $2$, $3$, $5$ and $9$."),
    ("shrinking-without-thrashing", am_thrash(), "Halved at half full: with $8$ items, every step copies all of them.", "Try it at eight items."),
],
"master-theorem": [
    ("intuition", mt_tree(), "Two helpers each: twice as many jobs, each half as long, so every level takes the same time."),
    ("one-number-decides", mt_factor(), "Three helpers each: three times as many jobs, each half as long. Every level takes $1.5$ times as long as the one above."),
    ("what-the-rule-leaves-out", mt_harmonic(), "Levels that cost $1, \\frac12, \\frac13, \\dots$ shrink slower and slower. Together they grow without end, but very slowly.", "There are gaps between these cases"),
    ("halving-the-bits", mt_bits(), "Each step halves the bits that are left, so $32$ bits take $6$ steps.", "A van Emde Boas tree stores keys"),
],
"greedy-exchange": [
    ("intuition", ge_copier(), "One page and a hundred pages, in both orders. How long does the second one wait?"),
    ("the-exchange-argument", ge_neighbours(), "$C$ and $B$ change places. $A$ doesn't notice.", "$B$ is ready"),
    ("when-greedy-fails", ge_coins(), "Coins of $1$, $3$ and $4$. The largest first isn't the best.", "You want to pay with as few coins"),
],
"lp-duality": [
    ("intuition", lp_adding(), "Two of the three limits, added up. On the left is what you earn."),
    ("weak-and-strong-duality", lp_meet(), "Better and better plans come from below, better and better bounds from above. They meet.", "No plan is ever above a bound."),
    ("prices-games-and-matchings", lp_game(), "Rock, paper, scissors. With a third of each, both players can be sure of $0$.", "In a game."),
],
"monte-carlo": [
    ("intuition", mc_margins(), "Darts, and how far you may be off. A hundred times the darts, a tenth of the error."),
    ("beating-one-over-root-n", mc_pair(), "$e^x$ at $0.2$ is too small and at $0.8$ too large. Halfway between them is almost the average.", "Take pairs that balance each other."),
    ("when-it-fails", mc_cauchy(), "The average of $400$ values, one after the other. A single wild one throws it off again.", "The average doesn't exist."),
],
}

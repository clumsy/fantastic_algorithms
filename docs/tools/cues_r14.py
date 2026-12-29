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
def dh_exchange():
    p, g, a, b = 23, 5, 6, 15
    A, Bv = pow(g, a, p), pow(g, b, p); s = pow(Bv, a, p)
    out = [lab(110, 14, f"p = {p}, g = {g}")]
    out.append(lab(40, 36, f"a = {a}", B)); out.append(lab(180, 36, f"b = {b}", G))
    out.append(arrow(64, 52, 156, 64, B)); out.append(lab(110, 52, f"A = {A}", B))
    out.append(arrow(156, 76, 64, 88, G)); out.append(lab(110, 98, f"B = {Bv}", G))
    out.append(lab(40, 116, f"{Bv}⁶ = {s}", Rd)); out.append(lab(180, 116, f"{A}¹⁵ = {s}", Rd))
    return pic(*out, h=122)


def dh_bsgs():
    w = 18; x0 = 44
    out = [lab(x0 - 6, 21, "baby", B, anchor="end"), boxes(x0, 6, ["g⁰", "g¹", "g²", "g³", "g⁴"], w=w * 1.6, h=22, size=12, mono=False, hi={2: Rd})]
    out.append(lab(x0 - 6, 61, "giant", G, anchor="end"))
    for k in range(4):
        out.append(C(x0 + 16 + k * 48, 56, 5, fill=FILL[G] if k != 2 else LR, stroke=G if k != 2 else Rd, sw=1.4))
        if k:
            out.append(arc(x0 + 16 + (k - 1) * 48, x0 + 16 + k * 48, 56, h=12, color=G, arrow=True, w=1.1))
    out.append(lab(110, 90, "x = 2m + 2", Rd))
    return pic(*out, h=96)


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


# ---------------------------------------------------------------- BFS / DFS
def bd_orders():
    p = {"a": (110, 20), "b": (60, 50), "c": (160, 50), "d": (36, 84), "e": (84, 84), "f": (160, 84)}
    e = [("a", "b"), ("a", "c"), ("b", "d"), ("b", "e"), ("c", "f"), ("e", "f")]
    out = [edge(*p[x], *p[y], r=11, color="#999999") for x, y in e]
    bfs = {"a": 1, "b": 2, "c": 3, "d": 4, "e": 5, "f": 6}
    dfs = {"a": 1, "b": 2, "d": 3, "e": 4, "f": 5, "c": 6}
    for k, (x, y) in p.items():
        out.append(node(x, y, k, r=11))
        out.append(lab(x - 14, y - 10, str(bfs[k]), B, anchor="end")); out.append(lab(x + 14, y - 10, str(dfs[k]), Rd, anchor="start"))
    out.append(lab(60, 118, "queue", B)); out.append(lab(160, 118, "stack", Rd))
    return pic(*out, h=122)


def bd_back():
    p = {"a": (30, 30), "b": (110, 30), "c": (190, 30), "d": (110, 90)}
    out = [edge(*p["a"], *p["b"], r=12, color=B, arrow=True), edge(*p["b"], *p["c"], r=12, color=B, arrow=True), edge(*p["c"], *p["d"], r=12, color=B, arrow=True)]
    out.append(edge(*p["d"], *p["b"], r=12, color=Rd, arrow=True, dash=True, w=2))
    for k, (x, y) in p.items():
        out.append(node(x, y, k, r=12, stroke=Rd if k in "bcd" else "black"))
    out.append(lab(80, 70, "back", Rd, anchor="end"))
    return pic(*out, h=110)


# ---------------------------------------------------------------- AVL tree
def avl_heights():
    pos = {"4": (110, 14), "2": (60, 46), "6": (160, 46), "1": (36, 80), "3": (84, 80), "5": (136, 80), "7": (184, 80), "8": (184, 112)}
    hts = {"4": 4, "2": 2, "6": 3, "1": 1, "3": 1, "5": 1, "7": 2, "8": 1}
    out = []
    for c, p_ in (("2", "4"), ("6", "4"), ("1", "2"), ("3", "2"), ("5", "6"), ("7", "6"), ("8", "7")):
        out.append(edge(*pos[p_], *pos[c], r=11, color="#999999"))
    for k, (x, y) in pos.items():
        out.append(node(x, y, k, r=11)); out.append(lab(x + 15, y - 4, f"h{hts[k]}", B, anchor="start"))
    out.append(lab(20, 112, "|2 − 3| ≤ 1", B, anchor="start"))
    return pic(*out, h=124)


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


# ---------------------------------------------------------------- prefix sums
def ps_diff():
    n = 7; D = [0] * (n + 1)
    for l, r, v in ((1, 4, 2), (3, 6, 3)):
        D[l] += v; D[r] -= v
    A = []; s = 0
    for i in range(n):
        s += D[i]; A.append(s)
    w = 26; x0 = 44
    out = [lab(x0 - 6, 23, "D", anchor="end"), boxes(x0, 8, [str(v) for v in D[:n]], w=w, hi={1: B, 4: B, 3: G, 6: G}),
           lab(x0 - 6, 55, "a", anchor="end"), boxes(x0, 40, [str(v) for v in A], w=w, sub=[str(i) for i in range(n)])]
    return pic(*out, h=86)


def ps_2d():
    s = 18; x0, y0 = 40, 8; out = []
    for i in range(5):
        for j in range(6):
            inr = 2 <= i < 4 and 2 <= j < 5
            out.append(R(x0 + j * s, y0 + i * s, s, s, fill=LR if inr else "white", stroke="#cccccc", sw=0.6))
    out.append(R(x0, y0, 5 * s, 4 * s, fill="none", stroke=B, sw=1.6)); out.append(R(x0, y0, 5 * s, 2 * s, fill="none", stroke=G, sw=1.4, rx=0))
    out.append(R(x0, y0, 2 * s, 4 * s, fill="none", stroke=O, sw=1.4))
    out.append(lab(x0 + 6 * s + 8, 22, "big", B, anchor="start")); out.append(lab(x0 + 6 * s + 8, 40, "− top", G, anchor="start"))
    out.append(lab(x0 + 6 * s + 8, 58, "− left", O, anchor="start")); out.append(lab(x0 + 6 * s + 8, 76, "+ corner", Gy, anchor="start"))
    return pic(*out, h=y0 + 5 * s + 6)


def ps_hash():
    a = [1, 2, 1, -1, 2]; k = 3
    P_ = [0]
    for v in a:
        P_.append(P_[-1] + v)
    w = 28; x0 = 50
    out = [lab(x0 - 6, 23, "a", anchor="end"), boxes(x0 + w / 2, 8, [str(v) for v in a], w=w),
           lab(x0 - 6, 55, "P", anchor="end"), boxes(x0, 40, [str(v) for v in P_], w=w, hi={0: B, 2: B, 4: B, 1: G, 3: G}, sub=[str(i) for i in range(6)])]
    out.append(lab(110, 98, "P[r] − P[l] = 3", Rd))
    return pic(*out, h=104)


# ---------------------------------------------------------------- greedy exchange
def ge_swap():
    out = []
    for k, (order, cost, col) in enumerate(((("j", "i"), "worse", Rd), (("i", "j"), "better", B))):
        y = 10 + k * 40; x = 30
        for t, ln in zip(order, (3 if order[0] == "j" else 1, 1 if order[0] == "j" else 3)):
            wd = ln * 26
            c = B if t == "i" else G
            out.append(R(x, y, wd, 22, fill=FILL[c], stroke=c, sw=1)); out.append(T(x + wd / 2, y + 15, t, size=12, color=c))
            x += wd
        out.append(lab(x + 10, y + 15, cost, col, anchor="start"))
    out.append(lab(110, 100, "others unchanged", Gy))
    return pic(*out, h=104)


def ge_coins():
    out = [lab(110, 14, "make 6")]
    out.append(lab(60, 40, "greedy", Rd)); out.append(boxes(100, 28, ["4", "1", "1"], w=26, h=22, hi={0: Rd, 1: Rd, 2: Rd}))
    out.append(lab(60, 74, "best", B)); out.append(boxes(100, 62, ["3", "3"], w=26, h=22, hi={0: B, 1: B}))
    return pic(*out, h=92)


# ---------------------------------------------------------------- pigeonhole
def ph_holes():
    out = []
    for k in range(4):
        out.append(R(20 + k * 48, 40, 40, 40, fill="white", stroke="#999999", sw=1))
    for k, slot in enumerate((0, 1, 2, 3, 1)):
        xs = 20 + slot * 48 + (12 if k < 4 else 28)
        out.append(C(xs, 60, 6, fill=Rd if slot == 1 else B, stroke=Rd if slot == 1 else B))
    out.append(lab(110, 24, "5 into 4", Gy)); out.append(lab(20 + 48 + 20, 98, "shared", Rd))
    return pic(*out, h=104)


def ph_birthday():
    def pr(k):
        p = 1
        for i in range(k):
            p *= 1 - i / 365
        return 1 - p
    pts = [(k, pr(k)) for k in range(0, 61)]
    return plot([pts], 0, 60, y0=0, y1=1, h=100, colors=(B,), vlines=[23], hlines=[0.5], dots=[(23, pr(23), Rd)], labels=[(31, 0.42, "23: 50.7%", Rd)])


def ph_rho():
    pts = [(14 + i * 26, 60) for i in range(4)]
    cx, cy, r = 170, 60, 34
    for k in range(5):
        t = math.pi - 2 * math.pi * k / 5
        pts.append((cx + r * math.cos(t), cy - r * math.sin(t)))
    out = []
    for i in range(len(pts) - 1):
        out.append(edge(*pts[i], *pts[i + 1], r=8, color="#999999", arrow=True))
    out.append(edge(*pts[-1], *pts[4], r=8, color=Rd, arrow=True))
    for i, (x, y) in enumerate(pts):
        out.append(node(x, y, "", r=8, stroke=Rd if i in (3, 8) else "black"))
    out.append(lab(pts[3][0], 90, "h(x) = h(y)", Rd))
    return pic(*out, h=100)


# ---------------------------------------------------------------- LP duality
def lp_bound():
    X = lambda p: (24 + p[0] * 36, 104 - p[1] * 30)
    poly = [(0, 0), (4, 0), (4, 1), (2, 3), (0, 3)]
    out = [P([X(p) for p in poly], color="black", w=1.4, close=True, fill="#eeeeee")]
    out.append(L(*X((0, 4.5)), *X((4.5, 0)), color=B, w=1.6, dash=True))
    out.append(C(*X((2, 3)), 4, fill=Rd, stroke=Rd)); out.append(lab(X((2, 3))[0] + 6, X((2, 3))[1] - 5, "x + y = 5", Rd, anchor="start"))
    out.append(lab(206, 30, "bound", B, anchor="end"))
    return pic(*out, h=112)


def lp_meet():
    xs = list(range(9))
    primal = [(t, 5 - 4 * 0.6 ** t) for t in xs]; dual = [(t, 5 + 4 * 0.6 ** t) for t in xs]
    return plot([primal, dual], 0, 8, y0=0, y1=10, h=96, colors=(B, Rd), hlines=[5], labels=[(6.4, 3.4, "primal", B), (6.4, 6.8, "dual", Rd)])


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
def mc_mean():
    rnd = random.Random(11); s = 0; pts = []
    for n in range(1, 401):
        s += 4 * (rnd.random() ** 2 + rnd.random() ** 2 <= 1); pts.append((n, s / n))
    sig = math.sqrt(math.pi * (4 - math.pi))
    up = [(n, math.pi + sig / math.sqrt(n)) for n in range(5, 401)]; dn = [(n, math.pi - sig / math.sqrt(n)) for n in range(5, 401)]
    return plot([pts, up, dn], 1, 400, y0=2.4, y1=3.9, h=96, colors=(B, Gy, Gy), dashed=(1, 2), hlines=[math.pi], labels=[(330, 3.75, "±σ/√n", Gy)])


def mc_cauchy():
    rnd = random.Random(3); s = 0; pts = []
    for n in range(1, 401):
        s += math.tan(math.pi * (rnd.random() - 0.5)); pts.append((n, max(-6, min(6, s / n))))
    return plot([pts], 1, 400, y0=-6, y1=6, h=96, colors=(Rd,), hlines=[0], labels=[(300, 4.5, "Cauchy", Rd)])


CUES = {
"lamport-signatures": [
    ("intuition", lam_sign(), "Two secrets per hash bit; to sign the bits $1011$, reveal $s^1, s^0, s^1, s^1$ (blue) and keep the others."),
    ("merkle-signatures", lam_merkle(), "Signature $2$ carries one-time key $pk_2$ and the sibling hashes (blue) from it up to the published root."),
],
"diffie-hellman": [
    ("intuition", dh_exchange(), "$p = 23$, $g = 5$: Alice sends $5^6 = 8$, Bob $5^{15} = 19$; both reach $19^6 = 8^{15} = 2 \\pmod{23}$."),
    ("choosing-the-group", dh_bsgs(), "Baby steps $g^j$ stored, giant steps of $g^{m}$: they meet after about $\\sqrt q$ of each.", "Even in a good group"),
    ("choosing-the-group", dh_mitm(), "Mallory runs one exchange with Alice and another with Bob and relays everything, holding both keys.", "Plain Diffie-Hellman authenticates nobody"),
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
"bfs-dfs": [
    ("intuition", bd_orders(), "Visit order from $a$: breadth-first (blue) finishes each ring first; depth-first (red) goes down $b, d$, then $e, f$, then back to $c$."),
    ("edge-types", bd_back(), "Depth-first from $a$: the edge $d \\to b$ reaches a vertex still on the stack, a back edge, so there is a cycle.", "A directed graph has a cycle exactly"),
],
"avl-tree": [
    ("intuition", avl_heights(), "Subtree heights (blue): at the root the children have heights $2$ and $3$, within one of each other, as at every node."),
    ("more-than-a-set", avl_sizes(), "With subtree sizes (green), the $5$th key: skip the left $3$ and the root, then the first of the right subtree, $5$.", "Nodes can store more than heights"),
],
"amortised-analysis": [
    ("intuition", am_doubling(), "Cost of $16$ pushes into a doubling array: the copies (red) at $2, 3, 5, 9$ sum to less than $2n$, at most $3$ per push on average."),
    ("shrinking-without-thrashing", am_thrash(), "Halving at half full: at size $8$, push, pop, push each copy all $8$ items.", "An array that also shrinks"),
],
"master-theorem": [
    ("intuition", mt_tree(), "Two helpers each: twice as many jobs, each half as long, so every level takes the same time."),
    ("one-number-decides", mt_factor(), "Three helpers each: three times as many jobs, each half as long. Every level takes $1.5$ times as long as the one above."),
    ("what-the-rule-leaves-out", mt_harmonic(), "Levels that cost $1, \\frac12, \\frac13, \\dots$ shrink slower and slower. Together they grow without end, but very slowly.", "There are gaps between these cases"),
    ("halving-the-bits", mt_bits(), "Each step halves the bits that are left, so $32$ bits take $6$ steps.", "A van Emde Boas tree stores keys"),
],
"prefix-sums": [
    ("difference-arrays", ps_diff(), "Add $2$ to $a[1..4)$ and $3$ to $a[3..6)$: mark $D$ at both ends of each, and one prefix sum gives $0, 2, 2, 5, 3, 3, 0$."),
    ("two-dimensions", ps_2d(), "The red rectangle's sum from four prefix sums: the big rectangle, minus the top and left strips, plus the corner they share."),
    ("counting-with-a-hash-map", ps_hash(), "For $k = 3$ in $1, 2, 1, -1, 2$ the prefix sums are $0, 1, 3, 4, 3, 5$; the pairs $(P_0, P_2)$, $(P_0, P_4)$, $(P_1, P_3)$ differ by $3$: three subarrays.", "A range"),
],
"greedy-exchange": [
    ("intuition", ge_swap(), "A long job before a short one: swapping the two neighbours lowers their total completion time, and nobody else moves."),
    ("when-greedy-fails", ge_coins(), "With coins $1, 3, 4$, largest-first makes $6$ as $4 + 1 + 1$; the best is $3 + 3$.", "The exchange argument is the test"),
],
"pigeonhole": [
    ("intuition", ph_holes(), "Five pigeons in four holes: one hole holds two."),
    ("the-birthday-paradox", ph_birthday(), "Chance of a shared birthday among $k$ people: at $k = 23$ it passes $\\frac12$.", "all are in different boxes with probability"),
    ("finding-a-collision", ph_rho(), "Iterating the hash from $0$ enters a cycle; the two values that lead into its entry (red) collide.", "To find a collision of a hash"),
],
"lp-duality": [
    ("intuition", lp_bound(), "Maximise $x + y$: adding the constraints with the right weights gives the dashed bound $x + y \\le 5$, which the corner $(2, 3)$ reaches."),
    ("weak-and-strong-duality", lp_meet(), "Feasible primal values rise from below, dual values fall from above; they meet at the optimum.", "Weak duality is the one-line argument"),
    ("prices-games-and-matchings", lp_game(), "Rock-paper-scissors: both players mixing $\\frac13$ each guarantee value $0$, the same from both sides.", "In a zero-sum game with payoff matrix"),
],
"monte-carlo": [
    ("introduction", mc_mean(), "Estimating $\\pi$ from points in the square: the running mean settles inside the $\\pm\\sigma/\\sqrt n$ band (dashed)."),
    ("when-it-fails", mc_cauchy(), "The running mean of Cauchy samples never settles: one huge sample keeps resetting it.", "Everything above assumes a finite variance"),
],
}

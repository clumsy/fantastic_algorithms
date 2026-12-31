"""Detailed margin cues, part R15: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, random
from math import comb
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import Plain, C, L, R, P, T, W, plot, Tex


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- entropy
def en_tree():
    out = []
    for lv in range(4):
        cnt = 2 ** lv
        for i in range(cnt):
            x = 14 + (196 / cnt) * (i + 0.5); y = 12 + lv * 26
            if lv:
                px = 14 + (196 / (cnt // 2)) * (i // 2 + 0.5)
                out.append(L(px, y - 26 + 4, x, y - 4, color="#bbbbbb", w=1))
            out.append(C(x, y, 4 if lv < 3 else 5, fill=B if lv == 3 else "white", stroke=B if lv == 3 else "black", sw=1.2))
    out.append(lab(110, 112, "depth 3", B))
    return pic(*out, h=118)


# ---------------------------------------------------------------- arithmetic coding
def ac_scale():
    X = lambda v: 14 + v * 192
    out = [L(X(0), 30, X(1), 30, color="#999999", w=1), L(X(0.5), 22, X(0.5), 38, color=Gy, w=1, dash=True)]
    out.append(R(X(0.56), 24, X(0.78) - X(0.56), 12, fill=LB, stroke=B, sw=1.2))
    out.append(lab(X(0.25), 52, "0", Gy)); out.append(lab(X(0.75), 52, "send 1", Rd))
    out.append(L(X(0), 80, X(1), 80, color="#999999", w=1))
    out.append(R(X(0.12), 74, X(0.56) - X(0.12), 12, fill=LB, stroke=B, sw=1.2))
    out.append(arrow(X(0.67), 40, X(0.34), 70, Gy)); out.append(lab(X(0.85), 72, "× 2", Gy))
    return pic(*out, h=94)


# ---------------------------------------------------------------- LZ77
def lz_canonical():
    syms = [("a", 1, "0"), ("b", 2, "10"), ("c", 3, "110"), ("d", 3, "111")]
    out = [lab(50, 14, "len", Gy), lab(130, 14, "code", B)]
    for k, (s_, ln, c) in enumerate(syms):
        y = 22 + k * 20
        out.append(lab(24, y + 14, s_)); out.append(lab(50, y + 14, str(ln))); out.append(lab(130, y + 14, c, B, mono=True))
    return pic(*out, h=22 + 4 * 20 + 4)


# ---------------------------------------------------------------- Hamming
def hm_distance():
    out = []
    for k, (x, col) in enumerate(((50, B), (170, G))):
        out.append(C(x, 56, 34, fill=FILL[col], stroke=col, sw=1, dash=True)); out.append(C(x, 56, 4, fill=col, stroke=col))
    out.append(L(50, 56, 170, 56, color=Gy, w=1)); out.append(lab(110, 50, "d = 3", Gy))
    out.append(C(70, 56, 3.5, fill=Rd, stroke=Rd)); out.append(lab(70, 76, "1 error", Rd))
    return pic(*out, h=100)


def hm_burst():
    w = 13; x0 = 14
    bits = [0] * 14 + [1, 1, 1, 1]
    out = [lab(110, 12, "block-by-block", Gy)]
    out.append(boxes(x0, 18, ["" for _ in range(14)], w=w, h=18, fills={i: LR for i in range(4, 8)}, hi={i: Rd for i in range(4, 8)}))
    out.append(lab(110, 56, "interleaved", B))
    out.append(boxes(x0, 62, ["" for _ in range(14)], w=w, h=18, fills={i: LR for i in (1, 5, 9, 13)}, hi={i: Rd for i in (1, 5, 9, 13)}))
    out.append(lab(110, 98, "1 per block", B))
    return pic(*out, h=104)


# ---------------------------------------------------------------- Reed-Solomon
def rs_poly():
    f = lambda x: 1 + 2 * x - 0.5 * x * x
    out = inner(plot([f], 0, 4, y0=-1.5, y1=3.6, h=96, colors=(B,), dots=[(x, f(x), Rd if x in (1, 3) else B) for x in range(5)]))
    return pic(out, lab(110, 110, "any 3 of 5", B), h=114)


def rs_erasure():
    w = 26; x0 = rowx(7, w)
    out = [boxes(x0, 18, ["m", "m", "?", "m", "c", "c", "c"], w=w, mono=False, hi={2: O}, fills={4: LB, 5: LB, 6: LB})]
    out.append(lab(x0 + 2.5 * w, 64, "known: 1 check", O))
    return pic(*out, h=70)


# ---------------------------------------------------------------- coloured noise
def cn_voss():
    out = []
    rows_ = 4
    for r_ in range(rows_):
        y = 8 + r_ * 20; per = 2 ** r_
        out.append(lab(40, y + 13, f"die {r_ + 1}", anchor="end"))
        for i in range(16):
            redraw = i % per == 0
            out.append(R(44 + i * 10.5, y, 10, 16, fill=LB if redraw else "white", stroke=B if redraw else "#dddddd", sw=0.8))
    out.append(lab(44 + 8 * 10.5, 8 + 4 * 20 + 14, "sum = pink", Pu))
    return pic(*out, h=8 + 4 * 20 + 20)


# ---------------------------------------------------------------- Floyd-Warshall
def fw_via():
    # the turn of d: b -> a is 7 so far, b -> d 3 and d -> a 2
    p = {"b": (24, 72), "d": (110, 22), "a": (196, 72)}
    out = [edge(*p["b"], *p["a"], r=12, color="#999999", label="7", off=-10, arrow=True), edge(*p["b"], *p["d"], r=12, color=B, label="3", arrow=True), edge(*p["d"], *p["a"], r=12, color=B, label="2", arrow=True)]
    for k, (x, y) in p.items():
        out.append(node(x, y, k, r=12, stroke=B if k == "d" else "black"))
    out.append(lab(110, 108, Plain("3 + 2 = 5"), B))
    return pic(*out, h=114)


def fw_next():
    out, x = [], [22, 80, 138, 196]
    out += [edge(x[i], 24, x[i + 1], 24, r=12, color=Rd, label=w, arrow=True) for i, w in enumerate("212")]
    out += [node(x[i], 24, v, r=12) for i, v in enumerate("bcda")]
    out.append(lab(110, 60, "5 hours", Rd))
    return pic(*out, h=66)


def fw_diag():
    # a circle of three roads, 2 + 1 - 4 = -1: after the loops the whole diagonal is negative
    inf = math.inf; D = [[0, 2, inf], [inf, 0, 1], [-4, inf, 0]]
    for k in range(3):
        for i in range(3):
            for j in range(3): D[i][j] = min(D[i][j], D[i][k] + D[k][j])
    assert all(D[i][i] < 0 for i in range(3))
    w = 36; x0 = 56; out = []
    for i, r_ in enumerate(D):
        out.append(boxes(x0, 8 + i * 26, [str(v).replace("-", "\u2212") for v in r_], w=w, h=24, mono=False, hi={i: Rd}))
    out.append(lab(110, 104, Plain("all below 0"), Rd))
    return pic(*out, h=110)


# ---------------------------------------------------------------- Newton
def nt_fail():
    f = lambda x: math.atan(x)
    out = inner(plot([f], -4, 4, y0=-1.6, y1=1.6, h=96, colors=(B,)))
    X = lambda v: 12 + (v + 4) / 8 * 196; Y = lambda v: 86 - (v + 1.6) / 3.2 * 76
    x0 = 1.6; x1 = x0 - math.atan(x0) * (1 + x0 * x0)
    out2 = [out, L(X(x0), Y(f(x0)), X(x1), Y(0), color=Rd, w=1.4), C(X(x0), Y(f(x0)), 3.5, fill=Rd, stroke=Rd), C(X(x1), Y(0), 3.5, fill=Rd, stroke=Rd)]
    out2.append(lab(X(x0), Y(f(x0)) - 8, "x₀ = 1.6", Rd)); out2.append(lab(X(x1) + 4, Y(0) + 14, f"x₁ ≈ {x1:.1f}", Rd, anchor="start"))
    return pic(*out2, h=100)


# ---------------------------------------------------------------- inclusion-exclusion
def ie_venn():
    out = [f'<circle cx="80" cy="46" r="34" fill="#dde6ff" fill-opacity="0.6" stroke="blue"/>', f'<circle cx="130" cy="46" r="34" fill="#dff2dd" fill-opacity="0.6" stroke="darkgreen"/>',
           f'<circle cx="105" cy="86" r="34" fill="#ffe5e5" fill-opacity="0.6" stroke="red"/>']
    for x, y, t in ((66, 40, "+1"), (144, 40, "+1"), (105, 104, "+1"), (105, 36, "+2−1"), (82, 76, "+2−1"), (128, 76, "+2−1"), (105, 64, "3−3+1")):
        out.append(lab(x, y, t, Gy))
    return pic(*out, h=124)


def ie_colour():
    p = {"a": (30, 30), "b": (110, 20), "c": (190, 30), "d": (70, 90), "e": (150, 90)}
    col = {"a": B, "c": B, "d": B, "b": Rd, "e": G}
    out = []
    for x, y in (("a", "b"), ("b", "c"), ("a", "e"), ("b", "d"), ("b", "e"), ("c", "e"), ("d", "e")):
        out.append(edge(*p[x], *p[y], r=11, color="#bbbbbb"))
    for k, (x, y) in p.items():
        out.append(node(x, y, k, r=11, stroke=col[k]))
    out.append(lab(110, 116, "3 classes", B))
    return pic(*out, h=120)


# ---------------------------------------------------------------- simulated annealing
def sa_accept():
    Ts = [2.0, 0.5, 0.1]
    curves = [[(d / 20, math.exp(-(d / 20) / T)) for d in range(0, 61)] for T in Ts]
    return plot(curves, 0, 3, y0=0, y1=1, h=96, colors=(Rd, O, B), labels=[(2.4, 0.4, "T = 2", Rd), (1.0, 0.25, "T = .5", O), (0.5, 0.06, "T = .1", B)])


# ---------------------------------------------------------------- Fermat's Little Theorem and Euler's Theorem
def fe_week():
    # days after Monday: 2, 4, 1 and round again
    x0, w = 12, 28; at = lambda d: x0 + d * w + w / 2
    assert [2 ** k % 7 for k in range(1, 7)] == [2, 4, 1, 2, 4, 1]
    out = [boxes(x0, 40, ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"], w=w, h=24, size=12, mono=False, hi={0: Gy, 1: B, 2: B, 4: B})]
    out += [arc(at(2), at(4), 38, h=22, color=B, arrow=True), arc(at(1), at(2), 38, h=16, color=B, arrow=True), arc(at(4), at(1), 66, h=26, color=B, arrow=True, up=False)]
    out += [lab(at(3), 14, Plain("times 2"), B)]
    return pic(*out, h=94)


def fe_halfway():
    # dividing by 3 on the clock with 7 hours is multiplying by 5
    out = []
    for r, (a, b) in enumerate(((3, 1), (6, 2), (1, 5))):
        assert a * 5 % 7 == b and b * 3 % 7 == a
        y = 26 + r * 30
        out += [boxes(30, y, [str(a)], w=36, h=24, hi={0: B}), arrow(72, y + 12, 146, y + 12, Rd), boxes(152, y, [str(b)], w=36, h=24, hi={0: Rd})]
    out.append(lab(110, 16, Plain("times 5"), Rd))
    return pic(*out, h=116)


def fe_shuffle():
    # times 3 on the clock with 7 hours: the same six numbers in another order
    to = [3 * k % 7 for k in range(1, 7)]; assert sorted(to) == [1, 2, 3, 4, 5, 6] and to == [3, 6, 2, 5, 1, 4]
    w = 32; x0 = rowx(6, w); at = lambda i: x0 + i * w + w / 2
    out = [boxes(x0, 8, [str(k) for k in range(1, 7)], w=w, h=22), boxes(x0, 74, [str(k) for k in range(1, 7)], w=w, h=22)]
    out += [arrow(at(k), 31, at(v - 1), 72, B, w=1.1) for k, v in enumerate(to)]
    return pic(*out, h=102)


def fe_last():
    # the last digits of the powers of 7
    assert [7 ** k % 10 for k in range(1, 5)] == [7, 9, 3, 1]
    p = [(40, 30), (180, 30), (180, 88), (40, 88)]; out = []
    for i, d in enumerate("7931"):
        a, b = p[i], p[(i + 1) % 4]; out += [edge(*a, *b, r=13, color=B, arrow=True), node(*a, d, r=13, stroke=Rd if d == "9" else B)]
    out.append(lab(110, 63, Plain("times 7"), B))
    return pic(*out, h=108)


# ---------------------------------------------------------------- Tail Bounds and Amplification
def tb_coin():
    # the chances of 0..100 heads; 75 and more in red
    n = 100; ch = [math.comb(n, k) / 2 ** n for k in range(n + 1)]; X = lambda k: 12 + (k - 30) * 3.9; top = max(ch)
    assert 3.5e6 < 1 / sum(ch[75:]) < 3.6e6
    out = [R(X(k) - 1.6, 80 - 62 * ch[k] / top, 3.2, max(62 * ch[k] / top, 0.5), fill=B, stroke="none", sw=0) for k in range(31, 74)]
    out += [L(X(30), 80, X(80), 80, color=Gy, w=1), L(X(75), 48, X(75), 76, color=Rd, w=1.6, arrow=True), lab(X(75), 42, "75", Rd), lab(X(50), 96, "50"), lab(X(40), 96, "40"), lab(X(60), 96, "60")]
    return pic(*out, h=102)


def tb_vote():
    return hbars([("1", 33.3, Gy), ("11", 12.2, B), ("51", 0.7, B)], fmt=lambda v: f"{v:g}%")


# ---------------------------------------------------------------- Bellman-Ford and Negative Cycles
def bf_detour():
    # s -> a takes 4, s -> b -> a takes 5 - 3
    p = {"s": (24, 34), "a": (196, 34), "b": (110, 88)}
    out = [edge(*p["s"], *p["a"], r=13, color="#999999", label="4", off=-10, arrow=True), edge(*p["s"], *p["b"], r=13, color=B, label="5", off=10, arrow=True), edge(*p["b"], *p["a"], r=13, color=B, label="−3", off=12, arrow=True)]
    return pic(*out, *[node(x, y, k, r=13) for k, (x, y) in p.items()], h=108)


def bf_circle():
    p = {"b": (110, 90), "a": (190, 26), "c": (30, 26)}; assert -3 + 2 + 0 == -1
    out = [edge(*p["b"], *p["a"], r=13, color=Rd, label="−3", off=14, arrow=True), edge(*p["a"], *p["c"], r=13, color=Rd, label="2", off=10, arrow=True), edge(*p["c"], *p["b"], r=13, color=Rd, label="0", off=10, arrow=True)]
    return pic(*out, *[node(x, y, k, r=13) for k, (x, y) in p.items()], lab(110, 56, Plain("together −1"), Rd), h=110)


def bf_height():
    # the car's roads with the distances from s as heights
    h = {"s": 0, "a": 2, "b": 5, "c": 4}; out = []
    for r, (u, v, w) in enumerate((("b", "a", -3), ("s", "a", 4), ("a", "c", 2))):
        n = w + h[u] - h[v]; assert n >= 0; y = 20 + r * 26; m = lambda x: str(x).replace("-", "−")
        out += [lab(12, y, Plain(f"{u} → {v}"), "black", anchor="start", size=13), lab(98, y, m(w), O if w < 0 else "black", anchor="end", size=14), arrow(110, y - 5, 150, y - 5, Gy), lab(176, y, m(n), B, anchor="end", size=14)]
    return pic(*out, h=80)


# ---------------------------------------------------------------- Minimum Spanning Trees: Kruskal, Prim and Borůvka
def mst_swap():
    # two groups, the cable that is there, and the shorter one
    out = [f'<ellipse cx="42" cy="54" rx="34" ry="44" fill="{LB}" stroke="{B}" stroke-width="1"/>', f'<ellipse cx="178" cy="54" rx="34" ry="44" fill="{LG}" stroke="{G}" stroke-width="1"/>']
    out += [L(52, 32, 168, 32, color=Rd, w=2.4), L(52, 76, 168, 76, color=Gy, w=1.6, dash=True), lab(110, 26, "7", Rd, size=14), lab(110, 70, "9", size=14), lab(110, 94, "take it away")]
    out += [C(x, y, 4, fill="black", stroke="none") for x in (52, 168) for y in (32, 76)]
    return pic(*out, h=104)


# ---------------------------------------------------------------- White, Pink and Brown Noise
def cn_dice():
    # the three dice of the table and their sum
    rows_ = ((3, 5, 2, 6, 1, 4, 4, 2), (4, 4, 1, 1, 5, 5, 3, 3), (2, 2, 2, 2, 6, 6, 6, 6)); s = [sum(c) for c in zip(*rows_)]; assert s == [9, 11, 5, 9, 12, 15, 13, 11]
    X = lambda i: 14 + i * 24; out = []
    for vals, k, col, y0, h in ((s, 1, Pu, 8, 4.6), (rows_[2], 4, B, 84, 4)):
        pts = []
        for i, v in enumerate(vals): pts += [(X(i), y0 + 72 - v * h if col == Pu else y0 + 28 - v * h), (X(i + 1), y0 + 72 - v * h if col == Pu else y0 + 28 - v * h)]
        out.append(P(pts, color=col, w=1.8))
    out += [lab(14, 16, "sum", Pu, anchor="start"), lab(14, 92, "third die", B, anchor="start")]
    return pic(*out, h=116)


# ---------------------------------------------------------------- Pseudorandom Number Generators
def rng_front():
    # the 16 states of 5x + 3 in order: the last binary digit goes back and forth, the first one doesn't
    x, xs = 0, []
    for _ in range(16): xs.append(x); x = (5 * x + 3) % 16
    assert x == 0 and [v % 2 for v in xs] == [0, 1] * 8
    w = 11; x0 = 40; out = []
    for r, (word, f) in enumerate((("first", lambda v: v >> 3), ("last", lambda v: v & 1))):
        y = 14 + r * 34; out.append(lab(x0 - 6, y + 14, word, anchor="end"))
        out += [R(x0 + i * w, y, w - 1.5, 20, fill=B if f(v) else "white", stroke=B, sw=0.8) for i, v in enumerate(xs)]
    return pic(*out, h=76)


# ---------------------------------------------------------------- Arithmetic Coding
def ac_zoom():
    # b, a, c: each time the piece is stretched to the whole width
    probs = [("a", 0.6, B), ("b", 0.3, G), ("c", 0.1, O)]; x0, w = 12, 196; out = []; lo, hi = 0.0, 1.0
    for r, pick in enumerate("bac"):
        y = 8 + r * 38; s = 0
        for name, p, col in probs:
            on = name == pick
            out += [R(x0 + s * w, y, p * w, 20, fill=FILL[col] if on else "white", stroke=col, sw=1.8 if on else 0.9), lab(x0 + (s + p / 2) * w, y + 15, name, col)]
            if on:
                a, b = lo + s * (hi - lo), lo + (s + p) * (hi - lo)
                if r < 2: out += [L(x0 + s * w, y + 21, x0, y + 37, color=Gy, w=0.8, dash=True), L(x0 + (s + p) * w, y + 21, x0 + w, y + 37, color=Gy, w=0.8, dash=True)]
            s += p
        lo, hi = a, b
    assert abs(lo - 0.762) < 1e-9 and abs(hi - 0.78) < 1e-9
    return pic(*out, h=110)


# ---------------------------------------------------------------- Entropy and Information Lower Bounds
def en_ask():
    # ape? bear? cat? and where each answer ends
    p = [(34, 20), (76, 48), (118, 76)]; names = ["ape", "bear", "cat"]; out = []
    for i, (x, y) in enumerate(p):
        out += [R(x - 24, y - 11, 48, 22, fill=LB, stroke=B, sw=1.2), lab(x, y + 5, names[i] + "?", B, size=13)]
        nx, ny = (x + 42, y + 28) if i < 2 else (x + 46, y + 28)
        out += [arrow(x + 14, y + 12, nx - 8, ny - (13 if i < 2 else 4), Gy), lab(x + 38, y + 14, "no", Gy)]
        out += [lab(170 + 0 * i, y + 5, f"{i + 1} question" + ("s" if i else ""), "black", anchor="middle") if i < 2 else lab(196, y + 5, "3", "black")]
    out.append(lab(178, 110, "dog", "black", size=13))
    return pic(*out, h=116)


def en_room():
    # the shares of 0, 10, 110, 111
    x, out = 10, []
    for word, share, name in (("0", 1 / 2, "ape"), ("10", 1 / 4, "bear"), ("110", 1 / 8, "cat"), ("111", 1 / 8, "dog")):
        w = 200 * share; out += [R(x, 10, w, 30, fill=LB, stroke=B, sw=1.2), lab(x + w / 2, 30, word, B), lab(x + w / 2, 56, name)]; x += w
    assert x == 210
    return pic(*out, h=62)


# ---------------------------------------------------------------- Hamming Codes
def hm_xor():
    # the places of the ones in 0110111, digit by digit
    on = [2, 3, 5, 6, 7]; s = 0; out = []
    for v in on: s ^= v
    assert s == 5
    for r, v in enumerate(on):
        y = 16 + r * 17; out.append(lab(66, y, str(v), "black", anchor="end", size=14))
        out += [lab(104 + c * 22, y, f"{v:03b}"[c], B if f"{v:03b}"[c] == "1" else Gy, size=14) for c in range(3)]
    out.append(L(50, 90, 162, 90, color=Gy, w=1.2)); out.append(lab(66, 108, "5", Rd, anchor="end", size=15)); out += [lab(104 + c * 22, 108, "101"[c], Rd, size=15) for c in range(3)]
    return pic(*out, h=114)


# ---------------------------------------------------------------- Catalan Numbers
def cat_arm():
    # eight people, person 1 takes person 4's hand: two on one side, four on the other
    cx, cy, q = 82, 66, 48; at = [(cx + q * math.sin(math.pi / 4 * (i + 0.5)), cy - q * math.cos(math.pi / 4 * (i + 0.5))) for i in range(8)]
    out = [C(cx, cy, q, stroke="#999999"), L(*at[0], *at[3], color=Rd, w=2.6)]
    for i, (x, y) in enumerate(at): out.append(node(x, y, i + 1, r=10, stroke=Rd if i in (0, 3) else B if i in (1, 2) else G))
    return pic(*out, lab(146, 60, Plain("2: 1 way"), B, anchor="start"), lab(146, 80, Plain("4: 2 ways"), G, anchor="start"), h=130)


# ---------------------------------------------------------------- LZ77 and DEFLATE
def lz_self():
    # ba, then copy 7 from 1 back: each a is copied from the one before it
    w = 22; x0 = rowx(9, w); out = [boxes(x0, 30, list("baaaaaaaa"), w=w, h=26, size=15, hi={i: Rd for i in range(2, 9)})]
    for k in range(2, 9): out.append(arc(x0 + (k + 0.5) * w, x0 + (k - 0.5) * w, 29, h=9, color=Rd, arrow=k < 4))
    return pic(*out, lab(110, 76, Plain("7 from 1 back"), Rd, size=13), h=84)


# ---------------------------------------------------------------- Reed-Solomon Codes
def rs_line():
    # heights 3, 5, 1, 9: three lie on one line
    X = lambda k: 34 + k * 48; Y = lambda v: 108 - v * 9.6; out = [L(X(-0.4), Y(0), X(3.4), Y(0), color="#cccccc", w=1), L(X(-0.35), Y(2.3), X(3.35), Y(9.7), color=B, w=1.8)]
    for k, v in enumerate((3, 5, 1, 9)): bad = k == 2; out += [C(X(k), Y(v), 5, fill=Rd if bad else B, stroke=Rd if bad else B), lab(X(k) + (12 if bad else -11), Y(v) + (4 if bad else -5), str(v), Rd if bad else B, size=15)]
    out += [C(X(2), Y(7), 5, fill="white", stroke=Rd, sw=1.6, dash=True), arrow(X(2), Y(1) - 8, X(2), Y(7) + 8, Rd), lab(X(2) - 12, Y(7) - 4, "7", Rd, size=15)]
    return pic(*out, h=116)


# ---------------------------------------------------------------- Simulated Annealing
def sa_hills():
    # the seven heights; from place 2 up over place 4 and down to 6
    v = [5, 3, 4, 6, 2, 1, 4]; X = lambda k: 18 + k * 30.5; Y = lambda h: 100 - h * 14
    out = [P([(X(k), Y(h)) for k, h in enumerate(v)], color="black", w=2)]
    for k, h in enumerate(v): out.append(lab(X(k), 118, str(k + 1), Gy, size=13))
    out += [C(X(1), Y(3), 5.5, fill=Rd, stroke=Rd), lab(X(1), Y(3) + 20, "stuck", Rd), C(X(5), Y(1), 5.5, fill=B, stroke=B), P([(X(1) + 8, Y(3) - 14), (X(2), Y(4) - 16), (X(3), Y(6) - 9), (X(4) + 4, Y(2) - 22)], color=B, w=1.8, dash=True), arrow(X(4) + 4, Y(2) - 22, X(5) - 3, Y(1) - 10, B, w=1.8)]
    return pic(*out, h=124)


# ---------------------------------------------------------------- Newton's Method
def nt_middle():
    # one side 1.5, the other 1.333: the middle, and the truth just below it
    X = lambda v: 20 + (v - 1.25) / 0.3 * 180; out = [L(14, 60, 206, 60, color="#999999", w=1.2)]
    for v, t, col, dy in ((4 / 3, "1.3333", None, -14), (1.5, "1.5", None, -14), (17 / 12, "middle", B, 26)): out += [C(X(v), 60, 5, fill=col or "black", stroke=col or "black"), lab(X(v) + (6 if col else 0), 60 + dy, t, col or "black", anchor="start" if col else "middle")]
    out.append(L(X(2 ** 0.5), 44, X(2 ** 0.5), 76, color=Rd, w=2)); out.append(lab(X(2 ** 0.5) - 4, 92, "the truth", Rd, anchor="end"))
    return pic(*out, h=104)


CUES = {
"catalan-numbers": [
    ("intuition", cat_arm(), "Person $1$ takes the hand of person $4$. Two people are left on one side and four on the other, so there are $1 \\cdot 2$ ways to go on."),
],
"random-number-generators": [
    ("linear-congruential", rng_front(), "The first and the last binary digit of the sixteen numbers, blue for a $1$. The last one goes back and forth.", "Now look at which ones are odd."),
],
"minimum-spanning-tree": [
    ("intuition", mst_swap(), "Two groups of villages. Whoever has the cable of $9$ can take the one of $7$ instead."),
],
"bellman-ford": [
    ("intuition", bf_detour(), "The direct road takes $4$. The detour takes $5$ and gives $3$ back."),
    ("negative-cycles", bf_circle(), "Each time round you have $1$ more in the battery.", "Do one more round than you need."),
    ("potentials", bf_height(), "The roads before and after. None is negative any more.", "Think of height."),
],
"tail-bounds": [
    ("intuition", tb_coin(), "How often $100$ flips give each number of heads. At $75$ the bars are far too low to see."),
    ("amplification", tb_vote(), "How often the majority of $1$, $11$ and $51$ runs is wrong, if each is right two times out of three.", "It can be wrong in both directions."),
],
"fermat-euler": [
    ("intuition", fe_week(), "From Monday on, $2$, $4$, $8$, $16$ and more days. The powers of $2$ only ever get to three of the seven days."),
    ("what-you-can-do-with-it", fe_halfway(), "On the clock with $7$ hours, times $5$ divides by $3$. A third of $6$ is $2$, and a third of $1$ is $5$.", "Divide."),
    ("why-it-holds", fe_shuffle(), "Times $3$, and always what is left after dividing by $7$. No two arrows end at the same number.", "Multiply each of the numbers"),
    ("when-it-is-not-a-prime", fe_last(), "The last digits of the powers of $7$. After $222$ steps you are at $9$.", "What is the last digit"),
],
"entropy": [
    ("intuition", en_ask(), "Ask for the likely one first. The ape takes one question, the cat and the dog take three."),
    ("codes-and-the-kraft-inequality", en_room(), "The room that each code takes. Everything is given away.", "There is only so much room."),
    ("counting-bounds", en_tree(), "Three questions with yes or no have eight different ends, and no more.", "Questions also have a limit"),
],
"arithmetic-coding": [
    ("intuition", ac_zoom(), "$b$, then $a$, then $c$. Each time the piece is stretched and divided again."),
    ("finite-precision", ac_scale(), "The piece lies in the upper half, so the first bit is a $1$. Send it, and double the piece.", "Send what is certain."),
],
"lz77-deflate": [
    ("intuition", lz_self(), "One note makes seven letters. Each $a$ is copied from the one just before it."),
    ("the-deflate-format", lz_canonical(), "If you know the lengths, you can work out the codes by counting upwards.", "Of course the other side must know the codes."),
],
"hamming-codes": [
    ("intuition", hm_xor(), "The places of the ones that arrived, in binary. Columns with an odd number of ones give a $1$. Place $5$ is wrong."),
    ("distance", hm_distance(), "Two allowed words with the distance $3$. With one mistake it is still clear where you belong.", "Count in how many places"),
    ("what-to-watch-out-for", hm_burst(), "Four mistakes in a row. If the blocks are mixed, each gets only one of them.", "Mistakes often come together."),
],
"reed-solomon": [
    ("intuition", rs_line(), "Four points arrive. Three lie on one line, so the red one is wrong, and it should be $7$."),
    ("how-many-errors", rs_poly(), "Five points of a curve that is fixed by three. Any two may be lost.", "For longer messages take a curve."),
    ("how-many-errors", rs_erasure(), "A lost byte costs one extra byte, a wrong one two.", "So the rule is simple."),
],
"coloured-noise": [
    ("intuition", cn_dice(), "The sum of three dice jumps a little all the time and changes its level when the third die is thrown."),
    ("pink", cn_voss(), "When each die is thrown (blue). With every step only one of the slower ones changes.", "You needn't look at all of them"),
],
"floyd-warshall": [
    ("intuition", fw_via(), "The turn of $d$. So far it takes $7$ hours from $b$ to $a$. Through $d$ it takes $5$."),
    ("the-way-itself", fw_next(), "The best way from $b$ to $a$, one town after the other.", "To read off a way"),
    ("negative-weights", fw_diag(), "Three roads in a circle, $2 + 1 - 4 = -1$. The loops leave a negative number for every place on it.", "But you must not win"),
],
"newtons-method": [
    ("intuition", nt_middle(), "One side is too short, the other too long by almost the same. So the middle is much closer than both."),
    ("when-it-fails", nt_fail(), "Here it is almost flat, so the line hits the ground far away on the other side, and the next guess is worse."),
],
"inclusion-exclusion": [
    ("intuition", ie_venn(), "Each region's count in $|A| + |B| + |C| - |A \\cap B| - \\cdots + |A \\cap B \\cap C|$: every element ends up counted once."),
    ("colouring", ie_colour(), "A $3$-colouring is three independent sets covering the vertices: $\\{a, c, d\\}$, $\\{b\\}$, $\\{e\\}$.", "Can the vertices of a graph be coloured"),
],
"simulated-annealing": [
    ("intuition", sa_hills(), "If you only go down, you are stuck at place $2$. The way to the lowest place goes over the hill."),
    ("the-acceptance-rule", sa_accept(), "The chance of a step that is worse by $\\Delta$. At $T = 2$ it is taken often, at $T = 0.1$ hardly ever.", "$T$ is the temperature."),
],
}

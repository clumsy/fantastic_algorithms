"""Detailed margin cues, part R9: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, random
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import Plain, C, L, R, P, T, W, plot, Tex


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- extended Euclid
def ee_table():
    # coins of 8 and 5: each amount is the difference of the two above it, and so are the coins
    rows_ = [(8, 1, 0), (5, 0, 1)]
    while rows_[-1][0] > 1:
        rows_.append(tuple(p - q for p, q in zip(rows_[-2], rows_[-1])))
    assert rows_[-1] == (1, 2, -3) and all(r == 8 * x + 5 * y for r, x, y in rows_)
    out = [lab(52, 13, "pay"), lab(110, 13, "8s", B), lab(168, 13, "5s", G)]
    for k, (r, x, y) in enumerate(rows_):
        yy, last = 34 + k * 19, k == len(rows_) - 1
        for at, v, col in ((52, r, Rd if last else None), (110, x, B), (168, y, G)):
            out.append(T(at, yy, str(v).replace("-", "\u2212"), size=14, color=col))
    return pic(*out, h=34 + 4 * 19 + 8)


def ee_swap():
    # five sixes and three tens are both 30
    out = [boxes(20, 10, ["6"] * 5, w=36, h=22, hi={i: B for i in range(5)}), boxes(20, 40, ["10"] * 3, w=60, h=22, hi={i: Rd for i in range(3)})]
    out.append(lab(110, 80, "both are 30", Gy))
    return pic(*out, h=86)


# ---------------------------------------------------------------- Stoer-Wagner
def sw_order():
    p = {"a": (24, 60), "b": (90, 20), "c": (90, 100), "d": (180, 60)}
    e = [("a", "b", "3"), ("a", "c", "1"), ("b", "c", "2"), ("b", "d", "1"), ("c", "d", "4")]
    out = [edge(*p[x][:2], *p[y][:2], r=12, color="#999999", label=w) for x, y, w in e]
    order = {"a": "1", "b": "2", "c": "3", "d": "4"}
    for k, (x, y) in p.items():
        out.append(node(x, y, k, r=12, stroke=Rd if k == "d" else B))
        out.append(lab(x + 16 if y < 60 else x, y - 8 if y < 60 else y + 26, f"#{order[k]}", Rd if k == "d" else B, anchor="start" if y < 60 else "middle"))
    out.append(lab(212, 112, "w = 5", Rd, anchor="end"))
    return pic(*out, h=128)


# ---------------------------------------------------------------- min-cost flow
def mcf_refund():
    p = {"s": (18, 60), "a": (90, 20), "b": (90, 100), "t": (196, 60)}
    out = [edge(*p["s"], *p["a"], r=12, color=B, label="1", arrow=True), edge(*p["a"], *p["b"], r=12, color=B, label="1", arrow=True, off=-9),
           edge(*p["b"], *p["t"], r=12, color=B, label="1", arrow=True, off=-9),
           edge(*p["s"], *p["b"], r=12, color=Rd, label="3", arrow=True, off=-9), edge(*p["a"], *p["t"], r=12, color=Rd, label="3", arrow=True)]
    out.append(f'<path d="M{p["b"][0] + 8:.0f},{p["b"][1] - 12:.0f} C108,70 108,50 {p["a"][0] + 8:.0f},{p["a"][1] + 13:.0f}" fill="none" stroke="red" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#cue-ar-red)"/>')
    for k, (x, y) in p.items():
        out.append(node(x, y, k, r=12))
    out.append(lab(124, 66, "−1", Rd, anchor="start"))
    return pic(*out, h=120)


# ---------------------------------------------------------------- segment intersection
def si_sweep():
    segs = [((0.05, 0.2), (0.9, 0.75), B), ((0.1, 0.85), (0.85, 0.15), G), ((0.3, 0.5), (0.95, 0.55), O)]
    X = lambda p: (12 + p[0] * 196, 8 + (1 - p[1]) * 96)
    out = []
    for a, b, c in segs:
        out.append(L(*X(a), *X(b), color=c, w=2))
    sx = 0.38
    out.append(L(X((sx, 0))[0], 4, X((sx, 0))[0], 108, color=Gy, w=1.2, dash=True))
    out.append(lab(X((sx, 0))[0] + 4, 118, "sweep", Gy, anchor="start"))
    out.append(C(*X((0.455, 0.49)), 4, fill=Rd, stroke=Rd))
    out.append(lab(X((0.455, 0.49))[0] + 8, X((0.455, 0.49))[1] + 16, "next", Rd, anchor="start"))
    return pic(*out, h=122)


# ---------------------------------------------------------------- Delaunay
def del_flip():
    A, Bp, Cp, D = (30, 70), (110, 18), (190, 70), (110, 104)
    out = []
    def circ(p, q, r):
        ax, ay = p; bx, by = q; cx, cy = r
        d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
        ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
        uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
        return ux, uy, math.dist((ux, uy), p)
    ux, uy, rr = circ(A, Bp, Cp)
    out.append(C(ux, uy, rr, fill="none", stroke=Rd, sw=1, dash=True))
    out.append(P([A, Bp, Cp, D], color="black", w=1.2, close=True))
    out.append(L(*A, *Cp, color=Rd, w=1.6, dash=True)); out.append(L(*Bp, *D, color=B, w=2))
    for p_ in (A, Bp, Cp, D):
        out.append(C(*p_, 3.5, fill="black", stroke="black"))
    out.append(lab(150, 92, "flip", B, anchor="start"))
    return pic(*out, h=116)


def del_hole():
    rnd = random.Random(1)
    pts = [(40, 30), (100, 14), (170, 34), (190, 90), (120, 110), (40, 96)]
    q = (110, 62)
    out = [P(pts, color="#999999", w=1, close=True, fill=LR)]
    for p_ in pts:
        out.append(L(*q, *p_, color=B, w=1.4))
        out.append(C(*p_, 3, fill="black", stroke="black"))
    out.append(C(*q, 4, fill=B, stroke=B)); out.append(lab(q[0] + 8, q[1] - 6, "p", B, anchor="start"))
    return pic(*out, h=118)


# ---------------------------------------------------------------- Gaussian quadrature
def gq_two():
    f = lambda x: x ** 3 + x * x + 0.3
    r = 1 / math.sqrt(3)
    out = inner(plot([f], -1, 1, y0=-0.8, y1=2.4, h=96, colors=(B,), dots=[(-r, f(-r), Rd), (r, f(r), Rd)], vlines=[-r, r], fill="blue"))
    X = lambda v: 12 + (v + 1) / 2 * 196
    return pic(out, lab(X(-r), 110, "−0.577", Rd), lab(X(r), 110, "0.577", Rd), h=114)


def gq_intro():
    return gq_two()


# ---------------------------------------------------------------- monotonic queue
def mq_window():
    a = [1, 3, 2, 5, 4, 1, 3]
    w = 26; x0 = rowx(7, w)
    out = [boxes(x0, 10, [str(v) for v in a], w=w, fills={i: LB for i in range(2, 6)}, hi={3: B, 4: B, 5: B}, sub=[str(i) for i in range(7)])]
    out.append(lab(110, 70, "deque: 5 4 1", B))
    out.append(lab(x0 + 2.5 * w, 70, "", Gy))
    out.append(lab(x0 + 2.5 * w, 88, "2: useless", Gy))
    return pic(*out, h=94)


def mq_dp():
    nums = [10, 2, -10, 5, 20]; k = 2; dp = []
    for i, v in enumerate(nums):
        best = max([dp[j] for j in range(max(0, i - k), i)] or [0])
        dp.append(v + max(0, best))
    w = 34; x0 = 50
    out = [lab(x0 - 6, 23, "nums", anchor="end"), boxes(x0, 8, [str(v) for v in nums], w=w, size=12),
           lab(x0 - 6, 55, "dp", anchor="end"), boxes(x0, 40, [str(v) for v in dp], w=w, size=12, hi={4: Rd, 3: B, 2: Gy}, mono=False)]
    out.append(brace(x0 + 2 * w, x0 + 4 * w, 66, "last k = 2", B))
    return pic(*out, h=92)


# ---------------------------------------------------------------- Miller-Rabin Primality Test
def mr_clocks():
    # the hours whose square is 1: on 7 only the first and the last, on 15 four of them
    out = []
    for (cx, n, r) in ((52, 7, 40), (162, 15, 48)):
        out.append(C(cx, 60, r, fill="none", stroke="#cccccc", sw=1))
        for h in range(n):
            t = 2 * math.pi * h / n; hot = h * h % n == 1; x, y = cx + r * math.sin(t), 60 - r * math.cos(t)
            out.append(C(x, y, 9.5 if hot else 3, fill="white" if hot else "#999999", stroke=(Rd if h not in (1, n - 1) else B) if hot else "#999999", sw=1.6))
            if hot: out.append(lab(x, y + 4.5, str(h), Rd if h not in (1, n - 1) else B, size=12))
        out.append(lab(cx, 65, f"{n}", "black", size=17))
    return pic(*out, h=124)


# ---------------------------------------------------------------- Simplex Method
def sx_runs_out():
    # windows: glass for 6, hours for 9; the shorter bar decides
    out = []; u = 15
    for k, (what, n, col) in enumerate((("glass", 6, Rd), ("hours", 9, None))):
        y = 26 + k * 38; out += [lab(48, y + 15, what, anchor="end"), R(56, y, n * u, 22, fill=LR if col else "white", stroke=col or "#999999"), lab(56 + n * u + 8, y + 16, str(n), col or Gy, anchor="start", size=15)]
    out.append(L(56 + 6 * u, 16, 56 + 6 * u, 96, color=Rd, w=1.6, dash=True))
    return pic(*out, lab(130, 114, "how many windows", Gy), h=120)


def sx_worth():
    # what one more pane and one more hour are worth, times what there is
    out = [lab(96, 18, "there is", Gy), lab(150, 18, "worth", Gy)]
    for k, (what, n, v) in enumerate((("frames", "4", "0"), ("panes", "12", "1.5"), ("hours", "18", "1"))):
        y = 26 + k * 26; out += [lab(62, y + 17, what, anchor="end"), boxes(74, y, [n, v], w=50, h=24, size=14, mono=False, hi={1: B} if v != "0" else {})]
    return pic(*out, lab(124, 122, Plain("18 + 18 = 36"), B), h=128)


# ---------------------------------------------------------------- Divide and Conquer DP Optimisation
def dc_road():
    # eight houses and the best three boxes, at 2, 7.5 and 14
    X = lambda v: 12 + v * 13; h = [1, 2, 3, 7, 8, 13, 14, 15]; out = [L(12, 62, 210, 62, color="#999999", w=1.4)]
    out += [R(X(v) - 5, 50, 10, 12, fill="white", stroke="black") for v in h]
    for a, b in ((0, 3), (3, 5), (5, 8)): m = sum(h[a:b]) / (b - a); out += [C(X(m), 34, 6, fill=Rd, stroke=Rd), P([(X(h[a]) - 7, 72), (X(h[a]) - 7, 78), (X(h[b - 1]) + 7, 78), (X(h[b - 1]) + 7, 72)], color=B, w=1.6)]
    return pic(*out, lab(110, 16, "three boxes", Rd), h=88)


def dc_half():
    # five houses have 4: fewer look up to 4, more from 4 on
    X = lambda v: 12 + (v - 2) * 30; out = [boxes(X(2), 40, [str(v) for v in range(2, 9)], w=28, h=24, size=14, mono=False, hi={2: Rd})]
    out += [arrow(X(4) + 10, 82, X(2) + 6, 82, B), arrow(X(4) + 18, 82, X(8) + 22, 82, B), lab(X(3), 100, "fewer", B), lab(X(7), 100, "more", B), lab(X(4) + 14, 30, "best for five", Rd)]
    return pic(*out, h=106)


# ---------------------------------------------------------------- Convex Hull Trick
def cht_three():
    # 2x, 4 + x and 6: the middle one is above the corner at three kilometres
    X = lambda x: 26 + x * 30; Y = lambda y: 104 - y * 9.4
    out = [L(X(0), Y(0), X(6.2), Y(0), color="#999999", w=1), L(X(0), Y(0), X(0), Y(9.8), color="#999999", w=1)]
    out += [L(X(0), Y(4), X(5.4), Y(9.4), color="#999999", w=1.6, dash=True), L(X(3), Y(6), X(4.8), Y(9.6), color="#999999", w=1.2), L(X(0), Y(6), X(3), Y(6), color="#999999", w=1.2), P([(X(0), Y(0)), (X(3), Y(6)), (X(6), Y(6))], color=B, w=3)]
    out += [C(X(3), Y(6), 4, fill=B, stroke=B), C(X(3), Y(7), 4, fill="white", stroke="black"), lab(X(3), 120, "3 km", Gy), lab(X(3) - 8, Y(7) - 4, "7", "black", anchor="end"), lab(X(3) + 8, Y(6) + 15, "6", B, anchor="start")]
    return pic(*out, h=126)


# ---------------------------------------------------------------- Burrows-Wheeler Transform
def bwt_before():
    # sorted rows of an English text: before "he" there is nearly always a t
    out = []
    for i, (a, b) in enumerate((("he best of", "t"), ("he age of", "t"), ("he worst", "t"), ("he epoch", "t"))):
        y = 10 + i * 25; out += [R(14, y, 124, 21, stroke="#cccccc"), lab(22, y + 15, Plain(a), Gy, anchor="start", size=13), lab(150, y + 15, Plain("..."), Gy), R(166, y, 26, 21, fill=LB, stroke=B), lab(179, y + 15, b, B, size=14)]
    return pic(*out, h=114)


# ---------------------------------------------------------------- Hirschberg's Algorithm
def hb_bridge():
    # a river in the middle: for each bridge the time to it and from it
    out = [R(10, 52, 200, 16, fill=LB, stroke="none", sw=0)]
    for i, (a, b) in enumerate((("2", "2"), ("2", "0"), ("3", "1"))):
        x = 50 + i * 60; on = i == 1; col = O if on else Gy
        out += [R(x - 5, 48, 10, 24, fill="white", stroke=col, sw=2 if on else 1.2), L(110, 12, x, 46, color=col, w=2.4 if on else 1.2), L(x, 74, 110, 108, color=col, w=2.4 if on else 1.2), lab((110 + x) / 2 + (-12 if i == 0 else 12), 30, a, col, size=14), lab((110 + x) / 2 + (-12 if i == 0 else 12), 98, b, col, size=14)]
    return pic(*out, C(110, 12, 5, fill="black"), C(110, 108, 5, fill="black"), h=118)


# ---------------------------------------------------------------- Histogram Method
def hm_next_row():
    # from one row to the next: a tower grows by one, or a pillar takes it away
    out = []
    for x0, hs in ((14, (2, 2, 1)), (134, (0, 3, 2))):
        out.append(L(x0 - 6, 84, x0 + 78, 84, w=1.4))
        for j, v in enumerate(hs):
            x = x0 + j * 25
            if v: out.append(R(x, 84 - v * 22, 21, v * 22, fill=LB, stroke=B, sw=1.4))
            else: out.append(R(x, 62, 21, 22, fill="#888888", stroke="#888888", sw=1))
            out.append(lab(x + 10.5, 101, str(v), B if v else Gy, size=14))
    return pic(*out, L(100, 50, 122, 50, color=Gy, w=1.6, arrow=True), h=106)


CUES = {
"histogram-method": [
    ("intuition", hm_next_row(), "One row further. Every tower grows by one, but the first has met a pillar and is gone."),
],
"hirschberg": [
    ("intuition", hb_bridge(), "It is like a river with bridges. For each one add the way to it and the way from it. The smallest sum wins."),
],
"burrows-wheeler": [
    ("intuition", bwt_before(), "Rows that begin with the same word stand together, and the letter before that word is nearly always the same."),
],
"convex-hull-trick": [
    ("intuition", cht_three(), "At three kilometres the two blue firms take $6$, and the dashed one takes $7$. So it is never the cheapest."),
],
"divide-and-conquer-dp": [
    ("intuition", dc_half(), "For five houses the best place is $4$. So fewer houses look only to the left of it, and more only to the right."),
    ("k-means-on-a-line", dc_road(), "All eight houses with three boxes. Each stands at the average of its houses.", "And three boxes?"),
],
"simplex": [
    ("intuition", sx_runs_out(), "The glass is enough for $6$ windows and the hours for $9$. What runs out first says how far you can go."),
    ("one-more-hour", sx_worth(), "What there is, times what one more of it is worth. Together that is exactly what the best plan brings.", "Calculate $12$ panes at $1.5$"),
],
"miller-rabin": [
    ("intuition", mr_clocks(), "The hours that give $1$ when you square them. With $7$ hours only the first and the last. With $15$ there are two more, in red."),
],
"extended-euclid": [
    ("intuition", ee_table(), "Coins of $8$ and $5$. Every row is the difference of the two rows above it, down to $1$."),
    ("every-way-to-pay", ee_swap(), "Five sixes are worth as much as three tens, so you can always swap them.", "Swap some of them"),
],
"stoer-wagner": [
    ("intuition", sw_order(), "From $a$, pull in the most tightly tied vertex: $b$ ($3$), then $c$ ($1 + 2$), last $d$ with $1 + 4 = 5$, the cut of the phase."),
],
"min-cost-flow": [
    ("intuition", mcf_refund(), "Unit capacities: first $s, a, b, t$ costs $3$; then $s, b$, back over $a \\to b$ for a refund of $1$, and $a, t$: $3 - 1 + 3 = 5$, total $8$."),
],
"segment-intersection": [
    ("intuition", si_sweep(), "Blue and green are neighbours on the sweep line, so their crossing (red) is the next event found."),
],
"delaunay": [
    ("intuition", del_flip(), "The large circle contains the fourth point, so the red cut is bad. Take the blue one."),
    ("bowyer-watson", del_hole(), "The triangles whose circles contain the new point are gone. It is joined to every corner of the hole.", "How do you draw it"),
],
"monotonic-queue": [
    ("intuition", mq_window(), "In the window $[2, 6)$ the deque keeps $5, 4, 1$, decreasing; the $2$ before $5$ can never be the maximum again."),
    ("in-a-dynamic-program", mq_dp(), "LeetCode 1425 with $10, 2, -10, 5, 20$ and $k = 2$: $dp_4 = 20 + \\max(dp_2, dp_3) = 37$.", "Many DPs have the form"),
],
}

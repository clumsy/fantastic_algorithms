"""Detailed margin cues, part R2: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math
from richlib import (pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import Plain, C, L, R, P, T, W, plot, Tex


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- cuckoo hashing
def cuckoo_buckets():
    w, h = 22, 20; out = []
    for t, (x0, fill) in enumerate(((20, ["a", "b", None, None]), (124, ["c", "d", "e", "f"]))):
        out.append(lab(x0 + 2 * w, 14, f"h{'₁₂'[t]}(x)"))
        out.append(boxes(x0, 20, [s or "" for s in fill], w=w, h=h, hi={i: B for i, s in enumerate(fill) if s}, size=12))
    out.append(boxes(20 + 2 * w, 20, ["x"], w=w, h=h, hi={0: Rd}, size=12))
    out.append(lab(110, 64, "free: no kick", Rd))
    out.append(lab(20, 88, "b = 1: 50%", Gy, anchor="start")); out.append(lab(200, 88, "b = 4: 95%", B, anchor="end"))
    return pic(*out, h=94)


# ---------------------------------------------------------------- cycle detection
def rho(cx=166, cy=56, r=34, tail=4, loop=6, tort=None, hare=None):
    pts = []
    for i in range(tail):
        pts.append((16 + i * 28, cy))
    for k in range(loop):
        t = math.pi - 2 * math.pi * k / loop
        pts.append((cx + r * math.cos(t), cy - r * math.sin(t)))
    out = []
    n = tail + loop
    for i in range(n - 1):
        out.append(edge(*pts[i], *pts[i + 1], r=10, arrow=True, color="#999999", w=1.2))
    out.append(edge(*pts[n - 1], *pts[tail], r=10, arrow=True, color="#999999", w=1.2))
    for i, (x, y) in enumerate(pts):
        col = Rd if i == tort else B if i == hare else G if i == tail else "black"
        out.append(node(x, y, str(i), stroke=col, r=10, size=12))
    return out, pts


def cyc_pollard():
    # f(x) = x^2 + 1 mod 8051 = 83 * 97; modulo 97 the walk 2, 5, 26, 677, ... cycles
    xs = [2, 5, 26, 677, 7474, 2839, 871]
    w = 30; x0 = 8
    out = [lab(x0, 14, "x mod 97", anchor="start")]
    out.append(boxes(x0, 20, [str(x % 97) for x in xs], w=w, h=22, size=12, hi={1: Rd, 4: Rd}, fills={2: LB, 3: LB, 5: LB, 6: LB}))
    out.append(arc(x0 + 4.5 * w, x0 + 1.5 * w, 42, h=18, color=Rd, up=False, arrow=True))
    out.append(lab(x0 + 3 * w, 80, "period 3", Rd)); out.append(lab(212, 80, "gcd = 97", B, anchor="end"))
    return pic(*out, h=88)


# ---------------------------------------------------------------- treap
def treap_implicit():
    vals = ["h", "e", "l", "l", "o"]
    w = 28; x0 = rowx(5, w)
    out = [boxes(x0, 8, vals, w=w, sub=["0", "1", "2", "3", "4"]), lab(110, 70, "split at 2", Rd)]
    out.append(L(x0 + 2 * w, 2, x0 + 2 * w, 36, color=Rd, w=2))
    out.append(boxes(x0 - 14, 80, vals[:2], w=w, hi={0: B, 1: B}))
    out.append(boxes(x0 + 2 * w + 14, 80, vals[2:], w=w, hi={0: G, 1: G, 2: G}))
    return pic(*out, h=108)


# ---------------------------------------------------------------- perfect hashing
def ph_levels():
    # the post's figure: 8 keys; level sizes 12, 8, 6, 6; a settled key shows its index
    levels = [(12, {6: "0", 9: "1", 11: "2"}), (8, {5: "3"}), (6, {}), (6, {0: "4", 1: "5", 3: "6", 4: "7"})]
    w = 15; x0 = 30; out = []
    for k, (n, got) in enumerate(levels):
        y = 6 + k * 26
        out.append(lab(x0 - 5, y + 15, f"L{k}", anchor="end"))
        out.append(boxes(x0, y, [got.get(i, "·") for i in range(n)], w=w, h=20, size=12, hi={i: B for i in got}, mono=False))
    out.append(lab(x0 + 8 * w + 8, 26 + 21, "eel", B, anchor="start"))
    out.append(lab(x0 + 6 * w + 8, 2 * 26 + 21, "all collide", Rd, anchor="start"))
    out.append(lab(x0 + 6 * w + 8, 3 * 26 + 21, "bee…hen", B, anchor="start"))
    return pic(*out, h=6 + 4 * 26)


# ---------------------------------------------------------------- van Emde Boas
def veb_split():
    out = [lab(110, 14, "x = 5 = 01|01")]
    w = 46; x0 = 18
    clusters = [["2", "3"], ["5"], [], ["14"]]
    for c, items in enumerate(clusters):
        col = Rd if c == 1 else B if c == 3 else None
        out.append(R(x0 + c * w, 24, w - 6, 30, fill=FILL.get(col, "white") if col else "white", stroke=col or "#999999", sw=1.6 if col else 0.8))
        out.append(T(x0 + c * w + (w - 6) / 2, 44, " ".join(items) or "–", size=12, color=col))
        out.append(lab(x0 + c * w + (w - 6) / 2, 68, f"c{c}"))
    out.append(lab(30, 96, "summary", anchor="start"))
    out.append(boxes(100, 84, ["1", "1", "0", "1"], w=24, h=20, size=12, hi={3: B, 1: Rd}))
    return pic(*out, h=108)


# ---------------------------------------------------------------- Floyd's and Brent's Cycle Detection
def cyc_behind():
    # the circle 19 16 21 8 5 10 at step 3: the tortoise in 19, the hare in 8, three rooms behind
    rooms = ["19", "16", "21", "8", "5", "10"]; cx, cy, q = 110, 66, 46
    at = [(cx + q * 1.35 * math.sin(math.pi / 3 * k), cy - q * math.cos(math.pi / 3 * k)) for k in range(6)]; out = []
    for k in range(6): out.append(edge(*at[k], *at[(k + 1) % 6], r=13, color=Rd if k >= 3 else "#999999", arrow=True))
    for k, (x, y) in enumerate(at): out.append(node(x, y, rooms[k], r=12, stroke=B if k == 0 else Rd if k == 3 else "black"))
    return pic(*out, lab(130, 20, "tortoise", B, anchor="start"), lab(130, 124, "hare", Rd, anchor="start"), lab(110, 70, "3 behind", Rd), h=132)


# ---------------------------------------------------------------- Fenwick Trees
def fen_seven():
    # the first seven days from the slips 4, 6 and 7
    A = [5, 2, 9, 1, 3, 6, 4, 8]; w = 25; x0 = 10; assert (sum(A[:4]), sum(A[4:6]), A[6]) == (17, 9, 4)
    out = [R(x0 + a * w + 1, y, (b - a) * w - 2, 22, fill=LB, stroke=B) for a, b, y in ((0, 4, 10), (4, 6, 36), (6, 7, 62))]
    out += [lab(x0 + (a + b) / 2 * w, y + 16, t, B, size=14) for a, b, y, t in ((0, 4, 10, "17"), (4, 6, 36, "9"), (6, 7, 62, "4"))]
    out.append(boxes(x0, 90, [str(v) for v in A], w=w, h=22, size=14, mono=False))
    return pic(*out, h=118)


def fen_both():
    # the two obvious ways, and what a correction of day 2 does to them
    out = [lab(110, 16, "single days", Gy), boxes(50, 24, ["5", "2", "9", "1"], w=30, h=24, size=14, mono=False, hi={1: Rd}), lab(110, 74, "all sums", Gy), boxes(50, 82, ["5", "7", "16", "17"], w=30, h=24, size=14, mono=False, hi={1: Rd, 2: Rd, 3: Rd})]
    return pic(*out, h=112)


# ---------------------------------------------------------------- Hungarian Algorithm
def hung_row():
    # taking 2 from Ann's row: every plan uses one of these numbers
    out = [lab(38, 30, "Ann", anchor="end"), boxes(48, 12, ["9", "2", "7", "8"], w=36, h=28, size=16, mono=False), arrow(120, 46, 120, 66, Gy), lab(130, 61, "minus 2", B, anchor="start")]
    out.append(boxes(48, 72, ["7", "0", "5", "6"], w=36, h=28, size=16, mono=False, hi={1: B}))
    return pic(*out, h=110)


def hung_stuck():
    # Ann and Bob both have their only zero at the roof
    p = {"Ann": (40, 24), "Bob": (40, 84), "roof": (170, 24), "walls": (170, 84)}; out = []
    for a, b, col, d in (("Ann", "roof", Rd, False), ("Bob", "roof", Rd, False), ("Bob", "walls", B, True)): out.append(edge(p[a][0] + 12, p[a][1], p[b][0] - 14, p[b][1], r=14, color=col, w=2, dash=d))
    for k, (x, y) in p.items(): out += [R(x - 27, y - 13, 54, 26, fill="white", stroke="black", rx=8), lab(x, y + 5, k, "black", size=14)]
    return pic(*out, lab(105, 104, "1 more", B), h=112)


# ---------------------------------------------------------------- Suffix Arrays and LCP
def sa_block():
    # the endings of banana that begin with ana stand together
    out = []; w = 20
    for r, e in enumerate(("a", "ana", "anana", "banana", "na", "nana")):
        hot = e.startswith("ana"); y = 6 + r * 21
        for k, ch in enumerate(e): out += [R(34 + k * w, y, w, 18, fill=LB if hot and k < 3 else "white", stroke=B if hot and k < 3 else "#999999"), lab(34 + k * w + w / 2, y + 14, ch, B if hot and k < 3 else "black", size=13)]
    return pic(*out, P([(150, 28), (156, 28), (156, 66), (150, 66)], color=B, w=1.6), lab(162, 52, "ana", B, anchor="start", size=15), h=134)


def sa_two():
    # anana against ana after two letters: look two places on, 1 against 0
    out = []
    for y, first, second in ((12, "an", "ana"), (58, "an", "a")): out += [boxes(20, y, [first], w=44, h=28, size=15, mono=False), boxes(70, y, [second], w=54, h=28, size=15, mono=False), arrow(130, y + 14, 152, y + 14, Gy)]
    out += [lab(166, 32, "1", "black", size=17), lab(166, 78, "0", B, size=17), lab(178, 77, "first", B, anchor="start")]
    return pic(*out, h=98)


# ---------------------------------------------------------------- Karger's Min Cut
def karger_glue():
    # A and C glued together: the two roads to D stay, side by side
    out = [L(26, 24, 26, 90, color=Rd, w=3), L(26, 24, 84, 57, color=Gy), L(26, 90, 84, 57, color=Gy), C(26, 24, 12), C(26, 90, 12), C(84, 57, 12)]
    out += [lab(26, 29, "A", "black", size=14), lab(26, 95, "C", "black", size=14), lab(84, 62, "D", "black", size=14), arrow(106, 57, 126, 57)]
    out += [L(154, 51, 202, 51, color=Gy), L(154, 63, 202, 63, color=Gy), C(150, 57, 18, fill=LR, stroke=Rd), C(202, 57, 12), lab(150, 62, "AC", "black", size=14), lab(202, 62, "D", "black", size=14)]
    return pic(*out, h=112)


# ---------------------------------------------------------------- Treaps
def treap_lots():
    # three numbers that came in order; the lots put 20 at the top
    out = [L(30, 22, 58, 58, color="#999999"), L(58, 58, 86, 94, color="#999999")]
    for x, y, k in ((30, 22, "10"), (58, 58, "20"), (86, 94, "30")): out += [C(x, y, 13), lab(x, y + 5, Plain(k), "black", size=13)]
    out += [arrow(96, 52, 122, 52), L(168, 34, 142, 72, color="#999999"), L(168, 34, 194, 72, color="#999999")]
    for x, y, k, z, dx in ((168, 34, "20", "63", 24), (142, 72, "10", "12", 0), (194, 72, "30", "18", 0)): out += [C(x, y, 13, fill=LB if k == "20" else "white", stroke=B if k == "20" else "black"), lab(x, y + 5, Plain(k), B if k == "20" else "black", size=13), lab(x + dx, y + (0 if dx else 28), Plain(z), Gy)]
    return pic(*out, h=112)


# ---------------------------------------------------------------- Xor Filters
def xf_boxes():
    # cat has the digit 5, and its boxes contain 3, 2 and 0
    out = [R(74, 8, 72, 26, fill=LB, stroke=B, rx=4), lab(110, 26, "cat   5", B, size=15)]
    for x, v in ((40, "3"), (110, "2"), (180, "0")): out += [L(110, 34, x, 66, color=B, w=1.6), R(x - 17, 66, 34, 30), lab(x, 87, v, "black", size=17)]
    return pic(*out, lab(75, 87, "+", Gy, size=17), lab(145, 87, "+", Gy, size=17), h=104)


# ---------------------------------------------------------------- Cuckoo Hashing
def ck_two():
    # x moves in where a lives, and a goes to its other nest
    out = [R(84, 48, 44, 28, fill="#ffe2d9", stroke=O, sw=1.8), lab(106, 68, "bee", O, size=14), R(170, 48, 44, 28, fill=LB, stroke=B, sw=1.8), lab(192, 68, "bee", B, size=14), lab(26, 67, "gnu", "black", size=15), arrow(44, 62, 80, 62), P([(118, 44), (130, 24), (170, 22), (186, 38)], color=O, w=1.8), arrow(180, 31, 188, 44, O, w=1.8)]
    return pic(*out, lab(106, 96, "left", Gy), lab(192, 96, "right", Gy), h=106)


CUES = {
"xor-filter": [
    ("intuition", xf_boxes(), "The name cat has the digit $5$. Its three boxes add up to $5$, so it is probably on the list."),
],
"karger-min-cut": [
    ("intuition", karger_glue(), "The red road is drawn, so A and C become one lump. Both roads to D stay, and now they count twice."),
],
"suffix-array": [
    ("intuition", sa_block(), "All endings that begin with ana stand together. You only have to find the first and the last."),
    ("building-sa", sa_two(), "Both begin with an. What follows has a number already, and the smaller one comes first.", "After two letters, anana and ana still have"),
],
"hungarian": [
    ("intuition", hung_row(), "Every plan uses exactly one of Ann's numbers. So every plan gets cheaper by $2$, and the best one stays the best."),
    ("the-algorithm", hung_stuck(), "Two want the roof (red). The cheapest way out costs $1$ more, Bob and the walls.", "Ann and Bob both have their only zero"),
],
"fenwick-tree": [
    ("introduction", fen_both(), "Correct the second day. With single days one number changes. With all sums everything after it changes too.", "Adding up is slow."),
    ("intuition", fen_seven(), "The first seven days from three slips, $17 + 9 + 4 = 30$. The eighth day isn't needed."),
],
"cuckoo-hashing": [
    ("intuition", ck_two(), "The gnu moves into the nest of the bee. The bee goes to its second nest on the other side."),
    ("buckets-and-filters", cuckoo_buckets(), "With room for four in each nest nobody has to move until both nests are full. So the table can be $95$ percent full.", "Half empty is a pity"),
],
"cycle-detection": [
    ("intuition", cyc_behind(), "Step $3$ in the building with nine rooms. The hare is three rooms behind the tortoise, then two, then one."),
    ("pollard-rho", cyc_pollard(), "The same walk, seen modulo $97$. It goes $5, 26, 95$ over and over.", "We can't see it"),
],
"treap": [
    ("intuition", treap_lots(), "Three numbers came in order and would hang in a chain. The lots $12$, $63$ and $18$ put the $20$ at the top."),
    ("implicit-treaps", treap_implicit(), "The letters are found by counting. Cut after the second one, and you have “he” and “llo”."),
],
"perfect-hashing": [
    ("intuition", ph_levels(), "Each level keeps the keys that landed alone; a key's index is the count of set bits before it: $fox, gnu, ant = 0, 1, 2$, $eel = 3$."),
],
"van-emde-boas": [
    ("intuition", veb_split(), "$x = 5$ is cluster $1$, offset $1$; nothing follows in cluster $1$, so the summary points to cluster $3$ and its minimum $14$."),
],
}

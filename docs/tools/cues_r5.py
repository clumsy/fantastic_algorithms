"""Detailed margin cues, part R5: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, random
from math import gcd
from richlib import (hbars, pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import Plain, C, L, R, P, T, W, plot, Tex


def inner(s):
    return s[s.index(">") + 1:s.rindex("</svg>")]


# ---------------------------------------------------------------- eertree
def eer_counts():
    w = 46; x0 = 40
    names = ["ee", "e", "r", "t", "rtr"]
    own = [1, 2, 1, 1, 1]
    out = [lab(x0 - 6, 23, "own", anchor="end")]
    out.append(boxes(x0, 8, [f"{n}:{c}" for n, c in zip(names[:4], own[:4])], w=w, h=22, size=12, mono=False))
    out.append(lab(x0 - 6, 75, "total", B, anchor="end"))
    out.append(boxes(x0, 60, ["ee:1", "e:3", "r:1", "t:1"], w=w, h=22, size=12, mono=False, hi={1: B}))
    out.append(arc(x0 + 0.5 * w, x0 + 1.5 * w, 32, h=-18, color=Rd, arrow=True, up=True))
    out.append(lab(x0 + w, 50, "+1", Rd))
    return pic(*out, h=90)


# ---------------------------------------------------------------- Pollard rho (n = 8383 = 83 * 101)
def pr_walk(n=8383, p=83, k=11):
    x = 2; xs = []
    for _ in range(k):
        xs.append(x); x = (x * x + 1) % n
    return xs


# ---------------------------------------------------------------- count sketch
def cs_square():
    out = [lab(110, 16, "s(a)·Z = f_a + noise")]
    terms = [("f_a", "5", B), ("−3·s_a s_b", "", Gy)]
    vals = [5, -3, 2, -4]
    xs = [30, 80, 130, 180]
    for x, v, nm in zip(xs, vals, "abcd"):
        col = B if nm == "a" else Gy
        h = abs(v) * 8
        y0 = 70
        out.append(R(x - 10, y0 - h if v > 0 else y0, 20, h, fill=FILL.get(col, "#dddddd") if col == B else "#dddddd", stroke=col, sw=1))
        out.append(lab(x, y0 + 50 if v > 0 else y0 + h + 14, "", col))
        out.append(lab(x, 116, nm, col))
    out.append(L(10, 70, 210, 70, color="#999999", w=1))
    return pic(*out, h=120)


# ---------------------------------------------------------------- Floyd-Rivest
def fr_bracket():
    rnd = random.Random(5)
    xs = [rnd.random() for _ in range(60)]
    X = lambda v: 12 + v * 196
    out = [L(12, 40, 208, 40, color="#999999", w=1)]
    lo, hi = 0.44, 0.56
    out.append(R(X(lo), 26, X(hi) - X(lo), 28, fill=LB, stroke=B, sw=1))
    for v in xs:
        col = B if lo <= v <= hi else Gy
        out.append(C(X(v), 40, 2.2, fill=col, stroke=col))
    out.append(lab(X(lo), 20, "u", B)); out.append(lab(X(hi), 20, "v", B))
    out.append(L(X(0.5), 56, X(0.5), 64, color=Rd, w=2)); out.append(lab(X(0.5), 78, "median", Rd))
    return pic(*out, h=84)


def fr_compare():
    return hbars([("Floyd-Rivest", 1.65, B), ("quickselect", 2.67, Gy)], fmt=lambda v: f"{v}n")


# ---------------------------------------------------------------- Aho-Corasick
AC_POS = {"": (110, 12), "h": (50, 44), "s": (170, 44), "he": (26, 78), "hi": (74, 78), "sh": (170, 78),
          "her": (26, 112), "his": (74, 112), "she": (170, 112), "hers": (26, 146)}
AC_PAT = {"he", "she", "his", "hers"}


def ac_trie(fail=(), out_links=(), h=160, hi=()):
    o = []
    for k in AC_POS:
        if k:
            o.append(edge(*AC_POS[k[:-1]], *AC_POS[k], r=10, color="#999999", label=k[-1], lcol=Gy, off=8))
    for a, b, col in fail:
        o.append(edge(*AC_POS[a], *AC_POS[b], r=10, color=col, dash=True, arrow=True, w=1.4))
    for k, (x, y) in AC_POS.items():
        o.append(node(x, y, "", r=10, stroke=Rd if k in hi else B if k in AC_PAT else "black"))
    return o


# ---------------------------------------------------------------- Predictive Text
def pt_note():
    # they, 30, goes along t and th, where the has 50, and gets only the note at they
    out = []
    for i, (b, n) in enumerate((("t", "the"), ("th", "the"), ("the", "the"), ("they", "they"))):
        x = 6 + i * 54; on = i == 3
        out += [R(x, 12, 42, 26, rx=7, stroke=B if on else "black"), lab(x + 21, 30, Plain(b), B if on else "black", size=15), R(x + 3, 48, 36, 22, fill=LB if on else "#eeeeee", stroke=B if on else "#999999"), lab(x + 21, 64, n, B if on else Gy, size=13)]
        if i: out.append(arrow(x - 12, 25, x - 1, 25))
    return pic(*out, lab(100, 90, Plain("the has 50"), Gy), lab(188, 90, Plain("30"), B), h=98)


# ---------------------------------------------------------------- Aho-Corasick
def ac_jump():
    # she ends with he: the last two letters stay
    out = []
    for i, c in enumerate("she"): out += [R(30 + i * 30, 10, 30, 30, fill=LB if i else "white", stroke=B if i else "#999999"), lab(45 + i * 30, 31, c, B if i else Gy, size=17)]
    for i, c in enumerate("her"): out += [R(60 + i * 30, 66, 30, 30, fill=LB if i < 2 else "white", stroke=B if i < 2 else O), lab(75 + i * 30, 87, c, B if i < 2 else O, size=17)]
    out += [L(75, 42, 75, 64, color=B, w=1.6, dash=True), L(105, 42, 105, 64, color=B, w=1.6, dash=True)]
    return pic(*out, lab(150, 30, "no r here", Gy, anchor="start"), lab(166, 86, "goes on", O, anchor="start"), h=104)


# ---------------------------------------------------------------- Booth's Least Rotation
def booth_ring():
    # the beads of BANANA in a ring, with the best beginning in blue
    out = []
    for i, c in enumerate("BANANA"):
        a = -math.pi / 2 + i * math.pi / 3; x, y = 78 + 42 * math.cos(a), 62 + 42 * math.sin(a); on = i == 5
        out += [C(x, y, 14, fill=LB if on else "white", stroke=B if on else "black", sw=2 if on else 1.2), lab(x, y + 5, c, B if on else "black", size=15)]
    return pic(C(78, 62, 42, fill="none", stroke="#dddddd"), *out, lab(136, 44, Plain("begin here:"), B, anchor="start"), lab(136, 66, Plain("ABANAN"), "black", anchor="start", size=14), h=124)


# ---------------------------------------------------------------- AMS and Count Sketch
def cs_rope():
    # five pull at a rope, three to the right and two to the left: only one is felt
    out = [L(16, 46, 204, 46, color="#999999", w=2.4)]
    for i, d in enumerate((1, -1, 1, 1, -1)):
        x = 34 + i * 38; out.append(arrow(x - 13 * d, 26 if d > 0 else 66, x + 13 * d, 26 if d > 0 else 66, B if d > 0 else O, w=2.2))
    return pic(*out, lab(110, 96, Plain("3 − 2 = 1"), "black", size=15), h=106)


# ---------------------------------------------------------------- Eertrees
def eer_wrap():
    # t, then r on both sides, then e on both sides
    out = []
    for k, w in enumerate(("t", "rtr", "ertre")):
        x0 = 110 - len(w) * 14; y = 8 + k * 36
        for i, c in enumerate(w):
            end = len(w) > 1 and i in (0, len(w) - 1); out += [R(x0 + i * 28, y, 28, 28, fill=LB if end else "white", stroke=B if end else "#999999"), lab(x0 + i * 28 + 14, y + 20, c, B if end else "black", size=16)]
    return pic(*out, h=116)


# ---------------------------------------------------------------- Freivalds' Algorithm
def frei_coin():
    # a coin for each shop: 1 and 3 take part, and the mistake in shop 3 shows
    out = []
    for i, (on, v) in enumerate(((True, "8"), (False, "11"), (True, "10"))):
        x = 24 + i * 60
        out += [R(x, 40, 46, 30, fill=LB if on else "white", stroke=B if on else "#999999", sw=1.8 if on else 1), lab(x + 23, 61, Plain(v), (O if i == 2 else B) if on else Gy, size=17), lab(x + 23, 28, Plain(f"shop {i + 1}"), B if on else Gy)]
    return pic(*out, lab(107, 96, Plain("8 + 10 = 18"), "black", size=15), lab(107, 116, Plain("should be 17"), O, size=13), h=122)


# ---------------------------------------------------------------- Gomory-Hu Trees
def gh_way():
    # from A to D in the tree: 5, 8, 7; the smallest decides
    out = []; xs = (18, 78, 142, 202)
    for i, (n, c) in enumerate((("5", B), ("8", Gy), ("7", Gy))):
        out += [L(xs[i], 46, xs[i + 1], 46, color=c, w=4 if i == 0 else 2.4 if i == 2 else 5, dash=False), lab((xs[i] + xs[i + 1]) / 2, 34, n, c, size=16)]
    out += [x for k, v in enumerate("ABCD") for x in (C(xs[k], 46, 12), lab(xs[k], 51, v, "black", size=14))]
    return pic(*out, lab(48, 84, Plain("the smallest"), B), h=92)


# ---------------------------------------------------------------- Pollard's Rho
def pr_clock():
    # two numbers far apart on the line stand at the same hour of the hidden clock
    out = [L(12, 22, 208, 22, color=Gy, w=1.6), C(110, 76, 26, fill="white", stroke="black", sw=1.6)]
    for x, t in ((58, "240"), (168, "354")): out += [C(x, 22, 5, fill=B, stroke=B), lab(x, 13, t, B, size=14), L(x, 30, 110 + (x - 110) * 0.18, 47, color=Gy, w=1.2, dash=True)]
    for h in range(19): a = 2 * math.pi * h / 19; out.append(L(110 + 22 * math.sin(a), 76 - 22 * math.cos(a), 110 + 26 * math.sin(a), 76 - 26 * math.cos(a), w=1))
    a = 2 * math.pi * 12 / 19
    return pic(*out, L(110, 76, 110 + 18 * math.sin(a), 76 - 18 * math.cos(a), color=O, w=3), h=106)


# ---------------------------------------------------------------- Power of Two Choices
def pt_two_queues():
    # one glance at two queues, and the shorter one is joined
    out = []
    for x, n in ((52, 4), (150, 1)):
        out.append(R(x - 16, 8, 32, 14, fill="#dddddd", stroke=Gy))
        for i in range(n): out.append(C(x, 34 + i * 16, 6, fill="white", stroke="black", sw=1.3))
    return pic(*out, C(102, 88, 7, fill=O, stroke=O), L(112, 82, 142, 58, color=O, w=2, arrow=True), h=102)


# ---------------------------------------------------------------- Priority Sampling
def ps_stands_for():
    # one of four small ones gets past the bar and counts for all four
    out = [L(10, 40, 210, 40, color=O, w=2, dash=True)]
    for i in range(4):
        x = 24 + i * 34; on = i == 2; h = 22; y = 14 if on else 66; out.append(R(x, y, 22, h, fill=LB if on else "#eeeeee", stroke=B if on else "#999999", sw=2 if on else 1.2))
    return pic(*out, lab(182, 28, "× 4", B, size=17), L(136, 26, 162, 24, color=B, w=1.8, arrow=True), h=96)


# ---------------------------------------------------------------- Rabin-Karp
def rk_frame():
    # the frame moves on by one: one digit goes out, one comes in, the sum changes only by these two
    out = []
    for i, ch in enumerate("1432"):
        c = O if i == 0 else B if i == 3 else "#999999"; out += [R(50 + i * 30, 12, 30, 34, fill="#ffe2d9" if i == 0 else LB if i == 3 else "white", stroke=c, sw=1.8 if i in (0, 3) else 1), lab(65 + i * 30, 36, ch, c if i in (0, 3) else "black", size=19)]
    return pic(*out, L(46, 28, 24, 28, color=O, w=2, arrow=True), L(196, 28, 174, 28, color=B, w=2, arrow=True), lab(110, 80, Plain("8 − 1 + 2 = 9"), "black", size=18), h=92)


# ---------------------------------------------------------------- Welzl's Smallest Enclosing Circle
def welzl_outside():
    # a circle that has to grow until a new house lies on its edge
    return pic(C(88, 68, 40, fill="white", stroke="gray", sw=1.4, dash=True), C(104, 62, 54, fill="none", stroke=B, sw=2), *[R(x - 5, y - 5, 10, 10, sw=1.4) for x, y in ((54, 84), (76, 50), (102, 84))], R(145, 30, 12, 12, fill="#ffe2d9", stroke=O, sw=2), T(166, 24, Plain("new"), size=14, color=O, anchor="start"), h=126)


# ---------------------------------------------------------------- Ziggurat Algorithm
def zig_corner():
    # one step, the part under the step above, and the corner where one has to look
    return pic(R(14, 58, 178, 36, fill="white", stroke=B, sw=1.6), R(14, 58, 132, 36, fill=LB, stroke="none", sw=0), R(14, 22, 132, 36, fill="white", stroke="#999999", sw=1.2), P([(124, 22), (146, 57), (192, 94), (212, 104)], color="black", w=2),
               T(76, 82, Plain("surely under it"), size=14, color=B), T(76, 46, Plain("step above"), size=14, color="gray"), C(180, 68, 4, fill=O, stroke=O), T(204, 50, Plain("look"), size=14, color=O, anchor="end"), h=110)


def zig_two_rolls():
    # two dice that know nothing of each other
    return pic(R(36, 16, 42, 42, fill=LB, stroke=B, sw=1.8, rx=7), R(142, 16, 42, 42, fill="#ffe2d9", stroke=O, sw=1.8, rx=7), C(48, 28, 3.5, fill=B, stroke=B), C(66, 46, 3.5, fill=B, stroke=B), C(163, 37, 3.5, fill=O, stroke=O), T(57, 78, Plain("which step"), size=14, color=B), T(163, 78, Plain("how far"), size=14, color=O), h=88)


CUES = {
"ziggurat": [
    ("intuition", zig_corner(), "Only in the corner does anybody have to look at the curve."),
    ("a-subtle-flaw", zig_two_rolls(), "Two rolls, and neither knows anything of the other."),
],
"welzl": [
    ("intuition", welzl_outside(), "The new one was outside. So now it lies on the edge."),
],
"rabin-karp": [
    ("intuition", rk_frame(), "From 143 to 432. The 1 goes out, the 2 comes in, and the 4 and the 3 needn't be looked at."),
],
"priority-sampling": [
    ("intuition", ps_stands_for(), "Of four equal small ones one gets past the bar on average. So it counts for all four."),
],
"power-of-two-choices": [
    ("intuition", pt_two_queues(), "Look at two and join the shorter one. The left queue only grows if the other one is just as long."),
],
"pollard-rho": [
    ("intuition", pr_clock(), "240 and 354 look different. But on a clock with 19 hours the hand stands at 12 both times."),
],
"gomory-hu": [
    ("intuition", gh_way(), "From A to D you pass $5$, $8$ and $7$. So $5$ cables have to break to separate them."),
],
"freivalds": [
    ("intuition", frei_coin(), "Bob’s row, and the coins chose shops $1$ and $3$. From the prices he would pay $17$ there, so something is wrong."),
],
"eertree": [
    ("intuition", eer_wrap(), "Put the same letter on both sides, and a palindrome becomes a longer one. That is how all of them grow."),
],
"count-sketch": [
    ("intuition", cs_rope(), "Five people pull, three to the right and two to the left. What you feel is the strength of a single one."),
],
"booth-rotation": [
    ("intuition", booth_ring(), "Clockwise from the blue bead you read ABANAN. No other bead gives a word that comes earlier in the dictionary."),
],
"aho-corasick": [
    ("intuition", ac_jump(), "After “she” no r can follow. But “she” ends with “he”, and from there it goes on to “her”."),
],
"predictive-text": [
    ("intuition", pt_note(), "“They” with $30$ goes past three notes that say “the” with $50$. Only on the last one does it write its own name."),
],
"floyd-rivest": [
    ("intuition", fr_bracket(), "Two of those you asked lie just below and just above the middle. Only the few points between them, in blue, are looked at again."),
    ("the-classic-implementation", fr_compare(), "Comparisons per number for the middle of a million. With a survey it is hardly more than the least that is possible.", "With plain numbers"),
],
}
CUES["welzl"] = CUES["welzl"][:1]

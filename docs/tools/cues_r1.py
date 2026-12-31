"""Detailed margin cues, part R1: the posts' own small examples, labelled (see richlib.py). See cues.py."""
import math, random
from richlib import (pic, lab, arrow, node, edge, net, boxes, row, rowx, cw, arc, brace, vbars, btree,
                     B, Rd, G, O, Pu, Gy, LB, LR, LG, FILL)
from cuelib import Plain, C, L, R, P, T, W, plot, Tex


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
def dp_stairs():
    # five steps with the number of ways to each, and the two last moves to the top
    out = []; x0, y0, w, h = 14, 104, 38, 15
    for k, n in enumerate(("1", "2", "3", "5", "8")):
        x, y = x0 + k * w, y0 - (k + 1) * h
        out += [L(x, y + h, x, y, w=1.8), L(x, y, x + w, y, w=1.8), T(x + w / 2, y + h + 4, Plain(n), size=16, color=O if n == "8" else B if n in "35" else None)]
    top = (x0 + 4.5 * w, y0 - 5 * h - 4)
    out += [P([(x0 + 3.5 * w, y0 - 4 * h - 4), (x0 + 3.5 * w, top[1] - 12), (top[0] - 6, top[1] - 12)], color=B, w=1.8), L(top[0] - 7, top[1] - 12, top[0], top[1], color=B, w=1.8, arrow=True)]
    out += [P([(x0 + 2.5 * w, y0 - 3 * h - 4), (x0 + 2.5 * w, top[1] - 22), (top[0] + 4, top[1] - 22)], color=B, w=1.8), L(top[0] + 4, top[1] - 22, top[0] + 4, top[1] - 1, color=B, w=1.8, arrow=True)]
    return pic(*out, h=112)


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
    out.append(lab(110, 12, Plain("1 is done")))
    out.append(lab(110, 82, "done: a, b, d", B)); out.append(lab(110, 98, Tex("now at $a$"), Rd))
    return pic(*out, h=104)


def dp_digits():
    w = 30; x0 = 50
    out = [lab(x0 - 8, 21, "up to", anchor="end"), boxes(x0, 6, ["3", "5", "2"], w=w),
           lab(x0 - 8, 55, "level", Rd, anchor="end"), boxes(x0, 40, ["3", "5", "≤2"], w=w, hi={2: Rd}),
           lab(x0 - 8, 89, "free", B, anchor="end"), boxes(x0, 74, ["3", "4", "0-9"], w=w, hi={2: B}),
           lab(x0 + 3 * w + 8, 55, "a limit", Rd, anchor="start"), lab(x0 + 3 * w + 8, 89, "any digit", B, anchor="start")]
    return pic(*out, h=102)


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


# ---------------------------------------------------------------- count-min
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


# ---------------------------------------------------------------- Bitap
def bitap_floor():
    # the floor for ana before and after reading an a: one steps to the end, a new one comes
    out = []
    for r, (t, on, col) in enumerate((("after n", (0, 1, 0), B), ("after a", (1, 0, 1), B))):
        y = 14 + r * 58; out.append(lab(62, y + 22, t, Gy, anchor="end"))
        for j, ch in enumerate("ana"): out += [R(74 + j * 44, y, 40, 34, fill=LB if on[j] else "white", stroke=B if on[j] else "#999999"), lab(94 + j * 44, y + 23, ch, B if on[j] else Gy, size=16)]
    out += [arrow(142, 50, 174, 70, Rd), arrow(62, 58, 84, 70, Gy)]
    return pic(*out, h=112)


# ---------------------------------------------------------------- Count-Min Sketch
def cm_three():
    # what the three helpers say for lime: 3, 1 and 7
    out = []
    for k, (t, v, col) in enumerate((("first", 3, None), ("second", 1, B), ("third", 7, None))):
        y = 14 + k * 32; out += [lab(62, y + 17, t, B if col else None, anchor="end"), R(72, y, v * 15, 24, fill=LB if col else "#eeeeee", stroke=col or "#999999"), lab(72 + v * 15 + 8, y + 18, str(v), col or Gy, anchor="start", size=15)]
    return pic(*out, h=112)


# ---------------------------------------------------------------- Majority Vote and Misra-Gries
def mv_room():
    # five for Ann and four others: each of the others leads one out, and one is left
    out = []
    for i in range(5):
        x = 26 + i * 42; on = i == 4
        out += [C(x, 28, 12, fill=LB, stroke=B, sw=2 if on else 1.2), lab(x, 33, "A", B, size=14)]
        if not on: out += [L(x, 41, x, 60, color="#999999", w=1.6, dash=True), C(x, 73, 12, stroke=Gy), lab(x, 78, "BCBB"[i], Gy, size=14)]
    return pic(*out, lab(194, 62, Plain("left over"), B), h=94)


# ---------------------------------------------------------------- Alias Method
def am_level():
    # two bars, 30 and 70: cut 20 off the high one and put it on the low one
    u, y = 1.2, 98
    out = [R(18, y - 30 * u, 34, 30 * u, fill="#eeeeee", stroke=Gy), R(60, y - 70 * u, 34, 70 * u, fill=LB, stroke=B), L(12, y - 50 * u, 100, y - 50 * u, color=Gy, dash=True), arrow(104, 62, 122, 62)]
    out += [R(128, y - 30 * u, 34, 30 * u, fill="#eeeeee", stroke=Gy), R(128, y - 50 * u, 34, 20 * u, fill=LB, stroke=B), R(170, y - 50 * u, 34, 50 * u, fill=LB, stroke=B)]
    out += [lab(35, y - 13, "30", Gy), lab(77, y - 37, "70", B), lab(145, y - 13, "30", Gy), lab(145, y - 43, "20", B), lab(187, y - 26, "50", B)]
    return pic(*out, h=106)


# ---------------------------------------------------------------- Morris Counters
def mc_steps():
    # each step is twice as high as the last, and takes twice as many cars
    out = []; x, y = 14, 92
    for i, (w, h) in enumerate(((8, 5), (16, 10), (32, 20), (64, 40))):
        out += [L(x, y, x + w, y, color=B, w=2.4), L(x + w, y, x + w, y - h, color=B, w=2.4)]; x += w; y -= h
    out += [L(x, y, x + 60, y, color=B, w=2.4), L(14, 92, 200, -6 + 14, color=O, w=1.8, dash=True)]
    return pic(*out, lab(166, 74, Plain("8 cars, 8 up"), Gy, size=13), h=100)


# ---------------------------------------------------------------- Rendezvous Hashing
def rv_drop_out():
    # the numbers of one coat as bars: a loser drops out, and the winner stays
    out = [L(12, 84, 208, 84, w=1.4)]
    for i, (n, v) in enumerate((("A", 56), ("B", 42), ("C", 19), ("D", 47))):
        x = 26 + i * 46; win = n == "A"; off = n == "C"
        out += [R(x, 84 - v * 1.1, 30, v * 1.1, fill=LB if win else "white", stroke=B if win else "#999999", sw=2 if win else 1.2), lab(x + 15, 102, n, B if win else Gy, size=15)]
        if off: out += [L(x + 2, 54, x + 28, 82, color=O, w=2.6), L(x + 28, 54, x + 2, 82, color=O, w=2.6)]
    return pic(*out, h=108)


# ---------------------------------------------------------------- Fisher-Yates and Sattolo
def sat_join():
    # swapping two arrows of different rounds makes one round of the two
    out = []
    for x0, one in ((8, False), (118, True)):
        P1 = [(x0 + 12, 22), (x0 + 12, 74)]; P2 = [(x0 + 78, 22), (x0 + 78, 74)]
        if one: es = [(P1[0], P2[0], O), (P2[0], P2[1], B), (P2[1], P1[1], O), (P1[1], P1[0], B)]
        else: es = [(P1[0], P1[1], B), (P1[1], P1[0], B), (P2[0], P2[1], B), (P2[1], P2[0], B)]
        for k, ((x1, y1), (x2, y2), c) in enumerate(es):
            d = 0 if one else 5 * (1 if k % 2 else -1)
            u, v = (x2 - x1), (y2 - y1); n = (u * u + v * v) ** 0.5; out.append(L(x1 + u / n * 12 + d, y1 + v / n * 12, x2 - u / n * 12 + d, y2 - v / n * 12, color=c, w=1.8, arrow=True))
        for x, y in P1 + P2: out.append(C(x, y, 9, fill="white", stroke="black"))
    return pic(*out, h=96)


# ---------------------------------------------------------------- Sparse Sets
def ss_note_and_board():
    # a true note and an old one, both leading to the same line
    return pic(R(16, 14, 58, 26, fill=LB, stroke=B, sw=2), R(146, 14, 58, 26, fill="#ffe2d9", stroke=O, sw=2), T(45, 33, Plain("line 2"), size=14, color=B), T(175, 33, Plain("line 2"), size=14, color=O),
               R(80, 76, 60, 26, fill="white", sw=1.8), T(110, 94, Plain("2"), size=16), P([(52, 42), (52, 70), (52, 89), (78, 89)], color=B, w=2.4), P([(168, 42), (168, 89), (142, 89)], color=O, w=2.4, dash=True), T(45, 10, Plain("child 2"), size=12), T(175, 10, Plain("child 4"), size=12), h=110)


# ---------------------------------------------------------------- Hierarchical Timing Wheels
def tw_down():
    # a slip that moves from the coarse board to the fine one
    out = []
    for y, w in ((14, "hundreds"), (50, "tens"), (86, "ones")): out += [R(84, y, 126, 22, fill="#fafafa", stroke="#999999"), T(76, y + 16, Plain(w), size=13, color="gray", anchor="end")]
    for x, y, d in ((108, 14, "2"), (182, 50, "8"), (126, 86, "3")): out += [R(x - 11, y, 22, 22, fill=LB, stroke=B, sw=1.8), T(x, y + 16, Plain(d), size=15, color=B)]
    return pic(*out, L(120, 30, 170, 54, color=O, w=2.2, arrow=True), L(170, 68, 139, 90, color=O, w=2.2, arrow=True), h=116)


# ---------------------------------------------------------------- Floyd's Sampling Algorithm
def floyd_newcomer():
    # the spin hits somebody who has won, so the one who has just joined gets it
    out = []
    for i in range(1, 7): w = i in (2, 5); n = i == 6; out += [R(14 + (i - 1) * 32, 44, 32, 28, fill="#ffe2d9" if n else LB if w else "white", stroke=O if n else "#999999", sw=2 if n else 1.2), T(30 + (i - 1) * 32, 64, Plain(str(i)), size=16, color=O if n else B if w else None)]
    return pic(*out, P([(62, 40), (62, 22), (190, 22), (190, 34)], color=O, w=2.2), L(190, 26, 190, 41, color=O, w=2.2, arrow=True), T(62, 92, Plain("has won"), size=13, color=B), T(186, 92, Plain("just joined"), size=13, color=O), h=102)


# ---------------------------------------------------------------- Welford's Algorithm
def welford_two_distances():
    # the new value, once from the old average and once from the new one
    return pic(L(14, 58, 206, 58, w=1.4), L(60, 50, 60, 66, color="gray", w=2), L(104, 48, 104, 68, color=B, w=2.6), C(192, 58, 6, fill=O, stroke=O), T(60, 86, Plain("old 5.5"), size=13, color="gray"), T(108, 86, Plain("new 8"), size=13, color=B), T(192, 86, Plain("13"), size=14, color=O),
               L(62, 36, 188, 36, color="gray", w=1.8, arrow=True), T(125, 29, Plain("7.5"), size=14, color="gray"), L(107, 47, 184, 47, color=B, w=1.8, arrow=True), T(205, 48, Plain("5"), size=14, color=B), h=96)


def welford_two_depots():
    # what is added when two groups are put together: how far they are apart
    return pic(L(12, 50, 208, 50, w=1.4), *[C(x, 50, 5, fill=LB, stroke=B, sw=1.6) for x in (30, 62)], *[C(x, 50, 5, fill="#ffe2d9", stroke=O, sw=1.6) for x in (152, 184)], L(46, 30, 46, 58, color=B, w=2), L(168, 30, 168, 58, color=O, w=2), L(49, 34, 165, 34, color="gray", w=1.8, arrow=True), T(107, 26, Plain("9 apart"), size=14, color="gray"), T(46, 78, Plain("5.5"), size=14, color=B), T(168, 78, Plain("14.5"), size=14, color=O), h=88)


CUES = {
"welford": [
    ("intuition", welford_two_distances(), "Bus 13 comes. It is 7.5 from the old average and 5 from the new one. That adds 37.5."),
    ("merging", welford_two_depots(), "Both depots are fairly even in themselves. The large difference lies between them."),
],
"floyd-sampling": [
    ("intuition", floyd_newcomer(), "The wheel stops at 2, who has won already. So 6 gets the prize."),
],
"timing-wheels": [
    ("intuition", tw_down(), "The slip for 283 goes from hook 2 to hook 8 to hook 3. Each move is one digit."),
],
"sparse-set": [
    ("intuition", ss_note_and_board(), "Both notes say line 2. But there stands child 2, so only that one is here."),
],
"sattolo": [
    ("intuition", sat_join(), "On the left two small rounds. Swap who gets the two orange ones, and a single large round comes out."),
],
"rendezvous-hashing": [
    ("intuition", rv_drop_out(), "Ann's numbers. A has won, and that stays so if C drops out."),
],
"morris-counter": [
    ("intuition", mc_steps(), "Each step is twice as high as the one before, and on average it takes twice as many cars to get there."),
],
"alias-method": [
    ("intuition", am_level(), "Two shares of $30$ and $70$ percent. Move $20$ over, and both columns are equally high. A coin picks the column."),
],
"majority-vote": [
    ("intuition", mv_room(), "Even if each of the four others leads one of Ann’s five voters out, one of hers is left over."),
],
"bitap": [
    ("intuition", bitap_floor(), "You read an a. The one on the n steps onto the last letter, and somebody new comes in from the left."),
],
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
    ("intuition", dp_stairs(), "On each step stands how many ways lead to it. The last two, 3 and 5, make 8."),
    ("the-recipe", dp_robber(), "Above the coins of the five houses, and below the best so far. That is all the next one has to know.", "The first question is the hard one"),
    ("subsets-and-digits", dp_mask(), "One digit for each place: done or not. In what order doesn't matter any more.", "A courier has delivered to A, B and C"),
    ("subsets-and-digits", dp_digits(), "As long as you are level with 352, the next digit has a limit. Once you are below it, everything is free.", "How often does the digit 1 come up"),
],
"count-min": [
    ("intuition", cm_three(), "Three answers for lime. Nobody can have counted too little, so the smallest one is the best."),
    ("conservative-update", cm_conservative(), "Two more are sold. Normally all three add $2$. If they talk first, the one with $5$ leaves it, and the others go up to $5$.", "The helpers can also talk to each other"),
],
}

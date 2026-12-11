"""Margin cues, part P4: pictures beside paragraphs, posts 136 to 180 of posts.py. See cues_p1.py."""
import math
from cuelib import graph, tree, plot, points, grid, bars, cells, stack

B, Rd, G, O, Pu, Gy = "blue", "red", "darkgreen", "darkorange", "purple", "gray"


def P(section, anchor, drawing, caption):
    return (section, drawing, caption, anchor)


def _ring(n, cols, r=2.0):
    names = "abcdefghijklmnop"[:n]
    pos = " ".join(f"{names[k]}:{2 + r * math.cos(2 * math.pi * k / n - math.pi / 2):.2f},{2 + r * math.sin(2 * math.pi * k / n - math.pi / 2):.2f}" for k in range(n))
    return f"{pos} | " + " ".join(f"{names[k]}={c}" for k, c in enumerate(cols) if c)


def _gray(i):
    return i ^ (i >> 1)


BIP = "a:0,0 b:0,1.5 c:0,3 x:3,0 y:3,1.5 z:3,3"

CUES = {
"half-plane-intersection": [
    P("unbounded-and-empty", "If the region is unbounded",
      points([(0.05, 0.05), (0.95, 0.05), (0.95, 0.95), (0.05, 0.95)], poly=[0, 1, 2, 3], hull_color=Gy,
             segs=[((0.3, 0.05), (0.55, 0.95), B), ((0.05, 0.3), (0.95, 0.45), B)], h=100),
      "Four sides of a large box make every region bounded."),
],
"gray-code": [
    P("the-bit-that-flips", "Going from", cells([[B if _gray(i) >> b & 1 else None for i in range(16)] for b in range(4)], size=10, gap=2),
      "Bit 0 flips every other step, bit 1 every fourth, and so on."),
],
"josephus": [
    P("every-second-person", "the first pass round the circle removes every odd",
      graph(_ring(8, [B, Gy, B, Gy, B, Gy, B, Gy]), labels=False, h=90),
      "One pass removes every second person; the rest is the same puzzle, half the size."),
],
"prufer-code": [
    P("decoding", "The code says how many times each vertex appears",
      graph("a:0,0 b:0,2 c:1.5,1 d:3,1 e:4.5,0 f:4.5,2 | a-c b-c c-d d-e d-f a=blue b=blue e=blue f=blue c=red d=red", labels=False, h=80),
      "Vertices missing from the code are the leaves."),
],
"johnson-scheduling": [
    P("why-it-is-optimal", "Take any order and two neighbouring jobs",
      stack(cells([[B, B, Rd, Rd, Rd, None, None, None], ["_", "_", B, B, B, B, Rd, Rd]], size=14, gap=2),
            cells([[Rd, Rd, Rd, B, B, None, None, None], ["_", "_", "_", Rd, Rd, B, B, B, B]], size=14, gap=2)),
      "Swapping two jobs that break the rule never makes the schedule longer."),
],
"minkowski-sum": [
    P("collisions", "share a point exactly when",
      points([(0.5, 0.5)], colors={0: Rd}, poly=[(0.1, 0.15), (0.85, 0.2), (0.9, 0.85), (0.15, 0.8)], hull_color=B, h=90),
      "The shapes touch exactly when the origin lies in P minus Q."),
],
"point-in-convex-polygon": [
    P("the-boundary", "With integer coordinates every test",
      points([(0.2, 0.2), (0.8, 0.15), (0.95, 0.6), (0.5, 0.95), (0.1, 0.7), (0.875, 0.375)], poly=[0, 1, 2, 3, 4], hull_color=Gy,
             segs=[((0.2, 0.2), (0.8, 0.15), "#bbbbbb"), ((0.2, 0.2), (0.95, 0.6), "#bbbbbb")], colors={5: Rd}, h=100),
      "A point on the far edge of a wedge has cross product exactly zero."),
],
"knuth-optimization": [
    P("merging-piles", "A row of", stack(bars([3, 1, 4, 1, 5], hi={1: B, 2: B}), tree("a(b(c,d),e(f,g(h,i)))", labels=False)),
      "Merging neighbouring piles is a binary tree over the row."),
],
"lattice-points": [
    P("pick-and-ehrhart", "For a polygon with integer corners",
      points([(x / 5, y / 5) for x in range(6) for y in range(6)], poly=[(0, 0), (0.8, 0.2), (0.6, 1.0)], hull_color=B, r=1.8,
             colors={k: (Rd if (k // 6, k % 6) in {(0, 0), (4, 1), (3, 5)} else "#bbbbbb") for k in range(36)}, h=100),
      "Interior points plus half the boundary points, minus one, is the area."),
],
"ukkonen": [
    P("ukkonens-tricks", "Adding the character", tree("r(a(b!,c!),d!,e(f!,g!))", labels=False),
      "Leaf edges run to the end of the text, so they grow on their own."),
],
"stable-roommates": [
    P("phase-1-proposals", "Everyone proposes to the first person",
      graph("a:0,0 b:4,0 c:0,2 d:4,2 | a>b! c>b~ b>d! d>c!", labels=False, h=80),
      "Everyone proposes along their list; a held proposal can be rejected later."),
],
"auction-algorithm": [
    P("why-it-is-optimal", "When the auction stops", bars([5, 7, 6.6, 4], hi={1: B, 2: G}),
      "Everyone holds an object within ε of their best choice."),
],
"tutte-matrix": [
    P("random-substitution", "Expanding the determinant symbolically", plot([lambda x: (x - 0.2) * (x - 0.55) * (x - 0.85) * 12], 0, 1, h=70, colors=(B,), hlines=[0],
                                                                         dots=[(0.2, 0, Rd), (0.55, 0, Rd), (0.85, 0, Rd)]),
      "A nonzero polynomial is zero at only a few points; a random one almost never hits them."),
],
"online-matching": [
    P("greedy-gets-half", "Greedy never leaves an arriving vertex", graph(BIP + " | a-x* b-y c-z b-x a-y~", labels=False, h=100),
      "Every edge of a best matching touches a greedy edge."),
],
"weighted-matching": [
    P("duals-and-blossoms", "The dual program gives every vertex a price",
      graph("a:0,1 b:3,1 c:6,1 | a-b* b-c a=blue b=blue c=blue", labels=False, h=40),
      "Prices on the vertices cover every edge; matched edges are tight."),
],
"micali-vazirani": [
    P("phases", "An augmenting path runs between two unmatched",
      graph("a:0,0 b:1.5,0 c:3,0 d:4.5,0 e:6,0 f:7.5,0 | a-b b-c* c-d d-e* e-f a=blue f=blue", labels=False, h=30),
      "Flip an augmenting path: one more matched edge."),
    P("double-depth-first-search", "For a bridge", tree("r(a(c(s!)),b(d(t*)))", labels=False),
      "Two searches go down from the bridge's ends towards the free vertices."),
],
"b-matching": [
    P("size-and-alternatives", "The gadget graph has",
      graph("u:0,1 u2:0,2 e1:2,1 e2:4,1 v:6,1 v2:6,2 | u-e1 u2-e1 e1-e2 e2-v e2-v2 u=blue u2=blue v=blue v2=blue", labels=False, h=70),
      "One copy of a vertex for each unit of its capacity."),
],
"chinese-postman": [
    P("the-algorithm", "Compute shortest paths between all vertices",
      graph("a:0,0 b:3,0 c:6,0 d:0,2 e:3,2 f:6,2 | a-b b-c a-d b-e c-f d-e e-f a-e* a=red e=red b=red c=red d=red f=red", labels=False, h=70),
      "Pair the odd-degree vertices; walk the paths between pairs twice."),
],
"subset-convolution": [
    P("fast-subset-convolution", "The subset convolution needs", cells([[B, B, None, None, None], [None, None, Rd, Rd, Rd], [B, B, Rd, Rd, Rd]]),
      "Disjoint parts are told apart by their sizes: they add up exactly."),
],
"de-bruijn": [
    P("lyndon-words", "A Lyndon word is a nonempty word", cells([[None, None, B, B], [None, B, B, None], [B, B, None, None], [B, None, None, B]], mark=None),
      "Of all its rotations, a Lyndon word comes first in order."),
],
"lucas-theorem": [
    P("kummer-and-prime-powers", "the exponent of", cells([[None, B, Rd, None, B], [None, B, Rd, B, None]], mark=2),
      "Each carry in base p adds one factor of p."),
],
"partition-numbers": [
    P("the-recurrence", "The two series multiply", bars([1, 2, 5, 7, 12, 15], hi={0: B, 1: B, 2: Rd, 3: Rd, 4: B, 5: B}),
      "Pentagonal steps back: two added, two subtracted, and so on."),
],
"knuth-yao": [
    P("uniform-integers", "To get a uniform integer below", bars([1, 2, 4, 8, 3, 6, 12, 5], hi={3: Rd, 6: Rd}, line=7),
      "Each bit doubles the range; once it passes n, the value is used or the leftover kept."),
],
"coupling-from-the-past": [
    P("coalescence", "Write the chain as a deterministic update",
      plot([[(0, 0), (1, 1), (2, 1), (3, 2), (4, 2)], [(0, 4), (1, 3), (2, 3), (3, 2), (4, 2)], [(0, 2), (1, 2), (2, 1), (3, 2), (4, 2)]], 0, 4, h=80, colors=(B, Rd, G), axis=False),
      "Copies from every start, driven by the same randomness, merge into one."),
],
"moser-tardos": [
    P("the-local-lemma", "Take a formula in conjunctive normal form", cells([[B, B, B, None, None, None], [None, None, B, B, B, None], [None, None, None, None, Rd, Rd]]),
      "Each clause shares variables with only a few others."),
],
"monte-carlo-tree-search": [
    P("the-ucb-rule", "Each node's choice among its children", bars([6, 3, 1], hi={0: B, 2: Rd}),
      "The best-looking move gets most visits, but a rarely tried one gets a bonus."),
],
"regret-matching": [
    P("regret-matching", "In round", bars([3, 0, 1], hi={0: B, 2: B}),
      "Play each action in proportion to its positive regret."),
],
"multiplicative-weights": [
    P("hedge", "Each round", plot([lambda t: math.exp(-0.3 * t), lambda t: math.exp(-0.05 * t)], 0, 10, h=70, colors=(Gy, B)),
      "Weights shrink by a factor per loss; the best option keeps most of the weight."),
],
"shapley-value": [
    P("the-definition", "A cooperative game gives each coalition", cells([[B, None, None], [B, Rd, None], [B, Rd, G]]),
      "Players join one by one; each gets what it adds on arrival."),
    P("sampling", "When nothing is known about", plot([lambda n: 1 / math.sqrt(n)], 1, 100, h=60, colors=(B,)),
      "Random orders, averaged: the error shrinks like one over the square root of the samples."),
],
"hilbert-curve": [
    P("locality", "The simpler Morton or Z-order key",
      points([(0.2, 0.8), (0.8, 0.8), (0.2, 0.2), (0.8, 0.2)], poly=[0, 1, 2, 3], hull_color=Rd, closed=False, r=3.5, h=90),
      "Z-order jumps across the square between quarters."),
],
"fractal-noise": [
    P("gradient-noise", "Place a lattice on the plane",
      points([(0.15, 0.15), (0.85, 0.15), (0.15, 0.85), (0.85, 0.85)],
             segs=[((0.15, 0.15), (0.3, 0.25), B), ((0.85, 0.15), (0.75, 0.32), B), ((0.15, 0.85), (0.33, 0.8), B), ((0.85, 0.85), (0.72, 0.72), B)], h=90),
      "A random direction at each lattice corner; values in between blend the slopes."),
],
"diamond-square": [
    P("diamonds-and-squares", "Then halve the size", plot([lambda k: 2 ** (-0.8 * k)], 0, 6, h=60, colors=(B,)),
      "Each round the cells are half as far apart and the noise smaller."),
],
"l-systems": [
    P("rewriting", "Start from an axiom", cells([[B], [B, Rd, B], [B, Rd, B, Rd, B, Rd, B]]),
      "Every symbol is rewritten at once; the string grows each generation."),
],
"mandelbrot": [
    P("smooth-colouring", "Points escape after an integer number",
      stack(cells([B, B, B, Pu, Pu, Pu, Rd, Rd, Rd], size=14, gap=0), cells([B, "#5b5bd6", "#7a4fc7", Pu, "#a347a0", "#c03c78", "#d43a52", Rd, Rd], size=14, gap=0)),
      "Bands from integer counts, smoothed by the fractional part."),
],
"diffusion-limited-aggregation": [
    P("making-it-fast", "A plain walker released far away",
      points([(0.5, 0.5), (0.54, 0.5), (0.46, 0.52), (0.5, 0.55), (0.52, 0.45), (0.8, 0.5)], circle=((0.5, 0.5), 0.3),
             colors={0: Rd, 1: Rd, 2: Rd, 3: Rd, 4: Rd}, segs=[((0.8, 0.5), (0.7, 0.62), Gy), ((0.7, 0.62), (0.62, 0.55), Gy), ((0.62, 0.55), (0.57, 0.52), Gy)], h=90),
      "Release walkers on a circle just around the cluster."),
],
"sha-256": [
    P("the-compression-function", "Each block becomes", cells([[B] * 16] + [[Rd] * 16] * 3, size=9, gap=2),
      "Sixteen words expanded to sixty-four, each from earlier ones."),
    P("length-extension-and-hmac", "has one well-known weakness",
      cells([[B, B, B, Gy, Rd, Rd]], mark=3),
      "The hash is the final state: anyone can keep hashing from it."),
],
}

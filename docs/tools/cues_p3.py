"""Margin cues, part P3: pictures beside paragraphs, posts 91 to 135 of posts.py. See cues_p1.py."""
import math
from cuelib import graph, tree, plot, points, grid, bars, cells, stack

B, Rd, G, O, Pu, Gy = "blue", "red", "darkgreen", "darkorange", "purple", "gray"


def P(section, anchor, drawing, caption):
    return (section, drawing, caption, anchor)


def _ring(n, cols, r=2.0):
    names = "abcdefghij"[:n]
    pos = " ".join(f"{names[k]}:{2 + r * math.cos(2 * math.pi * k / n - math.pi / 2):.2f},{2 + r * math.sin(2 * math.pi * k / n - math.pi / 2):.2f}" for k in range(n))
    return f"{pos} | " + " ".join(f"{names[k]}={c}" for k, c in enumerate(cols))


def _legendre4(x):
    return (35 * x ** 4 - 30 * x ** 2 + 3) / 8


_P4_ROOTS = (-0.861136, -0.339981, 0.339981, 0.861136)


def _bump(x):
    return math.exp(-x * x) + 0.6 * math.exp(-2 * (x - 2.5) ** 2)


CUES = {
"segment-tree": [
    P("blocks-of-blocks", "The root stands for the whole array", tree("a(b(d,e!),c!(f,g))", labels=False),
      "Any range is a few whole blocks, at most two on each level."),
],
"pareto-front": [
    P("one-sweep", "Sort the points by decreasing", points(
        [(0.1, 0.9), (0.4, 0.75), (0.6, 0.5), (0.9, 0.2), (0.2, 0.3), (0.5, 0.4), (0.3, 0.6), (0.7, 0.15)],
        poly=[(0, 0.9), (0.1, 0.9), (0.1, 0.75), (0.4, 0.75), (0.4, 0.5), (0.6, 0.5), (0.6, 0.2), (0.9, 0.2), (0.9, 0)],
        closed=False, hull_color=B, colors={0: Rd, 1: Rd, 2: Rd, 3: Rd}, h=110),
      "Sweeping from the right, a point joins the front when it is higher than all before it."),
    P("how-big-is-the-front", "the expected size of the front", plot([lambda x: math.log(x)], 1, 100, h=70, colors=(B,)),
      "The front of random points grows only like ln n."),
],
"morris-traversal": [
    P("why-its-linear", "The search for the predecessor looks expensive",
      graph("a:2,0 b:1,1 c:0.4,2 d:1.6,2 e:3,1 | a-b a-e b-c b-d d>a~ d=blue", labels=False, h=90),
      "A temporary thread from the predecessor back up; each chain is walked twice."),
],
"a-star": [
    P("why-it-stays-exact", "The better the estimate, the fewer cells", stack(
        grid(["XXXX...", "XXXXX..", "SXXXXXG", "XXXXX..", "XXXX..."], {"X": B, "S": G, "G": Rd}, h=60),
        grid([".......", ".......", "SXXXXXG", ".......", "......."], {"X": B, "S": G, "G": Rd}, h=60)),
      "Cells expanded with no estimate (top) and with a close one (bottom)."),
],
"optimal-bst": [
    P("choosing-the-root", "Whatever the root of a range", cells([B, B, B, Rd, G, G]),
      "Pick a root; the keys before and after it are two smaller problems."),
    P("knuths-speed-up", "Knuth proved in 1971", bars([1, 2, 2, 3, 4, 4, 5], hi={6: B}),
      "Best roots only move right as the range grows, so each search is short."),
],
"interval-tree": [
    P("stabbing", "To find the intervals that contain",
      plot([[(0.1, 1), (0.6, 1)], [(0.3, 2), (0.7, 2)], [(0.5, 3), (0.9, 3)], [(0.05, 4), (0.35, 4)]], 0, 1, y0=0, y1=5,
           colors=(B, B, Gy, B), vlines=[0.45], axis=False, h=70),
      "Sorted by left end, the scan stops at the first interval that starts past the point."),
],
"countdown": [
    P("pruning", "The rules prune the search by themselves", tree("r(a(b,c~?),d(e~?,f),g~?)", labels=False),
      "Negative, fractional and repeated results are cut off early."),
],
"sliding-window": [
    P("why-each-window-is-found", "A largest window", cells([[B, Rd, B, Rd, G, G, B], ["_", O, O, O, "_", "_", "_"]]),
      "Grow the right end, shrink the left: every largest window is passed."),
],
"bloom-filter": [
    P("deletion", "Clearing an element's bits", cells([[None, B, None, None, None, B, None, None], [None, None, None, Rd, None, B, None, Rd]], mark=5),
      "Two elements share a bit; clearing it for one loses the other."),
    P("deletion", "Two filters with the same", cells([[B, None, B, None, None, B, None], [None, Rd, B, None, None, None, Rd], [Pu, Pu, Pu, None, None, Pu, Pu]]),
      "OR the bits: the filter of the union."),
],
"hyperloglog": [
    P("the-estimate", "corrects a systematic bias", bars([3, 4, 3, 12, 4, 3], hi={3: Rd}),
      "One unlucky large register barely moves a harmonic mean."),
    P("the-estimate", "The standard error is", plot([lambda m: 1 / math.sqrt(m)], 1, 64, h=70, colors=(B,)),
      "Four times the registers, half the error."),
    P("small-counts", "When the count is small compared", cells([None, B, None, None, B, None, None, None, None, B, None, None]),
      "Most registers still empty: count the empty ones instead."),
],
"skip-list": [
    P("why-log-n", "The neat argument runs the search path backwards",
      cells([[B, "_", "_", "_", B, "_", "_"], [B, "_", B, "_", B, "_", "_"], [B, B, B, "_", B, B, "_"], [B, B, B, B, B, B, B]]),
      "Read backwards, the path climbs with chance one half at each node: about 2 log n steps."),
    P("why-log-n", "The expected number of pointers", bars([1, 2, 1, 3, 1, 1, 2, 1], hi={3: B}),
      "Towers have height 2 on average, so about 2n pointers."),
],
"union-find": [
    P("how-fast", "The practical difference is large", bars([9, 1], hi={1: B}),
      "Both heuristics together do a small fraction of the plain version's work."),
],
"suffix-automaton": [
    P("adding-a-character", "creates one new state for the new whole string",
      graph("a:0,1 b:1.5,1 c:3,1 d:4.5,1 e:6,1 | a>b b>c c>d d>e! e>b~ e=blue", labels=False, h=60),
      "One new state at the end; its suffix link points back into the automaton."),
],
"approximation-algorithms": [
    P("vertex-cover-from-a-matching", "Go through the edges, and whenever",
      graph("a:0,0 b:2,0 c:4,0 d:0,2 e:2,2 f:4,2 | a-b* c-f* d-e* b-e b-c e-f a=blue b=blue c=blue d=blue e=blue f=blue", labels=False, h=80),
      "Both ends of every matched edge: at most twice the best cover."),
],
"extended-euclid": [
    P("the-chinese-remainder-theorem", "The congruences", cells([[B if i % 3 == 1 else None for i in range(12)], [Rd if i % 4 == 1 else None for i in range(12)]], mark=1),
      "Two periodic patterns meet once in every lcm of the moduli."),
],
"miller-rabin": [
    P("how-many-liars", "A base that lets a composite pass", cells([Rd if i < 4 else B for i in range(16)]),
      "At most a quarter of the bases lie, so each round cuts the error chance by four."),
],
"burrows-wheeler": [
    P("undoing-it", "holds the same characters as",
      graph("a:0,0 b:0,1 c:0,2 d:0,3 w:3,0 x:3,1 y:3,2 z:3,3 | a-y b-w c-z d-x a=blue y=blue c=blue z=blue b=red w=red d=red x=red", labels=False, h=100),
      "The k-th copy of a character in L is the k-th in F: equal characters keep their order."),
    P("why-it-helps-compression", "After the transform, move-to-front", bars([1, 1, 2, 1, 1, 1, 4, 1, 2, 1]),
      "After move-to-front, runs become mostly zeros and small numbers."),
],
"segment-intersection": [
    P("why-neighbours-suffice", "Take the intersection point with the smallest",
      points([(0.5, 0.5)], colors={0: Rd}, segs=[((0.1, 0.2), (0.9, 0.8), B), ((0.1, 0.8), (0.9, 0.2), B),
                                                ((0.1, 0.95), (0.9, 0.92), "#999999"), ((0.1, 0.05), (0.9, 0.1), "#999999"),
                                                ((0.42, 0.0), (0.42, 1.0), "#bbbbbb")], h=100),
      "Just before the first crossing, the two segments are neighbours on the sweep line."),
],
"delaunay": [
    P("bowyer-watson", "Start with one huge triangle",
      points([(0.2, 0.3), (0.8, 0.3), (0.5, 0.8), (0.55, 0.5)], poly=[0, 1, 2], circle=((0.5, 0.46), 0.34), colors={3: Rd}, hull_color=Gy, h=110),
      "A new point inside a circumcircle removes that triangle; the hole is filled from the point."),
],
"gaussian-quadrature": [
    P("finding-the-points", "three-term recurrence", plot([_legendre4], -1, 1, h=80, colors=(B,), dots=[(x, 0, Rd) for x in _P4_ROOTS]),
      "The sample points are the roots of a Legendre polynomial."),
],
"simplex": [
    P("the-tableau", "A pivot picks an entering variable",
      points([(0, 0), (0.6, 0), (0.9, 0.4), (0.5, 0.9), (0, 0.7)], poly=[0, 1, 2, 3, 4], hull_color=Gy,
             segs=[((0, 0), (0.6, 0), Rd), ((0.6, 0), (0.9, 0.4), Rd)], colors={2: Rd}, h=100),
      "Each pivot walks along an edge to a better corner."),
    P("cycling-and-blands-rule", "Neither rule is polynomial",
      points([(0.1, 0.1), (0.9, 0.2), (0.85, 0.8), (0.15, 0.9)], poly=[0, 1, 2, 3], hull_color=Rd, closed=False, h=90),
      "On a squashed cube the walk visits every corner."),
],
"convex-hull-trick": [
    P("the-frog", "Expand the square",
      plot([lambda x: 3 - 1.0 * x, lambda x: 1.8 - 0.4 * x, lambda x: 0.6 + 0.2 * x,
            lambda x: min(3 - 1.0 * x, 1.8 - 0.4 * x, 0.6 + 0.2 * x)], 0, 6, h=90, colors=(Gy, Gy, Gy, Rd), axis=False),
      "Each earlier stone is a line; the best jump is the lowest line at the new height."),
],
"hirschberg": [
    P("why-it-costs-only-twice", "The passes at the top level",
      grid(["XXX.....", "XXX.....", "XXX.....", "XXX.....", "...XXXXX", "...XXXXX", "...XXXXX", "...XXXXX"], {"X": B}, h=100),
      "The two subproblems cover half the grid, the next level a quarter: twice in all."),
],
"divide-and-conquer-dp": [
    P("k-means-on-a-line", "for numbers on a line it can be solved exactly",
      points([(0.05, 0.5), (0.1, 0.5), (0.17, 0.5), (0.4, 0.5), (0.45, 0.5), (0.52, 0.5), (0.8, 0.5), (0.86, 0.5), (0.95, 0.5)],
             colors={0: B, 1: B, 2: B, 3: Rd, 4: Rd, 5: Rd, 6: G, 7: G, 8: G}, r=4, h=40, box=(0, 1, 0.45, 0.55)),
      "On a line, clusters are runs of consecutive sorted points."),
],
"monotonic-queue": [
    P("in-a-dynamic-program", "Many DPs have the form", bars([3, 5, 2, 4, 1, 3], hi={1: B, 3: B, 5: B}),
      "Only values with nothing larger after them stay in the queue."),
],
"histogram-method": [
    P("three-questions", "Largest rectangle. When a bar is popped", bars([2, 4, 5, 3, 1], hi={1: B, 2: B, 3: B}, line=3),
      "A popped bar's rectangle spans from the bar below it on the stack to the bar that popped it."),
],
"poisson-disk": [
    P("growing-from-active-points", "Checking a candidate against every point",
      grid([".......", "..XXX..", ".XXXXX.", ".XXRXX.", ".XXXXX.", "..XXX..", "......."], {"X": B, "R": Rd}, h=100),
      "Cells so small each holds one point; a candidate checks only the cells around it."),
],
"metropolis-hastings": [
    P("propose-and-accept", "From the current state", plot([_bump], -3, 4.5, h=80, colors=(Gy,), dots=[(0.3, _bump(0.3), B), (1.3, _bump(1.3), Rd)]),
      "Uphill proposals are always taken, downhill ones only sometimes."),
],
"chinese-remainder": [
    P("gausss-formula", "the product of all the other moduli", cells([[B, None, None], [None, B, None], [None, None, B]]),
      "Each e_i is one modulo its own modulus and zero modulo the others."),
],
"li-chao-tree": [
    P("segments", "A segment, a line valid only", tree("a(b(d,e!),c(f!,g))", labels=False),
      "A segment is stored at the few nodes whose ranges it covers fully."),
],
"sprague-grundy": [
    P("grundy-values", "For any impartial game, define", cells([B, B, None, B], mark=2),
      "The mex: the smallest value no move reaches."),
    P("grundy-values", "The useful part is sums", cells([[B, None, B], [B, B, None], [None, B, B], [None, None, None]]),
      "Xor the values bit by bit: zero means the player to move loses."),
],
"heavy-light": [
    P("chains-in-an-array", "Number the vertices chain by chain",
      stack(tree("a*(b*(c*(d*),e!),f(g))", labels=False), cells([Rd, Rd, Rd, Rd, B, None, None])),
      "Each heavy chain becomes one consecutive slice of the array."),
],
"centroid-decomposition": [
    P("paths-through-centroids", "The key property",
      graph("a:0,1 b:1.5,1 c:3,1 d:4.5,1 e:6,1 f:3,0 g:3,2 | a-b b-c! c-d! d-e c-f c-g c=red b=blue d=blue", labels=False, h=80),
      "A path either passes through the centroid or stays inside one piece."),
],
"stern-brocot": [
    P("continued-fractions", "The convergents", plot([lambda x: 0], 1, 7, h=80, colors=(Gy,), axis=False,
                                                    dots=[(k, (-0.62) ** k, B if k % 2 else Rd) for k in range(1, 8)]),
      "Convergents land alternately below and above, closing in."),
],
"burnside": [
    P("necklaces-and-cubes", "Rotating a necklace of", graph(_ring(6, [B, Rd, B, Rd, B, Rd]), labels=False, h=90),
      "Rotating six beads by two steps forms two cycles; a fixed colouring is constant on each."),
],
"mo-algorithm": [
    P("blocks", "a range", cells([None, B, B, Rd, Rd, Rd, Rd, Rd, Rd, B, None, None]),
      "Loose elements at the ends, whole blocks in between."),
],
}

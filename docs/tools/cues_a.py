"""Margin cues, part A: graphs, paths and flows. See cues.py."""
import math
from cuelib import row, rows, graph, tree, plot, points, grid, formula, bars, flow, stack, text

G7 = "a:0,1 b:2,0 c:4,0.4 d:0.6,3 e:2.6,2 f:4.4,2.8 g:2,4"

CUES = {
"dijkstra": [
    ("introduction", graph("s:0,2 a:2,0.5 b:2,3.5 c:4.5,1 d:4.5,3.4 | s-a*/2 s-b/5 a-c*/3 a-b*/1 b-d*/2 c-d/4 s=red a=red b=red c=blue d=blue"),
     "Shortest distances from s: red edges form the tree of shortest paths."),
    ("settling-vertices-in-order", graph("s:0,2 a:2,0.5 b:2,3.5 c:4.5,1 d:4.5,3.4 | s-a*/2 s-b/5 a-c/3 a-b*/1 b-d/2 c-d/4 s=red a=red b=red c=blue d=blue"),
     "Settle the closest unsettled vertex (red), then relax its edges (blue frontier)."),
    ("why-it-works", formula("d(u) ≤ d(v) + w ≥ d(v)", "no negative edge can undercut", size=14),
     "A popped vertex is final: any other path leaves the settled set through a no-shorter vertex."),
    ("the-priority-queue", tree("2*(5(9,7),3(8,6))", note="min-heap of tentative distances"),
     "A heap pops the smallest tentative distance in O(log V)."),
],
"fft": [
    ("introduction", flow(["coefficients", "values", "multiply", "back"], colors={1: "blue", 2: "red"}),
     "Multiply polynomials by evaluating, multiplying pointwise, and interpolating."),
    ("values-instead-of-coefficients", points([(math.cos(2 * math.pi * k / 8) * 0.45 + 0.5, math.sin(2 * math.pi * k / 8) * 0.45 + 0.5) for k in range(8)], circle=((0.5, 0.5), 0.45), h=130),
     "Evaluate at the 8 roots of unity: squaring them gives the 4th roots, twice each."),
    ("butterflies", graph("a:0,0 b:0,3 A:4,0 B:4,3 | a-A a-B* b-A! b-B*", labels=True, h=110),
     "A butterfly: E + ωO and E − ωO from one product. log n layers of them."),
    ("the-spectrum-of-a-signal", plot([lambda x: math.sin(2 * math.pi * 3 * x) + 0.5 * math.sin(2 * math.pi * 9 * x)], 0, 1, h=90),
     "A signal's spectrum: which frequencies it is made of, and how strongly."),
],
"montgomery-multiplication": [
    ("introduction", formula("a·b mod n", "without dividing by n", size=16),
     "Replace the division by n with a shift by k bits."),
    ("montgomery-form", formula("a ↦ aR mod n", "(aR)(bR) = abR · R", size=15),
     "Keep every number times R; one product has one R too many."),
    ("redc", row("1 0 0 1 0 0 1 0 0 0 0 0 0 0", hi={7: "red", 8: "red", 9: "red", 10: "red", 11: "red", 12: "red", 13: "red"}, label="t + m·n"),
     "Add the multiple of n that clears the low k bits, then shift them away."),
    ("word-by-word", rows("a₀ a₁ a₂ a₃", ("t₀ t₁ t₂ t₃ t₄", {0: "red"}), labels=["one word of b at a time", "the lowest word cleared"]),
     "Word by word: clear the lowest word after each step; the sum stays small."),
],
"bloom-filter": [
    ("introduction", row("0 1 0 1 1 0 0 1 0 1 0 0", hi={1: "blue", 4: "blue", 9: "blue"}, label="m bits, k hashes per key"),
     "A set as a bit array: no false negatives, a few false positives."),
    ("insertion", row("0 1 0 1 1 0 0 1 0 1 0 0", hi={1: "blue", 4: "blue", 9: "blue"}, mark=[1, 4, 9], label="insert x"),
     "Insert: set the k bits the key hashes to."),
    ("queries", row("0 1 0 1 1 0 0 1 0 1 0 0", hi={3: "red", 7: "red", 10: "darkorange"}, mark=[3, 7, 10], label="query y: one bit is 0"),
     "Query: all k bits set means maybe; any 0 means certainly not."),
    ("how-unlucky", plot([lambda k: (1 - math.exp(-k * 0.125)) ** k], 0.5, 16, h=90, dots=[(5.5, (1 - math.exp(-5.5 * 0.125)) ** 5.5, "red")]),
     "False positives (1 − e^(−kn/m))^k, smallest near k = (m/n) ln 2."),
],
"catalan-numbers": [
    ("introduction", formula("1, 1, 2, 5, 14, 42, 132", "Cₙ = C(2n, n) / (n + 1)", size=15),
     "Catalan numbers count everything that splits at its first return."),
    ("one-object-three-ways", tree("a(b(,c),d)", note="( A ) B"),
     "A balanced string ( A ) B is a binary tree: A on the left, B on the right."),
    ("the-reflection", plot([[(0, 0), (1, 1), (2, 0), (3, -1), (4, 0), (5, 1), (6, 0)], [(3, -1), (4, -2), (5, -1), (6, -2)]], 0, 6, h=100, dashed=(1,), colors=("black", "blue")),
     "Reflect a bad path after its first touch of −1: it ends at −2."),
    ("computing", formula("Cₖ₊₁ = Cₖ · 2(2k+1)/(k+2)", size=14),
     "One exact product per term; ballot numbers rank and unrank."),
],
}

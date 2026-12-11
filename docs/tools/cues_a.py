"""Margin cues, part A: graphs, paths and flows. See cues.py."""
import math
from cuelib import row, rows, graph, tree, plot, points, grid, formula, bars, flow, stack, text

G7 = "a:0,1 b:2,0 c:4,0.4 d:0.6,3 e:2.6,2 f:4.4,2.8 g:2,4"

CUES = {
"dijkstra": [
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
],
"montgomery-multiplication": [
    ("introduction", formula("a·b mod n", "without dividing by n", size=16),
     "Replace the division by n with a shift by k bits."),
    ("montgomery-form", formula("a ↦ aR mod n", "(aR)(bR) = abR · R", size=15),
     "Keep every number times R; one product has one R too many."),
    ("word-by-word", rows("a₀ a₁ a₂ a₃", ("t₀ t₁ t₂ t₃ t₄", {0: "red"}), labels=["one word of b at a time", "the lowest word cleared"]),
     "Word by word: clear the lowest word after each step; the sum stays small."),
],
"bloom-filter": [
    ("the-bit-array", formula("m bits, k hashes", "no false negatives", size=15),
     "Memory is m bits whatever the keys are; only the false positive rate depends on n."),
    ("deletion", formula("counting filter:", "4-bit counters, not bits", size=15),
     "Deleting needs counters instead of bits, at four times the memory."),
],
"catalan-numbers": [
    ("introduction", formula("1, 1, 2, 5, 14, 42, 132", "Cₙ = C(2n, n) / (n + 1)", size=15),
     "Catalan numbers count everything that splits at its first return."),
    ("computing", formula("Cₖ₊₁ = Cₖ · 2(2k+1)/(k+2)", size=14),
     "One exact product per term; ballot numbers rank and unrank."),
],
}

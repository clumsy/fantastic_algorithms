"""Margin cues, part D. See cues.py."""
import math
from cuelib import cells, row, rows, graph, tree, plot, points, grid, formula, bars, flow, stack, text

CUES = {
"gaussian-quadrature": [
    ("introduction", plot([lambda x: 1 + 0.5 * math.sin(3 * x)], -1, 1, h=90, fill="blue", dots=[(-0.775, 1 + 0.5 * math.sin(-2.32), "red"), (0, 1, "red"), (0.775, 1 + 0.5 * math.sin(2.32), "red")]),
     "n well-placed samples integrate every polynomial of degree up to 2n − 1."),
],
"simplex": [
],
"convex-hull-trick": [
],
"hirschberg": [
],
"divide-and-conquer-dp": [
],
"monotonic-queue": [
],
"histogram-method": [
],
"binary-exponentiation": [
],
"poisson-disk": [
    ("growing-from-active-points", points([(0.5, 0.5), (0.7, 0.55), (0.35, 0.65)], circle=((0.5, 0.5), 0.2), h=120, colors={0: "red"}),
     "Bridson: try candidates in an annulus around an active point; a grid checks neighbours in O(1)."),
],
"metropolis-hastings": [
],
"wilson": [
],
"low-discrepancy": [
    ("discrepancy-and-error", plot([lambda n: 1 / math.sqrt(n), lambda n: math.log(n) / n], 2, 200, h=90, colors=("gray", "red")),
     "Error falls like (log n)ᵈ/n instead of 1/√n for smooth integrands."),
],
"chinese-remainder": [
],
"li-chao-tree": [
],
"modular-inverse": [
],
"sprague-grundy": [
],
"heavy-light": [
],
"centroid-decomposition": [
],
"stern-brocot": [
],
"burnside": [
],
"mo-algorithm": [
],
"push-relabel": [
],
"broken-profile": [
],
"half-plane-intersection": [
],
"gray-code": [
],
"josephus": [
],
"prufer-code": [
],
"johnson-scheduling": [
],
"fifteen-puzzle": [
],
"minkowski-sum": [
],
"point-in-convex-polygon": [
],
"knuth-optimization": [
],
"lattice-points": [
],
"ukkonen": [
],
"main-lorentz": [
],
"stable-roommates": [
    ("introduction", graph("a:0,0 b:2,0 c:0,2 d:2,2 | a-b* c-d* a-c~ b-d~", labels=False),
     "A stable pairing within one group, if one exists."),
],
"auction-algorithm": [
    ("introduction", bars([3, 5, 4], hi={1: "red"}),
     "Assignment by bidding: each buyer bids for the object worth most to them."),
],
"tutte-matrix": [
],
"online-matching": [
],
"weighted-matching": [
],
"micali-vazirani": [
],
"b-matching": [
    ("introduction", graph("a:0,0 b:2,0 c:4,0 d:2,2 | a-b* a-d* b-c c-d* b-d* a=blue d=blue", labels=False),
     "Each vertex v may be matched up to b(v) times."),
],
"chinese-postman": [
],
"berlekamp-massey": [
],
"subset-convolution": [
],
"matrix-tree": [
],
"de-bruijn": [
],
"lucas-theorem": [
],
"partition-numbers": [
],
"knuth-yao": [
    ("a-fair-bit-from-a-biased-coin", cells([["blue", "red"], ["red", "blue"]], size=22),
     "Von Neumann: flip twice; HT and TH are equally likely."),
],
"particle-filter": [
    ("resampling-and-degeneracy", bars([8, 1, 1, 0, 0, 0], hi={0: "red"}),
     "Without resampling one particle soon carries all the weight."),
],
"coupling-from-the-past": [
],
"moser-tardos": [
],
"monte-carlo-tree-search": [
],
"retrograde-analysis": [
    ("labelling-backwards", graph("w:0,0 l:2,0 x:4,0 y:6,0 | l>w x>l* y>x", labels=False, h=60),
     "A position is lost if every move leads to a win; won if some move leads to a loss."),
],
"regret-matching": [
],
"multiplicative-weights": [
    ("introduction", bars([5, 3, 1, 1], hi={0: "blue"}),
     "Follow experts, shrinking the weight of each one that errs."),
],
"top-trading-cycles": [
],
"shapley-value": [
],
"hilbert-curve": [
],
"fractal-noise": [
],
"diamond-square": [
],
"box-counting": [
    ("choosing-the-scales", plot([lambda x: min(1.26 * x, 4.2)], 0, 6, h=80, vlines=[3.4]),
     "Below the sampling scale every point has its own box: the slope flattens."),
],
"chaos-game": [
],
"l-systems": [
],
"mandelbrot": [
],
"diffusion-limited-aggregation": [
],
"sha-256": [
],
"merkle-tree": [
],
"lamport-signatures": [
],
"diffie-hellman": [
],
"rsa": [
],
"shamir-secret-sharing": [
],
"x25519": [
],
"chacha20": [
],
}

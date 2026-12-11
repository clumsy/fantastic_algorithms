"""Margin cues, part B: the first block of posts in posts.py order. See cues.py."""
import math
from cuelib import cells, row, rows, graph, tree, plot, points, grid, formula, bars, flow, stack, text

CUES = {
"dynamic-programming": [
],
"reservoir-sampling": [
],
"alias-method": [
],
"majority-vote": [
],
"morris-counter": [
],
"sparse-set": [
],
"rendezvous-hashing": [
],
"bitap": [
],
"sattolo": [
],
"floyd-sampling": [
],
"welford": [
],
"timing-wheels": [
],
"count-min": [
],
"z-algorithm": [
],
"cuckoo-hashing": [
    ("the-cuckoo-graph", "move:img/graph.svg", "Cells are vertices, keys are edges: inserts fail only on two cycles."),
],
"karger-min-cut": [
],
"cycle-detection": [
],
"treap": [
],
"xor-filter": [
    ("why-1-23", plot([lambda c: 1 if c > 1.222 else 0.02], 1.0, 1.5, h=70, vlines=[1.222]),
     "Peeling succeeds once there are more than 1.222 cells per key."),
],
"hungarian": [
],
"suffix-array": [
],
"perfect-hashing": [
],
"van-emde-boas": [
],
"fenwick-tree": [
],
"wavelet-tree": [
],
"myers-bit-parallel": [
],
"lyndon-factorization": [
],
"dancing-links": [
    ("algorithm-x", tree("c(a(d,e*),f,g?)", labels=False),
     "Algorithm X: choose a column, try each row, recurse, backtrack."),
],
"minhash": [
],
"weighted-reservoir": [
],
"patience-sorting": [
],
"ternary-search": [
    ("golden-section", plot([lambda x: -(x - 0.62) ** 2], 0, 1, h=90, vlines=[0.382, 0.618]),
     "Golden-section points reuse one evaluation per step."),
],
"manacher": [
],
"quotient-filter": [
],
"t-digest": [
    ("the-scale-function", plot([lambda q: math.asin(2 * q - 1)], 0.001, 0.999, h=90),
     "The scale function keeps centroids small near the tails, where accuracy matters."),
],
"space-saving": [
],
"kahan-summation": [
],
"bresenham": [
],
"fast-inverse-sqrt": [
],
"pi-spigot": [
],
"rope": [
],
"skew-heap": [
],
"splay-tree": [
],
"link-cut-tree": [
    ("preferred-paths", "move:img/paths.svg", "The tree splits into preferred paths, each kept in a splay tree."),
],
"bloomier-filter": [
    ("construction", graph("k1:0,0 k2:2,0 a:0,2 b:1,2 c:2,2 | k1-a* k1-b k2-b k2-c* a=red c=red", labels=False),
     "Peel keys with a private cell, then set cells in reverse order."),
],
"tarjan-scc": [
],
"hopcroft-karp": [
],
"blossom": [
    ("shrinking-blossoms", "move:img/contracted.svg", "Shrink the blossom to one vertex, search, then expand the path."),
],
}

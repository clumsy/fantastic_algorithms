"""Margin cues, part C. See cues.py."""
import math
from cuelib import cells, row, rows, graph, tree, plot, points, grid, formula, bars, flow, stack, text

CUES = {
"gomory-hu": [
    ("the-tree", "move:img/tree.svg", "n − 1 maximum flows build the tree; each edge weight is one cut."),
],
"kmp": [
],
"booth-rotation": [
],
"eertree": [
],
"freivalds": [
],
"pollard-rho": [
],
"power-of-two-choices": [
],
"count-sketch": [
],
"priority-sampling": [
],
"floyd-rivest": [
],
"ziggurat": [
    ("rejection-sampling", plot([lambda x: math.exp(-x * x / 2), lambda x: 1.0], 0, 3.5, h=100, dots=[(1.2, 0.7, "blue"), (2.2, 0.5, "red")]),
     "Rejection: a point under the curve is kept, one above it is thrown away."),
],
"welzl": [
],
"aho-corasick": [
],
"rabin-karp": [
],
"predictive-text": [
    ("t9", cells([["blue", "blue", "blue"], ["blue", "blue", "blue"], ["red", "red", "red"]], size=18),
     "T9: digits map to letter sets; the trie follows all of them at once."),
],
"biconnected-components": [
],
"eulerian-tour": [
],
"min-mean-cycle": [
    ("walks-of-exactly-k-edges", "move:img/graph.svg", "D_k(v): the lightest walk of exactly k edges ending at v."),
],
"dinic": [
],
"gale-shapley": [
],
"dilworth": [
],
"two-sat": [
],
"horn-sat": [
],
"partition-refinement": [
    ("introduction", cells([[None, None, None, None, None, None], ["blue", "blue", "_", None, None, None, None]]),
     "Keep a partition and split classes by pivot sets in time proportional to the pivot."),
],
"held-karp": [
],
"shortest-cycle": [
],
"zero-one-bfs": [
],
"closest-pair": [
],
"convex-hull": [
    ("rotating-calipers", points([(0.1, 0.3), (0.3, 0.9), (0.7, 0.95), (0.9, 0.4), (0.6, 0.1)], poly=[0, 1, 2, 3, 4], segs=[((0.1, 0.3), (0.7, 0.95), "blue")], h=120),
     "Rotating calipers walk the hull once to find its diameter or width."),
],
"polygon-area": [
    ("inside-or-outside", points([(0.1, 0.2), (0.6, 0.1), (0.9, 0.6), (0.4, 0.9), (0.2, 0.6), (0.5, 0.5)], poly=[0, 1, 2, 3, 4], segs=[((0.5, 0.5), (1.0, 0.5), "blue")], h=120),
     "A ray from the point crosses the boundary an odd number of times if inside."),
],
"rectangle-union": [
    ("the-covered-length", tree("a(b*(c,d),e)", labels=False),
     "A segment tree keeps the covered length under interval add and remove."),
],
"largest-rectangle": [
    ("grids", grid(["##.#", "####", "###.", ".##."], {"#": "blue"}, h=90),
     "Maximal rectangle of ones: one histogram per row."),
],
"karatsuba": [
],
"linear-sieve": [
],
"gauss-jordan": [
],
"permutation-rank": [
],
"next-permutation": [
],
"meet-in-the-middle": [
],
"three-partition": [
],
"lowest-common-ancestor": [
],
"huffman-coding": [
],
"segment-tree": [
],
"counting-inversions": [
    ("counting-while-merging", cells([[None, None, None], ["red", None, None]]),
     "When the right half's element goes first, it jumps the rest of the left half."),
],
"pareto-front": [
],
"morris-traversal": [
],
"a-star": [
],
"optimal-bst": [
],
"interval-tree": [
],
"countdown": [
],
"sliding-window": [
],
"hyperloglog": [
],
"skip-list": [
],
"union-find": [
    ("find-and-union", "move:img/forest.svg", "find walks to the root; union links one root under the other."),
    ("union-by-rank", "move:img/rank.svg", "Attach the shorter tree under the taller: height stays O(log n)."),
],
"suffix-automaton": [
],
"approximation-algorithms": [
],
"extended-euclid": [
],
"miller-rabin": [
],
"burrows-wheeler": [
],
"stoer-wagner": [
],
"min-cost-flow": [
],
"segment-intersection": [
],
"delaunay": [
],
}

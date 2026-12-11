"""Margin cues, part E: the foundations and the newest posts. See cues.py."""
import math
from cuelib import cells, row, rows, graph, tree, plot, points, grid, formula, bars, flow, stack, text

CUES = {
"binary-search": [
],
"bfs-dfs": [
],
"binary-heap": [
],
"avl-tree": [
],
"amortised-analysis": [
],
"master-theorem": [
],
"prefix-sums": [
    ("difference-arrays", cells([[None, "blue", None, None, "red"], [None, "blue", "blue", "blue", None]]),
     "Range updates: mark both ends, take prefix sums once at the end."),
    ("two-dimensions", grid(["AAB", "AAB", "CCD"], {"A": "blue", "B": "red", "C": "red", "D": "darkgreen"}, h=70),
     "In 2D: S(rect) = S(big) − S(top) − S(left) + S(corner)."),
],
"greedy-exchange": [
],
"pigeonhole": [
],
"lp-duality": [
],
"monte-carlo": [
    ("introduction", points([(0.1, 0.3), (0.3, 0.8), (0.6, 0.4), (0.8, 0.9), (0.45, 0.65), (0.9, 0.2), (0.2, 0.55), (0.7, 0.7)], circle=((0, 0), 1), h=110, box=(0, 1, 0, 1)),
     "Estimate by averaging random samples: error σ/√n."),
],
"tail-bounds": [
],
"entropy": [
],
"fermat-euler": [
],
"arithmetic-coding": [
],
"lz77-deflate": [
],
"hamming-codes": [
],
"reed-solomon": [
    ("evaluating-a-polynomial", plot([lambda x: 0.5 + 0.3 * x - 0.4 * x * x + 0.2 * x ** 3], 0, 2, h=80, dots=[(0.25, 0.552, "black"), (0.75, 0.664, "black"), (1.25, 0.837, "red"), (1.75, 1.15, "black")]),
     "A message is a polynomial; the codeword is its values at many points."),
],
"coloured-noise": [
],
"bellman-ford": [
    ("negative-cycles", graph("a:0,0 b:2,0 c:1,1.6 | a>b* b>c* c>a*", labels=False, h=90),
     "Still improving after V − 1 rounds: a negative cycle."),
],
"floyd-warshall": [
],
"minimum-spanning-tree": [
],
"newtons-method": [
    ("when-it-fails", plot([lambda x: math.atan(x)], -6, 6, h=80, dots=[(1.5, math.atan(1.5), "red"), (-1.69, math.atan(-1.69), "red"), (2.32, math.atan(2.32), "red"), (-5.11, math.atan(-5.11), "red")]),
     "Flat tangents throw the guess far away; a bracket keeps it safe."),
],
"inclusion-exclusion": [
],
"simulated-annealing": [
    ("introduction", plot([lambda x: math.sin(3 * x) + 0.5 * x * x * 0.3 + 0.4 * math.sin(9 * x)], -2.5, 2.5, h=90, dots=[(-0.6, math.sin(-1.8) + 0.054 + 0.4 * math.sin(-5.4), "red")]),
     "Local search that sometimes goes uphill, less and less often."),
],
"random-number-generators": [
    ("testing", bars([2496, 1, 1, 1], hi={0: "red"}),
     "The serial test: RANDU fails by thousands of standard deviations."),
],
"durand-kerner": [
],
"johnson-lindenstrauss": [
],
}

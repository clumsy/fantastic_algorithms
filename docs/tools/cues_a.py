"""Margin cues, part A: graphs, paths and flows. See cues.py."""
import math
from cuelib import cells, row, rows, graph, tree, plot, points, grid, formula, bars, flow, stack, text

G7 = "a:0,1 b:2,0 c:4,0.4 d:0.6,3 e:2.6,2 f:4.4,2.8 g:2,4"

CUES = {
"dijkstra": [
    ("the-priority-queue", tree("a*(b(d,e),c(f,g))", labels=False),
     "A heap pops the smallest tentative distance in O(log V)."),
],
"fft": [
    ("values-instead-of-coefficients", points([(math.cos(2 * math.pi * k / 8) * 0.45 + 0.5, math.sin(2 * math.pi * k / 8) * 0.45 + 0.5) for k in range(8)], circle=((0.5, 0.5), 0.45), h=130),
     "Evaluate at the 8 roots of unity: squaring them gives the 4th roots, twice each."),
],
"montgomery-multiplication": [
    ("word-by-word", cells([["blue", "blue", "blue", "blue", "_"], ["red", None, None, None, None]]),
     "Word by word: clear the lowest word after each step; the sum stays small."),
],
"bloom-filter": [
],
"catalan-numbers": [
],
}

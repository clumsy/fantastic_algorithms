"""Margin cues, part P2: pictures beside paragraphs, posts 46 to 90 of posts.py. See cues_p1.py."""
import math
from cuelib import graph, tree, plot, points, grid, bars, cells, stack

B, Rd, G, O, Pu, Gy = "blue", "red", "darkgreen", "darkorange", "purple", "gray"


def P(section, anchor, drawing, caption):
    return (section, drawing, caption, anchor)


BIP = "a:0,0 b:0,1.5 c:0,3 x:3,0 y:3,1.5 z:3,3"

CUES = {
"hopcroft-karp": [
    P("phases", "After a phase, the shortest", bars([1, 3, 5, 7], hi={3: B}),
      "Each phase leaves only longer augmenting paths, and long ones are few."),
    P("konig", "A maximum matching also gives", graph(BIP + " | a-x* b-y* c-y a-y b=blue x=blue", labels=False, h=100),
      "As many cover vertices as matched edges: Kőnig's theorem."),
],
"blossom": [
    P("implementation", "The demo's code does not build", graph("a:0,1 b:1.5,0 c:3,0 d:3.5,1.5 e:1.5,2 | a-b b-c c-d d-e e-b a=blue b=blue c=blue d=blue e=blue", labels=False, h=80),
      "Contracting a blossom: every vertex in it gets the same base."),
],
"gomory-hu": [
    P("gusfield", "Start with every vertex hanging", tree("a(b,c,d,e)", labels=False),
      "Start as a star around one vertex; each cut re-hangs some neighbours."),
],
"kmp": [
    P("computing-pi", "The prefix function is computed", cells([[B, B, Rd, B, B, Rd], ["_", "_", "_", B, B, Rd]]),
      "Matching the pattern against itself gives its borders."),
],
"eertree": [
    P("counting-occurrences", "Each position ends exactly one", tree("a(b(c),d)", labels=False),
      "Count at the longest suffix, then pass counts down the suffix links."),
],
"freivalds": [
    P("why-one-half", "Let $D = AB - C$", grid(["...", ".X.", "..."], {"X": Rd}, h=60),
      "One wrong entry is enough: half of all 0/1 vectors expose it."),
],
"pollard-rho": [
    P("seeing-the-collision", "Comparing all pairs would need memory", graph("a:0,2 b:1.5,2 c:3,2 d:4.2,1 e:5.4,2 f:4.2,3 | a>b b>c c>d d>e e>f f>c b=blue d=red", labels=False, h=90),
      "Tortoise and hare: compare only two positions of the walk."),
],
"power-of-two-choices": [
    P("why-two-is-enough", "A ball lands in a bin with at least", plot([lambda i: 2 ** (-(2 ** i))], 0, 4, h=80, colors=(B,)),
      "The share of heavily loaded bins is squared at every level."),
],
"count-sketch": [
    P("random-signs", "Give every item", bars([3, 2, 1, 1, 2], hi={0: B, 1: Rd, 2: B, 3: Rd, 4: B}),
      "Square the signed sum: cross terms cancel on average."),
],
"priority-sampling": [
    P("why-it-is-unbiased", "Fix item $i$ and pretend", bars([8, 6, 5, 3, 2, 1], hi={0: B, 1: B, 2: B}, line=3),
      "The first item left out sets the threshold for the rest."),
],
"floyd-rivest": [
    P("the-classic-implementation", "On $10^6$ random numbers", bars([1.65, 2.67], hi={0: B}),
      "Far fewer comparisons than plain quickselect."),
],
"ziggurat": [
    P("a-subtle-flaw", "Marsaglia and Tsang's code took", cells([Rd, Rd, Rd, B, B, B, B, B, B, B]),
      "Layer and position taken from the same random word are not independent."),
],
"welzl": [
    P("why-random-order", "The nested loops look cubic", plot([lambda i: 3 / i], 3, 50, h=80, fill=B),
      "In random order, point i is on the new circle with chance at most 3/i."),
],
"aho-corasick": [
    P("failure-links", "The links are computed breadth-first", tree("r(a(b,c),d(e,f))", labels=False),
      "Failure links are filled in level by level, from the root down."),
    P("output-links", "One state can end several patterns", graph("s:0,0 h:2,0 e:4,0 | s>h h>e e=red", labels=False, h=40),
      "One position can end several patterns: she, and also he."),
],
"rabin-karp": [
    P("choosing-the-base", "With a large prime", plot([lambda x: math.sin(x * 3.1) * math.cos(x * 1.7)], -2, 2, h=70, hlines=[0]),
      "Two strings collide only where a polynomial is zero: few points."),
    P("beyond-one-pattern", "Because a window's hash does not depend", cells([[B, B, B, None, None, None, None], ["_", Rd, Rd, Rd, "_", "_", "_"], ["_", "_", "_", "_", Rd, Rd, Rd]]),
      "Hash every window once; a repeated hash means a repeated substring."),
],
"predictive-text": [
    P("more-than-one", "Phones usually show three suggestions", tree("r(a(b*,c*),d*(e))", labels=False),
      "Keep the top three under every node."),
],
"biconnected-components": [
    P("low-links", "Run a depth-first search", tree("a(b(c(d)),e)", labels=False),
      "A back edge lifts a subtree's low link above its parent."),
],
"eulerian-tour": [
    P("the-degree-condition", "A closed tour enters and leaves", graph("v:2,1 a:0,0 b:4,0 c:0,2 d:4,2 | a-v v-b c-v v-d v=blue", labels=False, h=80),
      "Every visit enters and leaves: each degree is even."),
],
"min-mean-cycle": [
    P("why-it-works", "Subtracting the same constant", plot([lambda x: math.sin(x) + 0.3, lambda x: math.sin(x) - 0.4], 0, 6, h=70, colors=(Gy, B)),
      "Shift every weight by the mean: the best cycle now has mean zero."),
],
"dinic": [
    P("phases", "After a blocking flow", bars([2, 3, 4, 5, 6], hi={4: B}),
      "Each phase makes the shortest path to the sink strictly longer."),
],
"gale-shapley": [
    P("why-it-is-stable", "Suppose proposer", graph(BIP + " | a-y* b-x* a-x~", labels=False, h=100),
      "A pair who would both swap is impossible: the proposal would have been held."),
],
"dilworth": [
    P("matching", "Make a bipartite graph with a left", graph(BIP + " | a-y* b-z* a-z", labels=False, h=100),
      "Each matched pair links two neighbours in a chain."),
],
"two-sat": [
    P("choosing-values", "Otherwise, an assignment comes from", graph("a:0,0 b:2,0 c:4,0 | a>b b>c a=blue b=blue c=red", labels=False, h=40),
      "Take components in reverse topological order and make each true."),
],
"horn-sat": [
    P("the-least-model", "The process is linear with one counter", bars([3, 2, 1, 0], hi={3: B}),
      "Each rule counts its premises still false; at zero it fires."),
],
"partition-refinement": [
    P("classes-as-slices", "Keep all elements in one array", cells([B, B, B, Rd, Rd, G, G, G, G]),
      "Each class is one slice of a single array."),
],
"held-karp": [
    P("hamiltonian-cycles", "With distances $1$ for edges", graph("a:0,0 b:2,0 c:3,1.5 d:1.5,3 e:0,1.5 | a-b* b-c* c-d* d-e* e-a* a-c b-d", labels=False, h=100),
      "The same table finds a cycle through every vertex."),
],
"shortest-cycle": [
    P("why-every-start", "From one start, the value", graph("s:2,0 a:0,1 b:4,1 c:0,3 d:4,3 | s-a s-b a-c b-d c-d*", labels=False, h=90),
      "From one start, the cycle found may be longer than the one it closes."),
],
"closest-pair": [
    P("the-strip", "The strip can still hold every point", grid(["X.", "..", ".X", "..", "X."], {"X": B}, h=80),
      "Each strip cell holds at most one point, so only a few neighbours count."),
],
"polygon-area": [
    P("the-shoelace-formula", "For vertices", points([(0.1, 0.2), (0.7, 0.1), (0.9, 0.7), (0.3, 0.9)], poly=[0, 1, 2, 3], segs=[((0.5, 0.5), (0.1, 0.2), "#999999"), ((0.5, 0.5), (0.7, 0.1), "#999999"), ((0.5, 0.5), (0.9, 0.7), "#999999"), ((0.5, 0.5), (0.3, 0.9), "#999999")], h=110),
      "Triangles from a centre point to each edge add up to the area."),
],
"gauss-jordan": [
    P("pivoting-and-rank", "In floating point, dividing by a tiny pivot", bars([0.001, 3, 1], hi={1: B}),
      "Pick the largest entry as the pivot; a tiny one magnifies errors."),
],
"meet-in-the-middle": [
    P("variants", "Sorting both lists turns", cells([[B, None, None, None, None, None], ["_", "_", "_", "_", "_", Rd]]),
      "Two sorted lists, one pointer from each end."),
],
"huffman-coding": [
    P("how-close-to-the-entropy", "Shannon's entropy", bars([2.2, 2.3], hi={0: Gy, 1: B}),
      "Within a bit per symbol of the entropy."),
],
}

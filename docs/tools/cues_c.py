"""Margin cues, part C. See cues.py."""
import math
from cuelib import row, rows, graph, tree, plot, points, grid, formula, bars, flow, stack, text

CUES = {
"gomory-hu": [
    ("cuts-and-flows", formula("min cut(s, t) = max flow", size=15),
     "Each pair's minimum cut is the smallest edge on its tree path."),
    ("the-tree", "move:img/tree.svg", "n − 1 maximum flows build the tree; each edge weight is one cut."),
    ("gusfield", formula("n − 1 flows", "on the original graph", size=15),
     "Gusfield's version needs no contractions, only n − 1 flow computations."),
],
"kmp": [
    ("computing-pi", formula("π[i]: fall back k ← π[k−1]", "while p[k] ≠ p[i]", size=13),
     "π is computed by running the search on the pattern against itself."),
],
"booth-rotation": [
    ("one-candidate", formula("two candidates i, j", "the loser skips ahead", size=14),
     "Compare two candidate starts; the worse one jumps past the compared block."),
],
"eertree": [
    ("nodes-and-edges", "move:img/tree.svg", "Edges add a letter on both sides; suffix links point to the longest palindromic suffix."),
    ("adding-a-character", row("a b a c a b a", hi={6: "red"}, fills={0: "blue", 1: "blue", 2: "blue", 3: "blue", 4: "blue", 5: "blue"}),
     "A new letter extends the longest palindromic suffix that it fits around."),
],
"freivalds": [
    ("introduction", formula("A · B ≟ C", "in O(n²)", size=17),
     "Check a matrix product without multiplying."),
    ("one-random-vector", formula("A(Br) = Cr ?", "r random in {0, 1}ⁿ", size=15),
     "Multiply both sides by a random 0/1 vector: three products of a matrix and a vector."),
    ("why-one-half", formula("P[miss] ≤ 1/2", "k rounds: 2⁻ᵏ", size=15),
     "A wrong product is caught at least half the time; repeat to be sure."),
],
"pollard-rho": [
    ("introduction", formula("x ↦ x² + 1 mod n", size=17),
     "Factor n in about √p steps, where p is its smallest prime factor."),
    ("seeing-the-collision", formula("gcd(|x − y|, n) = p", size=16),
     "When x ≡ y mod p but not mod n, a gcd pulls p out."),
],
"power-of-two-choices": [
    ("why-two-is-enough", formula("bins with load ≥ i+1", "≈ n (βᵢ/n)²", size=14),
     "Each level's share is squared, so the loads die out doubly exponentially."),
],
"count-sketch": [
    ("random-signs", formula("Z = Σ s(i) fᵢ", "E[Z²] = Σ fᵢ²", size=15),
     "AMS: the square of a signed sum estimates the second moment."),
],
"priority-sampling": [
    ("priorities", formula("q = w / u", "keep the k largest", size=16),
     "Priority = weight / uniform; keep the top k and the (k+1)-th as a threshold."),
    ("why-it-is-unbiased", formula("ŵ = max(w, τ)", size=17),
     "Each kept item counts as max(w, τ): unbiased for every subset."),
],
"floyd-rivest": [
    ("the-classic-implementation", formula("recurse on the sample", "then partition once", size=14),
     "Sample, recurse to find the brackets, then partition the rest once."),
],
"ziggurat": [
    ("rejection-sampling", plot([lambda x: math.exp(-x * x / 2), lambda x: 1.0], 0, 3.5, h=100, dots=[(1.2, 0.7, "blue"), (2.2, 0.5, "red")]),
     "Rejection: a point under the curve is kept, one above it is thrown away."),
    ("a-subtle-flaw", row("layer | position", mono=False, hi={0: "red"}, label="one 32-bit draw shared by both"),
     "Taking the layer and the position from the same random word breaks independence."),
],
"welzl": [
    ("two-or-three-points", "move:img/circle.svg", "The smallest circle is fixed by two or three points on its boundary."),
    ("adding-points", formula("p outside?", "then p is on the boundary", size=15),
     "A point outside the current circle must lie on the new circle's edge."),
    ("why-random-order", formula("P[last point is on it] ≤ 3/i", size=15),
     "In random order, rebuilding is rare, so the expected time is linear."),
],
"aho-corasick": [
    ("output-links", formula("she ⇒ also he", size=17),
     "Output links list every pattern that ends at the same position."),
],
"rabin-karp": [
    ("a-rolling-hash", formula("H ← (H − c₀ bᵐ⁻¹) b + cₘ", size=13),
     "Slide the window by removing one character and adding one: O(1)."),
    ("choosing-the-base", formula("P[collision] ≤ m / q", "b random mod a prime q", size=14),
     "A random base modulo a large prime makes collisions improbable for any input."),
    ("beyond-one-pattern", formula("all windows of length L", "in one hash set", size=14),
     "Hash every window into a set to find repeats and many patterns at once."),
],
"predictive-text": [
    ("more-than-one", formula("best k under a node", "kept at the node", size=14),
     "Keeping each node's top suggestions makes every query a short walk."),
    ("t9", row("2 2 8", label="c a t, a c t, b a t, …"),
     "T9: digits map to letter sets; the trie follows all of them at once."),
],
"biconnected-components": [
    ("low-links", formula("low[v] ≥ index[u]", "⇒ u separates v's subtree", size=14),
     "low[v]: how high v's subtree climbs by one back edge. No climb, a cut."),
],
"eulerian-tour": [
    ("the-degree-condition", formula("every degree even", "(or exactly two odd)", size=15),
     "Connected and every degree even: an Eulerian circuit exists."),
    ("splicing-loops", "move:img/tour.svg", "Hierholzer: walk until stuck, then splice in loops from vertices with unused edges."),
],
"min-mean-cycle": [
    ("walks-of-exactly-k-edges", "move:img/graph.svg", "D_k(v): the lightest walk of exactly k edges ending at v."),
    ("why-it-works", formula("μ = min_v max_k", "(Dₙ(v) − Dₖ(v)) / (n − k)", size=13),
     "Karp's formula reads the minimum mean off the table of walk lengths."),
],
"dinic": [
    ("phases", formula("at most V phases", "each: BFS + blocking flow", size=14),
     "Each phase saturates every shortest path; the distance to t then grows."),
],
"gale-shapley": [
    ("why-it-is-stable", formula("receivers only trade up", size=16),
     "A blocking pair is impossible: the proposer would have been held."),
],
"dilworth": [
    ("chains-and-antichains", formula("min chains = max antichain", size=15),
     "Elements that cannot be compared need separate chains."),
    ("matching", formula("chains = n − max matching", size=15),
     "Split each element into two copies; a matching links chain neighbours."),
],
"two-sat": [
    ("introduction", formula("(a ∨ ¬b) ∧ (b ∨ c) ∧ …", size=15),
     "Satisfiability with two literals per clause, in linear time."),
    ("choosing-values", formula("x and ¬x in one SCC", "⇒ unsatisfiable", size=14),
     "Unsatisfiable exactly when a variable and its negation share a component."),
],
"horn-sat": [
    ("introduction", formula("a ∧ b → c", "at most one positive literal", size=15),
     "Horn formulas: rules and facts, solved by forward chaining."),
    ("the-least-model", formula("set only what is forced", size=16),
     "Forward chaining finds the smallest model; a fired goal clause means no model."),
],
"partition-refinement": [
    ("introduction", rows(("a b c d e f", None), ("a c | b d e f", {0: "blue", 1: "blue"}), labels=["one class", "split by a pivot set"]),
     "Keep a partition and split classes by pivot sets in time proportional to the pivot."),
    ("classes-as-slices", row("a c | b d e f", hi={0: "blue", 1: "blue"}, label="each class is a slice of one array"),
     "Each class is a slice of an array; splitting swaps members to one end."),
],
"held-karp": [
    ("forgetting-the-order", "move:img/tour.svg", "Only the set visited and the last city matter, not the order."),
    ("hamiltonian-cycles", formula("dp[S][v] = min dp[S−v][u] + d(u, v)", size=11),
     "dp[S][v]: the shortest path from the start through S ending at v."),
],
"shortest-cycle": [
    ("one-search", "move:img/petersen.svg", "A BFS from each vertex: the first non-tree edge closes the shortest cycle through it."),
    ("why-every-start", formula("n BFS: O(nm)", size=16),
     "One BFS can miss the shortest cycle; from every start it cannot."),
],
"zero-one-bfs": [
    ("introduction", row("0 0 1 1 1", hi={0: "blue", 1: "blue"}, label="the deque holds two distances"),
     "Shortest paths with weights 0 and 1 in O(V + E) with a deque."),
    ("the-deque", "move:img/grid.svg", "0-edges go to the front, 1-edges to the back: the deque stays sorted."),
],
"closest-pair": [
    ("the-strip", formula("≤ 7 neighbours", "in the strip", size=16),
     "Inside the strip each point needs only its next few neighbours by y."),
],
"convex-hull": [
    ("turning-left", formula("cross(b − a, c − b) > 0", "keep turning left", size=14),
     "Sort by x and pop every point that makes a right turn."),
    ("rotating-calipers", points([(0.1, 0.3), (0.3, 0.9), (0.7, 0.95), (0.9, 0.4), (0.6, 0.1)], poly=[0, 1, 2, 3, 4], segs=[((0.1, 0.3), (0.7, 0.95), "blue")], h=120),
     "Rotating calipers walk the hull once to find its diameter or width."),
],
"polygon-area": [
    ("the-shoelace-formula", formula("A = ½ |Σ xᵢyᵢ₊₁ − xᵢ₊₁yᵢ|", size=14),
     "The shoelace formula: half the sum of cross products of neighbours."),
    ("picks-theorem", formula("A = I + B/2 − 1", size=18),
     "Pick: on a grid, the area follows from the points inside and on the boundary."),
    ("inside-or-outside", points([(0.1, 0.2), (0.6, 0.1), (0.9, 0.6), (0.4, 0.9), (0.2, 0.6), (0.5, 0.5)], poly=[0, 1, 2, 3, 4], segs=[((0.5, 0.5), (1.0, 0.5), "blue")], h=120),
     "A ray from the point crosses the boundary an odd number of times if inside."),
],
"rectangle-union": [
    ("the-covered-length", tree("0–8(2*(1,1),0)", note="how often each node is covered"),
     "A segment tree keeps the covered length under interval add and remove."),
],
"largest-rectangle": [
    ("grids", grid(["##.#", "####", "###.", ".##."], {"#": "blue"}, h=90),
     "Maximal rectangle of ones: one histogram per row."),
],
"karatsuba": [
    ("introduction", formula("3 products, not 4", "O(n^1.585)", size=16),
     "Multiply n-digit numbers with three half-size products instead of four."),
    ("three-products", formula("(a+b)(c+d) − ac − bd", "= ad + bc", size=15),
     "The middle term comes from one extra product and two subtractions."),
],
"linear-sieve": [
    ("one-owner-per-composite", formula("x = spf(x) · rest", "crossed out once, by rest", size=14),
     "Each composite is crossed out exactly once: by its smallest prime times the rest."),
],
"gauss-jordan": [
    ("pivoting-and-rank", formula("largest |pivot| first", "rank = number of pivots", size=14),
     "Partial pivoting keeps the rounding small; zero columns lower the rank."),
],
"permutation-rank": [
    ("introduction", formula("n! permutations", "↔ 0 … n! − 1", size=16),
     "A bijection between permutations and numbers, both ways in O(n log n)."),
],
"next-permutation": [
    ("introduction", formula("1 2 3 → 1 3 2 → 2 1 3 → …", size=14),
     "Step through all permutations in order, each in amortised O(1)."),
],
"meet-in-the-middle": [
    ("introduction", formula("2ⁿ → 2 · 2^(n/2)", size=17),
     "Split a search in two halves and match them up."),
    ("variants", formula("baby-step giant-step", "= the same split", size=15),
     "Baby-step giant-step and 4-SUM are the same trick."),
],
"three-partition": [
    ("introduction", row("4 5 5 3 4 2 1", label="three equal sums of 8"),
     "Can a multiset split into three parts of equal sum?"),
],
"lowest-common-ancestor": [
    ("introduction", formula("lca(u, v)", "the deepest shared ancestor", size=15),
     "Two answers: binary lifting in O(log n), or an Euler tour with a sparse table in O(1)."),
],
"huffman-coding": [
    ("merge-the-two-lightest", flow(["2 lightest", "merge", "reinsert"], colors={1: "red"}),
     "Repeatedly merge the two lightest trees."),
    ("how-close-to-the-entropy", formula("H ≤ L < H + 1", size=18),
     "The average length is within one bit of the entropy."),
],
"segment-tree": [
    ("introduction", formula("O(log n) per query", "and per range update", size=15),
     "Range queries and range updates, each touching O(log n) stored blocks."),
],
"counting-inversions": [
    ("counting-while-merging", rows(("1 4 6", None), ("2 3 5", {0: "red"}), labels=["left half", "taking 2 jumps over 4 and 6: +2"]),
     "When the right half's element goes first, it jumps the rest of the left half."),
],
"pareto-front": [
    ("one-sweep", formula("sort by x desc", "keep record highs of y", size=15),
     "In two dimensions: sort, then sweep keeping the best y so far."),
    ("how-big-is-the-front", formula("E[size] = Hₙ ≈ ln n", size=17),
     "For random points the front has about ln n points in two dimensions."),
],
"morris-traversal": [
    ("why-its-linear", formula("each edge walked ≤ 3 times", size=15),
     "Every edge is walked a constant number of times."),
],
"a-star": [
    ("g-plus-h", formula("f = g + h", "cost so far + estimate", size=17),
     "Expand the vertex with the smallest cost-so-far plus estimate."),
    ("why-it-stays-exact", formula("h ≤ true distance", "consistent h ⇒ exact", size=14),
     "An admissible, consistent estimate never skips the best path."),
],
"optimal-bst": [
    ("choosing-the-root", formula("C(i,j) = W(i,j) + min_r", "C(i,r) + C(r+1,j)", size=14),
     "Try every root; each subtree is again optimal."),
    ("knuths-speed-up", formula("root(i,j−1) ≤ root(i,j) ≤ root(i+1,j)", size=12),
     "The best root only moves right: O(n²) instead of O(n³)."),
],
"interval-tree": [
    ("centres", formula("intervals through the centre", "sorted by both ends", size=14),
     "Each node keeps the intervals crossing its centre, sorted by left and by right end."),
    ("stabbing", formula("O(log n + k)", size=17),
     "A stabbing query walks one path and reports from sorted lists."),
],
"countdown": [
    ("introduction", formula("25 50 75 100 3 6", "→ 952", size=16),
     "Reach a target from six numbers with + − × ÷."),
    ("subsets-not-expressions", formula("values(S) from", "values(A) ⊕ values(S − A)", size=14),
     "Keep the set of values each subset can make, not the expressions."),
    ("pruning", formula("skip a − b < 0, a ÷ b ∉ ℕ", "and duplicates", size=14),
     "Rules and symmetry cut the search to the distinct values."),
],
"sliding-window": [
    ("why-each-window-is-found", formula("left never moves back", size=16),
     "Both pointers only move right, so the total work is linear."),
],
"hyperloglog": [
    ("introduction", formula("count 10⁹ distinct", "in 1.5 KB", size=16),
     "Count distinct items with a few kilobytes and 2% error."),
],
"skip-list": [
    ("flipping-coins", formula("level ≥ i with chance 2⁻ⁱ", size=15),
     "Each node gets a random height by coin flips."),
],
"union-find": [
    ("find-and-union", "move:img/forest.svg", "find walks to the root; union links one root under the other."),
    ("union-by-rank", "move:img/rank.svg", "Attach the shorter tree under the taller: height stays O(log n)."),
],
"suffix-automaton": [
    ("end-positions", formula("states = endpos classes", size=16),
     "Substrings with the same set of end positions share a state."),
    ("adding-a-character", flow(["new state", "suffix links", "clone"], colors={2: "darkorange"}),
     "Extend along suffix links, cloning a state when a class splits."),
],
"approximation-algorithms": [
    ("introduction", formula("fast, and within ln n", "or factor 2", size=15),
     "Fast answers with a proven bound, for NP-hard covering problems."),
],
"extended-euclid": [
    ("introduction", formula("ax + by = gcd(a, b)", size=17),
     "Bézout coefficients, modular inverses and the Chinese remainder theorem."),
    ("inverses", formula("ax ≡ 1 mod m", "x from ax + my = 1", size=16),
     "When gcd(a, m) = 1, the coefficient of a is its inverse."),
],
"miller-rabin": [
    ("introduction", formula("aⁿ⁻¹ ≡ 1 mod n ?", "and square roots of 1", size=15),
     "A fast primality test: random bases expose composites."),
    ("how-many-liars", formula("≤ n/4 liars", "k bases: 4⁻ᵏ", size=16),
     "At most a quarter of bases lie, so k rounds leave a chance below 4^(−k)."),
],
"burrows-wheeler": [
    ("undoing-it", formula("LF: last → first", "the same rank", size=16),
     "The k-th a in the last column is the k-th a in the first."),
],
"stoer-wagner": [
    ("why-the-lemma-holds", formula("cut(last) = min s-t cut", "merge s, t, repeat", size=14),
     "Record that cut, merge the last two vertices, and repeat n − 1 times."),
],
"min-cost-flow": [
    ("cheapest-paths-first", formula("augment along the", "cheapest residual path", size=15),
     "Always augment along the cheapest path in the residual graph."),
    ("potentials", formula("c'(u,v) = c + π(u) − π(v) ≥ 0", size=13),
     "Johnson's potentials keep reduced costs non-negative, so Dijkstra works."),
],
"segment-intersection": [
    ("why-neighbours-suffice", formula("two segments meet only after", "being neighbours", size=14),
     "Only segments adjacent on the sweep line can meet next."),
],
"delaunay": [
    ("bowyer-watson", flow(["add point", "delete bad", "re-fan"], colors={1: "red"}),
     "Bowyer-Watson: delete triangles whose circles hold the new point, then re-fan the hole."),
],
}

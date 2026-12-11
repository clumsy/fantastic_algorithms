"""Margin cues, part B: the first block of posts in posts.py order. See cues.py."""
import math
from cuelib import row, rows, graph, tree, plot, points, grid, formula, bars, flow, stack, text

CUES = {
"dynamic-programming": [
    ("the-recipe", flow(["state", "transition", "order", "answer"], colors={0: "blue"}),
     "Name the state, write the transition, pick an order, read off the answer."),
    ("two-sequences", "move:img/edit.svg", "Two sequences: a grid of prefix pairs, filled row by row."),
    ("intervals", "move:img/interval.svg", "Intervals: solve short ranges first, then split longer ones."),
    ("trees", "move:img/robtree.svg", "On trees: each node keeps a small table for taken and not taken."),
    ("subsets-and-digits", row("1 0 1 1", hi={0: "blue", 2: "blue", 3: "blue"}, label="mask = the set chosen so far"),
     "Subsets as bitmasks, digits from the most significant down."),
],
"reservoir-sampling": [
    ("replacement", formula("item i enters with k / i", "and evicts a random slot", size=15),
     "Item i replaces a random slot with probability k/i."),
    ("why-it-works", formula("k/i · ∏ (1 − 1/j) = k/n", size=15),
     "Survival telescopes: every item ends up kept with chance k/n."),
],
"alias-method": [
    ("sampling", formula("i = roll(n)", "u < prob[i] ? i : alias[i]", size=14),
     "Pick a column uniformly, then flip its biased coin."),
],
"majority-vote": [
    ("the-algorithm", "move:img/trace.svg", "Boyer-Moore: one candidate and a counter."),
],
"morris-counter": [
    ("introduction", formula("store e, not n", "n ≈ 2ᵉ − 1", size=16),
     "Count to a billion in a few bits by storing roughly log n."),
    ("why-its-unbiased", formula("E[2ᵉ⁺¹ − 2ᵉ] · 2⁻ᵉ = 1", size=14),
     "Each event adds exactly 1 to the expected value of 2^e."),
    ("a-smaller-base", formula("increment w.p. aᵉ", "a closer to 1: less spread", size=14),
     "A base closer to 1 trades bits for a smaller spread."),
],
"sparse-set": [
    ("membership", formula("i = sparse[x]", "i < n and dense[i] = x", size=14),
     "x is in the set exactly when the two arrays point at each other."),
],
"rendezvous-hashing": [
    ("compared-with-consistent-hashing", formula("no ring, no virtual nodes", "O(servers) per lookup", size=14),
     "Rendezvous trades a ring for computing every server's score, which is simple and even."),
],
"bitap": [
    ("masks", "move:img/masks.svg", "A mask per character: where it occurs in the pattern."),
    ("the-update", formula("D ← ((D ≪ 1) | 1) & mask[c]", size=13),
     "Extend every partial match at once, keep those the character allows."),
],
"sattolo": [
    ("the-naive-shuffle", formula("nⁿ choice sequences", "n! permutations", size=15),
     "Swapping with any position: nⁿ is not divisible by n!, so some come up more."),
],
"floyd-sampling": [
    ("the-algorithm", formula("t = random(1..j)", "t ∈ S ? add j : add t", size=14),
     "Grow the range one number at a time; a repeat draw takes the new top."),
    ("why-its-uniform", formula("(k−1)/(j−1) · … = k/n", size=15),
     "Each j adds exactly the probability its newest element needs."),
],
"welford": [
    ("introduction", formula("Σx² − (Σx)²/n", "loses all its digits", size=14, colors=[None, "red"]),
     "The textbook variance formula cancels catastrophically; Welford does not."),
    ("the-update", "move:img/steps.svg", "Nudge the mean and the sum of squared deviations with each value."),
    ("merging", formula("M = M_a + M_b + δ² n_a n_b / n", size=13),
     "Two partial results merge exactly, so the work splits across threads."),
],
"timing-wheels": [
    ("introduction", formula("start, cancel, expire", "all O(1)", size=15),
     "Millions of timers with O(1) start, cancel and tick."),
    ("one-wheel", "move:img/single.svg", "One wheel: a bucket per tick, the hand moves one slot each tick."),
],
"count-min": [
    ("the-guarantee", formula("error ≤ εN", "with probability 1 − δ", size=15),
     "w = e/ε and d = ln(1/δ) bound the overestimate."),
],
"z-algorithm": [
    ("why-its-linear", formula("r only moves right", size=16),
     "Each comparison past r moves r right, so the total is O(n)."),
    ("pattern-search", row("p $ t e x t", hi={1: "red"}, label="pattern + separator + text"),
     "Search: Z of pattern$text; Z[i] = |p| marks a match."),
],
"cuckoo-hashing": [
    ("two-choices", formula("h₁(x) or h₂(x)", size=17),
     "Every key lives in one of its two cells, so lookups are worst-case O(1)."),
    ("the-cuckoo-graph", "move:img/graph.svg", "Cells are vertices, keys are edges: inserts fail only on two cycles."),
],
"karger-min-cut": [
    ("why-it-often-works", formula("P ≥ 2 / (n(n−1))", "repeat n² log n times", size=14),
     "Each run survives with chance about 2/n²; repetition makes failure rare."),
],
"cycle-detection": [
    ("the-rho", formula("μ = tail, λ = cycle", size=16),
     "Two numbers describe the walk: tail length μ and cycle length λ."),
    ("floyd", "move:img/floyd.svg", "Tortoise and hare: the hare moves twice as fast and catches it in the cycle."),
    ("brent", formula("teleport at 1, 2, 4, 8, …", size=15),
     "Brent: the tortoise jumps to the hare at powers of two; λ falls out directly."),
    ("pollard-rho", formula("gcd(x − y, n) > 1", size=16),
     "Pollard's rho: the walk modulo a hidden factor cycles first."),
],
"treap": [
    ("everything-else", formula("insert = split + merge", "delete = split + merge", size=14),
     "Insert, delete, ranges: a split or two, then merges."),
    ("implicit-treaps", row("t h e c a t", hi={3: "red"}, label="key = position, implicit"),
     "With positions as implicit keys a treap is an array that splits and joins in O(log n)."),
],
"xor-filter": [
    ("why-1-23", plot([lambda c: 1 if c > 1.222 else 0.02], 1.0, 1.5, h=70, vlines=[1.222]),
     "Peeling succeeds once there are more than 1.222 cells per key."),
],
"hungarian": [
    ("the-problem", "move:img/cost.svg", "A cost matrix: pick one entry in every row and column, as cheaply as possible."),
    ("the-algorithm", formula("u_i + v_j ≤ c_ij", "tight edges carry the matching", size=14),
     "Grow along tight edges; adjust the potentials when stuck."),
],
"suffix-array": [
    ("building-sa", formula("rank by 1, 2, 4, 8 … chars", size=15),
     "Prefix doubling: sort by pairs of ranks, doubling the length each round."),
],
"perfect-hashing": [
    ("lookup", formula("rank(level, slot)", "= the key's index", size=15),
     "A key's index is the count of occupied slots before its one."),
],
"van-emde-boas": [
    ("introduction", formula("successor in O(log log U)", size=15),
     "Predecessor and successor among integers in O(log log U)."),
    ("the-min-trick", formula("min lives outside", "the recursion", size=15),
     "Storing the minimum apart keeps every operation to one recursive call."),
],
"fenwick-tree": [
    ("lowest-set-bit", formula("i & −i", "12 = 1100₂ → 4", size=16),
     "Cell i covers the last (i & −i) entries."),
],
"wavelet-tree": [
    ("ranges-map-to-ranges", formula("[l, r) ↦ [rank₀ l, rank₀ r)", size=14),
     "A range at one level maps to a range in a child by two rank queries."),
],
"myers-bit-parallel": [
    ("the-step", formula("Xv = Eq | Mv; …", "a dozen word operations", size=14),
     "Each text character updates a whole column with a dozen bit operations."),
],
"lyndon-factorization": [
    ("lyndon-words", formula("aab < aba, baa", size=16),
     "A Lyndon word is strictly smaller than all of its rotations."),
],
"dancing-links": [
    ("exact-cover", "move:img/matrix.svg", "Exact cover: choose rows that cover every column exactly once."),
    ("algorithm-x", tree("c(r1(r4,r5*),r2,r3?)", note="pick the column with fewest rows"),
     "Algorithm X: choose a column, try each row, recurse, backtrack."),
],
"minhash": [
    ("introduction", formula("J(A, B) = |A ∩ B| / |A ∪ B|", size=14),
     "Estimate set similarity from short signatures."),
    ("the-minimum", formula("P[min h(A) = min h(B)] = J", size=14),
     "The smallest hash in A ∪ B lies in A ∩ B with probability J."),
],
"weighted-reservoir": [
    ("random-keys", formula("key = u^(1/w)", "keep the k largest", size=15),
     "Give each item the key u^(1/w); the k largest keys are the sample."),
    ("skipping", formula("skip weight X", "until the next entry", size=15),
     "A-ExpJ jumps over items, drawing far fewer random numbers."),
],
"patience-sorting": [
    ("the-game", formula("put x on the leftmost pile", "whose top ≥ x", size=14),
     "Each card goes on the leftmost pile it fits, found by binary search."),
    ("why-piles-count-the-lis", formula("one card per pile", "in increasing order", size=15),
     "Back-pointers pick one card per pile, increasing: an LIS."),
],
"ternary-search": [
    ("golden-section", plot([lambda x: -(x - 0.62) ** 2], 0, 1, h=90, vlines=[0.382, 0.618]),
     "Golden-section points reuse one evaluation per step."),
],
"manacher": [
    ("why-its-linear", formula("the right edge only grows", size=15),
     "Every expansion moves the rightmost reach, so the total is linear."),
],
"quotient-filter": [
    ("introduction", formula("f = q · 2ʳ + r", "slot q, remainder r", size=15),
     "Store the remainder of a fingerprint in the slot named by its quotient."),
    ("lookup", flow(["home q", "cluster start", "run of q"], colors={2: "blue"}),
     "Lookup walks back to the cluster start, then forward to q's run."),
],
"t-digest": [
    ("the-scale-function", plot([lambda q: math.asin(2 * q - 1)], 0.001, 0.999, h=90),
     "The scale function keeps centroids small near the tails, where accuracy matters."),
    ("merging", flow(["sort", "merge", "respect k"]),
     "Merge sorted centroids greedily while each stays within its size limit."),
],
"space-saving": [
    ("the-rule", formula("new item: replace the min", "count = min + 1", size=14),
     "An unseen item replaces the smallest counter and inherits its count."),
    ("guarantees", formula("true ≤ count ≤ true + min", size=14),
     "Each count overestimates by at most the smallest counter."),
],
"kahan-summation": [
    ("introduction", formula("1e16 + 1 − 1e16 = 0", size=15, colors=["red"]),
     "Adding many floats loses the small ones; a second variable keeps them."),
    ("the-compensation", formula("c = (t − s) − y", "the part of y that was lost", size=14),
     "Recover the rounding error of each addition and feed it into the next."),
    ("neumaier", formula("|s| ≥ |x| ? … : …", size=15),
     "Neumaier's variant also handles terms larger than the running sum."),
],
"bresenham": [
    ("the-idea", formula("err += 2dy", "err > dx: y++, err −= 2dx", size=13),
     "Carry the distance to the true line as an integer error term."),
],
"fast-inverse-sqrt": [
    ("introduction", formula("0x5f3759df − (i ≫ 1)", size=16),
     "1/√x from one shift and one subtraction, then one Newton step."),
    ("the-magic-constant", formula("log(1/√x) = −½ log x", size=15),
     "Halving and negating the logarithm is a shift and a subtraction."),
],
"pi-spigot": [
    ("introduction", formula("3.14159265358979…", size=17),
     "π digit by digit, with integer arithmetic only."),
    ("a-strange-base", formula("π = 2 + 1/3(2 + 2/5(2 + …))", size=13),
     "π has all digits 2 in a mixed radix of 1/3, 2/5, 3/7, …"),
    ("held-digits", row("3 1 4 1 5 9 9 9", hi={5: "darkorange", 6: "darkorange", 7: "darkorange"}, label="9s are held until a carry is decided"),
     "Nines are held back until the next digit shows whether they carry."),
],
"rope": [
    ("the-tree", "move:img/tree.svg", "Each node stores the length of its left subtree, its weight."),
    ("split-and-concat", flow(["rope", "split i", "concat"], colors={1: "blue"}),
     "Split at a position by walking the weights; concatenation adds one node."),
    ("balance", formula("depth O(log n)", "rebalance like Fibonacci", size=14),
     "Rebalancing keeps the depth logarithmic."),
],
"skew-heap": [
    ("why-it-works", formula("amortised O(log n)", "heavy right children pay", size=14),
     "Potential = heavy right children: swapping turns them light."),
],
"splay-tree": [
    ("why-it-works", formula("amortised O(log n)", "potential Σ log size", size=14),
     "The potential Σ log(subtree size) makes splaying amortised O(log n)."),
],
"link-cut-tree": [
    ("preferred-paths", "move:img/paths.svg", "The tree splits into preferred paths, each kept in a splay tree."),
    ("access", formula("access(v): make the path", "root → v preferred", size=14),
     "Access rewires preferred paths so that v's path to the root is one splay tree."),
],
"bloomier-filter": [
    ("introduction", formula("f(x) = ⊕ of 3 cells", size=16),
     "A static map from keys to values in about 1.23 n cells, with no keys stored."),
    ("construction", graph("k1:0,0 k2:2,0 a:0,2 b:1,2 c:2,2 | k1-a* k1-b k2-b k2-c* a=red c=red"),
     "Peel keys with a private cell, then set cells in reverse order."),
],
"tarjan-scc": [
    ("index-and-low-link", formula("low[v] = min index", "reachable through the stack", size=14),
     "low[v]: the earliest vertex still on the stack that v's subtree reaches."),
    ("popping-components", "move:img/condensation.svg", "low = index marks a root: pop its component; the components form a DAG."),
],
"hopcroft-karp": [
    ("phases", formula("√V phases", "BFS levels, then DFS", size=15),
     "Each phase finds a maximal set of shortest augmenting paths."),
],
"blossom": [
    ("shrinking-blossoms", "move:img/contracted.svg", "Shrink the blossom to one vertex, search, then expand the path."),
],
}

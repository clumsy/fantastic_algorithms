"""Complexity sections, one per post: (time, memory), HTML with $...$ maths, for the code on the page."""
TEXT = {
"dynamic-programming": (
 "the number of states times the work per transition. Edit distance and LCS on strings of lengths $n$ and $m$ fill $nm$ cells at $O(1)$ each, $O(nm)$; counting coin change ways for an amount $A$ with $c$ coins is $O(cA)$.",
 "one entry per state: $O(nm)$ for the full tables, which the demo keeps so it can trace a solution back. When only the value is needed, two rows suffice, $O(\\min(n, m))$; coin change needs $O(A)$."),
"reservoir-sampling": (
 "$O(n)$ for Algorithm R, one random number per item. Skipping ahead draws only $O(k(1 + \\log(n/k)))$ random numbers, because replacements become rare as the stream grows.",
 "$O(k)$ for the reservoir, however long the stream."),
"alias-method": (
 "building the table is $O(n)$, since each step of Vose's method finishes one column. A sample is $O(1)$: one random column and one biased coin.",
 "$O(n)$: a probability and an alias for each of the $n$ columns."),
"majority-vote": (
 "$O(n)$ for the majority vote. Misra-Gries is also $O(n)$ with a hash map: each decrement round removes $k$ units of count that were each added by one earlier item, so its cost of $O(k)$ is paid for in advance. A second pass to confirm the candidates is another $O(n)$.",
 "$O(1)$, one candidate and one counter, for the majority vote; $O(k)$ counters for Misra-Gries."),
"morris-counter": (
 "$O(1)$ per increment: one random number and a comparison.",
 "$O(\\log \\log n)$ bits to count to $n$, since only the exponent is stored."),
"sparse-set": (
 "$O(1)$ for insert, delete, membership and clear; iteration takes time proportional to the number of members, not to $U$.",
 "two arrays of $U$ entries, $O(U)$, which need no initialisation."),
"rendezvous-hashing": (
 "a lookup computes one hash per server, $O(n)$ for $n$ servers. The $r$ replicas are found by sorting the scores, $O(n \\log n)$, or $O(n \\log r)$ with a small heap.",
 "nothing beyond the list of servers: there is no ring or table to keep up to date."),
"bitap": (
 "building the masks is $O(m)$ for a pattern of length $m$; the search is $O(n)$ word operations on a text of length $n$, for patterns that fit in a machine word. Allowing $k$ errors keeps $k + 1$ words and costs $O(kn)$.",
 "one mask per distinct pattern character, $O(m)$, and $O(k)$ state words."),
"sattolo": (
 "$O(n)$: one random number and one swap per position, for both shuffles.",
 "$O(1)$ beyond the array, which is shuffled in place."),
"floyd-sampling": (
 "$O(k)$ expected for $k$ samples, with a hash set answering each membership test in $O(1)$. The ordered variant inserts into a plain list, which makes the demo's version $O(k^2)$.",
 "$O(k)$ for the chosen numbers, whatever the size of $n$."),
"welford": (
 "$O(1)$ per value, and $O(1)$ to merge two summaries.",
 "$O(1)$: a count, a mean and a sum of squared deviations."),
"timing-wheels": (
 "$O(1)$ to start or cancel a timer and to advance the clock one tick, plus cascading: a timer moves down a wheel at most once per level, so $O(L)$ over its life with $L$ wheels.",
 "$O(L s + n)$ for $L$ wheels of $s$ slots holding $n$ timers."),
"count-min": (
 "$O(d)$ per update or query, one hash and one counter per row, with $d = \\lceil \\ln(1/\\delta) \\rceil$ rows.",
 "$w \\times d$ counters with $w = \\lceil e / \\varepsilon \\rceil$: $O(\\varepsilon^{-1} \\log(1/\\delta))$, independent of the number of distinct items."),
"z-algorithm": (
 "$O(n)$ for the Z array, since every comparison either fails or moves the right end of the Z-box forward. Searching for a pattern of length $m$ in a text of length $n$ is $O(n + m)$.",
 "$O(n + m)$ for the Z array of the pattern, a separator and the text."),
"cuckoo-hashing": (
 "a lookup or delete reads at most two slots, $O(1)$ in the worst case. An insert is $O(1)$ expected; the demo stops after $32$ evictions and rebuilds with new hash functions, which costs $O(n)$ but is rare while the tables are under half full.",
 "two tables of $m$ slots, which must stay under half full in total: $O(n)$."),
"karger-min-cut": (
 "one contraction run is $O(m \\, \\alpha(n))$ with union-find over the edges in random order. The $O(n^2 \\log n)$ runs needed for a high chance of success make $O(n^2 m \\log n)$.",
 "$O(n + m)$: the edge list and the union-find arrays, reused for every run."),
"cycle-detection": (
 "$O(\\mu + \\lambda)$ evaluations of $f$ for both methods, where $\\mu$ is the tail length and $\\lambda$ the cycle length. Brent's method usually needs fewer of them.",
 "$O(1)$: two or three values of the sequence, never the sequence itself."),
"treap": (
 "insert, delete, search, split and merge take $O(\\log n)$ expected time, because random priorities make the expected depth logarithmic whatever the keys.",
 "$O(n)$: one node per key, holding the key, its priority and two children."),
"xor-filter": (
 "a query is $O(1)$: three reads and two XORs. Building is $O(n)$ expected; when peeling fails the build retries with a new seed, which happens a constant number of times on average.",
 "about $1.23 n$ fingerprints, $1.23k$ bits per key for $k$-bit fingerprints, plus $O(n)$ temporary space while building."),
"hungarian": (
 "$O(n^2 m)$ for $n$ rows and $m \\ge n$ columns: each of the $n$ rows needs at most $O(n)$ potential updates of $O(m)$ each. That is $O(n^3)$ for a square matrix.",
 "$O(n + m)$ for the potentials and the matching, besides the cost matrix itself."),
"suffix-array": (
 "building by prefix doubling is $O(n \\log^2 n)$ with the comparison sort used here, $O(n \\log n)$ with radix sort. Kasai's LCP pass is $O(n)$, and a search for a pattern $p$ is $O(|p| \\log n)$.",
 "$O(n)$ integers for the suffix array, the ranks, a scratch array and the LCP array."),
"perfect-hashing": (
 "building is $O(n)$ expected, since each level holds $39\\%$ of the keys of the one before. A lookup checks $O(1)$ levels on average, each in $O(1)$.",
 "about $3.3$ bits per key with $\\gamma = 2$ for the bit arrays. To keep the code short, the demo also stores a $32$-bit prefix count for every bit. A real implementation samples the rank every few hundred bits instead, which adds only a few percent."),
"van-emde-boas": (
 "$O(\\log \\log U)$ for insert, delete, membership, successor and predecessor, since each operation recurses into a single half-size universe.",
 "$O(U)$ when allocated in full; $O(n \\log \\log U)$ for $n$ keys when clusters are created lazily in a hash map, as in the demo."),
"fenwick-tree": (
 "$O(\\log n)$ for a point update, a prefix sum and a search for a prefix; $O(n)$ to build from an array.",
 "$n + 1$ numbers, $O(n)$, the same as the array itself."),
"wavelet-tree": (
 "$O(\\log \\sigma)$ per query, one step per level; $O(n \\log \\sigma)$ to build.",
 "the demo stores a prefix count per position at each level, $O(n \\log \\sigma)$ words. With succinct bit vectors it takes $n \\log_2 \\sigma + o(n \\log \\sigma)$ bits, about the size of the sequence."),
"myers-bit-parallel": (
 "$O(n)$ word operations for a text of length $n$ and a pattern that fits in a word, against $O(nm)$ for the plain table; $O(\\lceil m / w \\rceil n)$ for longer patterns and word size $w$.",
 "one bit mask per distinct pattern character, $O(m)$, and a few state words."),
"lyndon-factorization": (
 "$O(n)$: Duval's algorithm makes fewer than $4n$ character comparisons. The smallest rotation, found by factorizing $s + s$, is also $O(n)$.",
 "$O(1)$ beyond the string and the output, three indices."),
"dancing-links": (
 "exponential in the worst case, since exact cover is NP-complete. Removing or restoring a node is $O(1)$, and covering a column takes time proportional to the nodes in its rows.",
 "$O(N)$ for the $N$ ones of the matrix plus one header per column: a Sudoku has $729$ rows of $4$ ones, $2{,}916$ nodes."),
"minhash": (
 "a signature of $k$ values for a set of $s$ shingles takes $O(ks)$ hashes. Comparing two signatures is $O(k)$, and LSH finds candidate pairs with one bucket lookup per band instead of comparing all pairs.",
 "$k$ numbers per set, independent of the size of the set."),
"weighted-reservoir": (
 "A-Res is $O(\\log k)$ per item for the heap, $O(n \\log k)$ in total. Exponential jumps cut the random numbers and heap updates to about $O(k \\log(n/k))$.",
 "$O(k)$: the heap of the $k$ largest keys."),
"patience-sorting": (
 "$O(n \\log p)$ for the longest increasing subsequence, with a binary search over the $p$ piles for each card. Merging the piles with a heap finishes the sort in another $O(n \\log p)$.",
 "$O(n)$ for the piles and the back-pointers."),
"ternary-search": (
 "$O(\\log(L/\\varepsilon))$ evaluations to shrink an interval of length $L$ below $\\varepsilon$. Ternary search spends two evaluations per step, about $3.4 \\log_2(L/\\varepsilon)$, and golden-section search one, about $1.44 \\log_2(L/\\varepsilon)$. On an array of $n$ values, $O(\\log n)$.",
 "$O(1)$."),
"manacher": (
 "$O(n)$: the right edge of the rightmost palindrome only moves forward, so the total work of the expansions is linear.",
 "$O(n)$ for the two radius arrays."),
"quotient-filter": (
 "a lookup, insert or delete scans one cluster, $O(1)$ expected while the load factor stays bounded below $1$; clusters grow quickly as the table fills.",
 "$2^q$ slots of $r + 3$ bits each, for $q$ quotient bits and $r$ remainder bits. The demo keeps the remainders and the three flags in separate typed arrays for readability, which uses more bytes per slot."),
"t-digest": (
 "adding a point is amortised $O(\\log \\delta)$: points are buffered, then sorted and merged into the centroids in one pass. A quantile query scans the centroids, $O(\\delta)$.",
 "$O(\\delta)$ centroids and a buffer of $5\\delta$ points, for compression parameter $\\delta$, however long the stream."),
"space-saving": (
 "$O(1)$ for an item already counted. A new item replaces the smallest counter, which the demo finds by a linear scan, $O(k)$; a heap makes it $O(\\log k)$, and the stream-summary list of the original paper $O(1)$.",
 "$O(k)$: $k$ counters and their errors."),
"kahan-summation": (
 "$O(n)$, four floating-point operations per number instead of one.",
 "$O(1)$: the sum and one compensation term."),
"bresenham": (
 "$O(\\max(|\\Delta x|, |\\Delta y|))$, one pixel per step with integer additions and a comparison; the midpoint circle of radius $r$ is $O(r)$.",
 "$O(1)$ besides the pixels produced."),
"fast-inverse-sqrt": (
 "$O(1)$: a shift, a subtraction and one Newton step of three multiplications.",
 "$O(1)$; the magic constant is the only table."),
"pi-spigot": (
 "$O(n^2)$ for $n$ digits: each digit passes once over an array of about $10n/3$ entries.",
 "$O(n)$ small integers, fixed before the first digit is produced."),
"rope": (
 "$O(\\text{depth})$ for indexing, split and concatenation, which is $O(\\log n)$ while the tree is balanced; joining two ropes alone is $O(1)$. A rebuild is $O(n)$.",
 "$O(n)$ characters plus $O(n / B)$ nodes for leaves of $B$ characters. The demo uses $B = 8$ so the structure is visible; real ropes use leaves of hundreds of characters, so the tree adds little."),
"skew-heap": (
 "meld, insert and delete-min are $O(\\log n)$ amortised; a single meld can take $O(n)$.",
 "$O(n)$ nodes with a key and two children, and no balance information."),
"splay-tree": (
 "$O(\\log n)$ amortised per access, so $m$ operations on $n$ keys take $O((m + n) \\log n)$; a single access can take $O(n)$.",
 "$O(n)$ nodes with a key, two children and a parent, and no balance information."),
"link-cut-tree": (
 "$O(\\log n)$ amortised for link, cut, evert, connectivity and path sums.",
 "$O(n)$: per vertex, a parent, two children, a reversal flag, a value and a path sum."),
"bloomier-filter": (
 "a lookup is $O(1)$: three reads and two XORs. Building is $O(n)$ expected by peeling, with a retry on a new seed when it fails.",
 "about $1.23 n$ cells of value bits plus check bits: $39.4$ bits per key for the demo's $32$-bit cells."),
"tarjan-scc": (
 "$O(V + E)$: one depth-first search, with each vertex pushed and popped once.",
 "$O(V)$ for the indices, low-links and the two stacks, besides the graph."),
"hopcroft-karp": (
 "$O(E\\sqrt{V})$: each phase is one BFS and one DFS, $O(E)$, and there are $O(\\sqrt{V})$ phases.",
 "$O(V)$ for the matching and the layer distances, besides the graph."),
"blossom": (
 "$O(V^3)$: up to $V$ searches for an augmenting path, each $O(V^2)$ with blossom bases kept in arrays.",
 "$O(V)$ for the matching, parents, bases and marks, besides the graph."),
"gomory-hu": (
 "$n - 1$ maximum-flow computations; with Dinic's $O(V^2 E)$ each, $O(V^3 E)$ in the worst case and much less in practice.",
 "$O(V + E)$ for the residual graph of one flow at a time, and $O(V)$ for the tree."),
"kmp": (
 "$O(m)$ for the prefix function of a pattern of length $m$, and $O(n)$ for the search, with at most $2n$ comparisons. The automaton is built in $O(m \\sigma)$ for an alphabet of size $\\sigma$.",
 "$O(m)$ for the prefix function; $O(m \\sigma)$ for the automaton."),
"booth-rotation": (
 "$O(n)$: a KMP-style failure function over $s + s$, whose start only moves forward.",
 "$O(n)$ for the failure function over the doubled string."),
"eertree": (
 "$O(n)$ to build, with hash maps for edges: the suffix-link walks are paid for by a depth that grows by at most one per character.",
 "at most $n + 2$ nodes and $n$ edges, $O(n)$."),
"freivalds": (
 "$O(k n^2)$ for $k$ rounds of three matrix-vector products, against $O(n^3)$ to recompute the product; a wrong product passes with probability at most $2^{-k}$.",
 "$O(n)$ for the random vector and the products, besides the matrices."),
"pollard-rho": (
 "about $\\sqrt{p}$ steps to find a factor $p$, so $O(n^{1/4})$ multiplications modulo $n$ for the smallest prime factor, heuristically. Each step is a BigInt multiplication and a gcd on numbers the size of $n$.",
 "$O(1)$ numbers, since Floyd's cycle detection keeps only the tortoise and the hare."),
"power-of-two-choices": (
 "$O(d)$ per ball for $d$ choices, $O(dn)$ for $n$ balls.",
 "$O(n)$ for the bin loads."),
"count-sketch": (
 "$O(d)$ per update, one hash and sign per row; a query also takes the median of $d$ values.",
 "$w \\times d$ counters, with $w = O(1/\\varepsilon^2)$ for error $\\varepsilon$ times the stream's $L_2$ norm and $d = O(\\log(1/\\delta))$, independent of the number of distinct items."),
"priority-sampling": (
 "$O(n \\log k)$ for a stream with a heap of $k + 1$ items; the offline version sorts, $O(n \\log n)$. Estimating a subset's weight is $O(k)$.",
 "$O(k)$ for the stream version."),
"floyd-rivest": (
 "$O(n)$ expected, with about $n + \\min(k, n - k)$ comparisons; the worst case is $O(n^2)$, as for quickselect, but vanishingly unlikely.",
 "in place; the recursion runs on ever smaller samples, of size about $n^{2/3}$, so it is only $O(\\log \\log n)$ calls deep."),
"ziggurat": (
 "$O(1)$ expected per sample: about $97\\%$ of draws need only two random integers, a table lookup, a multiplication and a comparison. The rest evaluate the curve or sample the tail.",
 "$O(\\text{layers})$ for the tables, $128$ layers here, computed once."),
"welzl": (
 "$O(n)$ expected after the shuffle, whatever the input; a bad order would make the three nested loops $O(n^3)$.",
 "$O(n)$ for the shuffled copy of the points; the loops themselves use $O(1)$."),
"aho-corasick": (
 "$O(L)$ to build the trie and its links for patterns of total length $L$; the search is $O(n + z)$ for a text of length $n$ with $z$ matches, however many patterns there are.",
 "$O(L)$: at most $L + 1$ trie nodes, each with its edges, a failure link and an output link."),
"rabin-karp": (
 "$O(n + m)$ expected for a pattern of length $m$ in a text of length $n$; $O(nm)$ in the worst case, when every window's hash collides and needs a check. The longest repeated substring by binary search on the length is $O(n \\log n)$ expected.",
 "$O(1)$ for one search; $O(n)$ for the hash set of the repeated-substring search."),
"predictive-text": (
 "inserting a word of length $\\ell$ is $O(\\ell)$, offering it as the best word at each node on its path. A suggestion for a prefix of length $p$ is $O(p)$.",
 "$O(C)$ trie nodes for a vocabulary of $C$ characters in total, each with its edges and a pointer to its best word."),
"biconnected-components": (
 "$O(V + E)$: one depth-first search.",
 "$O(V + E)$ for discovery times, low-links and the stack of edges that becomes the components."),
"eulerian-tour": (
 "$O(V + E)$: each edge is used once, and each vertex keeps a pointer to its next unused edge.",
 "$O(V + E)$ for the used flags, the stack and the tour."),
"min-mean-cycle": (
 "$O(VE)$: $V$ rounds of relaxing every edge, then $O(V^2)$ for the minimum over vertices.",
 "$O(V^2)$ for the table of lightest walks of exactly $k$ edges, kept with parents to recover the cycle."),
"dinic": (
 "$O(V^2 E)$ in general: at most $V$ phases, each a BFS and a blocking flow in $O(VE)$. On unit-capacity bipartite graphs it is $O(E\\sqrt{V})$.",
 "$O(V + E)$ for the residual graph, the levels and the edge pointers."),
"gale-shapley": (
 "$O(n^2)$: each proposer proposes to each acceptor at most once, and a rank table makes each comparison $O(1)$.",
 "$O(n^2)$ for the preference lists and the rank table."),
"dilworth": (
 "$O(n^2)$ comparisons to build the comparability graph, then Kuhn's matching, $O(nE) = O(n^3)$ in the worst case; Hopcroft-Karp would make the matching $O(n^{2.5})$.",
 "$O(n^2)$ for the comparability edges."),
"two-sat": (
 "$O(n + m)$ for $n$ variables and $m$ clauses: the implication graph has $2n$ vertices and $2m$ edges, and Tarjan's algorithm is linear.",
 "$O(n + m)$ for the implication graph and the components."),
"horn-sat": (
 "linear in the size of the formula: each rule's counter is decremented at most once per body literal.",
 "$O(n + N)$ for the counters and the list of rules each variable appears in, with $N$ literals in total."),
"partition-refinement": (
 "$O(|S|)$ per refinement, independent of the sizes of the classes. Minimising a DFA with $n$ states over $k$ letters is $O(nk \\log n)$, because each state is in the smaller half of a split at most $\\log_2 n$ times.",
 "$O(n)$ for the partition; the DFA minimisation adds $O(nk)$ for the predecessor lists."),
"held-karp": (
 "$O(2^n n^2)$: $2^n n$ states, each with $n$ choices for the previous city.",
 "$O(2^n n)$: a distance and a back-pointer for every set and end city, about $190$ MB at $n = 20$."),
"shortest-cycle": (
 "$O(VE)$: one BFS of $O(V + E)$ from every vertex.",
 "$O(V + E)$: the graph and one BFS's distances and parents at a time."),
"zero-one-bfs": (
 "$O(V + E)$: each vertex is settled once and each edge relaxed once.",
 "$O(V + E)$: the distances, and the deque, which can hold stale copies of vertices up to one per edge."),
"closest-pair": (
 "$O(n \\log n)$: one sort by $x$, then $T(n) = 2T(n/2) + O(n)$, with the $y$ order produced by merging.",
 "$O(n)$ for the sorted copy, the merge buffer and the strip; the recursion is $O(\\log n)$ deep."),
"convex-hull": (
 "$O(n \\log n)$ for the sort; building the two chains is $O(n)$, since each point is pushed and popped at most once per chain. The diameter by rotating calipers is $O(h)$ for $h$ hull vertices.",
 "$O(n)$ for the sorted points and the stack."),
"polygon-area": (
 "$O(n)$ for the area and for the point-in-polygon test of an $n$-vertex polygon. Pick's boundary count adds a gcd per edge, $O(\\log C)$ for coordinates up to $C$.",
 "$O(1)$ beyond the vertices."),
"rectangle-union": (
 "$O(n \\log n)$ for $n$ rectangles: sorting the $2n$ edges, then a segment tree update of $O(\\log n)$ per edge.",
 "$O(n)$ for the events, the distinct $y$ coordinates and the segment tree."),
"largest-rectangle": (
 "$O(n)$ for a histogram of $n$ bars, since each bar is pushed and popped once. A binary grid is $O(\\text{rows} \\times \\text{cols})$, one histogram per row.",
 "$O(n)$ for the stack; $O(\\text{cols})$ for the grid, reusing one row of heights."),
"karatsuba": (
 "$T(n) = 3T(n/2) + O(n)$, which is $O(n^{\\log_2 3}) = O(n^{1.585})$ digit operations. Below $32$ digits the code switches to the school method, which is faster at that size.",
 "$O(n)$ in use at any moment, since each level of the recursion holds pieces half the size of the one above. The demo's arrays allocate $O(n^{1.585})$ in total over the run."),
"fft": (
 "$O(n \\log n)$ to multiply two polynomials whose product has fewer than $n$ coefficients, with $n$ a power of two: three transforms and one pointwise product.",
 "$O(n)$: four arrays of $n$ floating-point numbers."),
"linear-sieve": (
 "$O(n)$: each composite is crossed out exactly once, by its smallest prime factor. Factorizing a number with the smallest-factor table is then $O(\\log n)$.",
 "$O(n)$ for the smallest-factor table, plus the $\\pi(n) \\approx n / \\ln n$ primes."),
"gauss-jordan": (
 "$O(n^3)$ for $n$ equations in $n$ unknowns: $n$ pivots, each eliminating its column from $n$ rows of $n + 1$ entries. Inverting through $[A \\mid I]$ is also $O(n^3)$.",
 "$O(n^2)$ for the augmented matrix."),
"permutation-rank": (
 "$O(n \\log n)$ Fenwick tree operations for the counts. The rank is a number up to $n!$, about $n \\log_2 n$ bits, so for large $n$ the BigInt multiply-adds cost more than the counting.",
 "$O(n)$ words for the Fenwick tree, plus the table of factorials, $O(n^2 \\log n)$ bits in all."),
"next-permutation": (
 "$O(n)$ in the worst case per call, $O(1)$ amortised when stepping through all permutations of distinct items.",
 "$O(1)$: the sequence is rearranged in place."),
"meet-in-the-middle": (
 "$O(2^{n/2} n)$: listing $2^{n/2}$ subset sums per half, sorting one list, and a binary search for each sum of the other.",
 "$O(2^{n/2})$ for the two lists of sums, about a million numbers each for $n = 40$."),
"three-partition": (
 "$O(n S^2)$ with $S$ the target sum of each group: for each number, every reachable pair of the first two group sums is extended three ways.",
 "$O(S^2)$ to decide; the demo keeps one choice table per number to recover the groups, $O(n S^2)$ bytes."),
"lowest-common-ancestor": (
 "$O(n \\log n)$ to build the lifting table and $O(\\log n)$ per query. The Euler tour with a sparse table also takes $O(n \\log n)$ to build, and then $O(1)$ per query: two lookups.",
 "$O(n \\log n)$ for either table: $\\log_2 n$ ancestors per vertex, or $\\log_2 n$ rows of block minima over the $2n - 1$ tour entries."),
"huffman-coding": (
 "$O(n \\log n)$ for $n$ distinct symbols: $n - 1$ merges, each two pops and a push on a heap. With the weights already sorted, two queues replace the heap and it is $O(n)$. Encoding is one table lookup per symbol.",
 "$O(n)$: the tree has $2n - 1$ nodes, and the code table one entry per symbol."),
"segment-tree": (
 "$O(\\log n)$ per range update or range query, since at most two nodes per level straddle an end of the range; $O(n)$ to build.",
 "$O(n)$: the demo uses arrays of $4n$ entries for the sums, minima and pending notes."),
"counting-inversions": (
 "$O(n \\log n)$: merge sort, with one addition whenever an element of the back half goes first. Checking every pair would take $O(n^2)$. Kendall's tau distance between two rankings adds a lookup table, $O(n)$.",
 "$O(n)$ for the copy being sorted and the merge buffer; the recursion is $O(\\log n)$ deep."),
"pareto-front": (
 "$O(n \\log n)$ in two and three dimensions: one sort, then a sweep with a constant-time check in 2D and a binary search on the staircase in 3D. Comparing every pair is $O(n^2)$.",
 "$O(n)$ for the sorted order; the 3D staircase holds only the front of the points seen so far, which is small for random points."),
"morris-traversal": (
 "$O(n)$: every node is visited once, and the searches for in-order predecessors walk each edge at most twice in total.",
 "$O(1)$ extra: one pointer and the predecessor being searched for, instead of a stack of up to $n$ nodes on a degenerate tree. The tree is modified while it is walked, and restored."),
"a-star": (
 "$O(E \\log V)$ in the worst case, like Dijkstra's algorithm with a heap, since a consistent estimate expands every cell at most once. In practice far fewer cells are expanded the better the estimate: on the post's grid $105$ cells instead of $254$.",
 "$O(V)$ for the distances, parents and the priority queue; on huge or implicit graphs this is what limits A*, and variants such as IDA* trade it for time."),
"optimal-bst": (
 "$O(n^2)$ with Knuth's bounds on the root, against $O(n^3)$ for trying every root of every range: the windows along one diagonal of the table add up to $O(n)$.",
 "$O(n^2)$ for the table of costs and the table of best roots, from which the tree is read back."),
"interval-tree": (
 "$O(\\log n + k)$ per query for $k$ answers: one node per level, and each scan stops one interval after its last answer. Building takes $O(n \\log^2 n)$ as written, sorting at every node, and $O(n \\log n)$ with the endpoints sorted once in advance.",
 "$O(n)$: each interval is stored at exactly one node, in two sorted lists."),
"countdown": (
 "$O(3^n)$ splits of the subsets of $n$ numbers, each combining every value of one part with every value of the other; for six numbers the demo's code combined $36{,}624$ pairs of values. The number of values grows quickly with $n$, so it suits small $n$.",
 "One map of values, each with an expression, per subset: $31{,}290$ entries over the $63$ subsets of the post's game."),
"sliding-window": (
 "$O(n)$: each of the two pointers moves forward at most $n$ times, and each move updates one count in a hash map in $O(1)$ expected time. Counting the windows with exactly $k$ values takes two such scans.",
 "$O(\\min(n, \\sigma))$ for the counts of the values inside the window, with $\\sigma$ the number of different values."),
"bloom-filter": (
 "$O(k)$ per insertion or query: $k$ hash positions, each one bit to set or test. A query for an absent element can stop at the first $0$.",
 "$m$ bits, about $1.44 \\log_2(1/\\varepsilon)$ per element for false-positive rate $\\varepsilon$ with the best $k$: $9.6$ bits per element for $1\\%$, however large the elements are."),
"hyperloglog": (
 "$O(1)$ per item: one hash, a leading-zero count and a register update. An estimate reads all $m$ registers, $O(m)$, and so does merging two sketches.",
 "$m$ registers of $6$ bits, independent of the number of items: $12$ KB for $m = 16384$ and a standard error of $1.04 / \\sqrt{m} \\approx 0.8\\%$."),
"skip-list": (
 "$O(\\log n)$ expected for search, insertion and deletion: about $\\log_2 n$ levels, and about two steps per level on average.",
 "$O(n)$ expected: with promotion probability $1/2$ a node has two pointers on average."),
"union-find": (
 "$O(\\alpha(n))$ amortised per operation with union by rank and path compression, where the inverse Ackermann function $\\alpha$ is at most $4$ for any practical $n$. With either heuristic alone it is $O(\\log n)$; with neither, a find can take $O(n)$.",
 "$O(n)$: a parent and a rank per element."),
"suffix-automaton": (
 "$O(n)$ to build for a fixed alphabet, with hash maps for the transitions; then $O(|p|)$ to find a pattern and its number of occurrences, and $O(|t|)$ for the longest substring shared with a text $t$.",
 "At most $2n - 1$ states and $3n - 4$ transitions; on a million random DNA letters, $1.62n$ states."),
"approximation-algorithms": (
 "Greedy set cover as written takes $O(k \\cdot N)$ for $k$ chosen sets and $N$ elements over all sets, and $O(N)$ with buckets by current gain; the matching vertex cover is $O(V + E)$, one pass over the edges.",
 "$O(n)$ for the covered flags and the chosen sets or vertices, besides the input."),
"extended-euclid": (
 "$O(\\log \\min(a, b))$ division steps, at most about $\\log_\\varphi \\min(a, b)$ by Lam\u00e9's theorem, each on numbers of the inputs' size.",
 "$O(1)$ numbers: the last two remainders and coefficients, each no larger than the inputs."),
"miller-rabin": (
 "$O(k \\log n)$ multiplications modulo $n$ for $k$ bases, one modular exponentiation each; that is $O(k \\log^3 n)$ bit operations with schoolbook multiplication.",
 "$O(1)$ numbers of the size of $n$."),
"burrows-wheeler": (
 "$O(n \\log^2 n)$ for the transform as written, by prefix doubling with a comparison sort; $O(n)$ with a linear-time suffix array. The inverse is $O(n)$ with one pass to count characters and one to follow the LF map.",
 "$O(n)$ for the order of the rotations and, when inverting, the LF map."),
"stoer-wagner": (
 "$O(V^3)$ as written: $V - 1$ phases, each $O(V^2)$ with an array of connection weights; $O(VE + V^2 \\log V)$ with a Fibonacci heap.",
 "$O(V^2)$ for the weight matrix that is merged in place, and $O(V)$ per phase."),
"min-cost-flow": (
 "One Dijkstra run per augmenting path: $O(V^2)$ with an array, $O(E \\log V)$ with a heap, and at most $F$ paths for a flow of $F$ integer units.",
 "$O(V + E)$ for the residual network with its reverse edges, the potentials and the distances."),
"segment-intersection": (
 "$O(n \\log n)$ with a balanced search tree for the status: $2n$ events, each an insertion or deletion and at most two tests. The demo's array version has $O(n)$ insertions, $O(n^2)$ in the worst case.",
 "$O(n)$ for the sorted events and the status."),
"delaunay": (
 "$O(n^2)$ as written, since each insertion tests every triangle; $O(n \\log n)$ expected with a random insertion order and point location by walking through the triangulation.",
 "$O(n)$: $2n - 2 - h$ triangles for $n$ points, $h$ of them on the hull."),
"gaussian-quadrature": (
 "$O(n)$ evaluations of $f$ per integral; $O(n^2)$ once per $n$ to find the points and weights by Newton's method with the three-term recurrence.",
 "$O(n)$ for the points and weights."),
"simplex": (
 "$O(mn)$ per pivot on the dense tableau. The number of pivots is exponential in the worst case (the Klee-Minty cube takes $2^d - 1$ under the largest coefficient rule) but usually a small multiple of $m$ in practice, and polynomial in expectation for slightly perturbed inputs.",
 "$O(mn)$ for the tableau of $m$ rows and $n + m + 1$ columns."),
"convex-hull-trick": (
 "$O(n \\log n)$ for the DP: each line is pushed and popped once, and each query is a binary search; $O(n)$ when queries arrive in order. A Li Chao tree takes $O(\\log U)$ per insertion and query for $U$ possible query values.",
 "$O(n)$ for the stack of lines; at most $n$ nodes for a Li Chao tree, since each insertion adds at most one."),
"hirschberg": (
 "$O(mn)$: about $2mn$ cell updates, since each level of the recursion covers half the cells of the level above.",
 "$O(n + \\log m)$ besides the output: two rows for the current pass and the recursion stack, instead of the $(m + 1)(n + 1)$ table."),
"divide-and-conquer-dp": (
 "$O(kn \\log n)$: each of the $k$ layers scans $O(n)$ candidates per recursion level over $\\log n$ levels, with an $O(1)$ cost function.",
 "$O(n)$ for two layers of the DP, or $O(kn)$ to recover the groups, plus $O(\\log n)$ for the recursion."),
"monotonic-queue": (
 "$O(n)$ for $n$ values: each index is pushed once and popped at most once, so $O(1)$ amortised per step, though one step can pop up to $k$ values.",
 "$O(k)$ for the queue, which never holds more than the window."),
"histogram-method": (
 "$O(RC)$ for an $R \\times C$ grid: an $O(C)$ histogram update and an $O(C)$ stack pass per row.",
 "$O(C)$ for the histogram, the stack and the counts of one row."),
"binary-exponentiation": (
 "$\\lfloor \\log_2 n \\rfloor$ squarings and $\\nu(n) - 1$ multiplications for $\\nu(n)$ one bits: $O(\\log n)$ products, each $O(k^3)$ for $k \\times k$ matrices.",
 "$O(1)$ values besides the inputs: the base and the result."),
"poisson-disk": (
 "$O(kn)$ for $n$ points with $k$ tries per point: each point is added once and retired after at most $k$ failed tries, and each try checks a $5 \\times 5$ block of grid cells.",
 "$O(n)$ for the points, the active list and a grid of $O(A / r^2) = O(n)$ cells."),
"metropolis-hastings": (
 "$O(n)$ evaluations of the density for $n$ states; how many states are needed depends on how fast the chain mixes, measured by the effective sample size.",
 "$O(1)$ besides the states kept: the current state and its density."),
"wilson": (
 "Expected $O(\\text{mean hitting time})$ walk steps: the expected time for a random walk from a random vertex to reach the root, $O(V \\log V)$ on a square grid (a 60 by 40 grid took 27,559 steps); each step is $O(1)$.",
 "$O(V)$: one stored exit and one in-tree flag per vertex."),
"low-discrepancy": (
 "$O(\\log_b i)$ per coordinate of the $i$-th Halton point, $O(1)$ per R2 point; an estimate over $n$ points costs $n$ evaluations of the function.",
 "$O(1)$: each point comes from its index alone."),
"chinese-remainder": (
 "$O(k^2)$ small-number operations for Garner's algorithm with $k$ moduli, plus the final big-number sum; Gauss's formula needs $k$ multiplications of numbers as large as $M$.",
 "$O(k)$ digits, plus the $O(k^2)$ inverses $m_j^{-1} \\bmod m_i$ if they are precomputed."),
"li-chao-tree": (
 "$O(\\log U)$ per line insertion and per query for $U$ possible values of $x$; $O(\\log^2 U)$ per segment, which is split over $O(\\log U)$ nodes.",
 "$O(n)$ nodes for $n$ lines (nodes are made only when a line reaches them); $O(n \\log U)$ for segments."),
"modular-inverse": (
 "$O(\\log m)$ for one inverse by extended Euclid or Fermat; $3(n - 1)$ multiplications and one inversion for $n$ inverses by Montgomery's trick; $O(n)$ for the table of inverses of $1..n$ modulo a prime, and for inverse factorials.",
 "$O(n)$ for the prefix products (or the table) beside the $n$ results."),
"sprague-grundy": (
 "$O(k)$ to decide a Nim position with $k$ heaps and find a winning move; Grundy values cost one mex over the moves of every reachable position, $O(n \\cdot |S|)$ for a subtraction game up to $n$.",
 "$O(1)$ for Nim; one stored value per position for Grundy values."),
"heavy-light": (
 "$O(n)$ to build; $O(\\log^2 n)$ per path query or update: $O(\\log n)$ chains, each one segment tree operation.",
 "$O(n)$ for the parent, depth, heavy child, head and position arrays and the segment tree."),
"centroid-decomposition": (
 "$O(n \\log n)$ to build the centroid tree and the distances to centroid ancestors; $O(\\log n)$ per mark and per nearest-marked query; $O(n \\log^2 n)$ to count the pairs within distance $k$.",
 "$O(n \\log n)$ for each vertex's distances to its $O(\\log n)$ centroid ancestors."),
"stern-brocot": (
 "$O(\\log q)$ arithmetic steps for the continued fraction and convergents of $p/q$, as in Euclid's algorithm; $O(1)$ per term of a Farey sequence.",
 "$O(\\log q)$ for the partial quotients; $O(1)$ besides the output for Farey sequences."),
"burnside": (
 "$O(|G| \\cdot n)$ to find the cycles of every symmetry, plus $|G|$ big-number powers; $O(n \\log n)$-digit arithmetic for the closed necklace formula over the divisors of $n$.",
 "$O(n)$ per symmetry, $O(|G| \\cdot n)$ to keep the group."),
"mo-algorithm": (
 "$O(\\sqrt n)$ per query and $O(1)$ per update with blocks; $O((n + q)\\sqrt n)$ window moves for $q$ offline queries with Mo's order, plus $O(q \\log q)$ to sort them.",
 "$O(\\sqrt n)$ block summaries beside the array; $O(n + q)$ for Mo's counts and answers."),
"push-relabel": (
 "$O(V^3)$ with FIFO order: $O(V^2)$ relabels, $O(VE)$ saturating pushes and $O(V^3)$ others; the gap heuristic does not change the bound but helps a lot in practice.",
 "$O(V + E)$ for the residual graph, heights, excess and the queue."),
"broken-profile": (
 "$O(w h \\, 2^w)$ for a $w \\times h$ board: $2^w$ profiles per cell and at most two transitions each; put the shorter side first.",
 "$O(2^w)$ counts for the current cell, or $O(w h \\, 2^w)$ to sample tilings from the counts."),
"half-plane-intersection": (
 "$O(n \\log n)$ to sort the lines by angle, then $O(n)$ for the deque sweep: every line is pushed and popped at most once.",
 "$O(n)$ for the sorted lines and the deque."),
"gray-code": (
 "$O(1)$ per code with $i \\oplus (i \\gg 1)$, and $O(n)$ to decode an $n$-bit code (or $O(\\log n)$ with shifts by powers of two); $O(1)$ per subset when enumerating all $2^n$ subsets.",
 "$O(1)$ besides the output."),
"josephus": (
 "$O(n)$ by the recurrence; $O(1)$ for $k = 2$; $O(k \\log n)$ removing a whole lap at a time; $O(n \\log n)$ for the full elimination order with a Fenwick tree.",
 "$O(1)$ for the recurrence and the closed form; $O(k \\log n)$ stack for the lap version; $O(n)$ for the elimination order."),
"prufer-code": (
 "$O(n \\log n)$ to encode or decode with a heap of the current leaves; $O(n)$ with a pointer sweep over the labels.",
 "$O(n)$ for degrees, adjacency and the heap."),
"johnson-scheduling": (
 "$O(n \\log n)$ to sort the two groups of jobs; $O(n)$ to compute the finishing time of an order.",
 "$O(n)$ for the order."),
"fifteen-puzzle": (
 "$O(n^2)$ to count the inversions of $n$ tiles directly, $O(n \\log n)$ with a merge sort count.",
 "$O(n)$ for the tiles."),
"minkowski-sum": (
 "$O(n + m)$ to merge the edges of two convex polygons, after finding their lowest corners; $O(n + m)$ more to test a point against the result.",
 "$O(n + m)$ for the sum's corners."),
"point-in-convex-polygon": (
 "$O(\\log n)$ per query for a convex polygon with $n$ corners in counter-clockwise order, with no preprocessing.",
 "$O(1)$ besides the polygon."),
"knuth-optimization": (
 "$O(n^2)$: along each of the $n$ diagonals of the table the windows' sizes add up to $O(n)$; the plain DP tries $n^3/6$ splits.",
 "$O(n^2)$ for the DP table and the table of best splits."),
"lattice-points": (
 "$O(\\log m)$ rounds for a floor sum, each a few big-number operations; $O(k \\log C)$ for Pick's theorem on a polygon with $k$ corners and coordinates up to $C$.",
 "$O(1)$ numbers for the floor sum; $O(1)$ besides the polygon for Pick."),
"ukkonen": (
 "$O(n)$ to build for a fixed alphabet ($O(n \\log \\sigma)$ with sorted children); $O(m)$ to test a pattern of length $m$, plus the number of occurrences to count them.",
 "$O(n)$: at most $2n$ nodes, each edge label stored as two positions in the text."),
"main-lorentz": (
 "$O(n \\log n)$ plus the size of the output: $O(n)$ per level for the Z-functions, $\\log_2 n$ levels; squares come in contiguous groups, $O(n \\log n)$ of them.",
 "$O(n)$ for the Z-arrays of one level, plus the recursion."),
"stable-roommates": (
 "$O(n^2)$ with a careful implementation, linear in the size of the preference lists; the code here is $O(n^3)$ for clarity.",
 "$O(n^2)$ for the preference lists."),
"auction-algorithm": (
 "$O(n^2 C)$ per round in the worst case for benefits up to $C$ (each bid costs $O(n)$); with $\\varepsilon$-scaling, $O(n^3 \\log(nC))$ for dense problems.",
 "$O(n^2)$ for the benefits, $O(n)$ for prices and owners."),
"tutte-matrix": (
 "$O(n^3)$ for one Gaussian elimination modulo $p$ (matrix multiplication time with fast algorithms); finding the matching by self-reduction as here costs $O(m)$ eliminations.",
 "$O(n^2)$ for the matrix."),
"online-matching": (
 "$O(n)$ for the random order, then $O(\\deg u)$ per arrival $u$: $O(n + m)$ in all.",
 "$O(n)$ for the order and the matched slots."),
"weighted-matching": (
 "$O(V^3)$ with slack arrays: at most $V/2$ phases of $O(V^2)$ each; $O(VE + V^2 \\log V)$ with Gabow's data structures.",
 "$O(V^2)$ for the weight matrix and the blossoms' best edges."),
"micali-vazirani": (
 "$O(E\\sqrt{V})$: $O(\\sqrt{V})$ phases, each a breadth-first search and depth first searches costing $O(E)$ in the paper's analysis.",
 "$O(V + E)$ for the levels, predecessor lists, petals and bridges."),
"b-matching": (
 "$O((\\sum_v b(v) + E)^3)$ with the $O(n^3)$ weighted blossom algorithm on the gadget graph of $\\sum_v b(v) + 2E$ vertices; algorithms that do not depend on the size of $b$ exist.",
 "$O((\\sum_v b(v) + E)^2)$ for the weighted blossom code's matrices on the gadget graph."),
"chinese-postman": (
 "$O(V^3)$: Floyd-Warshall for the distances, the weighted blossom algorithm on the odd vertices, and $O(E)$ for the Euler tour.",
 "$O(V^2)$ for the distance and next-step tables."),
"berlekamp-massey": (
 "$O(N^2)$ for $N$ terms; then $O(L^2 \\log n)$ for the $n$-th term by powers of $x$ modulo the characteristic polynomial.",
 "$O(N)$ for the two recurrences."),
"subset-convolution": (
 "$O(n 2^n)$ for the zeta and Möbius transforms; $O(n^2 2^n)$ for one subset convolution; $O(n^3 2^n)$ for the partition counts, one convolution per number of parts.",
 "$O(n 2^n)$ for the transforms of the pieces split by size."),
"matrix-tree": (
 "$O(n^3)$ arithmetic operations for one determinant; the exact BigInt version also pays for the growing integers, and the edge shares cost one determinant per edge.",
 "$O(n^2)$ for the Laplacian."),
"de-bruijn": (
 "$O(k^n)$ for the sequence, by FKM with constant work per symbol on average or by an Euler tour.",
 "$O(n)$ beyond the output for FKM; $O(k^{n-1})$ for the Euler-tour construction."),
"lucas-theorem": (
 "$O(p)$ to build the factorial table, then $O(\\log_p n)$ per query; $O(p^e)$ and $O(\\log_p n)$ for a prime power $p^e$; one of these per prime power of $m$.",
 "$O(p^e)$ for the table of each prime power."),
"partition-numbers": (
 "$O(N\\sqrt{N})$ additions for $p(0), \\dots, p(N)$; the exact values have $O(\\sqrt{N})$ digits, which BigInt pays for.",
 "$O(N)$ for the table."),
"knuth-yao": (
 "Fewer than $H + 2$ random bits per sample on average for Knuth-Yao ($H$ the entropy), with $O(m)$ work per bit for $m$ outcomes; fewer than $\\log_2 n + 2$ bits for the Fast Dice Roller; $1/(q(1-q))$ flips per fair bit for von Neumann.",
 "$O(m)$ for the long-division remainders; $O(1)$ for the dice roller and von Neumann."),
"particle-filter": (
 "$O(N)$ per time step for $N$ particles, plus the cost of simulating the motion and evaluating the likelihood; errors shrink like $1/\\sqrt{N}$.",
 "$O(N)$ for the particles and their weights."),
"coupling-from-the-past": (
 "Within a small constant factor of the coalescence time of the coupled chains, by doubling $T$; for monotone chains two chains are run, at $O(1)$ per site update for the Ising model.",
 "$O(\\text{state})$ for the two chains; the random numbers come from a hash of the time index and are not stored."),
"moser-tardos": (
 "At most $m/d$ resamplings on average under $e\\,p\\,(d + 1) \\le 1$ for $m$ events each sharing variables with at most $d$ others; each resampling costs $O(k\\,d)$ to recheck the affected clauses.",
 "$O(n + m k)$ for the assignment, the clauses and the lists of clauses per variable."),
"monte-carlo-tree-search": (
 "$O(\\text{iterations} \\times \\text{game length})$: each iteration walks down the tree and plays one random game to the end.",
 "$O(\\text{iterations})$ tree nodes."),
"retrograde-analysis": (
 "$O(V + E)$ for $V$ positions and $E$ moves, after generating them; under a second for king and rook against king on the 8 × 8 board.",
 "$O(V + E)$ for the move lists and their reversal, plus one value and depth per position."),
"regret-matching": (
 "$O(|\\text{tree}|)$ per CFR iteration, with exploitability falling like $O(1/\\sqrt{T})$ after $T$ iterations; $O(mn)$ per round of regret matching on an $m \\times n$ matrix game.",
 "$O(\\text{information sets} \\times \\text{actions})$ for the regrets and strategy sums."),
"multiplicative-weights": (
 "$O(n)$ per round for $n$ options; for an $m \\times n$ zero-sum game, $O(mn)$ per round and $O(\\ln m / \\epsilon^2)$ rounds for accuracy $\\epsilon$ (payoffs in $[0, 1]$).",
 "$O(n)$ weights; $O(m + n)$ for the averages in a game."),
"top-trading-cycles": (
 "$O(n^2)$ for $n$ agents with complete rankings: at most $n$ rounds, and a pointer into each ranking that only moves forward.",
 "$O(n)$ beyond the rankings."),
"shapley-value": (
 "$O(n 2^n)$ evaluations of $v$ exactly; $O(n^2 W)$ per player for weighted voting with total weight $W$; $O(nM)$ evaluations for $M$ sampled orders, with error falling like $1/\\sqrt{M}$.",
 "$O(2^n)$ for the exact sum over all groups; $O(nW)$ for the table of votes; $O(n)$ for sampling."),
"hilbert-curve": (
 "$O(k)$ per conversion between $(x, y)$ and the position $d$ on a $2^k \\times 2^k$ grid.",
 "$O(1)$."),
"fractal-noise": (
 "$O(1)$ per noise evaluation (four corners in 2D, $2^d$ in $d$ dimensions); $O(k)$ for $k$ octaves of fBm.",
 "$O(1)$: a 512-entry permutation table."),
"diamond-square": (
 "$O(N^2)$ for an $N \\times N$ map, $N = 2^n + 1$: each cell is set once from four neighbours.",
 "$O(N^2)$ for the heightmap."),
"box-counting": (
 "$O(n)$ per box size for $n$ points, with a hash set of occupied boxes; $O(n \\log(1/\\varepsilon_{min}))$ over dyadic sizes.",
 "$O(\\min(n, \\varepsilon^{-2}))$ for the occupied boxes at one size."),
"chaos-game": (
 "$O(n)$ for $n$ plotted points, $O(k)$ per point to choose among $k$ maps (or $O(\\log k)$ with binary search); the deterministic iteration needs $k^d$ points for depth $d$.",
 "$O(1)$ beyond the image for the chaos game."),
"l-systems": (
 "$O(L)$ for a final string of length $L$, which grows geometrically with the number of generations; drawing is $O(L)$ too.",
 "$O(L)$ for the string, plus the turtle's stack, as deep as the brackets."),
"mandelbrot": (
 "$O(\\text{iterations})$ per computed pixel; the cardioid test and Mariani-Silver subdivision skip most interior pixels and large uniform areas.",
 "$O(W H)$ for the image."),
"diffusion-limited-aggregation": (
 "Dominated by the walks: about $O(N^{1 + 2/D})$ steps without shortcuts for $N$ particles; launching close, killing strays and jumping across empty space make it a fraction of a second for thousands of particles.",
 "$O(S^2)$ for an $S \\times S$ lattice."),
"sha-256": (
 "$O(n)$ for an $n$-byte message: 64 rounds of a few dozen word operations per 64-byte block.",
 "$O(1)$ beyond the message: the eight-word state and a 64-word schedule."),
"merkle-tree": (
 "$O(n)$ hashes to build the tree of $n$ leaves; $O(\\log n)$ hashes per inclusion or consistency proof and per verification.",
 "$O(n)$ to keep the tree; proofs are $O(\\log n)$ hashes."),
"lamport-signatures": (
 "512 hashes to make a Lamport key, 256 to verify a signature; $O(2^h)$ keys and hashes to make a Merkle key for $2^h$ signatures, and $O(h)$ extra hashes per signature and verification.",
 "16 KiB per Lamport public key and 8 KiB per signature; a 32-byte Merkle public key, plus $O(2^h)$ for the signer's tree (or a seed to regenerate it)."),
"diffie-hellman": (
 "$O(k^3)$ bit operations per modular exponentiation with $k$-bit numbers (schoolbook multiplication); baby-step giant-step takes $O(\\sqrt{q})$ steps and memory.",
 "$O(k)$ bits per key; $O(\\sqrt{q})$ for the baby-step table."),
"rsa": (
 "$O(k^3)$ bit operations for a $k$-bit exponentiation with schoolbook multiplication; decryption with the CRT does two half-size ones, about 4 times less work; key generation is dominated by the primality tests.",
 "$O(k)$ bits per key."),
"shamir-secret-sharing": (
 "$O(nk)$ field operations to make $n$ shares with threshold $k$; $O(k^2)$ to recombine; times the secret's length in bytes for GF(256).",
 "$O(n)$ shares, each the size of the secret."),
"x25519": (
 "255 ladder steps per scalar multiplication, each a few dozen multiplications of 255-bit numbers modulo p, plus one inversion.",
 "$O(1)$: a handful of field elements."),
"chacha20": (
 "$O(n)$ for $n$ bytes: 20 rounds of 4 quarter rounds of 12 word operations per 64-byte block, and blocks are independent, so they can run in parallel.",
 "$O(1)$: the 16-word state."),
"binary-search": (
 "$\\lceil \\log_2(n + 1) \\rceil$ evaluations of the predicate on a range of $n$ positions; one bit of precision per step for bisection.",
 "$O(1)$."),
"bfs-dfs": (
 "$O(V + E)$ for either search: each vertex is entered once and each edge looked at once from each end it can be followed from.",
 "$O(V)$ for the queue or the stack and the per-vertex marks, besides the graph."),
"binary-heap": (
 "$O(\\log n)$ to push or pop, $O(1)$ to peek, $O(n)$ to build from $n$ items (under $2n$ comparisons), $O(n \\log n)$ for heapsort.",
 "$n$ array slots, no pointers; $O(1)$ extra for heapsort, $O(n)$ more for the positions of an indexed heap."),
"dijkstra": (
 "$O((V + E) \\log V)$ with a binary heap; $O(V^2)$ with an array scan, better when $E$ is near $V^2$; $O(E + V \\log V)$ with a Fibonacci heap.",
 "$O(V)$ for distances and parents, plus up to $E + 1$ heap entries with lazy deletion."),
"avl-tree": (
 "$O(\\log n)$ in the worst case for search, insert and delete, with height below $1.4405 \\log_2(n + 2)$; at most one single or double rotation per insertion, $O(\\log n)$ rotations per deletion.",
 "$O(n)$: one node per key, each with a height (and here a subtree size)."),
"amortised-analysis": (
 "$O(1)$ amortised per push or pop on the doubling array (at most $3$ steps), and per increment of a binary counter (at most $2$ flips); single operations can cost $O(n)$.",
 "At most $4$ slots per item for the array that shrinks at a quarter full."),
"master-theorem": (
 "Reading off the answer is $O(1)$; the recurrence it solves describes an algorithm's running time.",
 "The recursion depth is $\\log_b n$ levels."),
"prefix-sums": (
 "$O(n)$ to build, $O(1)$ per range sum; $O(1)$ per range addition and $O(n)$ to apply them all; $O(hw)$ and $O(1)$ per rectangle in two dimensions.",
 "$O(n)$, or $O(hw)$ for a grid."),
"greedy-exchange": (
 "$O(n \\log n)$ for both scheduling rules: one sort.",
 "$O(n)$."),
"pigeonhole": (
 "$O(n)$ to find the run divisible by $n$; about $\\sqrt{\\pi N / 2}$ hash evaluations to find a collision among $N$ outputs.",
 "$O(n)$ for the remainders seen; $O(\\sqrt N)$ for the collision table, or $O(1)$ with cycle detection."),
"lp-duality": (
 "Solving the dual costs the same as the primal; the simplex method's final table contains both. Checking a certificate is $O(mn)$.",
 "$O(mn)$ for the table."),
"monte-carlo": (
 "$O(n)$ samples for error $\\sigma / \\sqrt n$; a hundred times more samples for each extra decimal digit.",
 "$O(1)$ with a running mean and variance."),
"tail-bounds": (
 "$\\ln(1/\\varepsilon)/p$ repetitions for one-sided failure $\\varepsilon$; $O(\\log(1/\\varepsilon))$ for a majority vote or the median trick.",
 "$O(1)$ beyond the runs, or $O(r)$ to take a median of $r$ estimates."),
"entropy": (
 "$O(k)$ to compute the entropy of $k$ symbol frequencies; the bounds themselves are about other algorithms.",
 "$O(k)$."),
"fermat-euler": (
 "$O(\\log e)$ multiplications for $a^e \\bmod n$; finding the order of $a$ needs the factors of $\\varphi(n)$.",
 "$O(1)$ numbers."),
"arithmetic-coding": (
 "$O(1)$ arithmetic per symbol with a static model, $O(\\log n)$ for an adaptive model over $n$ symbols in a Fenwick tree; output within 2 bits of the information content.",
 "$O(n)$ for the model's counts, and a few integers for the coder."),
"lz77-deflate": (
 "$O(n \\cdot c)$ to compress with hash chains searched up to $c$ candidates deep; $O(n)$ to decompress.",
 "$O(n)$ here, or a 32 KiB window plus the hash table in a streaming compressor."),
"hamming-codes": (
 "$O(n)$ to encode or decode a block of $n = 2^r - 1$ bits: one XOR of positions.",
 "$O(1)$ beyond the block; $r$ check bits for $2^r - 1 - r$ data bits."),
"reed-solomon": (
 "$O(n \\cdot (n - k))$ per block of $n$ bytes with $n - k$ check bytes, for the syndromes, Berlekamp-Massey and the Chien search.",
 "$O(n)$, and two 256-entry tables for the field."),
"coloured-noise": (
 "$O(n)$ for white, brown, violet and Voss-McCartney pink; $O(n \\log n)$ for spectral synthesis and for measuring a spectrum.",
 "$O(1)$ for the streaming generators (16 rows for pink), $O(n)$ for spectral synthesis."),
"bellman-ford": (
 "$O(VE)$; often far less with early stopping or the queue version, with the same worst case.",
 "$O(V)$ for distances and parents."),
"floyd-warshall": (
 "$O(V^3)$; $O(V^3 / w)$ for the transitive closure with $w$-bit words.",
 "$O(V^2)$ for the distance and next tables."),
"minimum-spanning-tree": (
 "$O(E \\log V)$ for each of Kruskal, Prim with a binary heap, and Borůvka; $O(V^2)$ for Prim on a dense graph with an array.",
 "$O(V + E)$."),
"newtons-method": (
 "$O(\\log \\log (1/\\varepsilon))$ steps near a simple root for precision $\\varepsilon$, each one evaluation of $f$ and $f'$; at most about $\\log_2((b - a)/\\varepsilon)$ steps for the bracketed version.",
 "$O(1)$; $O(n^2)$ for the Jacobian with $n$ unknowns."),
"inclusion-exclusion": (
 "$O(2^k)$ terms for $k$ properties, each as costly as one count $N(S)$; $O(2^n n)$ to test a $k$-colouring of $n$ vertices.",
 "$O(k)$ for the sum; $O(2^n)$ for the colouring test."),
"simulated-annealing": (
 "$O(1)$ per 2-opt move for the tour, chosen in advance as the number of moves.",
 "$O(n)$ for the tour."),
"catalan-numbers": (
 "$O(n)$ big-number steps for $C_n$, for ranking and unranking with a ballot table, and for a uniform random sample.",
 "$O(n)$."),
"random-number-generators": (
 "$O(1)$ per output; $O(\\log n)$ to jump an LCG $n$ steps ahead; $O(128^3 / w)$ bit operations to recover xoshiro128**'s state from four outputs.",
 "$O(1)$: one to four words of state."),
"montgomery-multiplication": (
 "$O(s^2)$ word operations per product for an $s$-word modulus ($2s^2 + s$ multiplications), with no division; $O(\\log k)$ steps once to find $n'$ for a $k$-bit modulus.",
 "$O(s)$ words: the running sum is never more than two words longer than $n$."),
"durand-kerner": (
 "$O(n^2)$ per iteration for degree $n$; usually a few dozen iterations, converging quadratically (Aberth: cubically) near simple roots.",
 "$O(n)$ for the guesses."),
"johnson-lindenstrauss": (
 "$O(nkd)$ to project $n$ points from $d$ to $k$ dimensions with a dense matrix; a third of that with sparse signs; $O(nd \\log d)$ with the fast JL transform.",
 "$O(kd)$ for the matrix, or a seed to regenerate it; $O(nk)$ for the projected points."),
"dot-and-cross": (
 "$O(1)$ per test: orientation, line intersection, segment intersection and point-to-segment distance each take a few multiplications; sorting $n$ directions by angle is $O(n \\log n)$ comparisons.",
 "$O(1)$ per test."),
"circles": (
 "$O(1)$ for each circle-line, circle-circle, tangent and lens computation; $O(n)$ for the area a circle shares with a polygon of $n$ edges.",
 "$O(1)$ besides the polygon."),
"manhattan-distance": (
 "$O(n)$ for the farthest pair; $O(n \\log n)$ for the spanning tree with a balanced tree as the sweep map (the demo's sorted array makes each sweep $O(n^2)$ in the worst case), plus Kruskal on at most $4n$ edges.",
 "$O(n)$ for the candidate edges and the union-find."),
"planar-faces": (
 "$O(E \\log E)$ to find the faces, dominated by sorting each vertex's neighbours by angle; $O(n^2)$ to build the slabs and $O(\\log n)$ per point location (a persistent search tree builds them in $O(n \\log n)$).",
 "$O(E)$ for the faces; $O(n^2)$ for the slabs in the worst case, $O(n)$ with a persistent search tree."),
"polygon-operations": (
 "$O(n)$ to cut a polygon of $n$ corners by a line or find its centroid; $O(N^2 \\log N)$ for the area of a union of polygons with $N$ edges in all.",
 "$O(n)$ for the cut polygon; $O(N)$ for one edge's crossings in the union."),
"walsh-hadamard": (
 "$O(N \\log N)$ additions for $N = 2^n$ entries, with no multiplications; $O(N \\log N)$ for an XOR or AND convolution and $O(N \\log N + N \\log k)$ for a $k$-th XOR power.",
 "$O(N)$: the transform runs in place."),
"paillier": (
 "One modular exponentiation modulo $n^2$ to encrypt or decrypt, $O(k^3)$ for a $k$-bit key with schoolbook multiplication; one multiplication modulo $n^2$ to add two locked numbers.",
 "$O(k)$ bits per key and per locked number, which is twice as long as the key."),
"learning-with-errors": (
 "$O(mn)$ to encrypt with $m$ public samples of dimension $n$, $O(n)$ to decrypt, and $O(n)$ to add two ciphertexts.",
 "$O(mn)$ numbers for the public key and $O(n)$ for a ciphertext, against one number for the message."),
"bk-tree": (
 "One distance per node visited: insertion follows one path, $O(\\text{depth})$ distances; a range query visits a share of the nodes that depends on the radius, from a handful for exact matches to most of the tree for a radius near the typical distance.",
 "$O(n)$ nodes, one per stored item."),
"maximum-subarray": (
 "$O(n)$ for Kadane's scan and the circular and minimum-length variants; $O(n \\log n)$ for the divide and conquer; $O(n^2 m)$ for the best rectangle of an $n \\times m$ matrix.",
 "$O(1)$ beyond the array for the scan; $O(m)$ for the column sums of the 2D version."),
"pairwise-sums": (
 "$O(n^3)$ for pairwise sums: at most $n - 2$ guesses, each removing $n(n-1)/2$ sums from a hash map. Turnpike: usually $O(n^2 \\log n)$, exponential in the worst case.",
 "$O(n^2)$ for the multiset of sums or distances."),
"line-graphs": (
 "$O(n^4)$ for van Rooij and Wilf's test as written, on $n$ vertices; the clique cover by backtracking is exponential in the worst case. Roussopoulos's and Lehot's algorithms recognise a line graph and rebuild its root in linear time.",
 "$O(n^2)$ for the adjacency matrix."),
"zero-knowledge": (
 "Two modular exponentiations for the prover and two for the verifier per round, $O(k^3)$ each for a $k$-bit modulus; the same for a signature and its check.",
 "$O(k)$ bits: a commitment, a challenge and an answer."),
"garbled-circuits": (
 "$4G$ hashes to lock the boxes of $G$ gates, and $G$ to open one box for each gate; one oblivious transfer, which takes a few modular exponentiations, for each of Bob's input bits.",
 "$4G$ boxes of $128$ bits, sent from Alice to Bob."),
"private-set-intersection": (
 "Two exponentiations per item on each side, $O(n + m)$ exponentiations for sets of $n$ and $m$ items, and a hash table to compare.",
 "One group element per item in each direction: $O(n + m)$."),
"gsw-homomorphic": (
 "$O(N^2 n)$ per multiplication for ciphertexts of $N \\times (n + 1)$ entries, $N = (n + 1) \\log q$; $O(N m n)$ to encrypt one bit.",
 "$O(N n)$ numbers per encrypted bit: $750 \\times 25$ with the demo's toy parameters, megabytes with secure ones."),
"number-theoretic-transform": (
 "$O(n \\log n)$ for a transform and for a product of two polynomials of $n$ terms; $O(n \\log n)$ for an inverse series or a division, a constant number of products; three times that for exact products with three primes.",
 "$O(n)$: the transform runs in place."),
"discrete-cosine-transform": (
 "$O(N \\log N)$ with one complex FFT of length $N$, against $O(N^2)$ from the definition; $O(n^2 \\log n)$ for an $n \\times n$ image by rows and columns, linear in the pixels for JPEG's fixed $8 \\times 8$ blocks.",
 "$O(N)$ for the FFT's arrays."),
"haar-wavelet": (
 "$O(N)$: rounds of $N$, $N/2$, $N/4$, ... pairs, fewer than $2N$ additions and subtractions; $O(n^2)$ for an $n \\times n$ image.",
 "$O(N)$ for the coefficients and one scratch array."),
"vector-clocks": (
 "$O(1)$ per event for a Lamport clock; $O(n)$ per receive and per comparison for vector clocks on $n$ processes.",
 "One counter per process for Lamport clocks; $n$ counters per process and per message for vector clocks."),
"crdts": (
 "$O(r)$ to merge two counters over $r$ replicas; $O(n)$ per text operation for a document of $n$ characters with tombstones, as written (indexed versions are $O(\\log n)$).",
 "$O(r)$ per counter; for texts, one entry per character ever inserted, deleted ones included, until tombstones are compacted."),
"raft": (
 "One round trip from the leader to a majority to commit an entry; an election takes one timeout plus a round trip, and the random timeouts make repeated split votes unlikely.",
 "The log on every server, plus $O(n)$ next and match indices on the leader for $n$ servers."),
"k-means": (
 "$O(nkd)$ per Lloyd iteration for $n$ points in $d$ dimensions; $O(nkd)$ for the $k$-means++ seeding, which updates each point's distance once per new centre.",
 "$O(n + kd)$: an assignment per point and the centres."),
"pagerank": (
 "$O(n + m)$ per power-iteration step on $n$ pages and $m$ links, and $O(\\log \\varepsilon / \\log d)$ steps for error $\\varepsilon$: about $170$ for $10^{-12}$ at $d = 0.85$, independent of $n$.",
 "$O(n + m)$ for the links and two rank vectors."),
"kd-tree": (
 "$O(n \\log^2 n)$ to build by sorting at every level; a nearest-neighbour query visits $O(\\log n)$ nodes in expectation for random points in a fixed low dimension, approaching $O(n)$ as the dimension grows.",
 "$O(n)$: one node per point."),
"runge-kutta": (
 "$s$ evaluations of $f$ per step for an $s$-stage method (4 for RK4, 7 for Dormand-Prince, with the last reused); for error $\\varepsilon$ a method of order $p$ needs about $\\varepsilon^{-1/p}$ steps.",
 "$O(s d)$ for the slopes of a $d$-dimensional system."),
"nelder-mead": (
 "One or two function evaluations per step, plus $n$ for a shrink, and $O(n)$ arithmetic per step in $n$ dimensions; the number of steps has no general bound and grows quickly with $n$.",
 "$O(n^2)$ for the $n + 1$ points of the simplex."),
"dithering": (
 "$O(1)$ per pixel for ordered dithering, independently of the others; $O(k)$ per pixel for error diffusion with a kernel of $k$ weights, in a fixed order.",
 "$O(1)$ beyond the image for ordered dithering; one or two rows of accumulated error for error diffusion."),
"seam-carving": (
 "$O(WH)$ for the energy and for the cheapest seam of a $W \\times H$ image; $O(kWH)$ to remove $k$ seams, recomputing after each.",
 "$O(WH)$ for the table of cumulative costs and the back pointers."),
"flood-fill": (
 "$O(A)$ for a region of $A$ pixels with a stack, a queue or scanlines; $O(WH \\, \\alpha(WH))$ to label every region of a $W \\times H$ image in two passes.",
 "$O(A)$ for the stack in the worst case, much less for the scanline fill's runs; $O(WH)$ labels for labelling."),
"asymmetric-numeral-systems": (
 "$O(1)$ per symbol to encode and decode: a division or multiplication, a table lookup and amortised $O(1)$ byte moves; $O(M)$ to build the slot table.",
 "$O(M)$ for the slot table, with $M = 4096$ here, and one 32-bit state."),
"convex-hull-3d": (
 "$O(n^2)$ as written, testing every face for every point; $O(n \\log n)$ expected with a conflict graph and the points in random order.",
 "$O(n)$: at most $2n - 4$ triangular faces."),
"line-convex-polygon": (
 "$O(\\log n)$ per query for a convex polygon of $n$ corners, with no preprocessing: two searches for the extreme vertices and two for the crossed edges.",
 "$O(1)$ besides the polygon."),
"union-of-intervals": (
 "$O(n \\log n)$ to sort the $2n$ endpoints, then $O(n)$ for the sweep; the same for the greedy stabbing points, sorted by right end.",
 "$O(n)$ for the sorted endpoints."),
"square-roots-mod-p": (
 "$O(\\log p)$ multiplications for Euler's criterion and for a root when $p \\equiv 3 \\pmod 4$; $O(\\log p + s^2)$ for Tonelli-Shanks with $p - 1 = q \\cdot 2^s$; $O(\\log p)$ multiplications of pairs for Cipolla; $O(\\log a + \\log p)$ divisions for the Jacobi symbol. Finding a non-square by trying $2, 3, 4, \\dots$ takes a few tries in practice.",
 "$O(1)$ numbers of the size of $p$."),
"rotating-calipers": (
 "$O(h)$ for the width and the least-area and least-perimeter rectangles of a convex polygon of $h$ corners, since each of the three pointers goes round once; $O(n \\log n)$ first to take the hull of $n$ points.",
 "$O(1)$ besides the polygon."),
"trapezoidal-map": (
 "Expected $O(n \\log n)$ to build the map of $n$ segments in random order, and expected $O(\\log n)$ per query, at most $12 H_n$ steps for any fixed point; a bad order can make queries $\\Theta(n)$.",
 "Expected $O(n)$ for the search structure; the map itself always has $3n + 1$ trapezoids."),
'conformal-prediction': (
 'One model fit plus $O(n \\log n)$ to sort the $n$ calibration scores; each new prediction costs one model evaluation.',
 '$O(n)$ for the calibration scores, besides the model.'),
'expression-parsing': (
 '$O(n)$ for $n$ tokens with either method: each token is pushed and popped at most once, or consumed by one call.',
 "$O(n)$ for the stack, the output and the tree; the recursion depth of Pratt's parser is the nesting depth."),
'bron-kerbosch': (
 '$O(3^{n/3})$ in the worst case with the pivot, which is optimal because a graph can have $3^{n/3}$ maximal cliques; $O(d\\, n\\, 3^{d/3})$ with a degeneracy order for degeneracy $d$.',
 '$O(n^2)$ for the sets along one branch of the recursion, besides the cliques reported.'),
'directed-mst': (
 '$O(VE)$ as described: each contraction costs $O(E)$ and removes a vertex; $O(E \\log V)$ with mergeable heaps (Tarjan) and $O(E + V \\log V)$ with Fibonacci heaps (Gabow, Galil, Spencer and Tarjan).',
 '$O(V + E)$ per level of contraction.'),
'bootstrap': (
 '$O(B \\cdot T(n))$ for $B$ resamples and a statistic that takes $T(n)$ on $n$ values; $O(B \\log B)$ more for the quantiles.',
 '$O(n + B)$: one resample at a time and the $B$ statistics.'),
'counting-intervals': (
 '$O(n)$ for the binomial probabilities behind an order-statistic interval; $O(1)$ for Wald, Wilson and the rule of three; $O(n \\log(1/\\varepsilon))$ for Clopper-Pearson by bisection on the binomial distribution.',
 '$O(n)$ for the binomial probabilities, $O(1)$ otherwise.'),
'edge-colouring': (
 '$O(nm)$ for $n$ vertices and $m$ edges: each edge builds one fan and inverts one path, $O(n)$ each.',
 '$O(n + m)$ for the colours and, per vertex, which colour leads to which neighbour.'),
'xor-basis': (
 '$O(w)$ per insertion, membership test and largest XOR for $w$-bit numbers; $O(w^2)$ to reduce the basis for $k$-th smallest queries; $O(n^2 m / 64)$ word operations for $m$ equations in $n$ unknowns with bitsets.',
 '$O(w)$ numbers for the basis.'),
'flows-with-lower-bounds': (
 "One maximum-flow computation on the network plus two vertices and $O(V)$ edges, so $O(V^2 E)$ with Dinic's algorithm; a second one for the largest or smallest feasible flow.",
 '$O(V + E)$ for the extended network.'),
'offline-dynamic-connectivity': (
 '$O(q \\log q \\log n)$ for $q$ operations on $n$ vertices: each edge is stored at $O(\\log q)$ nodes, and each union or find costs $O(\\log n)$ with union by size and no path compression.',
 '$O(q \\log q)$ for the edges at the tree nodes, $O(n + q)$ for the union-find and its undo stack.'),
'pell-equation': (
 '$O(L)$ steps of (2) for a period of length $L$, which is $O(\\sqrt n \\log n)$, plus big-number arithmetic for the convergents, whose digits grow linearly with $L$.',
 '$O(L)$ for the period and the digits of the solution.'),
'virtual-tree': (
 '$O(n \\log n)$ once to prepare the tree; then $O(k \\log k)$ per set of $k$ vertices: sorting, $k - 1$ lowest-common-ancestor queries of $O(\\log n)$, and a linear stack pass.',
 '$O(n \\log n)$ for binary lifting; $O(k)$ per virtual tree.'),
'confidence-sequences': (
 '$O(G)$ per new value for a grid of $G$ candidate means; $O(t)$ in total per candidate over $t$ values.',
 "$O(G)$ for the wealth of each candidate's two bettors."),
}

# one-line headline bounds for the cheat sheet: (time, memory), for the post's main operations
SHORT = {
"dynamic-programming": ("states times transitions; $O(nm)$ for edit distance", "one entry per state; $O(nm)$ for edit distance"),
"reservoir-sampling": ("$O(n)$; fewer random numbers with skips", "$O(k)$"),
"alias-method": ("$O(n)$ build, $O(1)$ per sample", "$O(n)$"),
"majority-vote": ("$O(n)$", "$O(1)$; $O(k)$ for Misra-Gries"),
"morris-counter": ("$O(1)$ per increment", "$O(\\log \\log n)$ bits"),
"sparse-set": ("$O(1)$ per operation, including clear", "$O(U)$, uninitialised"),
"rendezvous-hashing": ("$O(n)$ per lookup for $n$ servers", "$O(1)$ beyond the server list"),
"bitap": ("$O(n)$ word operations; $O(kn)$ with $k$ errors", "$O(m)$ masks"),
"sattolo": ("$O(n)$", "$O(1)$, in place"),
"floyd-sampling": ("$O(k)$ expected", "$O(k)$"),
"welford": ("$O(1)$ per value and per merge", "$O(1)$"),
"timing-wheels": ("$O(1)$ start, cancel and tick; $O(L)$ cascades per timer", "$O(Ls + n)$"),
"count-min": ("$O(\\log(1/\\delta))$ per update or query", "$O(\\varepsilon^{-1} \\log(1/\\delta))$"),
"z-algorithm": ("$O(n)$; $O(n + m)$ to search", "$O(n + m)$"),
"cuckoo-hashing": ("$O(1)$ worst-case lookup, $O(1)$ expected insert", "$O(n)$"),
"karger-min-cut": ("$O(m \\, \\alpha(n))$ per run, $O(n^2 m \\log n)$ in all", "$O(n + m)$"),
"cycle-detection": ("$O(\\mu + \\lambda)$ evaluations", "$O(1)$"),
"treap": ("$O(\\log n)$ expected per operation", "$O(n)$"),
"xor-filter": ("$O(1)$ query, $O(n)$ expected build", "$1.23k$ bits per key"),
"hungarian": ("$O(n^3)$", "$O(n)$ beyond the costs"),
"suffix-array": ("$O(n \\log^2 n)$ build, $O(n)$ LCP, $O(|p| \\log n)$ search", "$O(n)$"),
"perfect-hashing": ("$O(n)$ expected build, $O(1)$ lookup", "about $3.3$ bits per key"),
"van-emde-boas": ("$O(\\log \\log U)$ per operation", "$O(U)$; $O(n \\log \\log U)$ lazily"),
"fenwick-tree": ("$O(\\log n)$ update and prefix sum, $O(n)$ build", "$O(n)$"),
"wavelet-tree": ("$O(\\log \\sigma)$ per query, $O(n \\log \\sigma)$ build", "about $n \\log_2 \\sigma$ bits, succinctly"),
"myers-bit-parallel": ("$O(\\lceil m / w \\rceil n)$", "$O(m)$"),
"lyndon-factorization": ("$O(n)$", "$O(1)$ extra"),
"dancing-links": ("exponential worst case; $O(1)$ per link change", "$O(N)$ for $N$ ones"),
"minhash": ("$O(ks)$ per signature, $O(k)$ per comparison", "$k$ numbers per set"),
"weighted-reservoir": ("$O(n \\log k)$", "$O(k)$"),
"patience-sorting": ("$O(n \\log n)$", "$O(n)$"),
"ternary-search": ("$O(\\log(L/\\varepsilon))$ evaluations", "$O(1)$"),
"manacher": ("$O(n)$", "$O(n)$"),
"quotient-filter": ("$O(1)$ expected per operation", "$2^q (r + 3)$ bits"),
"t-digest": ("$O(\\log \\delta)$ amortised per point", "$O(\\delta)$"),
"space-saving": ("$O(\\log k)$ per item with a heap", "$O(k)$"),
"kahan-summation": ("$O(n)$", "$O(1)$"),
"bresenham": ("$O(\\max(|\\Delta x|, |\\Delta y|))$", "$O(1)$"),
"fast-inverse-sqrt": ("$O(1)$", "$O(1)$"),
"pi-spigot": ("$O(n^2)$ for $n$ digits", "$O(n)$"),
"rope": ("$O(\\log n)$ index, split and concat when balanced", "$O(n)$"),
"skew-heap": ("$O(\\log n)$ amortised per operation", "$O(n)$"),
"splay-tree": ("$O(\\log n)$ amortised per access", "$O(n)$"),
"link-cut-tree": ("$O(\\log n)$ amortised per operation", "$O(n)$"),
"bloomier-filter": ("$O(1)$ lookup, $O(n)$ expected build", "about $1.23 n$ cells"),
"tarjan-scc": ("$O(V + E)$", "$O(V)$"),
"hopcroft-karp": ("$O(E\\sqrt{V})$", "$O(V)$"),
"blossom": ("$O(V^3)$", "$O(V)$"),
"gomory-hu": ("$n - 1$ max flows", "$O(V + E)$"),
"kmp": ("$O(n + m)$", "$O(m)$"),
"booth-rotation": ("$O(n)$", "$O(n)$"),
"eertree": ("$O(n)$", "$O(n)$"),
"freivalds": ("$O(k n^2)$ for error $2^{-k}$", "$O(n)$"),
"pollard-rho": ("about $\\sqrt{p}$ steps, $O(n^{1/4})$", "$O(1)$"),
"power-of-two-choices": ("$O(d)$ per ball", "$O(n)$"),
"count-sketch": ("$O(\\log(1/\\delta))$ per update", "$O(\\varepsilon^{-2} \\log(1/\\delta))$"),
"priority-sampling": ("$O(n \\log k)$", "$O(k)$"),
"floyd-rivest": ("$O(n)$ expected, $n + \\min(k, n - k)$ comparisons", "in place"),
"ziggurat": ("$O(1)$ expected per sample", "$O(\\text{layers})$"),
"welzl": ("$O(n)$ expected", "$O(n)$"),
"aho-corasick": ("$O(L)$ build, $O(n + z)$ search", "$O(L)$"),
"rabin-karp": ("$O(n + m)$ expected, $O(nm)$ worst case", "$O(1)$"),
"predictive-text": ("$O(\\ell)$ insert, $O(p)$ per suggestion", "$O(C)$"),
"biconnected-components": ("$O(V + E)$", "$O(V + E)$"),
"eulerian-tour": ("$O(V + E)$", "$O(V + E)$"),
"min-mean-cycle": ("$O(VE)$", "$O(V^2)$"),
"dinic": ("$O(V^2 E)$; $O(E\\sqrt{V})$ for bipartite matching", "$O(V + E)$"),
"gale-shapley": ("$O(n^2)$", "$O(n^2)$"),
"dilworth": ("$O(n^3)$ with Kuhn's matching", "$O(n^2)$"),
"two-sat": ("$O(n + m)$", "$O(n + m)$"),
"horn-sat": ("linear in the formula", "$O(n + N)$"),
"partition-refinement": ("$O(|S|)$ per refinement; $O(nk \\log n)$ DFA minimisation", "$O(n)$"),
"held-karp": ("$O(2^n n^2)$", "$O(2^n n)$"),
"shortest-cycle": ("$O(VE)$", "$O(V + E)$"),
"zero-one-bfs": ("$O(V + E)$", "$O(V + E)$"),
"closest-pair": ("$O(n \\log n)$", "$O(n)$"),
"convex-hull": ("$O(n \\log n)$", "$O(n)$"),
"polygon-area": ("$O(n)$", "$O(1)$"),
"rectangle-union": ("$O(n \\log n)$", "$O(n)$"),
"largest-rectangle": ("$O(n)$; linear in the size of a grid", "$O(n)$"),
"karatsuba": ("$O(n^{1.585})$", "$O(n)$ live"),
"fft": ("$O(n \\log n)$", "$O(n)$"),
"linear-sieve": ("$O(n)$", "$O(n)$"),
"gauss-jordan": ("$O(n^3)$", "$O(n^2)$"),
"permutation-rank": ("$O(n \\log n)$ counting, plus big-number arithmetic", "$O(n)$ words"),
"next-permutation": ("$O(n)$ worst case, $O(1)$ amortised", "$O(1)$"),
"meet-in-the-middle": ("$O(2^{n/2} n)$", "$O(2^{n/2})$"),
"three-partition": ("$O(n S^2)$", "$O(S^2)$; $O(n S^2)$ to recover the groups"),
"lowest-common-ancestor": ("$O(\\log n)$ or $O(1)$ per query, $O(n \\log n)$ build", "$O(n \\log n)$"),
"huffman-coding": ("$O(n \\log n)$; $O(n)$ for sorted weights", "$O(n)$"),
"segment-tree": ("$O(\\log n)$ per update or query, $O(n)$ build", "$O(n)$"),
"counting-inversions": ("$O(n \\log n)$", "$O(n)$"),
"pareto-front": ("$O(n \\log n)$ in 2D and 3D", "$O(n)$"),
"morris-traversal": ("$O(n)$", "$O(1)$ extra"),
"a-star": ("$O(E \\log V)$ worst case, usually far fewer expansions", "$O(V)$"),
"optimal-bst": ("$O(n^2)$; $O(n^3)$ without Knuth's bounds", "$O(n^2)$"),
"interval-tree": ("$O(\\log n + k)$ per query", "$O(n)$"),
"countdown": ("$O(3^n)$ splits, times the values per subset", "the values of all $2^n$ subsets"),
"sliding-window": ("$O(n)$", "$O(\\min(n, \\sigma))$"),
"bloom-filter": ("$O(k)$ per insertion or query", "$1.44 \\log_2(1/\\varepsilon)$ bits per element"),
"hyperloglog": ("$O(1)$ per item, $O(m)$ per estimate", "$6m$ bits, error $1.04 / \\sqrt{m}$"),
"skip-list": ("$O(\\log n)$ expected per operation", "$O(n)$ expected, about $2$ pointers per node"),
"union-find": ("$O(\\alpha(n))$ amortised", "$O(n)$"),
"suffix-automaton": ("$O(n)$ build, $O(|p|)$ per query", "$\\le 2n - 1$ states, $\\le 3n - 4$ transitions"),
"approximation-algorithms": ("$O(N)$ with buckets; $O(V + E)$ for vertex cover", "$O(n)$"),
"extended-euclid": ("$O(\\log \\min(a, b))$ steps", "$O(1)$ numbers"),
"miller-rabin": ("$O(k \\log^3 n)$ for $k$ bases", "$O(1)$ numbers"),
"burrows-wheeler": ("$O(n \\log^2 n)$ as written, $O(n)$ inverse", "$O(n)$"),
"stoer-wagner": ("$O(V^3)$; $O(VE + V^2 \\log V)$ with a heap", "$O(V^2)$"),
"min-cost-flow": ("$O(F \\cdot E \\log V)$ with a heap", "$O(V + E)$"),
"segment-intersection": ("$O(n \\log n)$", "$O(n)$"),
"delaunay": ("$O(n^2)$ as written, $O(n \\log n)$ expected randomised", "$O(n)$"),
"gaussian-quadrature": ("$O(n)$ evaluations; $O(n^2)$ for the nodes", "$O(n)$"),
"simplex": ("$O(mn)$ per pivot; exponential pivots in the worst case", "$O(mn)$"),
"convex-hull-trick": ("$O(n \\log n)$; $O(n)$ with sorted queries", "$O(n)$"),
"hirschberg": ("$O(mn)$", "$O(m + n)$"),
"divide-and-conquer-dp": ("$O(kn \\log n)$", "$O(kn)$"),
"monotonic-queue": ("$O(n)$; $O(1)$ amortised per step", "$O(k)$"),
"histogram-method": ("$O(RC)$", "$O(C)$"),
"binary-exponentiation": ("$O(\\log n)$ multiplications", "$O(1)$"),
"poisson-disk": ("$O(kn)$", "$O(n)$"),
"metropolis-hastings": ("$O(n)$ density evaluations", "$O(1)$"),
"wilson": ("expected mean hitting time", "$O(V)$"),
"low-discrepancy": ("$O(\\log i)$ per point", "$O(1)$"),
"chinese-remainder": ("$O(k^2)$ small operations", "$O(k)$"),
"li-chao-tree": ("$O(\\log U)$ per operation", "$O(n)$"),
"modular-inverse": ("$3(n - 1)$ mults + 1 inversion", "$O(n)$"),
"sprague-grundy": ("$O(k)$ for Nim", "$O(1)$ for Nim"),
"heavy-light": ("$O(\\log^2 n)$ per path query", "$O(n)$"),
"centroid-decomposition": ("$O(n \\log n)$ build, $O(\\log n)$ query", "$O(n \\log n)$"),
"stern-brocot": ("$O(\\log q)$", "$O(\\log q)$"),
"burnside": ("$O(|G| \\cdot n)$", "$O(|G| \\cdot n)$"),
"mo-algorithm": ("$O((n + q)\\sqrt n)$", "$O(n + q)$"),
"push-relabel": ("$O(V^3)$", "$O(V + E)$"),
"broken-profile": ("$O(w h \\, 2^w)$", "$O(2^w)$"),
"half-plane-intersection": ("$O(n \\log n)$", "$O(n)$"),
"gray-code": ("$O(1)$ per code", "$O(1)$"),
"josephus": ("$O(n)$; $O(1)$ for k = 2", "$O(1)$"),
"prufer-code": ("$O(n \\log n)$", "$O(n)$"),
"johnson-scheduling": ("$O(n \\log n)$", "$O(n)$"),
"fifteen-puzzle": ("$O(n \\log n)$", "$O(n)$"),
"minkowski-sum": ("$O(n + m)$", "$O(n + m)$"),
"point-in-convex-polygon": ("$O(\\log n)$ per query", "$O(1)$"),
"knuth-optimization": ("$O(n^2)$", "$O(n^2)$"),
"lattice-points": ("$O(\\log m)$", "$O(1)$"),
"ukkonen": ("$O(n)$ build, $O(m)$ search", "$O(n)$"),
"main-lorentz": ("$O(n \\log n)$ + output", "$O(n)$"),
"stable-roommates": ("$O(n^2)$", "$O(n^2)$"),
"auction-algorithm": ("$O(n^3 \\log(nC))$ with scaling", "$O(n^2)$"),
"tutte-matrix": ("$O(n^3)$", "$O(n^2)$"),
"online-matching": ("$O(n + m)$", "$O(n)$"),
"weighted-matching": ("$O(V^3)$", "$O(V^2)$"),
"micali-vazirani": ("$O(E\\sqrt{V})$", "$O(V + E)$"),
"b-matching": ("$O((\\sum b + E)^3)$", "$O((\\sum b + E)^2)$"),
"chinese-postman": ("$O(V^3)$", "$O(V^2)$"),
"berlekamp-massey": ("$O(N^2)$", "$O(N)$"),
"subset-convolution": ("$O(n^2 2^n)$", "$O(n 2^n)$"),
"matrix-tree": ("$O(n^3)$", "$O(n^2)$"),
"de-bruijn": ("$O(k^n)$", "$O(n)$"),
"lucas-theorem": ("$O(p + \\log_p n)$", "$O(p)$"),
"partition-numbers": ("$O(N\\sqrt{N})$", "$O(N)$"),
"knuth-yao": ("$< H + 2$ bits per sample", "$O(m)$"),
"particle-filter": ("$O(N)$ per step", "$O(N)$"),
"coupling-from-the-past": ("about the coalescence time", "$O(\\text{state})$"),
"moser-tardos": ("$O(m)$ resamplings expected", "$O(n + mk)$"),
"monte-carlo-tree-search": ("$O(I \\times L)$", "$O(I)$"),
"retrograde-analysis": ("$O(V + E)$", "$O(V + E)$"),
"regret-matching": ("$O(|\\text{tree}|)$ per iteration", "$O(|I| \\cdot |A|)$"),
"multiplicative-weights": ("$O(n)$ per round", "$O(n)$"),
"top-trading-cycles": ("$O(n^2)$", "$O(n)$"),
"shapley-value": ("$O(n^2 W)$ per player (voting)", "$O(nW)$"),
"hilbert-curve": ("$O(k)$ per point", "$O(1)$"),
"fractal-noise": ("$O(k)$ per point", "$O(1)$"),
"diamond-square": ("$O(N^2)$", "$O(N^2)$"),
"box-counting": ("$O(n)$ per scale", "$O(n)$"),
"chaos-game": ("$O(n)$", "$O(1)$"),
"l-systems": ("$O(L)$", "$O(L)$"),
"mandelbrot": ("$O(I)$ per pixel", "$O(WH)$"),
"diffusion-limited-aggregation": ("random walks per particle", "$O(S^2)$"),
"sha-256": ("$O(n)$", "$O(1)$"),
"merkle-tree": ("$O(\\log n)$ per proof", "$O(n)$"),
"lamport-signatures": ("$O(h)$ hashes per signature", "8 KiB per signature"),
"diffie-hellman": ("$O(k^3)$", "$O(k)$"),
"rsa": ("$O(k^3)$", "$O(k)$"),
"shamir-secret-sharing": ("$O(k^2)$ to recombine", "$O(n)$ shares"),
"x25519": ("255 ladder steps", "$O(1)$"),
"chacha20": ("$O(n)$", "$O(1)$"),
"binary-search": ("$O(\\log n)$", "$O(1)$"),
"bfs-dfs": ("$O(V + E)$", "$O(V)$"),
"binary-heap": ("$O(\\log n)$", "$O(n)$"),
"dijkstra": ("$O((V + E) \\log V)$", "$O(V + E)$"),
"avl-tree": ("$O(\\log n)$", "$O(n)$"),
"amortised-analysis": ("$O(1)$ amortised", "$O(n)$"),
"master-theorem": ("$O(1)$", "$O(1)$"),
"prefix-sums": ("$O(1)$ per query", "$O(n)$"),
"greedy-exchange": ("$O(n \\log n)$", "$O(n)$"),
"pigeonhole": ("$O(\\sqrt N)$ expected", "$O(\\sqrt N)$"),
"lp-duality": ("$O(mn)$ to check", "$O(mn)$"),
"monte-carlo": ("$O(n)$, error $\\sigma/\\sqrt n$", "$O(1)$"),
"tail-bounds": ("$O(\\log(1/\\varepsilon))$ runs", "$O(r)$"),
"entropy": ("$O(k)$", "$O(k)$"),
"fermat-euler": ("$O(\\log e)$", "$O(1)$"),
"arithmetic-coding": ("$O(\\log n)$ per symbol", "$O(n)$"),
"lz77-deflate": ("$O(n)$ to inflate", "32 KiB window"),
"hamming-codes": ("$O(n)$", "$O(1)$"),
"reed-solomon": ("$O(n (n - k))$", "$O(n)$"),
"coloured-noise": ("$O(n)$, synthesis $O(n \\log n)$", "$O(1)$"),
"bellman-ford": ("$O(VE)$", "$O(V)$"),
"floyd-warshall": ("$O(V^3)$", "$O(V^2)$"),
"minimum-spanning-tree": ("$O(E \\log V)$", "$O(V + E)$"),
"newtons-method": ("$O(\\log \\log (1/\\varepsilon))$", "$O(1)$"),
"inclusion-exclusion": ("$O(2^k)$", "$O(k)$"),
"simulated-annealing": ("$O(\\text{moves})$", "$O(n)$"),
"catalan-numbers": ("$O(n)$", "$O(n)$"),
"random-number-generators": ("$O(1)$", "$O(1)$"),
"montgomery-multiplication": ("$O(s^2)$", "$O(s)$"),
"durand-kerner": ("$O(n^2)$ per iteration", "$O(n)$"),
"johnson-lindenstrauss": ("$O(nkd)$", "$O(kd)$"),
"dot-and-cross": ("$O(1)$ per test", "$O(1)$"),
"circles": ("$O(1)$; $O(n)$ for a polygon", "$O(1)$"),
"manhattan-distance": ("$O(n \\log n)$", "$O(n)$"),
"planar-faces": ("$O(E \\log E)$; $O(\\log n)$ per query", "$O(n^2)$, or $O(n)$ persistent"),
"polygon-operations": ("$O(n)$; $O(N^2 \\log N)$ union", "$O(n)$"),
"walsh-hadamard": ("$O(N \\log N)$", "$O(N)$"),
"paillier": ("$O(k^3)$ per encryption", "$O(k)$"),
"learning-with-errors": ("$O(mn)$ encrypt, $O(n)$ add", "$O(mn)$ key, $O(n)$ ciphertext"),
"bk-tree": ("$O(\\text{depth})$ insert", "$O(n)$"),
"maximum-subarray": ("$O(n)$", "$O(1)$"),
"pairwise-sums": ("$O(n^3)$", "$O(n^2)$"),
"line-graphs": ("$O(n^4)$ test", "$O(n^2)$"),
"zero-knowledge": ("$O(k^3)$ per proof", "$O(k)$"),
"garbled-circuits": ("$O(G)$ hashes", "$O(G)$"),
"private-set-intersection": ("$O(n + m)$ exponentiations", "$O(n + m)$"),
"gsw-homomorphic": ("$O(N^2 n)$ per multiplication", "$O(N n)$ per bit"),
"number-theoretic-transform": ("$O(n \\log n)$", "$O(n)$"),
"discrete-cosine-transform": ("$O(N \\log N)$", "$O(N)$"),
"haar-wavelet": ("$O(N)$", "$O(N)$"),
"vector-clocks": ("$O(n)$ per message", "$O(n)$ per message"),
"crdts": ("$O(r)$ merge", "$O(r)$, or $O(n)$ for text"),
"raft": ("one round trip per commit", "the log, on every server"),
"k-means": ("$O(nkd)$ per iteration", "$O(n + kd)$"),
"pagerank": ("$O(m)$ per step", "$O(n + m)$"),
"kd-tree": ("$O(\\log n)$ per query, low dimensions", "$O(n)$"),
"runge-kutta": ("$s$ slopes per step", "$O(s d)$"),
"nelder-mead": ("1 or 2 evaluations per step", "$O(n^2)$"),
"dithering": ("$O(1)$ per pixel", "a row of errors"),
"seam-carving": ("$O(WH)$ per seam", "$O(WH)$"),
"flood-fill": ("$O(A)$", "$O(A)$"),
"asymmetric-numeral-systems": ("$O(1)$ per symbol", "$O(M)$"),
"convex-hull-3d": ("$O(n \\log n)$ expected", "$O(n)$"),
"line-convex-polygon": ("$O(\\log n)$ per query", "$O(1)$"),
"union-of-intervals": ("$O(n \\log n)$", "$O(n)$"),
"square-roots-mod-p": ("$O(\\log p + s^2)$ mults", "$O(1)$"),
"rotating-calipers": ("$O(h)$ after the hull", "$O(1)$"),
"trapezoidal-map": ("$O(n \\log n)$ expected build, $O(\\log n)$ query", "$O(n)$ expected"),
'conformal-prediction': ('$O(n \\log n)$ calibration, one model call per prediction', '$O(n)$'),
'expression-parsing': ('$O(n)$', '$O(n)$'),
'bron-kerbosch': ('$O(3^{n/3})$, optimal in the worst case', '$O(n^2)$'),
'directed-mst': ('$O(VE)$; $O(E \\log V)$ with heaps', '$O(V + E)$'),
'bootstrap': ('$O(B\\, T(n))$ for $B$ resamples', '$O(n + B)$'),
'counting-intervals': ('$O(n)$, or $O(1)$ for Wilson', '$O(n)$'),
'edge-colouring': ('$O(nm)$', '$O(n + m)$'),
'xor-basis': ('$O(w)$ per insertion or query', '$O(w)$'),
'flows-with-lower-bounds': ('two max-flow calls', '$O(V + E)$'),
'offline-dynamic-connectivity': ('$O(q \\log q \\log n)$', '$O(q \\log q)$'),
'pell-equation': ('$O(L)$ for a period of length $L$', '$O(L)$'),
'virtual-tree': ('$O(k \\log k)$ per set of $k$ vertices', '$O(n \\log n)$ prepared, $O(k)$ per tree'),
'confidence-sequences': ('$O(G)$ per value for $G$ candidates', '$O(G)$'),
}

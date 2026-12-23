"""Named formulas in the posts' prose ("Gauss's formula", "Euler's criterion", "the shoelace formula") get a dotted
underline, and clicking one opens a small box with the formula itself (docs/formula.js, typeset by MathJax).

Each entry is (phrase, TeX, options). The phrase is matched as written, outside links, headings, pseudocode, maths,
figures, margin cues and the demo. Options: "only" (posts where the phrase means this formula) and "skip" (posts
where it means something else), "per" (a different TeX for some posts), "aka" (other names that are matched too
and shown in the box) and "also" (other names shown in the box but not matched, when they are ambiguous in the text), "hide" (names
not to show), and "where": a line of words with $maths$ under the formula saying what its symbols are, so that the box
reads on its own.
A name may run across <em>, <i>, <strong> or <b> tags, as in "the <em>Möbius</em> transform". Idempotent: old wrappers are removed and
the text is wrapped again, so the page text stays the source.
"""
import glob
import html
import os
import re

DOCS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FORMULAS = [
    ("Gauss's formula", r"x = \sum_i r_i\, M_i \left(M_i^{-1} \bmod m_i\right) \bmod M, \qquad M = m_1 \cdots m_k, \quad M_i = M / m_i", {}),
    ("Garner's algorithm", r"x = \sum_i v_i\, w_i, \qquad v_i = \Big(r_i - \sum_{j < i} v_j\, w_j\Big)\, w_i^{-1} \bmod m_i, \qquad w_i = m_1 \cdots m_{i-1}", {"only": {"chinese-remainder"}}),
    ("Garner's formula", r"m = m_2 + q \left( (m_1 - m_2)\, q^{-1} \bmod p \right)", {"where": r"from $m_1 = m \bmod p$ and $m_2 = m \bmod q$, for primes $p \ne q$; then $0 \le m < p q$"}),
    ("shoelace formula", r"A = \tfrac12 \sum_{i=1}^{n} \left(x_i\, y_{i+1} - x_{i+1}\, y_i\right)", {}),
    ("Pick's theorem", r"A = I + \tfrac{B}{2} - 1", {"aka": ["Pick's formula"], "where": r"$A$ the area of a polygon with lattice-point corners, $I$ and $B$ the lattice points inside and on its boundary"}),
    ("Ehrhart polynomial", r"L(t) = A\, t^2 + \tfrac{B}{2}\, t + 1", {"where": r"$L(t)$ the lattice points in the polygon scaled by $t$; $A$ its area, $B$ its boundary lattice points"}),
    ("Euler's criterion", r"a^{(p-1)/2} \equiv (a \mid p) = \begin{cases} 1 & a \text{ a square} \\ -1 & \text{otherwise} \end{cases} \pmod p \quad \text{for an odd prime } p \nmid a", {}),
    ("Fermat's little theorem", r"a^{p-1} \equiv 1 \pmod p \quad \text{for a prime } p \nmid a", {"also": ["Fermat's theorem"]}),
    ("Euler's theorem", r"a^{\varphi(n)} \equiv 1 \pmod n \quad \text{for } \gcd(a, n) = 1", {"skip": {"chinese-postman"}, "also": ["the Fermat-Euler theorem", "Euler's totient theorem"]}),
    ("Wilson's theorem", r"(p - 1)! \equiv -1 \pmod p \quad \text{for a prime } p", {}),
    ("Lagrange's theorem", r"|H| \text{ divides } |G| \text{ for a subgroup } H \text{ of } G\text{; so } \operatorname{ord}(a) \mid \varphi(n)", {"where": r"$\operatorname{ord}(a)$ the least $k \ge 1$ with $a^k \equiv 1 \pmod n$, $\varphi(n)$ the number of units modulo $n$"}),
    ("Lucas' theorem", r"\binom{n}{k} \equiv \prod_i \binom{n_i}{k_i} \pmod p, \quad n_i, k_i \text{ the base-}p\text{ digits of } n, k, \ p \text{ prime}", {}),
    ("Kummer's theorem", r"\nu_p\!\left(\tbinom{n}{k}\right) = \text{the number of carries when } k + (n - k) \text{ is added in base } p, \quad \nu_p = \text{the exponent of } p", {}),
    ("Eisenstein's lemma", r"(q \mid p) = (-1)^{\sum_{x=1}^{(p-1)/2} \lfloor q x / p \rfloor} \quad \text{for distinct odd primes } p, q", {}),
    ("Korselt's criterion", r"\begin{aligned} &n \text{ is a Carmichael number} \iff n \text{ is composite, squarefree, and} \\ &(p - 1) \mid (n - 1) \text{ for every prime } p \mid n \end{aligned}", {}),
    ("Bézout's identity", r"a x + b y = \gcd(a, b) \text{ for some integers } x, y", {"aka": ["Bézout's lemma", "Bezout's identity", "Bezout's lemma"], "hide": ["Bezout's identity", "Bezout's lemma"]}),
    ("Lamé's theorem", r"\text{steps of Euclid's algorithm} \lesssim \log_\varphi \min(a, b), \qquad \varphi = \tfrac{1 + \sqrt 5}{2}", {}),
    ("Cayley's formula", r"\#\{\text{labelled trees on } n \text{ vertices}\} = n^{n-2}", {}),
    ("Euler's formula", r"V - E + F = 2 \quad \text{for a connected plane graph}", {}),
    ("Kraft inequality", r"\sum_i 2^{-\ell_i} \le 1 \quad \text{for the codeword lengths } \ell_i \text{ of a prefix code}", {}),
    ("Gibbs' inequality", r"D(p \,\|\, q) = \sum_i p_i \log_2 \frac{p_i}{q_i} \ge 0 \quad \text{for distributions } p, q\text{, with equality only for } p = q", {}),
    ("Markov's inequality", r"P(X \ge a) \le \frac{E[X]}{a} \quad \text{for } X \ge 0", {}),
    ("Hoeffding's lemma", r"E\!\left[e^{\lambda (X - E X)}\right] \le e^{\lambda^2 (b - a)^2 / 8} \quad \text{for } a \le X \le b", {}),
    ("union bound", r"P\Big(\bigcup_i A_i\Big) \le \sum_i P(A_i)", {}),
    ("binomial theorem", r"(x + y)^n = \sum_{k=0}^{n} \binom{n}{k} x^k y^{n-k}", {}),
    ("Parseval's theorem", r"\sum_t |x_t|^2 = \frac{1}{n} \sum_f |X_f|^2, \qquad X \text{ the discrete Fourier transform of } x_0, \dots, x_{n-1}", {}),
    ("Parseval's identity", r"\sum_S \hat f(S)^2 = N \sum_x f(x)^2 \quad \text{for the unnormalised transform of length } N", {}),
    ("Schwartz-Zippel lemma", r"P\big[p(r_1, \dots, r_n) = 0\big] \le \frac{d}{|S|} \quad \text{for } p \ne 0 \text{ of degree } d,\ r_i \text{ uniform in } S", {}),
    ("Taylor's theorem", r"f(r) = f(x) + (r - x) f'(x) + \tfrac12 (r - x)^2 f''(\xi) \quad \text{for some } \xi \text{ between } x \text{ and } r", {}),
    ("Heron's rule", r"x \leftarrow \tfrac12 \left(x + \frac{a}{x}\right) \quad \text{converges to } \sqrt a", {"aka": ["Babylonian rule"]}),
    ("Cauchy-Binet formula", r"\det(A B) = \sum_{|S| = m} \det\big(A_{[\cdot,\, S]}\big) \det\big(B_{[S,\, \cdot]}\big)", {"where": r"for $A$ of size $m \times n$ and $B$ of size $n \times m$; $S$ runs over the $m$-element sets of columns of $A$ (rows of $B$)"}),
    ("Kirchhoff's matrix-tree theorem", r"\tau(G) = \det L_0", {"where": r"$\tau(G)$ the number of spanning trees, $L = D - A$ the Laplacian, $L_0$ the matrix $L$ with one row and the same column deleted"}),
    ("Lagrange interpolation", r"f(x) = \sum_i y_i \prod_{j \ne i} \frac{x - x_j}{x_i - x_j}", {}),
    ("Forney's formula", r"e_j = \frac{X_j\, \Omega(X_j^{-1})}{\Lambda'(X_j^{-1})}, \qquad \Omega(x) = S(x)\, \Lambda(x) \bmod x^{n-k}", {"where": r"$e_j$ the error value at $X_j = \alpha^{i_j}$; $\Lambda$ the error locator, $S$ the syndrome polynomial, $n - k$ check symbols, syndromes at $\alpha^0, \alpha^1, \dots$"}),
    ("Machin's formula", r"\frac{\pi}{4} = 4 \arctan\frac{1}{5} - \arctan\frac{1}{239}", {}),
    ("Cramer's rule", r"x_i = \frac{\det A_i}{\det A} \text{ solves } A x = b, \quad A_i = A \text{ with column } i \text{ replaced by } b", {}),
    ("Pascal's rule", r"\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}", {}),
    ("Fujiwara's bound", r"|z| \le 2 \max_i \left|\frac{a_i}{a_0}\right|^{1/i} \quad \text{for every root } z \text{ of } \textstyle\sum_i a_i z^{n-i}", {}),
    ("Horner's rule", r"a_0 + a_1 x + \dots + a_n x^n = a_0 + x\big(a_1 + x(a_2 + \dots + x\, a_n)\big)", {}),
    ("Simpson's rule", r"\int_a^b f(x)\, dx \approx \frac{b - a}{6} \left( f(a) + 4 f\!\left(\tfrac{a + b}{2}\right) + f(b) \right)", {}),
    ("Metropolis rule", r"\text{accept a move with probability } \min\left(1, e^{-\Delta / T}\right), \quad \Delta \text{ the rise in energy}, \ T \text{ the temperature}", {}),
    ("Koksma-Hlawka inequality", r"\left| \frac{1}{n} \sum_{i=1}^{n} f(x_i) - \int_{[0,1]^d} f \right| \le V(f)\, D^*_n", {"where": r"$V(f)$ the variation of $f$ (Hardy-Krause), $D^*_n$ the star discrepancy of the points $x_1, \dots, x_n$"}),
    ("Burnside's lemma", r"\#\{\text{orbits}\} = \frac{1}{|G|} \sum_{g \in G} \left|\{x : g x = x\}\right|", {"also": ["the Cauchy-Frobenius lemma", "the orbit-counting theorem"]}),
    ("Fermat's theorem", r"a^{p-1} \equiv 1 \pmod p \quad \text{for a prime } p \nmid a", {"only": {"rsa", "square-roots-mod-p"}, "also": ["Fermat's little theorem"]}),
    ("Dilworth's theorem", r"\min \#\{\text{chains covering the order}\} = \max |\text{antichain}|", {}),
    ("Kőnig's theorem", r"\max |\text{matching}| = \min |\text{vertex cover}| \quad \text{in a bipartite graph}", {"also": ["the Kőnig-Egerváry theorem"]}),
    ("Berge's theorem", r"M \text{ is maximum} \iff \text{there is no augmenting path for } M", {}),
    ("Smith's rule", r"\min \sum_j w_j C_j: \text{ run the jobs in increasing order of } p_j / w_j", {"where": r"job $j$ takes $p_j$, has weight $w_j$ and finishes at $C_j$"}),
    ("Jackson's rule", r"\min \max_j (C_j - d_j): \text{ run the jobs in increasing order of } d_j", {"where": r"job $j$ is due at $d_j$ and finishes at $C_j$"}),
    ("Johnson's rule", r"\text{jobs with } a_i \le b_i \text{ first, by increasing } a_i; \text{ then the rest, by decreasing } b_i", {"where": r"job $i$ takes $a_i$ on the first machine, then $b_i$ on the second; this order finishes soonest"}),
    ("Dantzig's rule", r"\text{enter the variable with the largest reduced cost } \bar c_j > 0", {}),
    ("Bland's rule", r"\begin{aligned} &\text{enter the improving variable with the lowest index;} \\ &\text{break ratio-test ties by the lowest index} \end{aligned}", {}),
    ("Karp's theorem", r"\mu = \min_v \max_{0 \le k < n} \frac{D_n(v) - D_k(v)}{n - k}", {"aka": ["Karp's formula"], "where": r"$\mu$ the least mean weight of a cycle, $D_k(v)$ the lightest walk of exactly $k$ edges to $v$ from a source joined to every vertex, $n$ vertices"}),
    ("Yao's theorem", r"\text{quadrangle inequality} \implies \operatorname{opt}(i, j - 1) \le \operatorname{opt}(i, j) \le \operatorname{opt}(i + 1, j)", {"where": r"$\operatorname{opt}(i, j)$ the best split point of the interval $[i, j]$"}),
    ("Bouton's theorem", r"\text{a Nim position is lost for the player to move} \iff h_1 \oplus h_2 \oplus \dots \oplus h_k = 0, \quad h_i \text{ the heap sizes}", {}),
    ("Sprague-Grundy theorem", r"g(G_1 + \dots + G_k) = g(G_1) \oplus \dots \oplus g(G_k), \qquad g(x) = \operatorname{mex}\{g(y) : x \to y\}", {}),
    ("Akra-Bazzi theorem", r"\begin{aligned} T(n) &= \textstyle\sum_i a_i T(b_i n) + f(n), \quad \sum_i a_i b_i^p = 1 \\ \implies T(n) &= \Theta\Big(n^p \big(1 + \textstyle\int_1^n f(u)\, u^{-p-1}\, du\big)\Big) \end{aligned}", {}),
    ("Johnson-Lindenstrauss lemma", r"\begin{aligned} &(1 - \varepsilon) |x - y|^2 \le |A x - A y|^2 \le (1 + \varepsilon) |x - y|^2 \\ &\text{for all } n \text{ points at once, for a random } k \times d \text{ map } A \text{ with } k = O(\log n / \varepsilon^2) \end{aligned}", {}),
    ("Bonferroni inequalities", r"\sum_{j=1}^{m} (-1)^{j+1} S_j \;\ge\; P\Big(\bigcup_i A_i\Big) \text{ for odd } m, \;\le \text{ for even } m", {"where": r"$S_j$ the sum of the probabilities of all intersections of $j$ of the events"}),
    ("Möbius transform", r"f(S) = \sum_{T \subseteq S} (-1)^{|S \setminus T|}\, \hat f(T), \quad \text{the inverse of } \hat f(S) = \sum_{T \subseteq S} f(T)", {}),
    ("Box-Muller transform", r"z_1 = \sqrt{-2 \ln u_1} \cos(2\pi u_2), \quad z_2 = \sqrt{-2 \ln u_1} \sin(2\pi u_2), \quad u_1, u_2 \text{ uniform in } (0, 1]", {}),
    ("BEST theorem", r"\operatorname{ec}(G) = t_w(G) \prod_v (\deg v - 1)!", {"where": r"$\operatorname{ec}(G)$ the Eulerian circuits of a directed graph, $t_w(G)$ its spanning trees directed towards any vertex $w$, $\deg v$ the out-degree"}),
    ("Catalan numbers", r"C_n = \frac{1}{n + 1} \binom{2n}{n}: \ 1, 1, 2, 5, 14, 42, \dots", {"skip": {"catalan-numbers"}}),
    ("Stirling numbers", r"{n \brace k} = \frac{1}{k!} \sum_{j=0}^{k} (-1)^j \binom{k}{j} (k - j)^n", {"aka": ["Stirling number"], "hide": True}),
    ("Chernoff bound", r"P\big(X \ge (1 + \delta)\mu\big) \le e^{-\mu \delta^2 / (2 + \delta)} \quad \text{for a sum of independent } [0,1] \text{ variables}", {}),
    ("Chebyshev's inequality", r"P(|X - \mu| \ge k \sigma) \le \frac{1}{k^2}, \quad \mu \text{ the mean and } \sigma \text{ the standard deviation of } X", {}),
    ("law of cosines", r"c^2 = a^2 + b^2 - 2 a b \cos\gamma, \quad \gamma \text{ the angle opposite } c", {}),
    ("max-flow min-cut theorem", r"\max_{\text{flows}} |f| = \min \{\, w(S, \bar S) : s \in S,\ t \notin S \,\}", {"aka": ["max-flow min-cut"], "hide": True}),
    ("Edmonds' theorem", r"\text{the matching polytope is } \{\, x \ge 0 : x(\delta(v)) \le 1 \ \forall v,\ x(E[B]) \le \tfrac{|B| - 1}{2} \ \forall B,\ |B| \text{ odd} \,\}", {"only": {"weighted-matching", "blossom"}}),
    ("Knuth's bounds", r"\operatorname{root}(i, j - 1) \le \operatorname{root}(i, j) \le \operatorname{root}(i + 1, j)", {"where": r"$\operatorname{root}(i, j)$ the root of the best search tree for keys $i$ to $j$"}),
]

# Maths terms: (phrase as a regex, definition in words, with $...$ maths allowed, options). Only the first mention in a
# post is marked, and not where the post itself defines the term (written in <em> or <strong>, the site's convention).
TERMS = [
    (r"bijections?", r"A one-to-one correspondence: a map that pairs every element of one set with exactly one element of the other, missing none on either side, so it can be undone.", {}),
    (r"injective", r"A map is injective (one-to-one) when different inputs always give different outputs: $f(x) = f(y)$ only if $x = y$.", {}),
    (r"surjective", r"A map is surjective (onto) when every element of the target is the image of at least one input.", {}),
    (r"coprime", r"Two integers are coprime when they share no factor other than $1$, that is $\gcd(a, b) = 1$, like $8$ and $15$.", {}),
    (r"modulo", r"$a \bmod m$ is the remainder of $a$ divided by $m$; $a \equiv b \pmod m$ means $m$ divides $a - b$. Arithmetic modulo $m$ wraps around like a clock with $m$ hours.", {}),
    (r"congruences?", r"A statement $a \equiv b \pmod m$: $a$ and $b$ leave the same remainder when divided by $m$, so $m$ divides $a - b$.", {}),
    (r"residues?", r"A remainder modulo $m$, one of $0, 1, \dots, m - 1$; numbers with the same residue are treated as equal in arithmetic modulo $m$.", {"skip": {"discrete-cosine-transform", "fft"}}),
    (r"gcd", r"The greatest common divisor: the largest integer dividing both numbers, $\gcd(12, 18) = 6$.", {}),
    (r"prime factors?", r"The primes whose product is the number, each as often as it divides it: $360 = 2^3 \cdot 3^2 \cdot 5$.", {}),
    (r"factorials?", r"$n! = 1 \cdot 2 \cdot 3 \cdots n$, the number of orders of $n$ things; $0! = 1$ and $5! = 120$.", {}),
    (r"binomial coefficients?", r"$\binom{n}{k} = \frac{n!}{k!\,(n - k)!}$, the number of ways to choose $k$ items from $n$ when the order does not matter.", {}),
    (r"permutations?", r"An ordering of a set of items, or the rearrangement that produces it; $n$ items have $n!$ permutations.", {}),
    (r"lexicographic(?:ally)?", r"Dictionary order: compare the first position where two sequences differ; a sequence that is a prefix of another comes first.", {}),
    (r"subsequences?", r"What is left of a sequence after deleting some elements, keeping the order of the rest; unlike a substring, it need not be contiguous.", {}),
    (r"palindromes?", r"A string that reads the same forwards and backwards, like racecar or abba.", {}),
    (r"amortised", r"Averaged over a whole sequence of operations: some may be slow, but the total for $n$ operations is bounded, so each costs that much on average, without any randomness.", {"skip": {"amortised-analysis"}}),
    (r"NP-complete", r"In NP (a proposed answer can be checked quickly) and at least as hard as every problem in NP; no polynomial-time algorithm is known for any of them.", {}),
    (r"NP-hard", r"At least as hard as every problem in NP: a fast algorithm for it would give fast algorithms for all of them. None is known.", {}),
    (r"pseudo-polynomial", r"Polynomial in the numeric values of the input, such as a target sum $S$, but not in the number of digits needed to write them, so it can still be exponential in the input size.", {}),
    (r"monotone", r"Never changing direction: always non-decreasing, or always non-increasing, as its argument grows.", {}),
    (r"convex", r"A set is convex when the segment between any two of its points stays inside it; a function is convex when the segment between two points of its graph lies on or above the graph.", {}),
    (r"affine", r"Linear plus a constant: $x \mapsto A x + b$. Affine maps keep straight lines straight and parallel lines parallel.", {}),
    (r"lattice points?", r"Points whose coordinates are all integers.", {}),
    (r"determinants?", r"A number computed from a square matrix that is the factor by which it scales area or volume; it is zero exactly when the matrix cannot be inverted.", {}),
    (r"eigenvalues?", r"A number $\lambda$ with $A v = \lambda v$ for some nonzero vector $v$: along $v$, the matrix only stretches by $\lambda$.", {}),
    (r"eigenvectors?", r"A nonzero vector $v$ that the matrix only stretches, $A v = \lambda v$, without turning it.", {}),
    (r"orthogonal", r"At right angles: two vectors are orthogonal when their dot product is $0$.", {}),
    (r"orthonormal", r"Vectors that are pairwise orthogonal and each of length $1$.", {}),
    (r"adjacency matrix", r"The $n \times n$ matrix of a graph with a $1$ (or the edge weight) in row $u$, column $v$ when there is an edge from $u$ to $v$, and $0$ otherwise.", {}),
    (r"Laplacian", r"The matrix $L = D - A$ of a graph: the degrees on the diagonal, minus the adjacency matrix.", {}),
    (r"derivatives?", r"The rate of change of a function: the slope of its tangent line, $f'(x) = \lim_{h \to 0} (f(x + h) - f(x))/h$.", {}),
    (r"gradients?", r"The vector of partial derivatives of a function of several variables; it points in the direction of steepest increase.", {}),
    (r"Jacobian", r"The matrix of all first partial derivatives of a vector function: entry $(i, j)$ is $\partial F_i / \partial x_j$. It is the best linear approximation of the function near a point.", {}),
    (r"Hessian", r"The matrix of second partial derivatives of a function of several variables; it describes its curvature.", {}),
    (r"Lipschitz", r"A function is Lipschitz with constant $L$ when it never changes faster than $L$: $|f(x) - f(y)| \le L\, |x - y|$.", {}),
    (r"variance", r"The average squared distance of a random value from its mean, $E[(X - \mu)^2]$: how spread out it is.", {}),
    (r"standard deviation", r"The square root of the variance, a measure of spread in the same units as the values.", {}),
    (r"expectation", r"The average value of a random quantity, each outcome weighted by its probability: $E[X] = \sum_x x\, P(X = x)$.", {}),
    (r"expected value", r"The average value of a random quantity, each outcome weighted by its probability: $E[X] = \sum_x x\, P(X = x)$.", {}),
    (r"unbiased", r"An estimate is unbiased when its average over all random draws equals the true value, so its errors cancel out on average.", {}),
    (r"uniformly at random", r"Chosen so that every possible outcome has the same probability.", {}),
    (r"uniformly random", r"Chosen so that every possible outcome has the same probability.", {}),
    (r"Markov chains?", r"A random process that moves between states, where the next state depends only on the current one, not on the history.", {}),
    (r"stationary distribution", r"A distribution over the states of a Markov chain that one more step leaves unchanged; a well-behaved chain settles into it whatever its start.", {}),
    (r"confidence interval", r"A range computed from the data that, over repeated experiments, contains the true value a stated fraction of the time, such as $95\%$.", {}),
    (r"quantiles?", r"The value below which a given fraction of the data lies: the $0.5$ quantile is the median, the $0.99$ quantile the 99th percentile.", {}),
    (r"linear programs?", r"Maximise or minimise a linear function of real variables subject to linear inequalities, such as $\max c^T x$ with $A x \le b$.", {}),
    (r"augmenting paths?", r"A path between two unmatched vertices whose edges alternate between unmatched and matched; swapping them along the path grows the matching by one.", {}),
    (r"bipartite", r"A graph is bipartite when its vertices split into two sides with every edge going between the sides, such as workers and jobs.", {}),
    (r"perfect matchings?", r"A set of edges that pairs up every vertex of the graph exactly once.", {}),
    (r"spanning trees?", r"A tree made of some of the graph's edges that reaches every vertex: connected, with no cycles, $V - 1$ edges.", {}),
    (r"independent sets?", r"A set of vertices no two of which are joined by an edge.", {}),
    (r"vertex covers?", r"A set of vertices that touches every edge, at least one endpoint of each.", {}),
    (r"cliques?", r"A set of vertices every two of which are joined by an edge.", {}),
    (r"topological order", r"An order of the vertices of a directed acyclic graph in which every edge goes from an earlier vertex to a later one.", {}),
    (r"strongly connected", r"A directed graph is strongly connected when every vertex can reach every other along directed edges.", {}),
    (r"Hamiltonian", r"A Hamiltonian path or cycle visits every vertex of the graph exactly once.", {"skip": {"metropolis-hastings"}}),
    (r"subgroups?", r"A subset of a group that is a group by itself: it contains the identity and is closed under the operation and inverses.", {}),
    (r"cyclic group", r"A group made of the powers of one element $g$, its generator: $1, g, g^2, \dots$.", {}),
    (r"primitive roots?", r"A number $g$ whose powers modulo a prime $p$ run through all of $1, \dots, p - 1$ before returning to $1$.", {}),
    (r"roots? of unity", r"Numbers $\omega$ with $\omega^n = 1$; the complex ones are $e^{2\pi i k / n}$, evenly spaced around the unit circle.", {}),
    (r"finite fields?", r"A finite set with addition, subtraction, multiplication and division (except by $0$) that obey the usual rules, such as the integers modulo a prime.", {}),
    (r"discrete logarithms?", r"Given $g$ and $h = g^x \bmod p$, the exponent $x$. Computing $g^x$ is fast; finding $x$ back is believed to be hard.", {}),
    (r"Legendre symbol", r"$\left(\frac{a}{p}\right)$ is $1$ if $a$ is a nonzero square modulo the prime $p$, $-1$ if it is not, and $0$ if $p$ divides $a$.", {}),
    (r"quadratic residues?", r"A number that is a square modulo $m$: $a \equiv x^2 \pmod m$ for some $x$.", {}),
    (r"Carmichael numbers?", r"Composite numbers $n$ with $a^{n-1} \equiv 1 \pmod n$ for every $a$ coprime to $n$, so they fool the Fermat test; the smallest is $561$.", {}),
    (r"convolution", r"The sequence $(f * g)_k = \sum_i f_i\, g_{k - i}$, which is what multiplying two polynomials does to their coefficients.", {}),
    (r"geometric series", r"A sum in which each term is a fixed ratio times the previous one, $1 + r + r^2 + \dots$; for $r < 1$ it adds up to $1/(1 - r)$.", {}),
    (r"harmonic series", r"$1 + \frac12 + \frac13 + \dots + \frac1n$, which grows like $\ln n$.", {}),
    (r"telescop(?:es|ing)", r"A sum telescopes when consecutive terms cancel, $(a_1 - a_0) + (a_2 - a_1) + \dots = a_n - a_0$, leaving only the ends.", {}),
    (r"invariants?", r"Something that stays true at every step of an algorithm; showing that it holds at the start and survives each step proves it at the end.", {"skip": {"chaos-game"}}),
    (r"partial orders?", r"A relation $\le$ that is reflexive, antisymmetric and transitive, where some pairs may be incomparable, such as divisibility or subsets.", {}),
    (r"antichains?", r"A set of elements of a partial order no two of which are comparable.", {}),
    (r"homomorphisms?", r"A map between structures that respects their operations: $f(a \cdot b) = f(a) \cdot f(b)$.", {}),
    (r"isomorphisms?", r"A homomorphism that is a bijection: the two structures are the same up to renaming.", {}),
    (r"associative", r"An operation is associative when grouping does not matter: $(a \cdot b) \cdot c = a \cdot (b \cdot c)$.", {}),
    (r"commutative", r"An operation is commutative when order does not matter: $a \cdot b = b \cdot a$.", {}),
    (r"idempotent", r"Applying it twice is the same as once: $f(f(x)) = f(x)$, or $a \cdot a = a$.", {}),
    (r"orbits?", r"All the objects one object can be turned into by the symmetries of a group; counting objects up to symmetry is counting orbits.", {"only": {"burnside", "fermat-euler", "necklaces"}}),
    (r"stabilis(?:er|ers)", r"The symmetries that leave a given object unchanged.", {}),
    (r"hypergraphs?", r"A generalisation of a graph in which an edge can join any number of vertices.", {}),
]


WRAP = re.compile(r'<span class="(?:formula|term)"[^>]*>(.*?)</span>', re.S)
# elements whose text is never wrapped
SKIP = re.compile(r'<(a|h[1-6]|pre|code|script|style|figure|aside|button|label|select|textarea|svg|figcaption)\b[^>]*>.*?</\1>'
                  r'|<p class="reading-order">.*?</p>|<div id="demo">.*', re.S)


# words that may stand between a name and the formula it introduces: "Euler's formula $V - E + F = 2$",
# "Kummer's theorem: the exponent...", "Cayley's formula, that there are $n^{n-2}$ ..."
BRIDGE = re.compile(r"^[\s,:;(—–-]*(?:(?:that|there|are|is)\s+){0,3}[\s(]*$", re.I)
# the maths that follows must state something (a relation), not just name a number or a symbol
RELATION = re.compile(r"=|<|>|\\(?:equiv|le|ge|leq|geq|lt|gt|ne|neq|mid|approx|sim|propto|iff|implies|to)\b|≤|≥|≡")


def followed_by_formula(parts, i, end):
    """True when the text right after a phrase (from position end of parts[i]) leads straight into maths"""
    gap = parts[i][end:]
    for j in range(i + 1, len(parts)):
        p = parts[j]
        if p.startswith("$"):
            return bool(BRIDGE.match(gap)) and bool(RELATION.search(p))
        if p.startswith("<"):
            if re.match(r"</?(em|strong|b|i|span)\b", p):
                continue
            return False
        gap += p
        if not BRIDGE.match(gap):
            return False
    return False


SPLIT = re.compile(r"(\$\$.*?\$\$|\$[^$]*\$|<[^>]+>)", re.S)
INLINE = r"</?(?:em|i|strong|b)>"


def other_names(opt, phrase, used):
    """the names to show as "Also called ...": every name but the one in the text, without spelling variants"""
    hide = opt.get("hide", [])
    if hide is True:
        return []
    key = lambda n: re.sub(r"['’]", "'", re.sub(r"\s+", " ", n)).lower()
    names = [phrase] + opt.get("aka", []) + opt.get("also", [])
    return [n for n in names if key(n) != key(used) and n not in hide]


def span(tex, opt, inner, phrase):
    used = re.sub(INLINE, "", inner)
    aka = other_names(opt, phrase, used)
    a = f' data-aka="{html.escape(" or ".join(aka), quote=True)}"' if aka else ""
    if opt.get("where"):
        a += f' data-where="{html.escape(opt["where"], quote=True)}"'
    return (f'<span class="formula" tabindex="0" role="button" aria-expanded="false" '
            f'data-formula="{html.escape(tex, quote=True)}"{a}>{inner}</span>')


def wrap_across_tags(text, slug):
    """names that run across inline tags, "the <em>Möbius</em> transform": wrapped whole when the tags balance"""
    for phrase, tex, opt in FORMULAS:
        if slug in opt.get("skip", ()) or ("only" in opt and slug not in opt["only"]):
            continue
        t = opt.get("per", {}).get(slug, tex)
        for name in [phrase] + opt.get("aka", []):
            ws = [re.escape(w).replace("'", "['’]") for w in name.split(" ")]
            if len(ws) < 2:
                continue
            rx = re.compile(r"(?<![\w>])(?:" + INLINE + r")?" + (r"(?:\s|" + INLINE + r")+").join(ws) + r"(?:" + INLINE + r")?(?![\w<])")
            out, pos = [], 0
            for m in rx.finditer(text):
                g = m.group(0)
                tags = re.findall(INLINE, g)
                opens = sorted(x for x in tags if not x.startswith("</")); closes = sorted(x.replace("/", "") for x in tags if x.startswith("</"))
                core = re.sub(r"^(?:" + INLINE + r")+|(?:" + INLINE + r")+$", "", g)      # a tag between the words
                if not re.search(INLINE, core) or opens != closes:
                    continue
                if followed_by_formula(SPLIT.split(text[m.end():]), 0, 0):
                    continue
                out.append(text[pos:m.start()]); out.append(span(t, opt, g, phrase)); pos = m.end()
            out.append(text[pos:])
            text = "".join(out)
    return text


def wrap(text, slug):
    """wrap the phrases in one stretch of prose, outside $...$ and $$...$$ and tags, unless the formula itself follows"""
    text = wrap_across_tags(text, slug)
    parts = SPLIT.split(text)                                              # maths and tags stay as they are
    inside = 0
    for i in range(0, len(parts), 2):
        if i:                                                              # not inside a name wrapped across tags
            tag = parts[i - 1]
            inside += tag.startswith('<span class="formula"') - (inside > 0 and tag == "</span>")
        if inside:
            continue
        for phrase, tex, opt in FORMULAS:
            if slug in opt.get("skip", ()) or ("only" in opt and slug not in opt["only"]):
                continue
            t = opt.get("per", {}).get(slug, tex)
            names = sorted([phrase] + opt.get("aka", []), key=len, reverse=True)      # the longest name first
            words = "|".join(re.escape(n).replace(r"\ ", r"\s+").replace("'", "['’]") for n in names)
            seg, out, pos = parts[i], [], 0
            for m in re.finditer(r"(?<![\w>])(" + words + r")(?![\w<])", seg):
                out.append(seg[pos:m.start()])
                parts_view = parts[:i] + [seg] + parts[i + 1:]
                if followed_by_formula(parts_view, i, m.end()):
                    out.append(m.group(1))
                else:
                    out.append(span(t, opt, m.group(1), phrase))
                pos = m.end()
            out.append(seg[pos:])
            parts[i] = "".join(out)
    return "".join(parts)


def mark_terms(parts, slug, seen):
    """the first mention of each term in this post, outside <em>/<strong> (where a post defines its own terms)"""
    for i in range(0, len(parts), 2):
        if i and re.match(r"<(em|strong|b|i)\b", parts[i - 1]):
            continue
        seg = parts[i]
        for k, (pat, d, opt) in enumerate(TERMS):
            if k in seen or slug in opt.get("skip", ()) or ("only" in opt and slug not in opt["only"]):
                continue
            rx = re.compile(r"(?<![\w-])(" + pat.replace(" ", r"\s+") + r")(?![\w-])")
            bits = re.split(r"(<span class=\"term\".*?</span>)", seg, flags=re.S)   # never inside an earlier term
            for j in range(0, len(bits), 2):
                m = rx.search(bits[j])
                if m:
                    bits[j] = bits[j][:m.start()] + (f'<span class="term" tabindex="0" role="button" aria-expanded="false" '
                                                     f'data-def="{html.escape(d, quote=True)}">{m.group(1)}</span>') + bits[j][m.end():]
                    seen.add(k)
                    break
            seg = "".join(bits)
        parts[i] = seg
    return parts


def process(h, slug):
    h = WRAP.sub(r"\1", h)
    a = h.find('<h3 id="introduction">')
    b = h.find('<h3 id="further-reading">')
    if a < 0:
        return h
    b = b if b > 0 else h.find("</article>")
    body, out, pos = h[a:b], [], 0
    for m in SKIP.finditer(body):
        out.append(wrap(body[pos:m.start()], slug)); out.append(m.group(0)); pos = m.end()
    out.append(wrap(body[pos:], slug))
    body = "".join(out)
    # terms: a second pass over the same prose, in page order, skipping what is already marked
    out, pos, seen = [], 0, set()
    skip2 = re.compile(SKIP.pattern + r'|<span class="formula"[^>]*>.*?</span>', re.S)
    for m in skip2.finditer(body):
        parts = re.split(r"(\$\$.*?\$\$|\$[^$]*\$|<[^>]+>)", body[pos:m.start()], flags=re.S)
        out.append("".join(mark_terms(parts, slug, seen))); out.append(m.group(0)); pos = m.end()
    parts = re.split(r"(\$\$.*?\$\$|\$[^$]*\$|<[^>]+>)", body[pos:], flags=re.S)
    out.append("".join(mark_terms(parts, slug, seen)))
    return h[:a] + "".join(out) + h[b:]


if __name__ == "__main__":
    n = nt = 0
    for f in sorted(glob.glob(os.path.join(DOCS, "*", "index.html"))):
        slug = os.path.basename(os.path.dirname(f))
        h = open(f).read()
        new = process(h, slug)
        if new != h:
            open(f, "w").write(new)
        n += new.count('class="formula"'); nt += new.count('class="term"')
    print(f"formulas: {n} named formulas and {nt} terms marked")

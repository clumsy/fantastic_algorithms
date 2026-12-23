import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Can everybody at a dance be paired up with somebody they know? You could
start pairing people and try to repair what goes wrong. Or you fill a table
with random numbers, calculate for a moment, and have the answer without
having paired anybody.</p>
<p>This post describes how to decide whether a graph has a perfect
matching, and find the size of a maximum matching, with no augmenting
paths and no <a href="../blossom/index.html">Edmonds' Blossom Algorithm</a>: put random
numbers into a matrix and compute its rank. Tutte showed in 1947 that a
graph has a perfect matching exactly when a certain symbolic matrix, its
<em>Tutte matrix</em>, has a nonzero determinant. Lovász observed in 1979
that substituting random values modulo a large prime keeps a nonzero
determinant nonzero with high probability. That turns matching into
Gaussian elimination: $O(n^3)$ arithmetic, or matrix multiplication time,
and it parallelises, which gave the first fast parallel matching
algorithms. I like it because the hardest part of matching theory, odd
cycles, simply does not appear: algebra takes care of it.</p>

<h3 id="the-tutte-matrix">The Tutte Matrix</h3>
<p>For a graph on $n$ vertices give each edge $uv$ a variable
$x_{uv}$, and let $T_{uv} = x_{uv}$, $T_{vu} = -x_{uv}$ for $u < v$, and $0$
where there is no edge. $T$ is skew-symmetric, and the determinant of a
skew-symmetric matrix is the square of a polynomial, its
<em>Pfaffian</em>, which has one term for each perfect matching of the
graph: a product of the variables of its edges, with a sign. Different
matchings give different products, so they cannot cancel, and the
determinant is a nonzero polynomial exactly when a perfect matching
exists. For the four vertices below, $\det T = (x_{01} x_{23} + x_{03} x_{12})^2$,
one term for each of the two perfect matchings.</p>
<img src="img/matrix.svg" alt="a four-vertex graph, a square with one diagonal, with variables on its edges, and its 4 by 4 Tutte matrix with x above the diagonal and minus x below; the determinant is the square of x01 x23 plus x03 x12" style="display: block; width: 70%; margin: 2em auto;"/>

<p>For a graph without a perfect matching, take three vertices that are all
joined to a fourth and to nothing else. Each of the three rows has a single
entry, always in the same column. So the rows are multiples of each other,
and the determinant is zero whatever numbers you choose.</p>

<h3 id="random-substitution">Random Substitution</h3>
<p>Expanding the determinant symbolically is hopeless; evaluating it at a
point is easy. By the Schwartz-Zippel lemma, a nonzero polynomial of
degree $d$ is zero at a random point of $\mathbb{F}_p^m$ with probability at
most $d/p$, and here $d = n$. With $p = 2^{31} - 1$ and $n$ in the
thousands, a wrong "no" has probability below one in a million, and
repeating the test drives it lower. A "yes" is always right. More
generally the rank of $T$ equals twice the size of a maximum matching, for
the symbolic matrix and, with the same high probability, for the random
one.</p>
<p>The rank only gives the size. A matching itself follows by
self-reduction: try deleting each edge in turn, and keep it deleted
whenever the maximum matching size does not drop; what remains is a
maximum matching. That is $O(m)$ rank computations, slow but simple;
Mucha and Sankowski (2004) find the matching in matrix multiplication
time. The tests compare the rank with a brute-force maximum matching on
$800$ random graphs; it never erred.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>max_matching_size(G) {
  T <- n x n zeros
  for each edge u-v, u < v: x <- random in 1 .. p - 1; T[u][v] <- x; T[v][u] <- -x  (mod p)
  return rank(T) / 2                      # Gaussian elimination mod p
}
has_perfect_matching(G) = (n is even and rank(T) = n)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Edit the graph as a list of edges; it starts as the Petersen graph. Each press of the button draws new
random numbers and computes the rank; the matching found by
self-reduction is drawn in red.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function tuRun() {
    const { names, E } = gdParse(document.getElementById('tug').value, false), n = names.length, edges = E.map(([u, v]) => [u, v]);
    const r = rankModP(tutteMatrix(n, edges)), M = n <= 30 ? findMaxMatching(n, edges) : [], inM = new Set(M.map(([u, v]) => Math.min(u, v) + '-' + Math.max(u, v)));
    document.getElementById('tufig').innerHTML = gdDraw(names, E, { edgeColor: i => inM.has(Math.min(E[i][0], E[i][1]) + '-' + Math.max(E[i][0], E[i][1])) ? 'red' : 'gray', edgeDash: i => !inM.has(Math.min(E[i][0], E[i][1]) + '-' + Math.max(E[i][0], E[i][1])) });
    document.getElementById('tunote').textContent = n + ' vertices, ' + E.length + ' edges: the random Tutte matrix has rank ' + r + ', so a maximum matching has ' + r / 2 + ' edges' + (n % 2 === 0 ? (r === n ? ', a perfect matching.' : ', not perfect.') : ' (no perfect matching with an odd number of vertices).');
}
'''
demo_html = r'''
<div id="demo">
  <p><label>edges <textarea id="tug" rows="3" cols="50" onchange="tuRun()">0 1, 1 2, 2 3, 3 4, 4 0, 0 5, 1 6, 2 7, 3 8, 4 9, 5 7, 7 9, 9 6, 6 8, 8 5</textarea></label></p>
  <button onClick="tuRun()">New random numbers</button>
  <div id="tufig"></div>
  <p id="tunote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1112/jlms/s1-22.2.107">The Factorization of Linear Graphs</a> - Tutte (1947).</li>',
 '<li>On Determinants, Matchings, and Random Algorithms - Lovász, in Fundamentals of Computation Theory (1979).</li>',
]
page('tutte-matrix/index.html', 'Matching by Random Matrices', body, 'cores/tutte-matrix.js', demo_js, demo_html, 'tuRun();', further)

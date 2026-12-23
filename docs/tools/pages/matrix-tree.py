import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Four towns are joined by five roads. Three roads are enough to keep them
all connected, if you choose the right three. There are ten ways to choose,
and eight of them work. With forty towns you could never go through the
choices, and yet you can count the ones that work.</p>
<p>Kirchhoff's matrix-tree theorem does it: the number of
spanning trees of a graph is a determinant, computable in $O(n^3)$ even
though the count itself can be exponential. Kirchhoff found it in 1847
while working out the currents in electrical networks. In programming it
counts spanning trees, possibly modulo a prime, for graphs far too large
to enumerate; with weights it sums the products of weights over all
spanning trees, which gives network reliability and partition functions
of spanning-tree models; and Tutte's directed version counts
arborescences (Tutte, 1948). I like it because a question about trees, which have no
obvious algebra, is answered by Gaussian elimination.</p>

<h3 id="the-theorem">The Theorem</h3>
<p>The <em>Laplacian</em> of a graph with $n$ vertices is the
$n \times n$ matrix $L = D - A$: each vertex's degree on the diagonal,
and minus the number of edges between $i$ and $j$ off it. Every row sums
to zero, so $L$ is singular. The theorem says that deleting any one row
and the same column leaves a matrix whose determinant is the number of
spanning trees:</p>
<img src="img/diamond.svg" alt="the diamond graph a, b, c, d with the chord ac; its Laplacian with row and column a struck out has determinant 8; below, its 8 spanning trees in red" style="display: block; width: 90%; margin: 2em auto;"/>
<p>Here the determinant is $2 \cdot (3 \cdot 2 - 1) - 1 \cdot 2 = 8$. Of
the ten ways to choose three of the five edges, only the two triangles
fail.</p>
<p>A short proof goes through the Cauchy-Binet formula. Write $L = B B^T$
where $B$ is the vertex-by-edge incidence matrix with the edges given any
orientation ($+1$ at one end, $-1$ at the other). Deleting a row of $B$
gives $B_0$, and Cauchy-Binet expands $\det(B_0 B_0^T)$ as the sum of
$\det(B_0[\cdot, F])^2$ over all sets $F$ of $n - 1$ edges. That square
is $1$ when $F$ is a spanning tree and $0$ otherwise. A set with a cycle
gives dependent columns, so its determinant is $0$. A tree has a leaf other
than the deleted vertex, and the leaf's row has a single entry, $\pm 1$.
Expand along that row, take the leaf away and repeat: the determinant is a
product of such entries, $\pm 1$, and its square is $1$.</p>

<h3 id="variants">Variants</h3>
<ul>
<li><strong>Weights.</strong> Put the edge weights in $L$ (weighted
degrees on the diagonal, minus the weights off it), and the determinant
is the sum over spanning trees of the products of their weights. With
weights $x$ on some edges it is a polynomial counting trees by how many
of those edges they use.</li>
<li><strong>Directed graphs.</strong> With in-degrees on the diagonal,
deleting row and column $r$ counts the spanning arborescences rooted at
$r$: trees with every edge directed away from $r$, so every other vertex
has exactly one edge coming in. This is Tutte's matrix-tree theorem; the
BEST theorem multiplies it by factorials of degrees to count Eulerian
circuits.</li>
<li><strong>Edge shares.</strong> The fraction of spanning trees that
contain an edge $uv$ is $1 - \tau(G - uv) / \tau(G)$, where $\tau$
counts spanning trees. Kirchhoff's other result says it equals the
effective resistance between $u$ and $v$ when every edge is a
$1$-ohm resistor. It is also the probability that a uniformly random
spanning tree, as drawn by <a href="../wilson/index.html">Wilson's Algorithm</a>, uses $uv$.</li>
</ul>

<h3 id="implementation">Implementation</h3>
<p>Counts grow fast ($K_{30}$ has $30^{28}$ spanning trees), so the demo
counts exactly with BigInt and Bareiss' fraction-free elimination, in
which every division is exact. It also counts modulo the prime
$998{,}244{,}353$ by ordinary elimination, as contest problems ask. The
exact counts, the counts modulo the prime and the arborescence counts
matched a brute-force check of every set of $n - 1$ edges on $400$
random graphs, multigraphs and weighted graphs among them. They gave
Cayley's $n^{n-2}$ for complete graphs up to $n = 30$ and
$m^{n-1} n^{m-1}$ for $K_{4,5}$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>spanning_trees(G) {
  L <- n x n zero matrix
  for each edge uv, weight w (u != v) {
    L[u][u] += w; L[v][v] += w
    L[u][v] -= w; L[v][u] -= w
  }
  delete row 0 and column 0 of L
  return <a href="../gauss-jordan/index.html">det</a>(L)          # Gaussian elimination
}

arborescences(G, r):     # directed: u -> v
  L[v][v] += w; L[u][v] -= w
  delete row r and column r; return det(L)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit the edges (one "u v" or "u v w" per line or
comma-separated, up to $40$ vertices) and count the spanning trees, also
modulo $998{,}244{,}353$. Each edge is labelled with the share of spanning
trees that use it, in thicker red the larger it is; a bridge is in all of
them.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function mtRandom() {
    const n = 9, out = new Set();
    for (let v = 1; v < n; v++) out.add(Math.floor(Math.random() * v) + ' ' + v);
    for (let i = 0; i < 7; i++) { const u = Math.floor(Math.random() * n), v = Math.floor(Math.random() * n); if (u !== v) out.add(Math.min(u, v) + ' ' + Math.max(u, v)); }
    document.getElementById('mtedges').value = [...out].join(', ');
    mtRun();
}
function mtRun() {
    const { names, E } = gdParse(document.getElementById('mtedges').value, true), out = document.getElementById('mtout'), n = names.length;
    if (n > 40) { out.textContent = 'At most 40 vertices for the demo.'; return; }
    if (E.some(e => !Number.isInteger(e[2]) || e[2] < 0)) { out.textContent = 'Weights must be whole numbers, 0 or more.'; return; }
    const total = countSpanningTrees(n, E), mod = countSpanningTreesMod(n, E), share = E.length <= 60 ? edgeShares(n, E) : null;
    out.innerHTML = gdDraw(names, E, {
        edgeColor: i => share && share[i] > 0 ? 'red' : 'gray',
        edgeLabel: i => share ? (E[i][0] === E[i][1] ? '' : share[i].toFixed(2)) : (E[i][2] !== 1 ? E[i][2] : ''),
    }) +
        '<p>' + (total === 0n ? 'Not connected: no spanning tree.' : total.toLocaleString('en-US') + ' spanning tree' + (total === 1n ? '' : 's') + (E.some(e => e[2] !== 1) ? ', counted with the products of their weights' : '') + '; modulo ' + P + ': ' + mod + '.') + '</p>';
    if (share) {                                  // thickness by share
        const paths = out.querySelectorAll('svg > path');
        let k = 0;
        // loops are drawn as circles, not paths, so they take no path index
        E.forEach((e, i) => { if (e[0] === e[1]) return; const p = paths[k++]; if (p && share[i] > 0) { p.setAttribute('stroke-width', (1 + 4 * share[i]).toFixed(2)); p.setAttribute('stroke-opacity', (0.35 + 0.65 * share[i]).toFixed(2)); } });
    }
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="mtedges" rows="3" cols="60">a b, b c, c h, c d, d a, a c, d e, e f, f g, g e</textarea><br/>
  <button onClick="mtRun()">Count</button>
  <button onClick="mtRandom()">Random graph</button>
  <div id="mtout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1002/andp.18471481202">Ueber die Auflösung der Gleichungen, auf welche man bei der Untersuchung der linearen Vertheilung galvanischer Ströme geführt wird</a> - Kirchhoff (1847).</li>',
 '<li><a rel="external" href="https://doi.org/10.1017/S030500410002449X">The Dissection of Equilateral Triangles into Equilateral Triangles</a> - Tutte (1948), with the directed version.</li>',
]
page('matrix-tree/index.html', 'Matrix-Tree Theorem', body, 'cores/matrix-tree.js', demo_js, demo_html, 'mtRun();', further)

import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>At a party you are looking for groups in which everybody knows everybody. You start with
one person, add another who knows her, then one who knows both, until nobody fits any more.
That gives one group. Now you want all of them, and none of them twice.</p>
<p>This post describes the Bron-Kerbosch algorithm, which lists every maximal clique of a graph: every set of
vertices that are all joined to each other and cannot take one more. The largest of them is a maximum clique, and a
maximum clique of the complementary graph is a maximum independent set, so the same search answers both questions,
which are NP-hard.</p>
<p>Coen Bron and Joep Kerbosch published it in 1973 as "Algorithm 457". It finds groups of friends
who all know each other in social networks, protein complexes in interaction graphs, and common substructures of
two molecules, as cliques of a product graph.</p>
<p>I like it because three sets of vertices and one choice of pivot make
it as fast as possible in the worst case.</p>

<h3 id="three-sets">Three Sets</h3>
<p>The search keeps three disjoint sets: $R$, the clique being grown; $P$, the vertices joined to all of $R$ that
may still be added; and $X$, the vertices joined to all of $R$ that were already tried in an earlier branch. For
each $v$ in $P$ it recurses with $R \cup \{v\}$, $P \cap N(v)$ and $X \cap N(v)$, where $N(v)$ are the neighbours
of $v$, then moves $v$ from $P$ to $X$.</p>
<p>When $P$ and $X$ are both empty, nothing can extend $R$, so $R$ is a
maximal clique; when only $P$ is empty, $R$ could still take a vertex of $X$, so it is not maximal, and that
clique was reported elsewhere. Every maximal clique is found exactly once:</p>
<img src="img/graph.svg" alt="seven vertices a to g: a, b, c, d all joined, a dashed blue box around them; c, d, e joined, a dashed red triangle; edges e-f, f-g and b-g coloured; the caption lists the maximal cliques abcd, cde, ef, fg, bg" style="display: block; width: 75%; margin: 2em auto;"/>

<h3 id="pivoting">Pivoting</h3>
<p>Without more care the search tries every subset of a clique as a prefix. The pivot rule removes most of that
work. Pick a vertex $u$ of $P \cup X$ and branch only on the vertices of $P$ that are <em>not</em> neighbours of
$u$. A maximal clique cannot consist only of neighbours of $u$, since it could then take $u$ itself, so it contains
$u$ or a non-neighbour of $u$, and one of the remaining branches finds it. Choosing the $u$ with the most neighbours
in $P$ leaves the fewest branches.</p>
<p>Etsuji Tomita, Akira Tanaka and Haruhisa Takahashi proved in 2006 that the search
then takes $O(3^{n/3})$ time on $n$ vertices. Moon and Moser had shown in 1965 that no graph has more maximal
cliques than that: $n/3$ groups of three vertices, joined to every vertex outside their own group, have
$3^{n/3}$ of them, one vertex from each group. So no algorithm that lists them all can be faster in the worst case.</p>
<p>For a random graph on $50$ vertices with edge probability $\frac12$, the demo's code found the same $1{,}033$ maximal
cliques in $2{,}325$ recursive calls with the pivot and $9{,}867$ without it, and the Moon-Moser graph on $18$
vertices gave its $3^6 = 729$ cliques in $1{,}093$ calls.</p>
<p>For sparse graphs, David Eppstein, Maarten Löffler and Darren Strash took the outer loop over the vertices in a
<em>degeneracy order</em>, each vertex having few later neighbours, which bounds the time by $O(d\, n\, 3^{d/3})$
for degeneracy $d$, small for road networks and most social graphs. The demo's code checked every maximal clique,
the maximum clique and the maximum independent set against trying all subsets on $400$ random graphs.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>bron_kerbosch(R, P, X) {
  if P and X are empty: report R                     # a maximal clique
  u <- the vertex of P ∪ X with the most neighbours in P
  for v in P \ N(u) {
    bron_kerbosch(R ∪ {v}, P ∩ N(v), X ∩ N(v))
    P <- P \ {v}; X <- X ∪ {v}
  }
}
start: bron_kerbosch({}, all vertices, {})

maximum_independent_set(G) = the largest clique of the complement of G
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below, a random graph and its maximal cliques; step through them, largest first, and compare the number of
recursive calls with and without the pivot.</p>
'''
demo_js = ESC + r'''

let bkG = null, bkI = 0;
function bkNew() {
    const n = Number(document.getElementById('bkn').value), p = Number(document.getElementById('bkp').value), E = [];
    for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) if (Math.random() < p) E.push([u, v]);
    const adj = graphFromEdges(n, E), s1 = { calls: 0 }, s2 = { calls: 0 };
    const cl = bronKerbosch(adj, true, s1); bronKerbosch(adj, false, s2);
    cl.sort((a, b) => b.length - a.length);
    bkG = { n, E, cl, s1, s2, mis: maximumIndependentSet(adj) }; bkI = 0; bkDraw();
}
function bkNext() { if (bkG) { bkI = (bkI + 1) % bkG.cl.length; bkDraw(); } }
function bkDraw() {
    const { n, E, cl, s1, s2, mis } = bkG, c = new Set(cl[bkI]), P = i => [190 + 150 * Math.cos(2 * Math.PI * i / n - Math.PI / 2), 170 + 150 * Math.sin(2 * Math.PI * i / n - Math.PI / 2)];
    let svg = '<svg viewBox="0 0 380 340" width="380" height="340" xmlns="http://www.w3.org/2000/svg">';
    for (const [u, v] of E) { const a = P(u), b = P(v), on = c.has(u) && c.has(v); svg += '<line x1="' + a[0].toFixed(1) + '" y1="' + a[1].toFixed(1) + '" x2="' + b[0].toFixed(1) + '" y2="' + b[1].toFixed(1) + '" stroke="' + (on ? 'blue' : '#999999') + '" stroke-width="' + (on ? 2.5 : 0.8) + '"/>'; }
    for (let i = 0; i < n; i++) { const a = P(i); svg += '<circle cx="' + a[0].toFixed(1) + '" cy="' + a[1].toFixed(1) + '" r="11" fill="' + (c.has(i) ? '#dde6ff' : 'white') + '" stroke="' + (c.has(i) ? 'blue' : 'black') + '"/><text x="' + a[0].toFixed(1) + '" y="' + (a[1] + 4).toFixed(1) + '" font-size="11" text-anchor="middle">' + i + '</text>'; }
    document.getElementById('bkfig').innerHTML = svg + '</svg>';
    document.getElementById('bkout').textContent = cl.length + ' maximal cliques; showing ' + (bkI + 1) + ': {' + cl[bkI].slice().sort((x, y) => x - y).join(', ') + '}, size ' + cl[bkI].length +
        '. Maximum clique ' + cl[0].length + ', maximum independent set ' + mis.length + '. Recursive calls: ' + s1.calls + ' with the pivot, ' + s2.calls + ' without.';
}
'''
demo_html = r'''
<div id="demo">
  <p><label>Vertices <select id="bkn" onchange="bkNew()"><option>8</option><option selected>12</option><option>16</option><option>20</option></select></label>
  <label>Edge probability <select id="bkp" onchange="bkNew()"><option>0.3</option><option selected>0.5</option><option>0.7</option></select></label>
  <button onClick="bkNew()">New graph</button> <button onClick="bkNext()">Next clique</button></p>
  <div id="bkfig"></div>
  <p id="bkout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/362342.362367">Algorithm 457: Finding All Cliques of an Undirected Graph</a> - Bron and Kerbosch (1973), Communications of the ACM.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/BF02760024">On Cliques in Graphs</a> - Moon and Moser (1965), Israel Journal of Mathematics: at most $3^{n/3}$ maximal cliques.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/j.tcs.2006.06.015">The Worst-Case Time Complexity for Generating All Maximal Cliques and Computational Experiments</a> - Tomita, Tanaka and Takahashi (2006), Theoretical Computer Science: the pivot rule and $O(3^{n/3})$.</li>',
 '<li><a rel="external" href="https://arxiv.org/abs/1006.5440">Listing All Maximal Cliques in Sparse Graphs in Near-optimal Time</a> - Eppstein, Löffler and Strash (2010), the degeneracy order.</li>',
]
page('bron-kerbosch/index.html', 'Maximal Cliques by Bron-Kerbosch', body, 'cores/bron-kerbosch.js', demo_js, demo_html, 'bkNew();', further)

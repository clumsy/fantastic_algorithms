import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You have to post guards at the crossings of a museum so that every
corridor is watched. Finding the smallest number could take a computer
centuries. Would you accept a plan that is ready in a second and provably
needs at most twice as many?</p>
<p>This post describes two such approximation algorithms: greedy set cover,
which comes within a factor $H(d) \le 1 + \ln d$ of the fewest sets that
cover everything, and the vertex cover from a maximal matching, which
comes within a factor $2$ of the fewest vertices that touch every edge.
Both problems are NP-hard, so no polynomial algorithm is known that
always finds the optimum, but these two run in polynomial time, the
vertex cover in linear time, and come with a proof of how far off they
can be. Choosing sensors,
test cases or warehouses to cover a set of needs is set cover; placing
monitors on the routers of a network so that every link is watched is
vertex cover. I'm fond of them because each guarantee is proved against
an optimum nobody has computed.</p>

<h3 id="greedy-set-cover">Greedy Set Cover</h3>
<p>Given a universe of $n$ elements and a family of sets, choose as few
sets as possible whose union is everything. The greedy rule: repeatedly
take the set that covers the most elements not yet covered. Charge each
newly covered element $1/g$, where $g$ is how many new elements the set
covered, so that every chosen set costs $1$ in total.</p>
<p>Take any set $S$ of
the optimal cover. When greedy covers an element of $S$ while $j$
elements of $S$ are still uncovered, the set it chose covers at least
$j$ new elements, since $S$ itself would, so that element is charged at
most $1/j$. Over the elements of $S$, covered in some order, that adds
up to at most $1 + 1/2 + \cdots + 1/|S| = H(|S|)$ per
optimal set, so greedy uses at most $H(d)$ times the optimum, for the
largest set size $d$.</p>
<p>The bound is nearly tight. Two rows of $7$ elements are the optimal
cover, but blocks of columns of $8$, $4$ and $2$ elements each look
better to greedy at the moment it chooses:</p>
<img src="img/covers.svg" alt="left: fourteen elements in two rows covered by three column blocks chosen greedily instead of the two rows; right: an eight-vertex graph with a maximal matching of four edges and the cover of all their ends" style="display: block; width: 95%; margin: 2em auto;"/>
<p>Greedy takes three sets where two would do. In each row, four elements
are charged $\frac18$, two are charged $\frac14$ and one $\frac12$, which
adds up to $\frac32$. The two rows together pay for the three sets, and
each stays below $H(7) \approx 2.59$.</p>
<p>Feige proved in 1998 that doing better than $(1 - \varepsilon) \ln n$
for any $\varepsilon > 0$ would mean NP problems have algorithms only
slightly slower than polynomial, so the greedy rule is essentially the
best possible.</p>

<h3 id="vertex-cover-from-a-matching">Vertex Cover from a Matching</h3>
<p>Go through the edges, and whenever neither end of an edge is in the
cover yet, put both ends in. The edges that triggered this form a
<em>matching</em>, no two sharing a vertex, and a maximal one, since every
other edge touches one of them. Every edge is covered. Any vertex cover,
the optimal one included, needs at least one end of each matched edge,
and those ends are all different vertices because the edges are
disjoint. So the optimum has at least as many vertices as there are
matched edges, and the cover found has exactly twice that many: at most
twice the optimum.</p>
<p>The factor $2$ is reached: on the figure's graph, $8$ vertices
against $4$. Under the Unique Games Conjecture no polynomial algorithm
does better than $2 - \varepsilon$. With weights, Chvátal's weighted greedy keeps
the $H(d)$ factor for set cover, and rounding a linear programming
relaxation keeps the factor $2$ for vertex cover.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>greedy_set_cover(U, sets) {
  C <- []; uncovered <- U
  while uncovered is not empty {
    S <- the set with the most elements in uncovered
    append S to C; remove S's elements from uncovered
  }
  return C                                 # at most H(d) * optimum
}

matching_vertex_cover(edges) {
  C <- {}
  for each edge (u, v): if u and v are not in C then add both to C
  return C                                 # at most 2 * optimum
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Draw a random graph and compare the cover from a maximal matching
with the smallest cover, found by an exponential search. Below, draw a
random set system and compare greedy with the best choice of sets.</p>
'''
demo_js = ESC + r'''

function apGraph() {
    const n = 12, P = Array.from({ length: n }, (_, i) => [200 + 150 * Math.cos(2 * Math.PI * i / n), 170 + 140 * Math.sin(2 * Math.PI * i / n)]), edges = [];
    for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) if (Math.random() < 0.22) edges.push([u, v]);
    edges.sort(() => Math.random() - 0.5);
    const a = matchingVertexCover(n, edges), o = exactVertexCover(n, edges), A = new Set(a), O = new Set(o);
    const matched = new Set(); for (let k = 0; k < a.length; k += 2) matched.add(a[k] + ',' + a[k + 1]);
    let svg = '<svg viewBox="0 0 400 340" width="400" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="a random graph with two vertex covers">';
    edges.forEach(([u, v]) => { const m = matched.has(u + ',' + v) || matched.has(v + ',' + u); svg += '<line x1="' + P[u][0] + '" y1="' + P[u][1] + '" x2="' + P[v][0] + '" y2="' + P[v][1] + '" stroke="' + (m ? 'red' : '#999999') + '" stroke-width="' + (m ? 3 : 1) + '"/>'; });
    P.forEach(([x, y], v) => svg += '<circle cx="' + x + '" cy="' + y + '" r="13" fill="' + (A.has(v) ? '#dde6ff' : 'white') + '" stroke="' + (O.has(v) ? 'darkorange' : 'black') + '" stroke-width="' + (O.has(v) ? 3 : 1) + '"/><text x="' + x + '" y="' + (y + 5) + '" text-anchor="middle" font-size="12">' + v + '</text>');
    document.getElementById('apg').innerHTML = svg + '</svg><p>' + edges.length + ' edges. The matching gives a cover of <b>' + a.length + '</b> vertices (blue, from the red edges); the smallest has <b>' + o.length + '</b> (orange rings): a ratio of ' + (o.length ? (a.length / o.length).toFixed(2) : '–') + '.</p>';
}
function apSets() {
    const ne = 16, m = 12, sets = Array.from({ length: m }, () => [...new Set(Array.from({ length: 2 + Math.floor(Math.random() * 5) }, () => Math.floor(Math.random() * ne)))].sort((a, b) => a - b));
    for (let e = 0; e < ne; e++) if (!sets.some(s => s.includes(e))) sets[Math.floor(Math.random() * m)].push(e);
    const g = greedySetCover(ne, sets), o = exactSetCover(ne, sets), d = Math.max(...sets.map(s => s.length));
    const rows = sets.map((s, i) => '<tr><td>S' + i + '</td><td style="font-family: monospace;">' + s.join(' ') + '</td><td>' + (g.includes(i) ? 'greedy #' + (g.indexOf(i) + 1) : '') + '</td><td>' + (o.includes(i) ? 'best' : '') + '</td></tr>').join('');
    document.getElementById('aps').innerHTML = '<table class="trace"><tr><th>set</th><th>elements</th><th>greedy</th><th>optimal</th></tr>' + rows + '</table><p>Greedy uses <b>' + g.length + '</b> sets, the optimum <b>' + o.length + '</b>; the guarantee is H(' + d + ') = ' + harmonic(d).toFixed(2) + ' times the optimum, here ' + (harmonic(d) * o.length).toFixed(1) + ' sets.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <button onClick="apGraph()">Random graph</button>
  <div id="apg"></div>
  <button onClick="apSets()">Random sets</button>
  <div id="aps"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/S0022-0000(74)80044-9">Approximation Algorithms for Combinatorial Problems</a> - Johnson (1974), the greedy bound for set cover.</li>',
 '<li><a rel="external" href="https://doi.org/10.1287/moor.4.3.233">A Greedy Heuristic for the Set-Covering Problem</a> - Chvátal (1979), the weighted version.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/285055.285059">A Threshold of ln n for Approximating Set Cover</a> - Feige (1998), why greedy is essentially optimal.</li>',
 '<li><a href="../hopcroft-karp/index.html">Hopcroft-Karp Matching</a> - in bipartite graphs, a maximum matching gives the exact minimum vertex cover.</li>',
]
page('approximation-algorithms/index.html', 'Set Cover and Vertex Cover Approximations', body, 'cores/approximation-algorithms.js', demo_js, demo_html, 'apGraph(); apSets();', further)

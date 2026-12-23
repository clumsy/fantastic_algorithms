import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A postman has to walk down every street of his district and come home
again. He would like to walk no street twice, but that is rarely possible.
Which streets should he repeat?</p>
<p>That is the Chinese postman problem: find the shortest closed walk
through a connected graph that travels along every edge at least once. A
snowplough and a robot inspecting every pipe in a network face it too.
Meigu Guan (Mei-Ko Kwan) posed and studied it in 1960, and the name was
coined in his honour at the U.S. National Bureau of Standards. Edmonds
and Johnson gave the polynomial algorithm in 1973. It looks like the
travelling salesman problem, which is NP-hard, but asking for every edge
instead of every vertex makes it easy. I like it because the answer is
a chain of three classic algorithms: shortest paths, weighted matching
and Euler tours.</p>

<h3 id="odd-vertices">Odd Vertices</h3>
<p>Euler's theorem settles the easy case: a connected graph has a closed
walk using every edge exactly once exactly when every vertex has even
degree, and <a href="../eulerian-tour/index.html">Eulerian Tours</a> builds it. Then that tour is the answer, and its
length is the total weight. Otherwise some edges must be walked twice.
Walking an edge again is like adding a parallel copy of it, and the walk
must then be an Eulerian tour of the graph with the copies, so the copies
must make every degree even.</p>
<p>The odd-degree vertices come in an even number, since the degrees add
up to twice the number of edges. Copies that fix their parity can always
be split into paths, each joining two odd vertices, plus cycles that can
be dropped without making anything odd again. So the cheapest fix
pairs the odd vertices up and copies a shortest path between each pair,
and the best pairing is a <em>minimum weight perfect matching</em> on
the odd vertices, with shortest-path distances as weights. In this
graph every vertex has degree $3$:</p>
<img src="img/k4.svg" alt="the complete graph on a, b, c, d with weights ab = cd = 1, ac = bd = 3, ad = bc = 4; all four vertices are odd; the cheapest pairing, a with b and c with d, costs 2, and the walk costs 16 + 2 = 18" style="display: block; width: 85%; margin: 2em auto;"/>
<p>Of the three pairings, $a$-$b$ with $c$-$d$ costs $1 + 1 = 2$, against $6$ and $8$ for the others. So the
postman walks $ab$ and $cd$ twice, for $16 + 2 = 18$ in all.</p>

<h3 id="the-algorithm">The Algorithm</h3>
<p>Compute shortest paths between all vertices, here by Floyd-Warshall
in $O(V^3)$, keeping the next step of each path. Find a minimum weight
perfect matching of the odd vertices on the complete graph of their
distances. <a href="../weighted-matching/index.html">Maximum Weight Matching (Weighted Blossom)</a> finds maximum weight matchings, so the demo gives each pair the
weight $C - d$ for a $C$ larger than the sum of all distances: then a
perfect matching always outweighs a smaller one, and among perfect
matchings the lightest wins. Add a copy of each matched pair's shortest
path, and find an Eulerian tour of the result with Hierholzer's
algorithm. In an optimal answer no edge is copied twice. If two chosen
paths share an edge, which can happen with zero-weight ties, removing
both copies keeps every degree even and costs nothing, so the code adds
each edge at most once. In all it takes $O(V^3)$ time.</p>
<p>The demo's code agreed with a brute-force search over every set of
edges to walk twice on $1{,}500$ random connected graphs with up to $8$
vertices and $13$ edges. Each walk it returned was closed, followed the
graph's edges and covered all of them. On a random graph with $300$
vertices, $599$ edges and $146$ odd vertices it took $76$ milliseconds in
Node.</p>

<h3 id="variants">Variants</h3>
<p>On a directed graph the same idea works with flow instead of
matching: each vertex with more edges in than out must send its surplus
along shortest paths to vertices with more out than in, which is a flow problem,
<a href="../min-cost-flow/index.html">Minimum-Cost Flow</a>; a walk exists
exactly when the graph is strongly connected. With some edges directed
and some not (the mixed postman), or with each street costing
differently in the two directions (the windy postman), the problem is
NP-hard, and so is the rural postman, who only has to cover some of the
edges.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>postman(G, w) {
  d, next <- all-pairs shortest paths
  T <- vertices of odd degree
  M <- min weight perfect matching
         of T, weight d(s, t)
  H <- G
  for (s, t) in M:
    add a copy of each edge on the
      shortest path s .. t to H
  return <a href="../eulerian-tour/index.html">eulerian_tour</a>(H)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit the weighted edges (one "u v w" per line or
comma-separated) and find the shortest walk. Odd vertices are outlined
in blue, and the copies the postman walks a second time are dashed red.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function cpRandom() {
    const n = 9, out = new Map();
    for (let v = 1; v < n; v++) out.set(Math.floor(Math.random() * v) + ' ' + v, 1 + Math.floor(Math.random() * 9));
    for (let i = 0; i < 6; i++) { const u = Math.floor(Math.random() * n), v = Math.floor(Math.random() * n); if (u !== v) out.set(Math.min(u, v) + ' ' + Math.max(u, v), 1 + Math.floor(Math.random() * 9)); }
    document.getElementById('cpedges').value = [...out].map(([k, w]) => k + ' ' + w).join(', ');
    cpRun();
}
function cpRun() {
    const { names, E } = gdParse(document.getElementById('cpedges').value, true), out = document.getElementById('cpout');
    if (E.some(e => !(e[2] >= 0))) { out.textContent = 'Weights must be numbers, 0 or more.'; return; }
    if (names.length > 60) { out.textContent = 'Too large for the demo: at most 60 vertices.'; return; }
    const edges = E.filter(([u, v]) => u !== v), r = chinesePostman(names.length, edges);
    if (!r) { out.innerHTML = gdDraw(names, edges, { edgeLabel: i => edges[i][2] }) + '<p>The edges are not all connected, so no single walk covers them.</p>'; return; }
    const all = [...edges, ...r.extra.map(i => edges[i])], odd = new Set(r.odd), total = edges.reduce((s, e) => s + e[2], 0);
    out.innerHTML = gdDraw(names, all, { edgeColor: i => i < edges.length ? 'gray' : 'red', edgeDash: i => i >= edges.length, edgeLabel: i => i < edges.length ? all[i][2] : '', nodeStroke: v => odd.has(v) ? 'blue' : 'black' }) +
        '<p>' + r.odd.length + ' odd vertices' + (r.pairs.length ? ', paired ' + r.pairs.map(([s, t]) => escapeHtml(names[s]) + '–' + escapeHtml(names[t])).join(', ') : '') +
        '. Walk of length ' + r.cost + ' (edges ' + total + ' + repeats ' + (r.cost - total) + '): ' + r.walk.map(v => escapeHtml(names[v])).join(' → ') + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="cpedges" rows="3" cols="60">a b 3, b c 2, c d 4, d e 1, e f 2, f a 3, a c 4, d f 3</textarea><br/>
  <button onClick="cpRun()">Find walk</button>
  <button onClick="cpRandom()">Random graph</button>
  <div id="cpout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF01580113">Matching, Euler Tours and the Chinese Postman</a> - Edmonds and Johnson (1973).</li>',
 '<li><a rel="external" href="https://doi.org/10.4171/dms/6/10">Euler, Mei-Ko Kwan, Königsberg, and a Chinese Postman</a> - Grötschel and Yuan (2012), the history.</li>',
 '<li>Graphic Programming Using Odd or Even Points - Kwan (1960), in Acta Mathematica Sinica 10, translated in Chinese Mathematics 1 (1962).</li>',
]
page('chinese-postman/index.html', 'Chinese Postman Problem', body, 'cores/chinese-postman.js', demo_js, demo_html, 'cpRun();', further)

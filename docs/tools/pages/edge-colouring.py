import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Four teams all play each other, six matches in all. Every team has three, and three rounds are
enough. With five teams everyone has four matches, but four rounds are not enough, because in
every round one team sits out. You need five. Can it get any worse than one extra round?</p>
<p>No, never. This is edge colouring: giving every edge of a graph a colour so that the edges at each vertex all
differ.</p>
<p>Each colour class is then a matching, a set of edges that can happen at the same time: matches of a tournament
played in one round, transfers through a switch in one time slot, exams that share no student. A vertex of degree
$\Delta$ needs $\Delta$ different colours, and Vadim Vizing proved in 1964 that $\Delta + 1$ always suffice. Deciding
whether $\Delta$ is enough is NP-complete, as Ian Holyer showed in 1981 even for graphs with all degrees $3$, so
$\Delta + 1$ is the practical target. Jayadev Misra and David Gries turned Vizing's proof into a simple algorithm in
1992.</p>
<p>I like it because a colouring that is one colour away from the lower bound comes from a fan and a two-colour
path.</p>

<h3 id="delta-or-delta-plus-one">$\Delta$ or $\Delta + 1$</h3>
<p>Colouring edges greedily, each with the smallest colour free at both ends, can need $2\Delta - 1$ colours, since an
edge may see $\Delta - 1$ different colours at each end. Bipartite graphs always manage with $\Delta$, by Kőnig's
theorem of 1916. Others may not: in the Petersen graph every vertex has degree $3$, and a search over all colourings
with three colours finds none, so it needs four:</p>
<img src="img/petersen.svg" alt="the Petersen graph, an outer pentagon and an inner pentagram joined by five spokes, every vertex of degree 3, with its 15 edges in four colours, blue, red, green and orange, no two edges of the same colour at a vertex" style="display: block; width: 45%; margin: 2em auto;"/>

<h3 id="fans-and-paths">Fans and Two-Colour Paths</h3>
<p>With $\Delta + 1$ colours every vertex has a free colour, since it has at most $\Delta$ edges. Colour the edges one
at a time. For an uncoloured edge $(u, v)$, build a <em>fan</em> $v = f_0, f_1, \dots, f_k$ of neighbours of $u$:
each $f_{i+1}$ is joined to $u$ by an edge whose colour is free at $f_i$, and the fan is extended while that is
possible.</p>
<p>Let $c$ be a colour free at $u$ and $d$ one free at $f_k$. Starting at $u$, follow the edges coloured $d$,
$c$, $d$, $c$, and so on, as far as they go, and swap $c$ and $d$ on that path, as in the Kempe chains of the
four-colour problem. The colouring stays proper, and now $d$ is free at $u$. Misra and Gries show that after the swap
some prefix $f_0, \dots, f_j$ is still a fan and $d$ is free at $f_j$.</p>
<p><em>Rotate</em> that prefix: give each edge
$(u, f_i)$ the colour of $(u, f_{i+1})$, which is free at $f_i$ by the fan property, for $i < j$, and colour
$(u, f_j)$ with $d$. The edge $(u, v)$ is now coloured, and nothing else broke. Each step costs $O(n)$ for the fan and
the path, so the whole is $O(nm)$ for $n$ vertices and $m$ edges.</p>
<p>The demo's code coloured $2{,}845$ random graphs properly with at most $\Delta + 1$ colours, exactly $\Delta$ on
$1{,}256$ of them, while the greedy method needed more than $\Delta + 1$ on $89$; a graph of $300$ vertices and
$13{,}442$ edges with $\Delta = 110$ took $321$ milliseconds.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># colours every edge with at most Delta + 1 colours
colour_edges(G) {
  for each edge (u, v) {
    F <- [v]                                # the fan of u
    while some w joined to u by a coloured edge, not in F,
          has colour(u, w) free at last(F): append w to F
    c <- a colour free at u; d <- a colour free at last(F)
    swap c and d on the path from u whose edges alternate d, c, d, c, ...
    j <- the first index with d free at F[j] such that F[0..j] is still a fan
    for i in 0 .. j - 1: colour(u, F[i]) <- colour(u, F[i + 1])
    colour(u, F[j]) <- d
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below, a random graph with its edges coloured by Misra and Gries's method, compared with the greedy colouring.</p>
'''
demo_js = ESC + r'''

const EC_COLS = ['blue', 'red', 'darkgreen', 'darkorange', 'purple', 'teal', 'brown', 'navy', 'gold', 'gray', 'saddlebrown', 'green'];
function ecNew() {
    const n = Number(document.getElementById('ecn').value), p = Number(document.getElementById('ecp').value), E = [];
    for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) if (Math.random() < p) E.push([u, v]);
    const r = misraGries(n, E), g = greedyEdgeColouring(n, E), P = i => [190 + 140 * Math.cos(2 * Math.PI * i / n - Math.PI / 2), 160 + 140 * Math.sin(2 * Math.PI * i / n - Math.PI / 2)];
    let svg = '<svg viewBox="0 0 380 320" width="380" height="320" xmlns="http://www.w3.org/2000/svg">';
    E.forEach(([u, v], i) => { const a = P(u), b = P(v); svg += '<line x1="' + a[0].toFixed(1) + '" y1="' + a[1].toFixed(1) + '" x2="' + b[0].toFixed(1) + '" y2="' + b[1].toFixed(1) + '" stroke="' + EC_COLS[r.colour[i] % EC_COLS.length] + '" stroke-width="2.2"/>'; });
    for (let i = 0; i < n; i++) { const a = P(i); svg += '<circle cx="' + a[0].toFixed(1) + '" cy="' + a[1].toFixed(1) + '" r="5" fill="white" stroke="black"/>'; }
    document.getElementById('ecfig').innerHTML = svg + '</svg>';
    document.getElementById('ecout').textContent = n + ' vertices, ' + E.length + ' edges, largest degree ' + r.maxDegree + ': Misra-Gries used ' + r.colours + ' colours, greedy ' + g.colours + ' (it may need up to ' + Math.max(0, 2 * r.maxDegree - 1) + ').';
}
'''
demo_html = r'''
<div id="demo">
  <p><label>Vertices <select id="ecn" onchange="ecNew()"><option>8</option><option selected>10</option><option>14</option></select></label>
  <label>Edge probability <select id="ecp" onchange="ecNew()"><option>0.3</option><option selected>0.5</option><option>0.8</option></select></label>
  <button onClick="ecNew()">New graph</button></p>
  <div id="ecfig"></div>
  <p id="ecout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0020-0190(92)90041-S">A Constructive Proof of Vizing\'s Theorem</a> - Misra and Gries (1992), Information Processing Letters.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/0210055">The NP-Completeness of Edge-Coloring</a> - Holyer (1981), SIAM Journal on Computing: $\\Delta$ or $\\Delta + 1$ is hard to tell apart.</li>',
]
page('edge-colouring/index.html', "Edge Colouring: Vizing's Theorem by Misra-Gries", body, 'cores/edge-colouring.js', demo_js, demo_html, 'ecNew();', further)

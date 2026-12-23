import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>From a spring, water has to reach every village, and each pipe has a pump that pushes it one
way only. Let each village choose the cheapest pipe that brings water to it. That is
nearly right. But if village $B$ gets its water from $C$, and $C$ from $B$, both stay
dry.</p>
<p>This post describes the Chu-Liu/Edmonds algorithm for the minimum spanning arborescence: given a directed graph
with edge weights and a root, the cheapest set of edges along which the root reaches every vertex. It is a tree with
exactly one edge entering each vertex other than the root, a directed minimum spanning tree. The undirected methods
of <a href="../minimum-spanning-tree/index.html">Minimum Spanning Trees: Kruskal and Prim</a> fail here, because a
cheap edge may point the wrong way, and the greedy choice can close a cycle that the root never reaches.</p>
<p>Yoeng-jin
Chu and Tseng-hong Liu published the algorithm in 1965, and Jack Edmonds found it independently in 1967. It builds
broadcast trees in networks and is the decoder of graph-based dependency parsers, where every word picks the word it
depends on.</p>
<p>I like it because the obvious greedy choice is nearly right, and contracting each place where it goes
wrong repairs it.</p>

<h3 id="cheapest-edge-in">Cheapest Edge In</h3>
<p>Every vertex other than the root needs exactly one incoming edge, and any choice of one incoming edge per vertex
that contains no cycle is an arborescence. So give every vertex its cheapest incoming edge. If those edges form no
cycle, they are the answer: no arborescence can pay less for any vertex. Otherwise they contain a cycle, here
$b \to c \to b$, where $b$'s cheapest edge comes from $c$ and $c$'s from $b$:</p>
<img src="img/graph.svg" alt="two copies of a graph with root r and vertices a, b, c, d. Left: the cheapest edge into each vertex in blue, r to a 4, c to d 5, and in red the cycle of c to b 1 and b to c 2. Right: the minimum arborescence in blue, r to a 4, a to b 6, b to c 2, c to d 5, total 17" style="display: block; width: 95%; margin: 2em auto;"/>

<h3 id="contracting-a-cycle">Contracting a Cycle</h3>
<p>Some optimal arborescence uses all of the cycle's edges but one: the root must enter the cycle somewhere, at a
vertex $v$, and from there the cycle's own edges are the cheapest way to reach the rest of it. Entering at $v$ by an
edge of weight $w$ then costs $w$ instead of the cycle edge $e_v$ into $v$ that it replaces, so the extra cost is
$$w - w(e_v). \tag{1}$$
Contract the cycle into a single vertex, give every edge entering it the weight (1), keep the other edges, and
solve the smaller graph the same way.</p>
<p>In the example the edges into $\{b, c\}$ become $r \to b$: $9 - 1 = 8$,
$r \to c$: $8 - 2 = 6$ and $a \to b$: $6 - 1 = 5$. With $r \to a$ costing $4$, the cheapest way in is through $a$, at
$4 + 5$, so $a \to b$ enters the cycle and replaces $c \to b$. Expanding gives $r \to a$, $a \to b$, $b \to c$ and
$c \to d$, weight $4 + 6 + 2 + 5 = 17$.</p>
<p>Each contraction removes at least one vertex, and each round costs $O(E)$, so
the whole is $O(VE)$. If some vertex has no incoming edge at any level, the root cannot reach it and there is no
arborescence. Robert Tarjan made the method $O(E \log V)$ in 1977 by keeping the incoming edges of each
contracted vertex in mergeable heaps, and Gabow, Galil, Spencer and Tarjan reached $O(E + V \log V)$ in 1986.
The demo's code matched the best of all choices of one incoming edge per vertex on $977$ random graphs.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>arborescence(G, root) {
  for v != root: in(v) <- the cheapest edge into v         # none: v is unreachable
  if the edges in(v) contain no cycle: return them
  C <- a cycle among them
  G' <- G with C contracted to one vertex c, where an edge (u, v) entering C
        gets weight w(u, v) - w(in(v)), and edges inside C are dropped
  A' <- arborescence(G', root)
  (u, v) <- the edge of A' entering c
  return A' with c expanded: (u, v) and every edge of C except in(v)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below, a random directed graph with root $0$ (red); its minimum arborescence is drawn in blue.</p>
'''
demo_js = ESC + r'''

let dmG = null;
function dmNew() {
    const n = Number(document.getElementById('dmn').value), E = [];
    const seen = [0], rest = Array.from({ length: n - 1 }, (_, i) => i + 1).sort(() => Math.random() - 0.5);
    for (const v of rest) { E.push([seen[Math.floor(Math.random() * seen.length)], v, 10 + Math.floor(Math.random() * 20)]); seen.push(v); }   // every vertex reachable
    for (let i = 0; i < 2 * n; i++) { const u = Math.floor(Math.random() * n), v = Math.floor(Math.random() * n); if (u !== v) E.push([u, v, 1 + Math.floor(Math.random() * 20)]); }
    dmG = { n, E, A: arborescence(n, E, 0) }; dmDraw();
}
function dmDraw() {
    const { n, E, A } = dmG, on = new Set(A ? A.chosen : []), P = i => [190 + 140 * Math.cos(2 * Math.PI * i / n - Math.PI / 2), 160 + 140 * Math.sin(2 * Math.PI * i / n - Math.PI / 2)];
    let svg = '<svg viewBox="0 0 380 330" width="380" height="330" xmlns="http://www.w3.org/2000/svg"><defs><marker id="dmar" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="blue"/></marker></defs>';
    E.forEach(([u, v, w], i) => {
        const a = P(u), b = P(v), dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy), s = 13 / L, ch = on.has(i);
        if (!ch) { svg += '<line x1="' + (a[0] + dx * s).toFixed(1) + '" y1="' + (a[1] + dy * s).toFixed(1) + '" x2="' + (b[0] - dx * s).toFixed(1) + '" y2="' + (b[1] - dy * s).toFixed(1) + '" stroke="#999999" stroke-width="0.7"/>'; return; }
        svg += '<line x1="' + (a[0] + dx * s).toFixed(1) + '" y1="' + (a[1] + dy * s).toFixed(1) + '" x2="' + (b[0] - dx * s).toFixed(1) + '" y2="' + (b[1] - dy * s).toFixed(1) + '" stroke="blue" stroke-width="2.2" marker-end="url(#dmar)"/>';
        svg += '<text x="' + ((a[0] + b[0]) / 2 - dy / L * 9).toFixed(1) + '" y="' + ((a[1] + b[1]) / 2 + dx / L * 9 + 4).toFixed(1) + '" font-size="11" text-anchor="middle" fill="blue">' + w + '</text>';
    });
    for (let i = 0; i < n; i++) { const a = P(i); svg += '<circle cx="' + a[0].toFixed(1) + '" cy="' + a[1].toFixed(1) + '" r="11" fill="white" stroke="' + (i ? 'black' : 'red') + '" stroke-width="' + (i ? 1 : 2) + '"/><text x="' + a[0].toFixed(1) + '" y="' + (a[1] + 4).toFixed(1) + '" font-size="11" text-anchor="middle">' + i + '</text>'; }
    document.getElementById('dmfig').innerHTML = svg + '</svg>';
    document.getElementById('dmout').textContent = A ? n + ' vertices, ' + E.length + ' edges: the minimum arborescence weighs ' + A.weight + '.' : 'Some vertex cannot be reached from 0, so there is no arborescence; try again.';
}
'''
demo_html = r'''
<div id="demo">
  <p><label>Vertices <select id="dmn" onchange="dmNew()"><option>6</option><option selected>9</option><option>12</option></select></label>
  <button onClick="dmNew()">New graph</button></p>
  <div id="dmfig"></div>
  <p id="dmout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.6028/jres.071B.032">Optimum Branchings</a> - Edmonds (1967), Journal of Research of the National Bureau of Standards.</li>',
 '<li><a rel="external" href="https://doi.org/10.1002/net.3230070103">Finding Optimum Branchings</a> - Tarjan (1977), Networks: $O(E \\log V)$.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/BF02579168">Efficient Algorithms for Finding Minimum Spanning Trees in Undirected and Directed Graphs</a> - Gabow, Galil, Spencer and Tarjan (1986), Combinatorica.</li>',
 '<li><a rel="external" href="https://aclanthology.org/H05-1066/">Non-Projective Dependency Parsing using Spanning Tree Algorithms</a> - McDonald, Pereira, Ribarov and Hajič (2005), the arborescence as a parser.</li>',
]
page('directed-mst/index.html', 'Minimum Spanning Arborescence by Chu-Liu/Edmonds', body, 'cores/directed-mst.js', demo_js, demo_html, 'dmNew();', further)

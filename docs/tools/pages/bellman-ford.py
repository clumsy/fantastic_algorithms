import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You change $100$ euros into dollars, those into yen, and the yen back into
euros, and now you have $101$. Once more, and it is $102$. Whoever finds such a
circle has found free money. For a computer that looks for the cheapest way it
is a trap, since going round once more always seems better. How do you notice
it?</p>
<p>This post describes the Bellman-Ford algorithm, which finds shortest
paths from one vertex when some edges have negative weights, and detects
the negative cycles that make shortest paths meaningless.
<a href="../dijkstra/index.html">Dijkstra's Algorithm</a> settles each
vertex for good, which a later negative edge can prove wrong. Bellman-Ford
never settles anything: it relaxes every edge, again and again, $V - 1$
times. That costs $O(VE)$ instead of $O(E \log V)$, but it is correct for
any weights.</p>
<p>Richard Bellman published it in 1958 as an example of dynamic
programming, Lester Ford had it in 1956, and Edward Moore in 1959.
Distance-vector routing protocols such as RIP are this algorithm run by the
routers themselves, and currency arbitrage is a negative cycle.</p>
<p>I like it
because the proof is one sentence about path lengths.</p>

<h3 id="rounds-of-relaxation">Rounds of Relaxation</h3>
<p>Start with $\text{dist}(s) = 0$ and every other distance $\infty$. One
round relaxes every edge $u \to v$ of weight $w$ once, in any order:
$\text{dist}(v) \leftarrow \min(\text{dist}(v), \text{dist}(u) + w)$. After
round $k$, every vertex whose shortest path has at most $k$ edges has its
final distance, because that path's last edge was relaxed after its
predecessor was right. Without negative cycles, a shortest path repeats no
vertex, so it has at most $V - 1$ edges, and $V - 1$ rounds are enough.</p>
<p>In
this example, with the edges relaxed in a fixed order, $z$ gets its final
$-2$ only in round $4$, through $s, y, x, t, z$:</p>
<img src="img/rounds.svg" alt="a directed graph on s, t, x, y, z with weights including -4, -3 and -2, its shortest-path tree in red with final distances s 0, t 2, x 4, y 7, z -2, and a table of the distances after rounds 0 to 5: values change in rounds 1 to 4 and nothing changes in round 5" style="display: block; width: 95%; margin: 2em auto;"/>
<p>Stopping as soon as a round changes nothing is a free speed-up. The
<em>queue</em> version, often called SPFA, goes further: it only relaxes the
edges out of vertices whose distance just changed. On the demo's random
graphs it relaxed $22\%$ as many edges. Its worst case is still $O(VE)$, and
inputs that force it are easy to build.</p>

<h3 id="negative-cycles">Negative Cycles</h3>
<p>If a cycle of negative total weight can be reached from $s$, going round
it again always helps, and the vertices it reaches have no shortest
distance at all, only $-\infty$. Then round $V$ still lowers some distance,
which is the test.</p>
<p>To find the cycle itself, start at a vertex that changed
in round $V$ and follow parent pointers $V$ times. That lands on the cycle,
and following parents from there until the start repeats lists it. The
vertices at $-\infty$ are everything reachable from such a cycle.</p>
<p>Negative cycles have uses. Exchange rates $r_{ij}$ allow arbitrage
exactly when some cycle has $\prod r_{ij} &gt; 1$. With weights
$-\log r_{ij}$ that product is a negative cycle. A system of <em>difference
constraints</em> $x_v - x_u \le w$, common in scheduling, has a solution
exactly when the graph with an edge $u \to v$ of weight $w$ per constraint
has no negative cycle. The distances from an extra source joined to every
vertex by a $0$ edge are then a solution.</p>

<h3 id="potentials">Potentials and Johnson's Algorithm</h3>
<p>Those distances $h$ have another use. Replacing each weight by
$w(u, v) + h(u) - h(v)$ makes every weight non-negative, because
$h(v) \le h(u) + w(u, v)$. It also changes every path from $a$ to $b$ by the
same constant $h(a) - h(b)$, so the shortest paths stay the same. Donald
Johnson's 1977 algorithm finds shortest paths between all pairs this way:
one Bellman-Ford for the potentials, then Dijkstra from every vertex,
$O(VE + V E \log V)$, which beats $O(V^3)$ on sparse graphs.
<a href="../min-cost-flow/index.html">Minimum-Cost Flow</a> keeps exactly
such potentials so that it can use Dijkstra on residual graphs with
negative edges. <a href="../min-mean-cycle/index.html">Karp's Minimum Mean Cycle</a> is a Bellman-Ford recurrence over walks of exactly $k$ edges.</p>
<p>The demo's code matched Floyd-Warshall on $3{,}000$ random graphs with
negative weights, including the $-\infty$ vertices of the $739$ graphs with
a reachable negative cycle. Every cycle it reported had negative total
weight. Its potentials made every weight non-negative whenever no negative
cycle existed.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>bellman_ford(G, s) {
  dist(v) <- infinity for all v; dist(s) <- 0
  repeat V - 1 times {
    for each edge u -> v of weight w:
      if dist(u) + w < dist(v): dist(v) <- dist(u) + w; parent(v) <- u
    stop early if nothing changed
  }
  for each edge u -> v of weight w:
    if dist(u) + w < dist(v): a negative cycle is reachable
       (walk V parents back from v to land on it)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit a weighted directed graph and run Bellman-Ford from a
start, or look for arbitrage in a table of exchange rates.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function bfRun() {
    const { names, E } = gdParse(document.getElementById('bfedges').value, true), out = document.getElementById('bfout');
    if (!names.length || E.some(e => !isFinite(e[2]))) { out.textContent = 'Edges as "from to weight", separated by commas.'; return; }
    const s = Math.max(0, names.indexOf(document.getElementById('bfs').value.trim())), r = bellmanFord(names.length, E, s), mi = minusInfinity(names.length, E, s);
    const onCycle = new Set(), cyc = r.negativeCycle || [];
    for (let i = 0; i < cyc.length; i++) { const a = cyc[i], b = cyc[(i + 1) % cyc.length]; onCycle.add(E.findIndex(([u, v]) => u === a && v === b)); }
    const tree = new Set(); if (!r.negativeCycle) r.parent.forEach((p, v) => { if (p >= 0) tree.add(E.findIndex(([u, x, w]) => u === p && x === v && r.dist[p] + w === r.dist[v])); });
    const label = (x, v) => x + ' ' + (mi[v] === -Infinity ? '−∞' : mi[v] === Infinity ? '∞' : mi[v]);
    out.innerHTML = gdDraw(names.map(label), E, { directed: true, edgeLabel: i => E[i][2], edgeColor: i => onCycle.has(i) ? 'red' : tree.has(i) ? 'blue' : E[i][2] < 0 ? 'darkorange' : 'gray' }) +
        '<p>' + (r.negativeCycle ? 'A negative cycle is reachable: <b>' + cyc.map(v => escapeHtml(names[v])).join(' → ') + ' → ' + escapeHtml(names[cyc[0]]) + '</b> (red), total ' + cyc.reduce((a, v, i) => a + Math.min(...E.filter(([x, y]) => x === v && y === cyc[(i + 1) % cyc.length]).map(e => e[2])), 0) + '; every vertex it reaches is at −∞.' : 'No negative cycle. Shortest paths from ' + escapeHtml(names[s]) + ' in blue, after ' + r.rounds + ' round' + (r.rounds === 1 ? '' : 's') + ' of ' + E.length + ' relaxations, the last one changing nothing; negative edges in orange.') + '</p>';
}
function bfArb() {
    const rows = document.getElementById('bfrates').value.trim().split('\n').map(l => l.trim().split(/\s+/)), out = document.getElementById('bfaout');
    const names = rows[0], rates = rows.slice(1).map(r => r.slice(1).map(Number));
    if (rates.length !== names.length || rates.some(r => r.length !== names.length || r.some(x => !(x > 0)))) { out.textContent = 'A header row of currency names, then one row per currency: its name and its rate to each.'; return; }
    const a = findArbitrage(names, rates);
    out.textContent = a ? 'Arbitrage: ' + a.cycle.join(' → ') + ' → ' + a.cycle[0] + ' turns 1 into ' + a.product.toFixed(4) + '.' : 'No arbitrage: every cycle of exchanges loses or breaks even.';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="bfedges" rows="3" cols="60">t x 5, t y 8, t z -4, x t -2, y x -3, y z 9, z x 7, z s 2, s t 6, s y 7</textarea><br/>
  <label>start <input id="bfs" size="4" value="s"/></label>
  <button onClick="bfRun()">Bellman-Ford</button>
  <button onClick="document.getElementById('bfedges').value='a b 1, b c -2, c a 0, c d 3, d e 1, s a 2';document.getElementById('bfs').value='s';bfRun()">A negative cycle</button>
  <div id="bfout"></div>
  <textarea id="bfrates" rows="4" cols="40">USD EUR GBP JPY
USD 1 0.92 0.79 151
EUR 1.09 1 0.86 165
GBP 1.27 1.17 1 192
JPY 0.0066 0.0061 0.0052 1</textarea><br/>
  <button onClick="bfArb()">Find arbitrage</button>
  <p id="bfaout"></p>
</div>'''
further = [
 '<li>On a Routing Problem - Bellman (1958), Quarterly of Applied Mathematics 16, pages 87-90.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/321992.321993">Efficient Algorithms for Shortest Paths in Sparse Networks</a> - Johnson (1977), the reweighting.</li>',
]
page('bellman-ford/index.html', 'Bellman-Ford and Negative Cycles', body, 'cores/bellman-ford.js', demo_js, demo_html, 'bfRun(); bfArb();', further)

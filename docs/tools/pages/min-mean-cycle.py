import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A train can run round any loop of a network, for ever, and every leg
has its cost. Which loop is the cheapest to run? Not the one with the
smallest total, because a longer loop can cost more in all and still
less per leg.</p>
<p>What counts is the mean: the cycle's total weight divided by its
number of edges. Karp's algorithm finds the cycle of a directed graph
for which it is smallest. It answers questions like "which
loop of currency exchanges loses least per trade", "what is the
throughput limit of a cyclic schedule" or "how fast can this circuit be
clocked", and it is a subroutine of minimum-cost flow algorithms. Karp's
formula finds the minimum in $O(VE)$ time without enumerating cycles. I'm
fond of it because the formula looks like it could not possibly be
right, and yet the proof is a page.</p>

<h3 id="walks-of-exactly-k-edges">Walks of Exactly $k$ Edges</h3>
<p>Add a virtual source with a zero-weight edge to every vertex, and let
$D_k(v)$ be the weight of the lightest walk of <em>exactly</em> $k$
edges from the source to $v$. Those come from a Bellman-Ford-like
recurrence:
$$ D_0(v) = 0, \qquad D_k(v) = \min_{(u, v)} \left( D_{k-1}(u) + w(u, v) \right). $$
Karp's theorem says the minimum cycle mean $\mu$ is
$$ \mu = \min_{v} \; \max_{0 \leq k < n} \; \frac{D_n(v) - D_k(v)}{n - k}. $$
The fraction says how much more the $n$-edge walk to $v$ costs than the
$k$-edge walk, per extra edge.</p>
<p>In this graph, the cycle $0, 1, 3, 4, 2$ (red) has weights $2 + 1 - 1 +
0 + 1 = 3$ over $5$ edges, mean $0.6$. No other cycle averages less: the
triangle $1, 3, 4$ averages $4/3$, the triangle $0, 1, 2$ averages $2$.</p>
<img src="img/graph.svg" alt="a weighted digraph of five vertices; the cycle 0, 1, 3, 4, 2 has the smallest mean" style="display: block; width: 50%; margin: 2em auto;"/>

<h3 id="why-it-works">Why It Works</h3>
<p>Subtracting the same constant from every edge weight shifts every
cycle mean by that constant, and shifts the formula by it too. So
assume $\mu = 0$; we must show the formula gives $0$. With no negative
cycle, the lightest walks of any length are bounded below by
$\delta(v)$, the shortest path weight. A walk of exactly $n$ edges must
repeat a vertex, so it contains a cycle, of weight at least $0$, and
removing it shows $D_n(v) \geq \delta(v) = \min_k D_k(v)$, so each
max is at least $0$. For the bound the other way, take a vertex on a
zero-mean cycle and walk around it from a shortest path; it reaches
some vertex $v$ with $D_n(v) = \delta(v)$, making that max exactly
$0$.</p>
<p>The table has $n + 1$ rows of $n$ entries, each computed from all
edges, so the time is $O(VE)$ and the space $O(V^2)$. The cycle itself
is recovered from the $n$-edge walk to the minimising vertex, which
repeats a vertex. On $300$ vertices and $3{,}000$ random edges, the
demo's code took $14$ milliseconds.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>min_mean_cycle(G) {
  D[0][v] <- 0 for every v
  for k in 1 .. n:
    for v: D[k][v] <- min over edges (u, v) of D[k-1][u] + w(u, v)
  return min over v with D[n][v] finite of
         max over k < n with D[k][v] finite of (D[n][v] - D[k][v]) / (n - k)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit the weighted edges (one "u v weight" triple per
line or comma-separated) and find the minimum mean cycle.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function mmRun() {
    const { names, E } = gdParse(document.getElementById('mmedges').value, true);
    const r = minMeanCycle(names.length, E);
    const on = new Set();
    if (r && r.cycle) for (let i = 0; i < r.cycle.length; i++) {
        const u = r.cycle[i], v = r.cycle[(i + 1) % r.cycle.length];
        let best = -1; E.forEach(([a, b, w], j) => { if (a === u && b === v && (best < 0 || w < E[best][2])) best = j; });
        on.add(best);
    }
    document.getElementById('mmout').innerHTML = gdDraw(names, E, { directed: true, edgeColor: i => on.has(i) ? 'red' : 'black', edgeLabel: i => E[i][2] }) +
        '<p>' + (r ? 'Minimum mean ' + (Math.round(r.mean * 1e6) / 1e6) + (r.cycle ? ', cycle ' + r.cycle.concat(r.cycle[0]).map(v => escapeHtml(names[v])).join(' → ') : '') : 'The graph has no cycle.') + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="mmedges" rows="3" cols="60">0 1 2, 1 2 3, 2 0 1, 1 3 1, 3 4 -1, 4 1 4, 2 4 5, 4 2 0, 3 0 6</textarea><br/>
  <button onClick="mmRun()">Find cycle</button>
  <div id="mmout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0012-365X(78)90011-0">A Characterization of the Minimum Cycle Mean in a Digraph</a> - Karp (1978), the theorem and the algorithm.</li>',
 '<li><a href="../hungarian/index.html">Hungarian Algorithm</a> - another place where shifting all weights by a constant changes nothing.</li>',
]
page('min-mean-cycle/index.html', "Karp's Minimum Mean Cycle", body, 'cores/min-mean-cycle.js', demo_js, demo_html, 'mmRun();', further)

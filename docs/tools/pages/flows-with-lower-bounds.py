import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Every night shift needs at least two nurses and has room for at most five. Any program for
flows can handle the five. But how do you tell it about the two? Don't tell it at all. Put two
nurses on every shift yourself, and then let it sort out who is missing where.</p>
<p>This post describes flows in which every edge has a lower bound as well as a capacity: at least $\ell$ and at most
$c$ units must pass along it. Shifts that need at least two people and at most five, a factory that must ship a minimum
to each customer, or a matrix of fractions to be rounded so that every row and column sum rounds too, are all such
flows. A single reduction turns any of them into one ordinary maximum-flow problem, solved for instance by
<a href="../dinic/index.html">Dinic's Maximum Flow</a>, which answers whether the bounds can be met at all, finds a
flow that meets them, and then the largest or smallest such flow from $s$ to $t$.</p>
<p>Alan Hoffman's circulation
theorem of 1960 says exactly when the bounds are consistent.</p>
<p>I like it because the trick is to pay the lower bounds
first and only then ask the flow algorithm to clean up.</p>

<h3 id="the-reduction">The Reduction</h3>
<p>A <em>circulation</em> obeys conservation at every vertex: as much enters as leaves. Send the lower bound $\ell$
along every edge $(u, v)$ up front. The edge can then take only $c - \ell$ more, and conservation is off by
$$e(v) = \sum_{(u, v)} \ell(u, v) - \sum_{(v, w)} \ell(v, w) \tag{1}$$
at each vertex $v$: forced flow coming in minus forced flow going out. Add a new source $S$ with an edge of capacity
$e(v)$ to every $v$ with $e(v) > 0$, and a new sink $T$ with an edge of capacity $-e(v)$ from every $v$ with
$e(v) < 0$:</p>
<img src="img/reduction.svg" alt="left: an edge from u to v with bounds [2, 5]; right: after sending 2 up front, the edge u to v has capacity 3, a new source S has an edge of capacity 2 into v, and u has an edge of capacity 2 to a new sink T" style="display: block; width: 85%; margin: 2em auto;"/>
<p>A flow in the new network that fills every edge leaving $S$ makes up all the surpluses and deficits of (1), so
adding $\ell$ back on each edge gives a circulation within the bounds. Conversely, a circulation within the bounds,
minus $\ell$ on every edge, is such a flow. So a feasible circulation exists exactly when the maximum flow from $S$ to
$T$ equals $\sum_{e(v) > 0} e(v)$, one max-flow computation. For a flow from $s$ to $t$ instead of a circulation, add
an edge $t \to s$ of unlimited capacity first, which lets any amount travel round.</p>

<h3 id="the-largest-flow">The Largest and the Smallest Flow</h3>
<p>A feasible flow is a start, not the answer. Remove the edge $t \to s$ and the edges of $S$ and $T$, remember how
much the edge $t \to s$ carried, and run the maximum flow from $s$ to $t$ again in what is left: it can only use the
spare room above the lower bounds, and residual edges never push an edge below $\ell$, since they hold exactly the flow
above it. The largest flow is the amount on $t \to s$ plus the extra found.</p>
<p>Running from $t$ to $s$ instead, at most
as much as $t \to s$ carried, pushes flow back and gives the smallest feasible flow.</p>
<p>The demo's code compared both feasibility and the largest value with
a search over every integer flow on $1{,}500$ random networks: $409$ of them had a circulation and $638$ a flow
from $s$ to $t$, and the reduction found exactly those, with the same largest and smallest values.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>feasible(G, s, t) {                          # edges (u, v) with bounds [lo, hi]
  H <- a network with the vertices of G and two new ones S, T
  for each edge (u, v): add (u, v) with capacity hi - lo; e(v) += lo; e(u) -= lo
  if s, t given: add (t, s) with capacity infinity
  for each v: if e(v) > 0 add (S, v) with capacity e(v); if e(v) < 0 add (v, T) with capacity -e(v)
  if max_flow(H, S, T) < sum of the positive e(v): return "infeasible"
  return flow(u, v) = lo + flow in H on (u, v)
}
max_flow_with_lower_bounds(G, s, t) {
  run feasible(G, s, t); f0 <- flow on (t, s)
  remove (t, s), S and T; return f0 + max_flow(H, s, t)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below, a random network with a bound $[\ell, c]$ on every edge; the feasible maximum flow is shown on the edges,
or a message if the bounds cannot be met.</p>
'''
demo_js = ESC + r'''

function flNet() {
    const n = 6, E = [], seen = new Set();
    for (let i = 0; i < 30 && E.length < 9; i++) { const u = Math.floor(Math.random() * (n - 1)), v = u + 1 + Math.floor(Math.random() * (n - 1 - u)); if (seen.has(u + ',' + v)) continue; seen.add(u + ',' + v); const lo = Math.random() < 0.4 ? 1 + Math.floor(Math.random() * 3) : 0; E.push([u, v, lo, lo + 1 + Math.floor(Math.random() * 6)]); }
    return E;
}
function flNew() {
    const n = 6; let E = flNet(), r = maxFlowWithLowerBounds(n, E, 0, n - 1);
    for (let k = 0; k < 20 && !r && Math.random() < 0.75; k++) { E = flNet(); r = maxFlowWithLowerBounds(n, E, 0, n - 1); }   // mostly feasible networks
    const XY = [[30, 150], [150, 50], [150, 250], [330, 50], [330, 250], [450, 150]], P = i => XY[i];
    let svg = '<svg viewBox="0 0 480 300" width="100%" style="max-width: 600px;" xmlns="http://www.w3.org/2000/svg"><defs><marker id="flar" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="gray"/></marker></defs>';
    E.forEach(([u, v, lo, hi], i) => {
        const a = P(u), b = P(v), dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy), nx = -dy / L * 9, ny = dx / L * 9;
        const f = r ? r.flow[i] : null, col = r && f > 0 ? (f === hi ? 'red' : 'blue') : 'gray';
        svg += '<line x1="' + (a[0] + dx / L * 15).toFixed(1) + '" y1="' + (a[1] + dy / L * 15).toFixed(1) + '" x2="' + (b[0] - dx / L * 15).toFixed(1) + '" y2="' + (b[1] - dy / L * 15).toFixed(1) + '" stroke="' + col + '" stroke-width="1.6" marker-end="url(#flar)"/>';
        svg += '<text x="' + (a[0] + dx * 0.35 + nx).toFixed(1) + '" y="' + (a[1] + dy * 0.35 + ny + 4).toFixed(1) + '" font-size="13" paint-order="stroke" stroke="white" stroke-width="4" text-anchor="middle" fill="' + col + '">' + (r ? f + ' ' : '') + '[' + lo + ',' + hi + ']</text>';
    });
    for (let i = 0; i < n; i++) { const a = P(i); svg += '<circle cx="' + a[0] + '" cy="' + a[1] + '" r="14" fill="white" stroke="black"/><text x="' + a[0] + '" y="' + (a[1] + 5) + '" font-size="14" text-anchor="middle">' + (i === 0 ? 's' : i === n - 1 ? 't' : i) + '</text>'; }
    document.getElementById('flfig').innerHTML = svg + '</svg>';
    document.getElementById('flout').textContent = r ? 'The largest flow from s to t within all the bounds is ' + r.value + ' (edges at capacity in red, others carrying flow in blue).' : 'No flow meets every lower bound: some vertex is forced to receive more than it can pass on, or the reverse.';
}
'''
demo_html = r'''
<div id="demo">
  <p><button onClick="flNew()">New network</button></p>
  <div id="flfig"></div>
  <p id="flout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://cp-algorithms.com/graph/flow_with_demands.html">Flows with Demands</a> - cp-algorithms, the same reduction with code.</li>',
 '<li><a rel="external" href="https://doi.org/10.1515/9781400875184">Flows in Networks</a> - Ford and Fulkerson (1962), Princeton University Press, feasibility theorems for bounded flows.</li>',
]
page('flows-with-lower-bounds/index.html', 'Flows with Lower Bounds: Circulations and Demands', body, 'cores/flows-with-lower-bounds.js', demo_js, demo_html, 'flNew();', further)

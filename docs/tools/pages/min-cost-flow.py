import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You have goods to ship and several roads, each with a price and a
limit. The first batch takes the cheapest route. The second finds one of
those roads full. Should the first have gone another way? The method here
lets you change your mind later, and charges you exactly the
difference.</p>
<p>The problem is minimum-cost flow: send a given amount of flow
from a source to a sink through a network whose edges have capacities
and a cost per unit, as cheaply as possible. The <em>successive shortest
paths</em> algorithm repeatedly sends flow along the cheapest path that
still has room, with costs of reverse edges negated so that earlier
choices can be undone. Shipping goods from factories to shops, assigning
workers to jobs, and scheduling with time windows are minimum-cost flow
problems, and so are the assignment problem and shortest paths as
special cases. I'm fond of it because one rule, always take the
cheapest remaining path, is enough, once you allow taking flow back.</p>

<h3 id="cheapest-paths-first">Cheapest Paths First</h3>
<p>Keep the <em>residual network</em>: an edge with spare capacity can
carry more at its cost, and an edge that carries flow can give it back,
which saves its cost, so it appears reversed with the cost negated. Find
the cheapest path from source to sink in the residual network, push as
much as the path allows, and repeat until the required amount is sent or
no path is left. Here $4$ units go from $s$ to $t$:</p>
<img src="img/network.svg" alt="a five-vertex network s, a, b, c, t; edges labelled with flow, capacity and cost; sending 4 units costs 25" style="display: block; width: 75%; margin: 2em auto;"/>
<p>Here is the refund at work. Five roads carry one unit each:
$s \to a$, $a \to b$ and $b \to t$ cost $1$, and $s \to b$ and $a \to t$
cost $5$. The first unit goes $s, a, b, t$ for $3$. The second goes
$s \to b$ for $5$, then backwards along $a \to b$, which refunds $1$, and
on by $a \to t$ for $5$: $9$ in all. Together that is $12$. In effect one
unit now travels $s, a, t$ and the other $s, b, t$, which also costs
$6 + 6 = 12$, and nothing cheaper is possible.</p>
<p>A flow is of minimum cost for its amount exactly when its residual
network has no cycle of negative cost, a certificate that is easy to
check. The empty flow has none, and pushing along a shortest path never
creates one, so the flow after each step is the cheapest way to send
that much. With
integer capacities each push is a whole number, so the algorithm makes
at most $F$ pushes for a flow of $F$ units.</p>

<h3 id="potentials">Potentials</h3>
<p>Reverse edges have negative costs, which rules out Dijkstra's
algorithm. Johnson's trick fixes that: keep a potential $\pi(v)$ for
every vertex, the distance from the source found in the previous round,
and use the reduced cost $c(u, v) + \pi(u) - \pi(v)$, which is never
negative on an edge with room. Every path from $s$ to $t$ changes by the
same constant, $\pi(s) - \pi(t)$, so the cheapest path is the same, and
each round is one Dijkstra run, $O(V^2)$ with an array or $O(E \log V)$
with a heap. On a $60 \times 60$ assignment problem the demo's code needed
exactly $60$ shortest paths, one per worker.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>min_cost_flow(G, s, t, F) {
  pi(v) <- 0 for all v; flow <- 0; cost <- 0
  while flow < F {
    d <- Dijkstra from s in the residual network, with costs c(u, v) + pi(u) - pi(v)
    if t is unreachable then stop
    pi(v) <- pi(v) + d(v)                 # now the reduced costs stay non-negative
    P <- the shortest path; push <- min(F - flow, smallest residual capacity on P)
    send push along P: cost <- cost + push * (pi(t) - pi(s)); flow <- flow + push
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through the cheapest paths on the network above, sending as many
units as you choose. Below, solve a random assignment problem as a
flow.</p>
'''
demo_js = ESC + r'''

const MC_CODE = ['pi <- 0; flow <- 0', 'd <- shortest paths from s with reduced costs; pi <- pi + d', 'push along the cheapest path as much as it allows', 'no path left, or the amount is sent'];
const MC_N = ['s', 'a', 'b', 'c', 't'], MC_P = [[50, 120], [200, 40], [200, 200], [360, 120], [500, 120]];
const MC_E = [[0, 1, 3, 1], [0, 2, 2, 4], [1, 2, 2, 1], [1, 3, 2, 5], [2, 3, 3, 1], [2, 4, 1, 6], [3, 4, 4, 2]];
let mcPlayer = null;
function mcDraw(f) {
    const on = new Set(f.path || []);
    let svg = '<svg viewBox="0 0 560 240" width="560" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the network and its flow">';
    svg += '<defs><marker id="mcarrow" viewBox="0 0 10 10" refX="10" refY="5" markerUnits="userSpaceOnUse" markerWidth="10" markerHeight="10" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="gray"/></marker></defs>';
    MC_E.forEach(([u, v, c, w], k) => {
        const [x1, y1] = MC_P[u], [x2, y2] = MC_P[v], L = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / L, uy = (y2 - y1) / L, fl = f.flows[k], hot = on.has(k);
        let nx = -uy, ny = ux; if (ny > 0 || (ny === 0 && nx > 0)) { nx = -nx; ny = -ny; }
        svg += '<line x1="' + (x1 + 18 * ux) + '" y1="' + (y1 + 18 * uy) + '" x2="' + (x2 - 19 * ux) + '" y2="' + (y2 - 19 * uy) + '" stroke="' + (hot ? 'darkorange' : fl ? 'red' : 'gray') + '" stroke-width="' + (1 + fl) + '" marker-end="url(#mcarrow)"/>';
        svg += '<text x="' + ((x1 + x2) / 2 + 16 * nx) + '" y="' + ((y1 + y2) / 2 + 16 * ny + 4) + '" text-anchor="middle" font-size="11" fill="' + (fl ? 'red' : 'gray') + '">' + fl + '/' + c + ', $' + w + '</text>';
    });
    MC_P.forEach(([x, y], v) => svg += '<circle cx="' + x + '" cy="' + y + '" r="17" fill="white" stroke="black"/><text x="' + x + '" y="' + (y + 5) + '" text-anchor="middle" font-size="14" font-style="italic">' + MC_N[v] + '</text>');
    return svg + '</svg>';
}
function mcRun() {
    const want = Math.max(1, parseInt(document.getElementById('mcf').value, 10) || 1), F = new MinCostFlow(5), ids = MC_E.map(([u, v, c, w]) => F.addEdge(u, v, c, w));
    const flows = () => ids.map(e => F.flowOn(e)), edgeOf = new Map(ids.map((e, k) => [e, k]));
    const frames = [{ line: 0, flows: flows(), note: 'no flow yet; send up to ' + want + ' units' }];
    const r = F.run(0, 4, want, p => {
        const path = p.edges.map(e => edgeOf.has(e) ? edgeOf.get(e) : edgeOf.get(e ^ 1)), names = [0].concat(p.edges.map(e => F.to[e])).map(v => MC_N[v]).join('');
        frames.push({ line: 1, flows: frames[frames.length - 1].flows, path, note: 'the cheapest path with room is ' + names + ', at $' + p.unitCost + ' per unit' + (p.edges.some(e => !edgeOf.has(e)) ? ', taking back flow on a reversed edge' : '') });
        frames.push({ line: 2, flows: flows(), path, note: 'push ' + p.push + ' unit' + (p.push > 1 ? 's' : '') + ': ' + p.flow + ' sent so far for $' + p.cost });
    });
    frames.push({ line: 3, flows: flows(), note: r.flow < want ? 'no path is left: at most ' + r.flow + ' units fit, for $' + r.cost : r.flow + ' units sent for $' + r.cost + ', the least possible' });
    if (!mcPlayer) mcPlayer = new Player(document.getElementById('mcplayer'), { code: MC_CODE, frames: [], draw: mcDraw });
    mcPlayer.load(frames);
    mcPlayer.go(1e9);
}
function mcAssign() {
    const n = 6, c = Array.from({ length: n }, () => Array.from({ length: n }, () => 1 + Math.floor(Math.random() * 20))), r = assignmentByFlow(c), m = new Map(r.match.map(([i, j]) => [i, j]));
    document.getElementById('mcaout').innerHTML = '<table class="trace"><tr><th></th>' + c.map((_, j) => '<th>job ' + (j + 1) + '</th>').join('') + '</tr>' + c.map((row, i) => '<tr><td>worker ' + (i + 1) + '</td>' + row.map((x, j) => '<td' + (m.get(i) === j ? ' style="color: red; font-weight: bold;"' : '') + '>' + x + '</td>').join('') + '</tr>').join('') + '</table><p>Minimum total cost <b>' + r.cost + '</b> (red), from ' + n + ' shortest paths in a network of ' + (2 * n + 2) + ' vertices.</p>';
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <label>units to send <input type="number" id="mcf" value="4" min="1" max="10" style="width: 4em;" oninput="mcRun()" /></label>
  <div id="mcplayer"></div>
  <button onClick="mcAssign()">Random assignment</button>
  <div id="mcaout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/321694.321699">Theoretical Improvements in Algorithmic Efficiency for Network Flow Problems</a> - Edmonds and Karp (1972), shortest augmenting paths with potentials.</li>',
 '<li><a rel="external" href="https://cp-algorithms.com/graph/min_cost_flow.html">Minimum-cost flow</a> - cp-algorithms, successive shortest paths in code.</li>',
 '<li><a href="../hungarian/index.html">Hungarian Algorithm</a> - the assignment problem by potentials directly.</li>',
 '<li><a href="../dinic/index.html">Dinic\'s Maximum Flow</a> - the maximum flow, without costs.</li>',
]
page('min-cost-flow/index.html', 'Minimum-Cost Flow', body, 'cores/min-cost-flow.js', demo_js, demo_html, 'mcRun(); mcAssign();', further)

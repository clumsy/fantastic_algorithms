import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Most maximum-flow methods look for a whole path from the source to the
sink. Water doesn't do that. A drop only notices whether the next place is
lower, and it gets to the sea all the same.</p>
<p>The push-relabel algorithm of Goldberg and Tarjan (1988) finds a maximum
flow like that. The augmenting-path methods, Ford-Fulkerson,
Edmonds-Karp and <a href="../dinic/index.html">Dinic's Maximum Flow</a>, always keep a
valid flow and improve it along whole paths from source to sink.
Push-relabel works locally instead. It floods the network from the
source, lets vertices hold more flow than they pass on, and moves that
excess one edge at a time, downhill according to a height function, until
everything that can reach the sink has, and the rest has drained back.
The FIFO version shown here runs in $O(V^3)$, and with the global and
gap heuristics push-relabel is among the fastest maximum flow methods in
practice. It is used for image segmentation with graph cuts, in
bipartite matching at scale, and in network design. I like it because
water running downhill is a good enough rule to find a maximum flow.</p>

<h3 id="preflows-and-heights">Preflows and Heights</h3>
<p>A <em>preflow</em> respects every edge capacity, but a vertex may
receive more than it sends: the difference is its <em>excess</em>. Each
vertex has a height $h$. The source starts at height $V$, everything else
at $0$, and the source pushes as much as each of its edges can take.
Then, while some vertex $u$ other than the source and sink has excess:</p>
<ul>
<li><b>Push</b> along a residual edge $u \to v$ with $h(u) = h(v) + 1$:
send $\min(\text{excess}(u), \text{residual capacity})$.</li>
<li><b>Relabel</b> if no such edge exists: set $h(u)$ to one more than the
lowest height among its residual neighbours.</li>
</ul>
<p>Pushes only go one level down, and heights never decrease, which
keeps an invariant: no residual edge drops by more than one level. Since
the source is $V$ levels above the sink and a simple path has at most
$V - 1$ edges, no residual path leads from source to sink at any time.
When no vertex has excess, the preflow is a flow, and a flow with no
augmenting path is maximum. Excess that cannot reach the sink keeps
being relabelled until it rises above $V$ and flows back to the
source.</p>
<p>Take the smallest case, $s \to a$ with room for $5$ and $a \to t$ with
room for $3$. The source stands at height $3$ and sends $5$ to $a$. Raise
$a$ to $1$, and $3$ units run down to $t$. Two are left, and the only way
out is back to $s$. So $a$ is raised to $4$, and the two run back. What
has reached $t$ is $3$, the maximum.</p>
<img src="img/heights.svg" alt="a six-vertex network drawn with each vertex at its height on a vertical axis, s at height 6, t at 0; edges labelled flow over capacity, saturated ones red; vertices b and d hold excess 5 and 2; t has received 11 so far" style="display: block; width: 70%; margin: 2em auto;"/>

<h3 id="bounds-and-heuristics">Bounds and Heuristics</h3>
<p>Every height stays below $2V$, so there are $O(V^2)$ relabels.
Pushes that saturate an edge number $O(VE)$, and the non-saturating ones,
which empty a vertex, $O(V^3)$ when vertices are processed in FIFO order,
or $O(V^2 \sqrt E)$ always taking the highest vertex. The
<em>gap heuristic</em> helps a lot in practice: if relabelling empties a
height level $k$ below $V$, no vertex above $k$ can reach the sink any
more, so they can all jump straight above $V$ and start draining back.
The tests check the flow values, flow conservation and the minimum cut
read from the final residual graph against Edmonds-Karp on random
networks.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>push_relabel(G, s, t) {
  h[s] <- V; saturate every edge out of s
  queue <- vertices with excess
  while queue not empty {
    u <- pop(queue)
    while excess[u] > 0 {
      for each residual edge u -> v with h[u] = h[v] + 1: push min(excess[u], residual) to v; enqueue v
      if excess[u] > 0: h[u] <- 1 + min over residual edges u -> v of h[v]   # relabel
    }
  }
  return excess[t]
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through push-relabel on the network above or a random one. Each
step is one push or relabel; vertices are drawn at their current
heights, excess in blue, saturated edges red. The last step shows the
maximum flow and the minimum cut that proves it.</p>
'''
demo_js = ESC + r'''

const PR_CODE = ['saturate every edge out of s', 'push excess one level down along a residual edge', 'no edge goes one level down: relabel', 'no excess left: the flow is maximum'];
let prPlayer = null, prG = null;
function prDraw(f) {
    const { n, E, X, names } = prG, maxH = Math.max(2 * n, ...f.h.filter(x => x < 4 * n)), Y = v => 270 - Math.min(f.h[v], maxH) * (250 / maxH);
    let svg = '<svg viewBox="0 0 480 300" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the network at the current heights">';
    for (let k = 0; k <= maxH; k += Math.max(1, Math.floor(maxH / 6))) svg += '<line x1="20" y1="' + (270 - k * 250 / maxH) + '" x2="460" y2="' + (270 - k * 250 / maxH) + '" stroke="#999999" stroke-opacity="0.2"/><text x="12" y="' + (274 - k * 250 / maxH) + '" font-size="9" fill="gray">' + k + '</text>';
    E.forEach(([u, v, c], i) => {
        const x1 = X[u], y1 = Y(u), x2 = X[v], y2 = Y(v), L = Math.hypot(x2 - x1, y2 - y1) || 1, ux = (x2 - x1) / L, uy = (y2 - y1) / L, fl = f.flow[i];
        const col = f.cut ? (f.cut[u] && !f.cut[v] ? 'red' : '#999999') : fl === c ? 'red' : fl ? 'black' : '#999999';
        svg += '<line x1="' + (x1 + 12 * ux) + '" y1="' + (y1 + 12 * uy) + '" x2="' + (x2 - 12 * ux) + '" y2="' + (y2 - 12 * uy) + '" stroke="' + col + '" stroke-width="' + (fl ? 1.8 : 1) + '"' + (f.cut && f.cut[u] && !f.cut[v] ? ' stroke-dasharray="5,3"' : '') + '/>';
        svg += '<circle cx="' + (x2 - 13 * ux) + '" cy="' + (y2 - 13 * uy) + '" r="2.2" fill="' + col + '"/>';
        svg += '<text x="' + ((x1 + x2) / 2 + 9 * uy) + '" y="' + ((y1 + y2) / 2 - 9 * ux + 3) + '" text-anchor="middle" font-size="9" fill="gray">' + fl + '/' + c + '</text>';
    });
    for (let v = 0; v < n; v++) {
        const hot = v === f.u;
        svg += '<circle cx="' + X[v] + '" cy="' + Y(v) + '" r="11" fill="' + (f.ex[v] > 0 && v !== 0 && v !== n - 1 ? '#dde6ff' : 'white') + '" stroke="' + (hot ? 'red' : 'black') + '" stroke-width="' + (hot ? 2 : 1) + '"/><text x="' + X[v] + '" y="' + (Y(v) + 4) + '" text-anchor="middle" font-size="11">' + names[v] + '</text>';
        if (f.ex[v] > 0 && v !== 0 && v !== n - 1) svg += '<text x="' + (X[v] + 14) + '" y="' + (Y(v) - 9) + '" font-size="11" fill="blue">' + f.ex[v] + '</text>';
    }
    return svg + '</svg>';
}
function prLoad(g) {
    prG = g;
    const { n, E, names } = g, frames = [];
    let first = true;
    const res = pushRelabel(n, E, 0, n - 1, st => {
        if (st.kind === 'push') frames.push({ line: first && st.u === 0 ? 0 : 1, u: st.u, h: st.h, ex: st.ex, flow: st.flow, note: 'push ' + st.amount + ' from ' + names[st.u] + ' to ' + names[st.v] });
        else { first = false; frames.push({ line: 2, u: st.u, h: st.h, ex: st.ex, flow: st.flow, note: 'relabel ' + names[st.u] + ': height ' + st.from + ' to ' + st.h[st.u] }); }
        if (st.kind === 'push' && st.u !== 0) first = false;
    });
    const last = frames[frames.length - 1] || { h: new Array(n).fill(0), ex: new Array(n).fill(0), flow: E.map(() => 0) };
    const cutCap = E.reduce((a, [u, v, c]) => a + (res.sourceSide[u] && !res.sourceSide[v] ? c : 0), 0);
    frames.push({ line: 3, u: -1, h: last.h, ex: last.ex, flow: res.flow, cut: res.sourceSide, note: 'maximum flow ' + res.value + ' after ' + res.pushes + ' pushes and ' + res.relabels + ' relabels; the dashed edges are a minimum cut of capacity ' + cutCap });
    if (!prPlayer) prPlayer = new Player(document.getElementById('prplayer'), { code: PR_CODE, frames: [], draw: prDraw });
    prPlayer.load(frames);
    prPlayer.go(1e9);
}
function prExample() { prLoad({ n: 6, names: ['s', 'a', 'b', 'c', 'd', 't'], X: [40, 140, 190, 300, 340, 440], E: [[0, 1, 10], [0, 2, 8], [1, 2, 5], [1, 3, 5], [2, 4, 10], [3, 2, 7], [3, 5, 8], [4, 3, 3], [4, 5, 6]] }); }
function prRandom() {
    const n = 8; let E;
    do {                                          // until some flow gets through
        E = [];
        for (let u = 0; u < n - 1; u++) for (let v = 1; v < n; v++) if (u !== v && v > u - 2 && Math.random() < 0.35) E.push([u, v, 1 + Math.floor(Math.random() * 12)]);
    } while (pushRelabel(n, E, 0, n - 1).value === 0);
    prLoad({ n, E, names: ['s', 'a', 'b', 'c', 'd', 'e', 'f', 't'], X: Array.from({ length: n }, (_, i) => 40 + i * 400 / (n - 1)) });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <button onClick="prExample()">The network above</button>
  <button onClick="prRandom()">Random network</button>
  <div id="prplayer"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/48014.61051">A New Approach to the Maximum-Flow Problem</a> - Goldberg and Tarjan (1988).</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/PL00009180">On Implementing the Push-Relabel Method for the Maximum Flow Problem</a> - Cherkassky and Goldberg (1997), the heuristics that make it fast.</li>',
]
page('push-relabel/index.html', 'Push-Relabel Maximum Flow', body, 'cores/push-relabel.js', demo_js, demo_html, 'prExample();', further)

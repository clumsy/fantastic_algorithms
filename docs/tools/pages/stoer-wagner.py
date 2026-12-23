import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A company of friends is held together by many ties, some strong and
some weak. If it ever broke into two groups, where would it break most
easily?</p>
<p>That is a minimum cut of an undirected graph with non-negative edge
weights: the lightest set of edges whose removal splits the graph in two.
The Stoer-Wagner algorithm finds one. It is
deterministic, needs no flow computations, and takes $O(V^3)$ time in the
simple array form, $O(VE + V^2 \log V)$ with a Fibonacci heap.
<a href="../karger-min-cut/index.html">Karger's Min Cut</a> answers the
same question by random contraction and must be repeated many times;
max-flow methods need a flow for every candidate pair. Reliability of a
network, image segmentation and clustering all ask for weak cuts.
Stoer and Wagner published it in 1997, simplifying Nagamochi and
Ibaraki's method. I'm fond of it because each phase finds a minimum
cut, just not between vertices you get to choose.</p>

<h3 id="maximum-adjacency-order">Maximum Adjacency Order</h3>
<p>Think of a party that starts with one guest. The next to be invited is
always the one with the strongest ties to those already there. Whoever
comes last is the least attached of all.</p>
<p>A phase starts from any vertex and grows a set $A$ one vertex at a
time, always adding the vertex with the largest total edge weight into
$A$. Let $s$ and $t$ be the last two vertices added. The <em>cut of the
phase</em>, $t$ alone against everything else, weighs as much as $t$'s
connection to $A$ when it was added. The key lemma says this is a
minimum $s$–$t$ cut: no way of separating $s$ from $t$ is lighter.</p>
<p>Every cut of the graph either separates $s$ from $t$, and then the
cut of the phase is at least as good, or keeps them together, and then
nothing is lost by merging $s$ and $t$ into one vertex, adding up the
weights of their edges to each other vertex. So run a phase, remember its
cut, merge its last two vertices, and repeat on a graph with one vertex
fewer. After $V - 1$ phases the lightest cut of all the phases is a
minimum cut. For the example in Stoer and Wagner's paper, the phases cut
$5, 7, 7, 4, 8, 7, 5$, and the minimum, $4$, separates $\{3, 4, 7, 8\}$:</p>
<img src="img/graph.svg" alt="an eight-vertex weighted graph in two rows; the minimum cut of weight 4, edges of weight 3 and 1, separates vertices 3, 4, 7 and 8" style="display: block; width: 60%; margin: 2em auto;"/>

<h3 id="why-the-lemma-holds">Why the Lemma Holds</h3>
<p>Take any cut $C$ separating $s$ from $t$, and call a vertex
<em>active</em> if it lies on the other side of $C$ from the vertex added
just before it. Take the active vertices in order. Each one's connection
to the set before it weighs no more than the edges of $C$ among the
vertices added so far:</p>
<ul>
<li><b>The first active vertex.</b> Everything before it lies on the other side of $C$, so all its edges to that set belong to $C$.</li>
<li><b>A later one, $v$.</b> Let $u$ be the active vertex before it. When $u$ was added, $v$ was still waiting, so $v$ was connected to the set at that time no more strongly than $u$, and for $u$ the claim is already shown. The vertices added from $u$ up to $v$ are all on $u$'s side, opposite $v$, so $v$'s edges to them belong to $C$ too, and they have not been counted before.</li>
</ul>
<p>Since $t$ is active, its connection to everything before
it, the cut of the phase, is at most the weight of $C$. A phase costs
$O(V^2)$ with an array of connection weights, so the algorithm is
$O(V^3)$; with a priority queue it is $O(VE + V^2 \log V)$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>stoer_wagner(G) {
  best <- infinity
  while G has more than one vertex {
    A <- {any vertex}
    while A != V(G): add to A the vertex with the largest weight to A
    s, t <- the last two vertices added
    best <- min(best, weight of the edges from t to the rest)   # the cut of the phase
    merge t into s, adding parallel edge weights
  }
  return best and the original vertices merged into t's side
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through the phases on the paper's graph or a random one. Each
step shows the order in which a phase added the (merged) vertices, and
the original vertices on the last vertex's side of its cut.</p>
'''
demo_js = ESC + r'''

const SW_CODE = ['grow A, adding the vertex most tightly connected to it', 'the last vertex t against the rest: the cut of the phase', 'merge t into the vertex added before it', 'the lightest cut of all the phases is a minimum cut'];
let swPlayer = null, swG = null;
function swDraw(f) {
    const { P, E } = swG, side = new Set(f.side);
    let svg = '<svg viewBox="0 0 480 240" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the graph and a cut">';
    E.forEach(([u, v, w]) => { const c = side.has(u) !== side.has(v); svg += '<line x1="' + P[u][0] + '" y1="' + P[u][1] + '" x2="' + P[v][0] + '" y2="' + P[v][1] + '" stroke="' + (c ? 'red' : '#999999') + '" stroke-width="' + (c ? 2 : 1.2) + '"' + (c ? ' stroke-dasharray="5,3"' : '') + '/><text x="' + ((P[u][0] + P[v][0]) / 2 + 6) + '" y="' + ((P[u][1] + P[v][1]) / 2 - 4) + '" font-size="11" fill="' + (c ? 'red' : 'gray') + '">' + w + '</text>'; });
    P.forEach(([x, y], v) => svg += '<circle cx="' + x + '" cy="' + y + '" r="13" fill="' + (side.has(v) ? '#dde6ff' : 'white') + '" stroke="' + (side.has(v) ? 'blue' : 'black') + '" stroke-width="' + (side.has(v) ? 2 : 1) + '"/><text x="' + x + '" y="' + (y + 5) + '" text-anchor="middle" font-size="12">' + (v + 1) + '</text>');
    return svg + '</svg>';
}
function swLoad(g) {
    swG = g;
    const n = g.P.length, W = Array.from({ length: n }, () => new Array(n).fill(0));
    g.E.forEach(([u, v, w]) => { W[u][v] += w; W[v][u] += w; });
    const frames = [{ line: 0, side: [], note: 'start: ' + n + ' vertices' }], label = v => v + 1;
    let k = 0;
    const best = stoerWagner(W, ph => { k++; frames.push({ line: 1, side: ph.side, note: 'phase ' + k + ': cut of the phase ' + ph.cut + ', vertex ' + label(ph.merge[1]) + ' and what was merged into it on one side' }); });
    frames.push({ line: 3, side: best.side, note: 'the minimum cut weighs ' + best.weight + ': {' + best.side.map(label).sort((a, b) => a - b).join(', ') + '} against the rest' });
    if (!swPlayer) swPlayer = new Player(document.getElementById('swplayer'), { code: SW_CODE, frames: [], draw: swDraw });
    swPlayer.load(frames);
    swPlayer.go(1e9);
}
function swPaper() {
    const E = [[1, 2, 2], [1, 5, 3], [2, 3, 3], [2, 5, 2], [2, 6, 2], [3, 4, 4], [3, 7, 2], [4, 7, 2], [4, 8, 2], [5, 6, 3], [6, 7, 1], [7, 8, 3]].map(([u, v, w]) => [u - 1, v - 1, w]);
    const P = [[60, 50], [180, 50], [300, 50], [420, 50], [60, 170], [180, 170], [300, 170], [420, 170]];
    swLoad({ P, E });
}
function swRandom() {
    const n = 10, P = Array.from({ length: n }, (_, i) => [240 + 190 * Math.cos(2 * Math.PI * i / n), 115 + 95 * Math.sin(2 * Math.PI * i / n)]), E = [];
    for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) if (Math.random() < 0.35) E.push([u, v, 1 + Math.floor(Math.random() * 6)]);
    swLoad({ P, E });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <button onClick="swPaper()">The paper's graph</button>
  <button onClick="swRandom()">Random graph</button>
  <div id="swplayer"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/263867.263872">A Simple Min-Cut Algorithm</a> - Stoer and Wagner (1997), with the example graph.</li>',
 '<li><a href="../karger-min-cut/index.html">Karger\'s Min Cut</a> - the randomised way to the same answer.</li>',
 '<li><a href="../gomory-hu/index.html">Gomory-Hu Trees</a> - minimum cuts between every pair of vertices.</li>',
]
page('stoer-wagner/index.html', 'Stoer-Wagner Minimum Cut', body, 'cores/stoer-wagner.js', demo_js, demo_html, 'swPaper();', further)

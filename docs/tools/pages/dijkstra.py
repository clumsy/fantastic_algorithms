import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Knot fuses together into a net, each as long as the road it stands for,
and light one knot. The fire runs along all of them at the same speed. The
moment it reaches a knot is the length of the shortest way there. Dijkstra's
algorithm works out this fire without watching it burn: it jumps from one
knot that catches fire to the next.</p>
<p>This post describes Dijkstra's algorithm, which finds the shortest
paths from one vertex to all others in a graph whose edge weights are
non-negative. With a binary heap it takes $O((V + E) \log V)$ time. Edsger
Dijkstra designed it in 1956, he later said in about twenty minutes at a
café in Amsterdam, to show off a new computer by finding routes between
Dutch cities, and published it in 1959. Route planners, network routing
protocols such as OSPF, and many other algorithms are built on it.</p>
<p>I like
it because it is <a href="../bfs-dfs/index.html">Breadth-First and Depth-First Search</a>
with the queue replaced by a priority queue, and the proof that this is
enough takes three lines.</p>

<h3 id="settling-vertices-in-order">Settling Vertices in Order</h3>
<p>Give the start $s$ the distance $0$ and every other vertex the
tentative distance $\infty$. Repeatedly take the unsettled vertex $u$ with
the smallest tentative distance, declare it <em>settled</em>, and
<em>relax</em> each edge $u \to v$ of weight $w$: if
$\text{dist}(u) + w &lt; \text{dist}(v)$, lower $\text{dist}(v)$ and remember
$u$ as its parent. The parents form a tree of shortest paths. Here the
numbers inside the vertices are the final distances from $s$, the gray
numbers the order in which vertices were settled, and red edges the
tree:</p>
<img src="img/dijkstra.svg" alt="a weighted graph of 7 vertices s, a, b, c, d, e, t with the shortest-path tree from s in red: s 0, a 2, b 3, d 5, c 6, e 7, t 10, settled in the order s, a, b, d, c, e, t. The direct edge s to c of weight 9 is not used: s, a, b, c costs 6" style="display: block; width: 80%; margin: 2em auto;"/>
<p>The direct edge from $s$ to $c$ weighs $9$, but $c$ is settled at $6$,
through $a$ and $b$. Vertices are settled in increasing order of
distance, so the search grows outwards from $s$ the way a breadth-first
search grows layer by layer.</p>

<h3 id="why-it-works">Why It Works</h3>
<p>Suppose $u$ is the unsettled vertex with the smallest tentative
distance $d$. Any path from $s$ to $u$ starts among settled vertices and
has to leave them somewhere, along an edge to some unsettled vertex $x$.
The part of the path up to $x$ is at least $\text{dist}(x) \ge d$, because
that edge was relaxed when its settled end was settled. The rest of the
path has weight $\ge 0$. So no path to $u$ is shorter than $d$, and $u$'s
distance is final.</p>
<p>The step "the rest has weight $\ge 0$" is the whole reason for the
restriction. With a negative edge, a vertex can be settled before a
cheaper route to it through a farther vertex is found. With edges
$s \to a$ of weight $2$, $s \to b$ of weight $3$ and $b \to a$ of weight $-2$,
$a$ is settled at $2$ although $s, b, a$ costs $1$.</p>
<p>The demo's code refuses
negative weights. Bellman-Ford handles them in $O(VE)$, and Johnson's
algorithm reweights the edges so that Dijkstra's algorithm can run
afterwards, as <a href="../min-cost-flow/index.html">Minimum-Cost Flow</a>
does with its potentials.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>Build the graph out of beads and strings, with each string cut to the
weight of its edge, and lift it by $s$. Every bead sinks until some chain
of tight strings holds it, so it hangs exactly its shortest distance below
$s$. The tight strings are the shortest paths, and the slack ones are edges
that no shortest path uses. George Minty described this model in 1957.
Dijkstra's algorithm lifts the beads in the same order. At every moment the
settled beads are those already off the table, and the next one to rise is
the closest of the rest. Strings pull both ways, so the model is for
undirected graphs:</p>
<img src="img/strings.svg" alt="the example graph hung from s: each vertex hangs at its distance below s, 0 to 10 on a scale; the strings of the shortest-path tree are taut and red, the others are slack, dashed and sagging" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="the-priority-queue">The Priority Queue</h3>
<p>The algorithm needs "take the smallest" and "lower a key". The usual
implementation uses <a href="../binary-heap/index.html">Binary Heaps</a>
with <em>lazy deletion</em>: lowering $\text{dist}(v)$ just pushes a new
entry $(\text{dist}(v), v)$. When an entry for an already settled vertex
comes off the heap, it is stale and is skipped. The heap holds at most
$E + 1$ entries, so each operation is $O(\log E) = O(\log V)$ and the total
is $O((V + E) \log V)$.</p>
<p>An indexed heap with a real decrease-key gives the
same bound with a smaller heap. A Fibonacci heap makes decrease-key
$O(1)$ amortised, for $O(E + V \log V)$, but its constant factors rarely pay
off. On a dense graph with $E$ close to $V^2$, the plain array version is
best: scan all vertices for the closest unsettled one, $O(V^2)$ with no
heap at all.</p>
<p>Special cases are faster. With all weights $1$, the priority queue can
be a plain queue, which is breadth-first search. With weights $0$ and $1$
it can be a double-ended queue, which is <a href="../zero-one-bfs/index.html">0-1
BFS</a>. With a good estimate of the distance left to a single target,
<a href="../a-star/index.html">A* Search</a> settles vertices in order of distance
so far plus the estimate, and expands far fewer of them.</p>
<p>The demo's code, both the heap and the array version, matched
Bellman-Ford on $1{,}500$ random directed and undirected graphs with zero
weights, loops and parallel edges. Vertices were always settled in order
of distance, and every path found had the shortest length. On a random
graph of $200{,}000$ vertices and $800{,}000$ edges the heap version took
well under a second in Node.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>dijkstra(G, s) {                    # all weights >= 0
  dist(v) <- infinity for all v; dist(s) <- 0
  H <- min-heap containing (0, s)
  while H not empty {
    (d, u) <- pop H
    if u is settled: continue       # a stale entry
    settle u
    for each edge u -> v of weight w {
      if d + w < dist(v) {
        dist(v) <- d + w; parent(v) <- u
        push (dist(v), v) on H
      }
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit the weighted edges, choose a start and a target,
and step through the search. The red vertex has just been settled, blue
ones have a tentative distance, red edges are the current tree, and the
target's path is drawn in blue at the end.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

let djG = null, djTr = [], djK = 0;
function djRun() {
    const { names, E } = gdParse(document.getElementById('djedges').value, true), dir = document.getElementById('djdir').checked, out = document.getElementById('djout');
    if (!names.length) { out.textContent = 'Enter some edges.'; return; }
    if (E.some(e => !isFinite(e[2]))) { out.textContent = 'Weights must be numbers.'; return; }
    if (E.some(e => e[2] < 0)) { out.textContent = 'Dijkstra\'s algorithm needs non-negative weights; a negative edge can make it settle a vertex too early.'; return; }
    const s = Math.max(0, names.indexOf(document.getElementById('djs').value.trim())), t = names.indexOf(document.getElementById('djt').value.trim());
    djG = { names, E, dir, s, t, adj: weightedAdj(names.length, E, dir) };
    djTr = []; dijkstra(names.length, djG.adj, s, djTr); djK = 0; djDraw();
}
function djStep(d) { if (!djTr.length) return; djK = Math.max(0, Math.min(djTr.length - 1, djK + d)); djDraw(); }
function djEnd() { if (!djTr.length) return; djK = djTr.length - 1; djDraw(); }
function djDraw() {
    const { names, E, dir, s, t } = djG, st = djTr[djK], nm = v => escapeHtml(names[v]), last = djK === djTr.length - 1;
    const settled = new Set(djTr.slice(0, djK + 1).map(x => x.u));
    const edgeOf = (p, v) => E.findIndex(([a, b, w]) => ((a === p && b === v) || (!dir && a === v && b === p)) && st.dist[p] + w === st.dist[v]);
    const tree = new Set(), path = new Set();
    st.parent.forEach((p, v) => { if (p >= 0) tree.add(edgeOf(p, v)); });
    if (last && t >= 0 && st.dist[t] < Infinity) { const p = pathTo(st.parent, s, t); for (let i = 1; i < p.length; i++) path.add(edgeOf(p[i - 1], p[i])); }
    const html = gdDraw(names.map((x, v) => st.dist[v] < Infinity ? x + ' ' + st.dist[v] : x), E, { directed: dir,
        edgeColor: i => path.has(i) ? 'blue' : tree.has(i) ? 'red' : 'gray', edgeLabel: i => E[i][2],
        nodeStroke: v => v === st.u ? 'red' : !settled.has(v) && st.dist[v] < Infinity ? 'blue' : 'black', nodeFill: v => settled.has(v) ? '#dddddd' : 'white' });
    let msg = 'Step ' + (djK + 1) + ' of ' + djTr.length + ': settle <b>' + nm(st.u) + '</b> at distance ' + st.d + (st.relaxed.length ? '; lowered ' + st.relaxed.map(v => nm(v) + ' to ' + st.dist[v]).join(', ') : '; nothing to lower') + '.';
    if (last) {
        msg += '<br/>Settled in order: ' + djTr.map(x => nm(x.u)).join(' ') + '.';
        if (t >= 0) msg += ' ' + (st.dist[t] < Infinity ? 'Shortest path to ' + nm(t) + ': ' + pathTo(st.parent, s, t).map(nm).join(dir ? ' → ' : ' – ') + ', length <b>' + st.dist[t] + '</b>.' : nm(t) + ' is unreachable.');
    }
    document.getElementById('djout').innerHTML = html + '<p>' + msg + '</p>';
}
function djExample(edges, dir, s, t) { document.getElementById('djedges').value = edges; document.getElementById('djdir').checked = dir; document.getElementById('djs').value = s; document.getElementById('djt').value = t; djRun(); }
'''
demo_html = r'''
<div id="demo">
  <textarea id="djedges" rows="3" cols="60">s a 2, s b 5, s c 9, a b 1, a d 7, b c 3, b d 2, c e 2, d e 2, d t 5, e t 6</textarea><br/>
  <label><input type="checkbox" id="djdir"/> directed</label>
  <label>start <input id="djs" size="4" value="s"/></label>
  <label>target <input id="djt" size="4" value="t"/></label>
  <button onClick="djRun()">Run</button>
  <button onClick="djStep(-1)">&larr;</button>
  <button onClick="djStep(1)">&rarr;</button>
  <button onClick="djEnd()">End</button>
  <button onClick="djExample('s a 2, s b 3, b a -2', true, 's', 'a')">A negative edge</button>
  <div id="djout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF01386390">A Note on Two Problems in Connexion with Graphs</a> - Dijkstra (1959), shortest paths and minimum spanning trees in three pages.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/1787234.1787249">An Interview with Edsger W. Dijkstra</a> - Frana and Misa (2010), Communications of the ACM, where he tells how he designed it.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/28869.28874">Fibonacci Heaps and Their Uses in Improved Network Optimization Algorithms</a> - Fredman and Tarjan (1987), the $O(E + V \\log V)$ bound.</li>',
]
page('dijkstra/index.html', "Dijkstra's Algorithm", body, 'cores/dijkstra.js', demo_js, demo_html, 'djRun();', further)

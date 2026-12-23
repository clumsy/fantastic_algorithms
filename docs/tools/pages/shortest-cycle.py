import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Go for a walk and come home without using any road twice. How short
can such a round trip be, if you may live wherever you like?</p>
<p>That's the shortest cycle of an undirected, unweighted graph, its
<em>girth</em>. A breadth-first search from every vertex finds it.
Each search takes $O(V + E)$, so the whole
algorithm is $O(VE)$, against the exponential number of cycles a
graph can have. Itai and Rodeh studied the problem in 1978. Girth
measures how tree-like a network is locally, and short cycles matter in
error-correcting codes, where they weaken decoding. I'm fond of it
because a single BFS can overestimate, yet the minimum over all
starting points is exact.</p>

<h3 id="one-search">One Search</h3>
<p>Run a BFS from $s$. A non-tree edge $(u, v)$ between two visited
vertices closes a cycle through $s$'s search tree: up from $u$ to where
the two tree paths meet, and down to $v$. Its length is at most
$\text{dist}(u) + \text{dist}(v) + 1$, and exactly that when the two
paths meet at $s$. In the Petersen graph, the first such edge found
from $0$ is $2$-$3$ (dashed), closing the cycle $0, 1, 2, 3, 4$ of
length $5$ (red); the small numbers are BFS distances:</p>
<img src="img/petersen.svg" alt="the Petersen graph with a 5-cycle through vertex 0 highlighted" style="display: block; width: 40%; margin: 2em auto;"/>
<p>The Petersen graph has $10$ vertices and $15$ edges, every vertex has
degree $3$, and its girth is $5$: no triangles or squares at all.</p>

<h3 id="why-every-start">Why Every Start</h3>
<p>From one start, the value $\text{dist}(u) + \text{dist}(v) + 1$ can
exceed the cycle it actually closes, when the two tree paths share a
tail. It's as if you walked down your own street, once round the block
and back up the street, and counted the street twice.</p>
<p>But take a start $s$ <em>on</em> a shortest cycle $C$ of length $g$.
The search runs round $C$ in both directions, and there is no shortcut,
or $C$ would not be shortest. The two arms meet opposite $s$, and the
edge that joins them has $\text{dist}(u) + \text{dist}(v) + 1 = g$
exactly. It need not be the first closing edge that is found, because
another one may give $g + 1$ a moment earlier. So the search keeps the
smallest value. No value is ever too small, since each is at least the
length of some real cycle, and the minimum over all starts is the
girth.</p>
<p>A search can stop as soon as the level being expanded is too deep to
improve on the best cycle so far, which cuts most searches short. The
demo's code agrees with removing each edge in turn and measuring the
shortest path between its ends, on $400$ random graphs.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>girth(G) {
  best <- infinity
  for each vertex s {
    BFS from s, recording dist and the tree edge into each vertex
    for each vertex u in BFS order, while 2 * dist(u) + 1 < best {
      for each edge (u, v) that is not u's tree edge {
        if v unvisited: visit v with dist(u) + 1
        else best <- min(best, dist(u) + dist(v) + 1)
      }
    }
  }
  return best
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit the edges and find a shortest cycle.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function scRun() {
    const { names, E } = gdParse(document.getElementById('scedges').value, false);
    const r = shortestCycle(names.length, E.map(([u, v]) => [u, v]));
    const on = new Set();
    if (r.cycle) for (let i = 0; i < r.cycle.length; i++) { const a = r.cycle[i], b = r.cycle[(i + 1) % r.cycle.length]; on.add(E.findIndex(([x, y]) => (x === a && y === b) || (x === b && y === a))); }
    document.getElementById('scout').innerHTML = gdDraw(names, E, { edgeColor: i => on.has(i) ? 'red' : 'gray' }) + '<p>' +
        (r.cycle ? 'Girth <b>' + r.length + '</b>: ' + r.cycle.concat(r.cycle[0]).map(v => escapeHtml(names[v])).join(' – ') : 'No cycle: the graph is a forest.') + '</p>';
}
function scExample(s) { document.getElementById('scedges').value = s; scRun(); }
'''
demo_html = r'''
<div id="demo">
  <textarea id="scedges" rows="3" cols="60">0 1, 1 2, 2 3, 3 4, 4 0, 0 5, 1 6, 2 7, 3 8, 4 9, 5 7, 7 9, 9 6, 6 8, 8 5</textarea><br/>
  <button onClick="scRun()">Find</button>
  <button onClick="scExample('a b, b c, c d, d e, e f, f a, a d')">Hexagon with a chord</button>
  <button onClick="scExample('1 2, 2 3, 3 4, 4 5')">A path</button>
  <div id="scout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0207033">Finding a Minimum Circuit in a Graph</a> - Itai and Rodeh (1978), the BFS method and faster ones using matrix multiplication.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Petersen_graph">Petersen graph</a> - Wikipedia.</li>',
]
page('shortest-cycle/index.html', 'Shortest Cycle', body, 'cores/shortest-cycle.js', demo_js, demo_html, 'scRun();', further)

import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Which road cuts a village off when it is closed? Which router splits
the network when it fails? You could take each one away in turn and see
what happens. But a single walk through the graph finds them all.</p>
<p>One depth-first search of an undirected graph gives three things:
the <em>bridges</em>, edges whose
removal disconnects the graph, the <em>articulation points</em> (cut
vertices), vertices whose removal does, and the <em>biconnected
components</em>, the pieces in which no single vertex is critical.
Networks, power grids and road maps are checked for single points of
failure this way. The algorithm is Hopcroft and Tarjan's, and it runs
in linear time. I'm fond of it because one number per vertex, the same
low-link as in <a href="../tarjan-scc/index.html">Tarjan's Strongly Connected Components</a>, answers all three questions.</p>

<h3 id="the-pieces">The Pieces</h3>
<p>In this graph, the bridges are dashed red and the cut vertices are
shaded. Every other edge belongs to a biconnected component, drawn in
its own colour:</p>
<img src="img/graph.svg" alt="a graph with three triangles joined by bridges and shared vertices" style="display: block; width: 55%; margin: 2em auto;"/>
<p>Vertex $4$ belongs to two components, the green and the blue
triangle: removing it separates them. Vertex $1$ is a cut vertex
because it holds the bridge to $9$. Every edge belongs to exactly one
component, and a bridge is a component of a single edge.</p>

<h3 id="low-links">Low-Links</h3>
<p>Run a depth-first search, numbering vertices in discovery order.
Every non-tree edge of an undirected DFS joins a vertex to one of its
ancestors; call it a <em>back edge</em>. Let $\text{low}(v)$ be the
smallest discovery number reachable from $v$'s subtree using tree edges
down and at most one back edge up.</p>
<ul>
<li>A tree edge $(p, v)$ is a <b>bridge</b> exactly when $\text{low}(v)
> \text{disc}(p)$: nothing in $v$'s subtree reaches back to $p$ or
above, so this edge is the only link.</li>
<li>A non-root $p$ is a <b>cut vertex</b> exactly when some child has
$\text{low}(v) \geq \text{disc}(p)$: that subtree can climb back to $p$
but not past it. The root is a cut vertex when it has two or more tree
children.</li>
<li>Pushing edges on a stack as they are explored, each time
$\text{low}(v) \geq \text{disc}(p)$ the edges down to $(p, v)$ form one
<b>biconnected component</b>.</li>
</ul>
<p>Why $>$ for a bridge, but $\geq$ for a cut vertex? Suppose $v$'s
subtree can climb back to $p$ itself and no higher. Close the road
$(p, v)$, and there is still another way to $p$. Take $p$ away, and both
ways are gone.</p>
<p>Parallel edges need care: a second edge between the same two
vertices makes a cycle, so the search skips only the very edge it
arrived by, not every edge to the parent. The demo's code keeps an
explicit stack, so a path of $100{,}000$ vertices does not overflow the
call stack.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>dfs(v, entering edge pe) {
  disc(v) <- low(v) <- time++
  for each edge e = (v, w), e != pe {
    if w unvisited {
      push e; dfs(w, e)
      low(v) <- min(low(v), low(w))
      if low(w) >= disc(v) {
        v is a cut vertex (if not the root, or if the root has 2+ children)
        pop edges down to e: one biconnected component
        if low(w) > disc(v): e is a bridge
      }
    } else if disc(w) < disc(v) {
      push e; low(v) <- min(low(v), disc(w))       # back edge
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit the edges (one "u v" pair per line or
comma-separated) and see the components, bridges and cut vertices.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function bcRun() {
    const { names, E } = gdParse(document.getElementById('bcedges').value, false);
    const r = biconnected(names.length, E.map(([u, v]) => [u, v]));
    const comp = new Int32Array(E.length).fill(-1);
    r.components.forEach((c, k) => c.forEach(e => comp[e] = k));
    const bridges = new Set(r.bridges), cut = new Set(r.cutVertices);
    let k2 = 0; const colorOf = {};
    r.components.forEach((c, k) => { if (c.length > 1 || !bridges.has(c[0])) colorOf[k] = GD_PALETTE[k2++ % GD_PALETTE.length]; });
    const svg = gdDraw(names, E, { edgeColor: i => bridges.has(i) ? 'red' : colorOf[comp[i]], edgeDash: i => bridges.has(i), nodeFill: v => cut.has(v) ? '#dddddd' : 'white' });
    document.getElementById('bcout').innerHTML = svg + '<p>' + r.components.length + ' biconnected components. Bridges: ' + (r.bridges.length ? r.bridges.map(i => escapeHtml(names[E[i][0]]) + '–' + escapeHtml(names[E[i][1]])).join(', ') : 'none') +
        '. Cut vertices: ' + (r.cutVertices.length ? r.cutVertices.map(v => escapeHtml(names[v])).join(', ') : 'none') + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="bcedges" rows="3" cols="60">0 1, 1 2, 2 0, 2 3, 3 4, 4 5, 5 3, 5 6, 4 7, 7 8, 8 4, 1 9</textarea><br/>
  <button onClick="bcRun()">Find components</button>
  <div id="bcout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/362248.362272">Algorithm 447: Efficient Algorithms for Graph Manipulation</a> - Hopcroft and Tarjan (1973), biconnected components in linear time.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/0201010">Depth-First Search and Linear Graph Algorithms</a> - Tarjan (1972), low-links for strong and biconnected components.</li>',
]
page('biconnected-components/index.html', 'Bridges and Biconnected Components', body, 'cores/biconnected-components.js', demo_js, demo_html, 'bcRun();', further)

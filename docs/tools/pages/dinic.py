import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Water runs from a reservoir to a town through a network of pipes, some
wide and some narrow. How much can arrive? Replacing a pipe by a wider
one may change nothing at all, because the bottleneck is somewhere
else.</p>
<p>This is the maximum-flow problem: how much can flow from a source $s$
to a sink $t$ through pipes with capacities. Dinic's algorithm solves it
quickly. Ford and Fulkerson's method augments one path at a time
and can be slow; Edmonds and Karp always take a shortest path, giving
$O(VE^2)$. Dinic groups all shortest paths of the same length into one
<em>phase</em> and saturates them together, for $O(V^2E)$ in general
and $O(E\sqrt{V})$ on unit-capacity bipartite graphs, where it becomes
<a href="../hopcroft-karp/index.html">Hopcroft-Karp Matching</a>. It is the max
flow used in most contest libraries. I'm fond of it because a BFS and
a DFS with one pointer per vertex are all it takes.</p>

<h3 id="augmenting-paths">Augmenting Paths</h3>
<p>Every maximum-flow method here works on the <em>residual graph</em>: an edge with capacity $c$ carrying flow
$f$ can take $c - f$ more forward, and can give back $f$ by a reverse edge. Nothing
flows backwards through the pipe. Giving back means that some units which came this way are sent another way.</p>
<p>Ford and Fulkerson's method finds any
path from $s$ to $t$ in it, sends as much as the path's narrowest edge allows, and repeats until $t$ is
unreachable.</p>
<p>How many paths does that take? With integer capacities each path adds at least $1$, so it ends, but the number of paths can grow
with the capacities: in a diamond with two routes of capacity $10^6$ and a middle edge of capacity $1$, paths that
keep crossing the middle edge send $1$ unit each, $2 \cdot 10^6$ times. With irrational capacities it may not
end at all.</p>
<p>Edmonds and Karp take a shortest path each time, found by breadth-first search. Then each edge can
be the narrowest one only $O(V)$ times, which bounds the paths by $O(VE)$ and the time by $O(VE^2)$, whatever
the capacities.</p>
<p>Dinic's step is to send flow along all the shortest paths of one length before searching again.
On a random network of $2{,}000$ vertices and $19{,}990$ edges, Edmonds-Karp ran a breadth-first search for each
of its $42$ paths, while Dinic found the same $42$ paths with $4$.</p>

<h3 id="the-level-graph">The Level Graph</h3>
<p>Run a breadth-first search from $s$ over edges with spare capacity
and label every vertex with its distance, its <em>level</em>. Keep only
edges that go from one level to the next; every shortest augmenting
path uses only those. Here is the first phase on a small network, with
each edge labelled flow/capacity:</p>
<img src="img/phase1.svg" alt="a network with levels 0 to 3; the first blocking flow sends 14 units" style="display: block; width: 70%; margin: 2em auto;"/>
<p>The dashed edges, $1 \to 2$ and $4 \to 3$, stay within a level and
are not used in this phase. Pushing along level edges until every
$s$-$t$ path in the level graph has a saturated edge, a <em>blocking
flow</em>, sends $14$ units (blue): $4$ along $s, 1, 3, t$, $6$ along
$s, 1, 4, t$, and $4$ along $s, 2, 4, t$.</p>

<h3 id="phases">Phases</h3>
<p>After a blocking flow, every shortest path has a saturated edge, so
the next BFS finds $t$ strictly farther away, and there are at most
$V - 1$ phases. In the example the second phase uses the path $s, 2, 4,
3, t$, of length $4$, and sends $5$ more units; then $t$ is no longer
reachable and the maximum flow is $19$. The vertices still reachable
from $s$ form the $s$ side of a minimum cut.</p>
<p>Inside a phase, a depth-first search pushes flow along level edges.
Each vertex keeps a pointer to the next edge worth trying; an edge that
led nowhere is never looked at again in this phase. That pointer is
what makes a phase cost $O(VE)$ instead of exponential.</p>
<p>On unit capacities the phases are few. Matching $10^5$ left vertices
to $10^5$ right ones with $3$ random edges each took $11$ phases and
$0.6$ seconds in Node, finding a matching of size $93{,}807$; a random
network of $2{,}000$ vertices and $20{,}000$ edges with capacities up to
$100$ needed $3$ phases and $6$ milliseconds.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>max_flow(s, t) {
  flow <- 0
  while bfs labels t with a level {           # levels of the residual graph
    ptr(v) <- first edge of v, for every v
    while (f = push(s, infinity)) > 0: flow <- flow + f
  }
  return flow
}

push(v, f) {
  if v = t then return f
  for e = (v, w) from ptr(v) onwards, advancing ptr(v) {
    if cap(e) > 0 and level(w) = level(v) + 1 {
      let d = push(w, min(f, cap(e)))
      if d > 0 { cap(e) -= d; cap(reverse e) += d; return d }
    }
  }
  return 0
}

edmonds_karp(s, t) {                           # for comparison: one shortest path per search
  flow <- 0
  while bfs finds a path P from s to t in the residual graph {
    d <- the smallest residual capacity on P
    for e in P: cap(e) -= d; cap(reverse e) += d
    flow <- flow + d
  }
  return flow
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit the directed edges ("u v capacity") and compute a
maximum flow from s to t. Edges are labelled flow/capacity; the minimum
cut's edges are red.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function dnRun() {
    const { names, E } = gdParse(document.getElementById('dnedges').value, true), out = document.getElementById('dnout');
    const s = names.indexOf('s'), t = names.indexOf('t');
    if (s < 0 || t < 0) { out.innerHTML = '<p>name the source s and the sink t</p>'; return; }
    const g = new Dinic(names.length), ids = E.map(([u, v, c]) => g.addEdge(u, v, Math.max(0, c))), st = { phases: 0, paths: 0 };
    const { flow, side } = g.maxFlow(s, t, st);
    const cut = E.map(([u, v]) => side[u] && !side[v]);
    out.innerHTML = gdDraw(names, E, { directed: true, edgeColor: i => cut[i] ? 'red' : g.flowOn(ids[i]) > 0 ? 'blue' : 'gray', edgeLabel: i => g.flowOn(ids[i]) + '/' + E[i][2], nodeFill: v => side[v] ? '#e8eeff' : 'white' }) +
        '<p>Maximum flow <b>' + flow + '</b> in ' + st.phases + ' phases and ' + st.paths + ' augmenting paths. Minimum cut: {' + names.filter((_, v) => side[v]).map(escapeHtml).join(', ') + '} (shaded) against the rest, capacity ' +
        E.reduce((a, [u, v, c], i) => a + (cut[i] ? c : 0), 0) + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="dnedges" rows="3" cols="60">s 1 10, s 2 10, 1 2 2, 1 3 4, 1 4 8, 2 4 9, 3 t 10, 4 3 6, 4 t 10</textarea><br/>
  <button onClick="dnRun()">Max flow</button>
  <div id="dnout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/11685654_10">Dinitz\' Algorithm: The Original Version and Even\'s Version</a> - Dinitz (2006), on the 1970 algorithm and how it is usually implemented.</li>',
 '<li><a href="../hopcroft-karp/index.html">Hopcroft-Karp Matching</a> - Dinic\'s phases on a bipartite graph.</li>',
 '<li><a href="../gomory-hu/index.html">Gomory-Hu Trees</a> - all-pairs minimum cuts from $n - 1$ maximum flows.</li>',
]
page('dinic/index.html', "Dinic's Maximum Flow", body, 'cores/dinic.js', demo_js, demo_html, 'dnRun();', further)

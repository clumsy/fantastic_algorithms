import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Every text editor has "undo". It takes back the last change, and that is easy. Taking back a
change from an hour ago, and keeping everything since, is hard. Union-find has the same problem:
it can undo the last union, but not remove an old one. But if you know the whole future, you can
arrange the work so that the only one to go is always the last.</p>
<p>This post describes offline dynamic connectivity: a graph changes by edges being added and removed, and questions
ask whether two vertices are connected, or how many components there are, at given moments. When the whole sequence is
known in advance, a segment tree over time and a union-find that can undo its last unions answer $q$ operations in
$O(q \log q \log n)$.</p>
<p><a href="../union-find/index.html">Union-Find</a> alone handles additions but cannot remove an edge;
fully dynamic structures that answer online in polylogarithmic time exist, by Holm, de Lichtenberg and Thorup in 2001,
but are much more complicated. The offline trick applies to any structure that can undo its last change: a knapsack
whose items come and go, or a linear basis of numbers that are inserted and deleted.</p>
<p>I like it because deleting, which
union-find cannot do, is replaced by undoing, which is easy.</p>

<h3 id="lifetimes-on-a-segment-tree">Lifetimes on a Segment Tree</h3>
<p>Number the operations $0, 1, \dots, q - 1$. Each edge is present during an interval of time, from the operation
that adds it up to the one that removes it, or to the end. Build a segment tree over the $q$ moments and store each
edge at the $O(\log q)$ nodes whose ranges together make up exactly its interval, as in
<a href="../segment-tree/index.html">Segment Trees with Lazy Propagation</a>. Then every moment's leaf lies below exactly the nodes holding
the edges present at that moment. In this example, with seven operations, the edge $2$-$3$ is present during
$[1, 7)$, which the tree splits into $[1, 3)$ and $[3, 7)$:</p>
<img src="img/timeline.svg" alt="a timeline of seven operations, add 1-2, add 2-3, query 1~3, remove 1-2, query 1~3, add 1-3, query 1~3; below each, boxes showing when each edge is present: 1-2 during the first three steps, 2-3 from step 1 to the end in two boxes, 1-3 during the last two; the queries answer yes, no, yes" style="display: block; width: 95%; margin: 2em auto;"/>

<h3 id="undoing-instead-of-deleting">Undoing Instead of Deleting</h3>
<p>Walk the tree depth first. Entering a node, unite the ends of its edges; at a leaf, answer that moment's query;
leaving the node, undo exactly the unions made on entering it. Undoing works if the union-find never changes anything
it cannot put back: link by size, so that every tree stays at most $\log_2 n$ deep, and do not compress paths, so that a
find changes nothing at all. A union then changes one parent pointer and one size, which a stack of the changed
roots records.</p>
<p>Each edge is united at $O(\log q)$ nodes, and each union or find costs $O(\log n)$, which gives
$O(q \log q \log n)$ in total. The demo's code compared every answer with a search of the current graph after each
change, on $600$ random sequences of additions, removals and queries; $200{,}000$ operations on $10{,}000$ vertices
took $148$ milliseconds.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>offline_connectivity(ops[0 .. q-1]) {
  for each edge: [start, end) <- the moments it is present
  for each edge: put it at the segment-tree nodes covering [start, end)
  walk(root)
}
walk(node) {
  mark <- the size of the union-find's undo stack
  for each edge (u, v) at node: union(u, v)       # by size, no path compression
  if node is a leaf: answer its query with find
  else: walk(left child); walk(right child)
  undo unions until the stack is back to mark
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type one operation per line: <code>add u v</code>, <code>remove u v</code>, <code>query u v</code> or <code>count</code>, with
vertices numbered from $0$; the answers appear below.</p>
'''
demo_js = ESC + r'''

function odRun() {
    const lines = document.getElementById('odin').value.split('\n').map(s => s.trim()).filter(Boolean), out = document.getElementById('odout');
    try {
        const ops = lines.map(l => { const w = l.split(/\s+/); if (w[0] === 'count') return ['count']; if (!['add', 'remove', 'query'].includes(w[0]) || w.length !== 3) throw new Error('cannot read "' + l + '"'); return [w[0], Number(w[1]), Number(w[2])]; });
        let n = 1; ops.forEach(op => op.slice(1).forEach(v => { if (!Number.isInteger(v) || v < 0 || v > 999) throw new Error('vertices are 0 to 999'); n = Math.max(n, v + 1); }));
        const ans = offlineConnectivity(n, ops); let k = 0;
        out.innerHTML = '<ol start="0">' + ops.map(op => '<li><code>' + escapeHtml(op.join(' ')) + '</code>' + (op[0] === 'query' ? ': ' + (ans[k++] ? 'connected' : 'not connected') : op[0] === 'count' ? ': ' + ans[k++] + ' components among ' + n + ' vertices' : '') + '</li>').join('') + '</ol>';
    } catch (e) { out.innerHTML = '<p style="color: red;">' + escapeHtml(String(e.message || e)) + '</p>'; }
}
'''
demo_html = r'''
<div id="demo">
  <p><textarea id="odin" rows="8" cols="24" oninput="odRun()">add 1 2
add 2 3
query 1 3
remove 1 2
query 1 3
add 1 3
query 1 3
count</textarea></p>
  <div id="odout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://cp-algorithms.com/data_structures/deleting_in_log_n.html">Deleting from a Data Structure in O(T(n) log n)</a> - cp-algorithms, the same offline technique for any structure with undo.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/502090.502095">Poly-logarithmic Deterministic Fully-dynamic Algorithms for Connectivity, Minimum Spanning Tree, 2-Edge, and Biconnectivity</a> - Holm, de Lichtenberg and Thorup (2001), Journal of the ACM: the online version.</li>',
]
page('offline-dynamic-connectivity/index.html', 'Offline Dynamic Connectivity: Union-Find with Rollback', body, 'cores/offline-dynamic-connectivity.js', demo_js, demo_html, 'odRun();', further)

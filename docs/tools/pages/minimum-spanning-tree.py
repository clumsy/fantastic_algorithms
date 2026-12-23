import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In the 1920s Otakar Borůvka was asked how to bring electricity to the
towns of Moravia with as little cable as possible. Every town must be
connected, and a loop would be a waste. His answer: every town picks the
shortest line to another town, and then every connected group does the
same.</p>
<p>This post describes three algorithms for the minimum spanning tree of a
weighted undirected graph. A spanning tree is a set of $V - 1$ edges that
connects all $V$ vertices without a cycle. The minimum one has the smallest total
weight: the cheapest way to wire up every house, pipe every
field, or link every city.</p>
<p>Kruskal (1956) sorts the edges and takes each one
that does not close a cycle. Prim (1957, and Jarník in 1930) grows a single
tree from one vertex. Borůvka (1926), the oldest of the three, lets every
fragment grab its cheapest edge at once. All three run in $O(E \log V)$, and all
three are greedy. Greedy algorithms are usually wrong, but here one short
argument, the cut property, shows every one of them is right. The same trees
give single-linkage clustering, a factor-2 approximation for the metric
travelling salesman, and, with random weights, the contractions of
<a href="../karger-min-cut/index.html">Karger's Min Cut</a>.</p>
<p>I like the topic
because the three algorithms look so different and one argument covers them all.</p>

<h3 id="the-cut-property">The Cut Property</h3>
<p>Split the vertices into two non-empty sides, any way at all. This is a cut, and the
edges with one end on each side cross it. <em>The cut property</em>: a
lightest crossing edge belongs to some minimum spanning tree.</p>
<p>Proof: take a
minimum tree $T$ without that edge $e$. Adding $e$ to $T$ makes a cycle,
and the cycle crosses the cut once on $e$ and must cross back on some other
edge $f$ of $T$. Swapping $f$ for $e$ gives another spanning tree, and it is no
heavier, because $e$ was a lightest crossing edge. So some minimum tree uses $e$.</p>
<img src="img/cut.svg" alt="a weighted graph on seven vertices a to g with its minimum spanning tree of weight 38 in red; the shaded side a, d, g of a cut has five crossing edges, of which the lightest, ab with weight 7, is drawn thick and is in the tree; on the right Kruskal's list of edges by weight marks each as taken or skipped because its ends are already connected" style="display: block; width: 95%; margin: 2em auto;"/>
<p>The mirror statement is the <em>cycle property</em>: a heaviest edge on any
cycle, if strictly heaviest, is in no minimum tree, because every tree using it could swap it for
another edge of the cycle. Each algorithm below adds edges that the cut property
says are safe. Kruskal's cut separates the two fragments an edge joins. Prim's cut separates
the tree so far from everything else. Borůvka's cut separates each fragment from the rest.</p>
<p>If all weights are distinct, the minimum tree is unique, since every
"some minimum tree" above becomes "every minimum tree". With ties there can be
several, all of the same weight. Breaking ties by edge index, as the code here does,
makes the three algorithms return the same tree.</p>

<h3 id="three-algorithms">Three Algorithms</h3>
<ul>
<li><em>Kruskal</em> sorts the edges by weight and takes each edge whose ends
are not yet connected. A <a href="../union-find/index.html">Union-Find</a>
structure answers "already connected?" in near-constant time, so sorting
dominates: $O(E \log E)$. It can stop once it has $V - 1$ edges. On the
$100{,}000$-edge test graph it stopped after $86{,}617$ edges. Edges that come
already sorted, or with small integer weights, make it nearly linear.</li>
<li><em>Prim</em> starts at any vertex and repeatedly takes the lightest edge
leaving the tree. It is the loop of <a href="../dijkstra/index.html">Dijkstra's Algorithm</a>
with the edge weight as the key in place of the distance from the source. With <a href="../binary-heap/index.html">Binary Heaps</a> holding the candidate edges
it runs in $O(E \log V)$. The code here uses lazy deletion: edges whose ends
are both in the tree are discarded when popped. On a dense graph, an array of
"cheapest edge to each outside vertex" scanned in full each step gives $O(V^2)$, the
best possible when $E \approx V^2$.</li>
<li><em>Borůvka</em> works in rounds. Every fragment, starting with single
vertices, finds its lightest outgoing edge, and all of these edges are added at
once. Each round at least halves the number of fragments, so there are at most
$\log_2 V$ rounds of $O(E)$ work. On $20{,}000$ vertices it needed $7$
rounds, far fewer than the bound of $15$. Each round is a scan of all the edges, so it splits across
threads or machines, which is why parallel and external-memory MST codes start
from it. It is also the basis of the fastest known algorithms: Karger, Klein and Tarjan
mix Borůvka rounds with random sampling for expected $O(E)$ time.</li>
</ul>
<p>Borůvka needs tie-breaking to be safe. With two equal edges, two fragments
could each pick a different one and close a cycle, and comparing equal weights by edge index
prevents this.</p>

<h3 id="variants">Variants</h3>
<ul>
<li><em>Maximum spanning tree</em>: negate the weights, or sort the other way.
The maximum tree's path between two vertices has the widest bottleneck of any
path, which answers widest-path queries for all pairs at once.</li>
<li><em>Minimum spanning forest</em>: on a disconnected graph all three
algorithms return a minimum tree per component, as the code here does.</li>
<li><em>Second-best tree</em>: the second-lightest spanning tree differs from
a minimum one by a single swap. For each non-tree edge $(u, v)$, adding it and
removing the heaviest tree edge on the tree path from $u$ to $v$ is a candidate.
The best candidate wins. Walking the tree from every vertex gives the path maxima in $O(V^2)$.
Binary lifting, as in
<a href="../lowest-common-ancestor/index.html">Lowest Common Ancestor</a>,
with the heaviest edge stored next to each jump, gives them in
$O(\log V)$ per edge.</li>
<li><em>Clustering</em>: run Kruskal and stop when $k$ fragments remain. The
result is single-linkage clustering, which maximises the smallest gap
between clusters.</li>
<li><em>Euclidean MST</em>: for points in the plane, the minimum tree of the
complete graph uses only edges of the
<a href="../delaunay/index.html">Delaunay Triangulation</a>, at most $3n$
of them, so $O(n \log n)$ in total.</li>
<li><em>Travelling salesman</em>: for distances that obey the triangle
inequality, walking around the minimum tree and skipping repeated cities gives
a tour at most twice the optimum. Removing one edge from the optimal tour leaves a
spanning tree, so the tree is no longer than the tour.</li>
</ul>
<p>The demo's code was checked on $1{,}500$ random multigraphs with ties and loops,
some disconnected. Kruskal, Prim and Borůvka returned the same tree, of the weight that
brute force over all edge subsets found. The second-best tree matched brute
force as well.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>kruskal(V, E) {
  sort E by weight
  for (u, v, w) in E
    if union(u, v)                    # false when u and v are already connected
      tree.add((u, v, w))
}
prim(V, E, s) {
  in_tree[s] <- true; push the edges of s on a heap
  while heap not empty {
    (u, v, w) <- pop the lightest
    if in_tree[v] continue            # both ends inside: stale
    in_tree[v] <- true; tree.add((u, v, w)); push the edges of v
  }
}
boruvka(V, E) {
  repeat until no edge is added
    for each fragment, best[fragment] <- its lightest outgoing edge
    add every best edge (union-find skips duplicates)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit a weighted undirected graph and step through each
algorithm: red edges are in the tree, a dashed orange edge was just skipped
because it would close a cycle.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

let msG = null, msEv = [], msK = 0, msAlg = 'kruskal';
function msEvents(alg) {                 // each event: { take: [edge indices], skip: edge index or -1, note }
    const { names, E } = msG, n = names.length, ev = [], nm = v => escapeHtml(names[v]), en = i => nm(E[i][0]) + nm(E[i][1]) + ' ' + E[i][2];
    if (alg === 'kruskal') {
        const d = makeDSU(n), order = E.map((_, i) => i).sort((i, j) => E[i][2] - E[j][2] || i - j);
        for (const i of order) ev.push(d.union(E[i][0], E[i][1]) ? { take: [i], skip: -1, note: 'take ' + en(i) + ', the lightest edge left' } : { take: [], skip: i, note: 'skip ' + en(i) + ': its ends are already connected' });
    } else if (alg === 'prim') {
        const inT = new Uint8Array(n);
        for (let s = 0; s < n; s++) {
            if (inT[s]) continue; inT[s] = 1;
            for (;;) {
                let b = -1; E.forEach(([u, v], i) => { if (inT[u] !== inT[v] && (b < 0 || edgeLess(E, i, b))) b = i; });
                if (b < 0) break;
                const x = inT[E[b][0]] ? E[b][1] : E[b][0]; inT[x] = 1;
                ev.push({ take: [b], skip: -1, note: 'take ' + en(b) + ', the lightest edge leaving the tree grown from ' + nm(s) });
            }
        }
    } else {
        const d = makeDSU(n); let round = 0;
        for (;;) {
            const best = new Map();
            E.forEach(([u, v], i) => { const a = d.find(u), b = d.find(v); if (a === b) return; for (const c of [a, b]) if (!best.has(c) || edgeLess(E, i, best.get(c))) best.set(c, i); });
            const take = [...new Set(best.values())].filter(i => d.union(E[i][0], E[i][1]));
            if (!take.length) break;
            ev.push({ take, skip: -1, note: 'round ' + (++round) + ': every fragment takes its lightest outgoing edge, ' + take.map(en).join(', ') });
        }
    }
    return ev;
}
function msRun(alg) {
    const { names, E } = gdParse(document.getElementById('msedges').value, true), out = document.getElementById('msout');
    if (!names.length || E.some(e => !isFinite(e[2]))) { out.textContent = 'Edges as "u v weight", separated by commas.'; return; }
    msG = { names, E }; msAlg = alg || msAlg; msEv = msEvents(msAlg); msK = 0; msDraw();
}
function msStep(d) { if (!msG) return; msK = Math.max(0, Math.min(msEv.length, msK + d)); msDraw(); }
function msDraw() {
    const { names, E } = msG, n = names.length, taken = new Set(), last = msK ? msEv[msK - 1] : null;
    for (let k = 0; k < msK; k++) msEv[k].take.forEach(i => taken.add(i));
    const skip = last ? last.skip : -1, w = [...taken].reduce((s, i) => s + E[i][2], 0), done = msK === msEv.length, r = kruskal(n, E);
    const label = { kruskal: 'Kruskal', prim: 'Prim', boruvka: 'Borůvka' }[msAlg];
    let msg = label + ', step ' + msK + ' of ' + msEv.length + ': ' + (last ? last.note : 'nothing taken yet') + '. Weight so far ' + w + '.';
    if (done) { const sb = n > 1 && r.components === 1 ? secondBest(n, E) : Infinity; msg += ' Done: ' + (r.components === 1 ? 'minimum spanning tree' : 'minimum spanning forest of ' + r.components + ' components') + ', weight ' + r.weight + (isFinite(sb) ? '; the second-best spanning tree weighs ' + sb : '') + '.'; }
    document.getElementById('msout').innerHTML = gdDraw(names, E, { edgeLabel: i => E[i][2], edgeColor: i => taken.has(i) ? 'red' : i === skip ? 'darkorange' : 'gray', edgeDash: i => i === skip }) + '<p>' + msg + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="msedges" rows="3" cols="60">a b 7, a d 5, b c 8, b d 9, b e 7, c e 5, d e 15, d g 6, e f 8, e g 9, f g 11, c f 12</textarea><br/>
  <button onClick="msRun('kruskal')">Kruskal</button>
  <button onClick="msRun('prim')">Prim</button>
  <button onClick="msRun('boruvka')">Borůvka</button>
  <button onClick="msStep(-1)">&larr;</button>
  <button onClick="msStep(1)">&rarr;</button>
  <button onClick="msStep(1e9)">End</button>
  <div id="msout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1090/S0002-9939-1956-0078686-7">On the Shortest Spanning Subtree of a Graph and the Traveling Salesman Problem</a> - Kruskal (1956).</li>',
 '<li><a rel="external" href="https://doi.org/10.1002/j.1538-7305.1957.tb01515.x">Shortest Connection Networks and Some Generalizations</a> - Prim (1957), Bell System Technical Journal.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/S0012-365X(00)00224-7">Otakar Borůvka on Minimum Spanning Tree Problem</a> - Nešetřil, Milková and Nešetřilová (2001), a translation of the 1926 papers with their history.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/201019.201022">A Randomized Linear-Time Algorithm to Find Minimum Spanning Trees</a> - Karger, Klein and Tarjan (1995).</li>',
]
page('minimum-spanning-tree/index.html', 'Minimum Spanning Trees: Kruskal, Prim and Borůvka', body, 'cores/minimum-spanning-tree.js', demo_js, demo_html, "msRun('kruskal'); msStep(1e9);", further)

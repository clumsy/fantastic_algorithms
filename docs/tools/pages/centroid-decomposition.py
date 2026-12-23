import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In a region where every two towns are joined by exactly one route, how
many pairs of towns lie within an hour of each other? With a hundred
thousand towns there are five billion pairs. The way out is to cut the map
at a well-chosen town, count the pairs whose route passes through it, and
do the same with the pieces.</p>
<p>This is centroid decomposition, a divide and conquer
scheme for trees. It answers questions about <em>all</em> paths of a
tree, such as how many pairs of vertices lie within distance $k$, and
supports online queries like "how far is the nearest marked vertex from
$v$?" in $O(\log n)$ per update and query. Splitting a tree in the middle
the way merge sort splits an array is not obvious, since a tree has no
middle element; the centroid plays that part. Removing it leaves pieces
of at most half the size, so the recursion is $O(\log n)$ deep. Path
counting in contests, distance queries on tree-shaped networks and some
phylogenetics computations use it. Jordan proved in 1869 that every
tree has a centroid. I like it because a tree, however lopsided, always
has a vertex that cuts it fairly.</p>

<h3 id="the-centroid">The Centroid</h3>
<p>A <em>centroid</em> of a tree with $n$ vertices is a vertex whose
removal leaves no piece with more than $n/2$ vertices. One always exists,
and finding one takes a single pass: compute subtree sizes from any root,
then start at the root and step to a child whose subtree has more than
$n/2$ vertices as long as there is one. Each step makes the part above
smaller than $n/2$, so the walk stops at a vertex where every piece,
below or above, is at most $n/2$.</p>
<p>On a path of seven vertices, start at one end. The next subtree has $6$
vertices, more than $3.5$, so step. Then $5$, step, then $4$, step. The
next has only $3$, so stop: you are on the fourth vertex, the middle one.
In a star the walk stops at the hub.</p>
<p>The decomposition removes the centroid, decomposes each remaining
piece recursively, and makes the centroids of the pieces children of the
first one. The result is the <em>centroid tree</em>. Pieces at least halve
at every level, so its depth is at most $\log_2 n$, and since every vertex
is in one piece per level, the whole construction costs $O(n \log n)$.</p>
<img src="img/decomposition.svg" alt="left: a 19-vertex tree with each vertex shaded by the level at which it becomes a centroid, the first centroid 6 ringed in red; right: the centroid tree rooted at 6, three levels deep" style="display: block; width: 75%; margin: 2em auto;"/>

<h3 id="paths-through-centroids">Paths Through Centroids</h3>
<p>The key property: for any two vertices $u$ and $v$, the path between
them passes through their lowest common ancestor in the centroid tree.
That centroid was the first one removed that separated them (before it,
they were in the same piece; after it, in different pieces, or one of
them is the centroid itself). So the tree distance is
$d(u, v) = d(u, c) + d(c, v)$ for that centroid $c$, and $u$ has only
$O(\log n)$ centroid ancestors to try.</p>
<p><b>Nearest marked vertex.</b> Store at every centroid $c$ the distance
to its closest marked vertex in its piece. Marking $v$ updates the
$O(\log n)$ centroids above it with $d(v, c)$; a query at $v$ returns the
minimum of $\text{best}[c] + d(v, c)$ over the same ancestors. Precomputing
each vertex's distances to its centroid ancestors, $O(n \log n)$ numbers
in total, makes both operations $O(\log n)$.</p>
<p><b>Pairs within distance $k$.</b> Each pair is counted at the centroid
where its path passes through. In the piece of centroid $c$, count the
pairs with $d(u, c) + d(v, c) \le k$ by sorting the distances and sweeping
with two pointers, then subtract the pairs that lie on the same branch
below $c$: their paths do not pass through $c$, and they are counted
again at a deeper centroid. That is $O(n \log^2 n)$ overall, whatever $k$
is; on a $16{,}000$-vertex deep tree with $k = 800$ it took $99$ ms in
Node, against $527$ ms for a breadth-first search from every vertex.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>decompose(piece, parent_centroid) {
  sizes <- subtree sizes in the piece
  c <- start anywhere; while a neighbour's side has more than |piece| / 2 vertices: step into it
  centroid_parent[c] <- parent_centroid
  record d(v, c) for every v in the piece
  remove c; for each remaining piece P adjacent to c: decompose(P, c)
}

mark(v):  for c in centroid ancestors of v (v included): best[c] <- min(best[c], d(v, c))
query(v): return min over the same c of best[c] + d(v, c)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Click vertices to mark them (red). Every vertex shows its distance to
the nearest marked vertex, each answered by a query over its centroid
ancestors. The last vertex clicked has its centroid ancestors ringed in
blue: those are the only places the query looks. The growth chart counts
the pairs within distance $k = n / 20$ on deep random trees, with the
decomposition and with a breadth-first search from every vertex cut off
at depth $k$. (For a small fixed $k$ on a bushy tree the cut-off searches
are just as fast, since each one stops after a few vertices.)</p>
'''
demo_js = ESC + r'''

let cdAdj = [], cdN = null, cdX = [], cdDepth = [], cdMarked = [], cdLast = -1;
function cdNew() {
    const n = 30;
    cdAdj = Array.from({ length: n }, () => []);
    const par = [-1];
    for (let v = 1; v < n; v++) { const p = Math.max(0, v - 1 - Math.floor(Math.random() * 5)); par.push(p); cdAdj[p].push(v); cdAdj[v].push(p); }
    cdN = new NearestMarked(cdAdj); cdMarked = []; cdLast = -1;
    const kids = Array.from({ length: n }, () => []); for (let v = 1; v < n; v++) kids[par[v]].push(v);
    cdDepth = new Array(n).fill(0); for (let v = 1; v < n; v++) cdDepth[v] = cdDepth[par[v]] + 1;
    let c = 0; cdX = new Array(n);
    const place = v => { if (!kids[v].length) { cdX[v] = c++; return; } kids[v].forEach(place); cdX[v] = (cdX[kids[v][0]] + cdX[kids[v][kids[v].length - 1]]) / 2; };
    place(0); cdX = cdX.map(x => x / Math.max(1, c - 1));
    cdDraw();
}
function cdDraw() {
    const n = cdAdj.length, T = cdN.T, maxD = Math.max(...cdDepth), X = v => 20 + cdX[v] * 440, Y = v => 18 + cdDepth[v] * (250 / Math.max(1, maxD));
    const anc = new Set(); for (let c = cdLast; c >= 0; c = T.cparent[c]) anc.add(c);
    let svg = '<svg viewBox="0 0 480 290" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the tree; click to mark vertices">';
    for (let v = 0; v < n; v++) for (const w of cdAdj[v]) if (w > v) svg += '<line x1="' + X(v) + '" y1="' + Y(v) + '" x2="' + X(w) + '" y2="' + Y(w) + '" stroke="#999999"/>';
    for (let v = 0; v < n; v++) {
        if (anc.has(v)) svg += '<circle cx="' + X(v) + '" cy="' + Y(v) + '" r="13" fill="none" stroke="blue" stroke-width="2" pointer-events="none"/>';
        const d = cdMarked.length ? cdN.query(v) : '';
        svg += '<circle data-v="' + v + '" cx="' + X(v) + '" cy="' + Y(v) + '" r="9" fill="' + (cdMarked.includes(v) ? 'red' : 'white') + '" stroke="black" style="cursor: pointer;"/>';
        svg += '<text x="' + X(v) + '" y="' + (Y(v) + 4) + '" text-anchor="middle" font-size="10" pointer-events="none"' + (cdMarked.includes(v) ? ' fill="white"' : '') + '>' + d + '</text>';
    }
    document.getElementById('cdfig').innerHTML = svg + '</svg>';
    const levels = Math.max(...T.level) + 1;
    document.getElementById('cdnote').textContent = cdMarked.length
        ? cdMarked.length + ' marked. Vertex ' + cdLast + ' has ' + anc.size + ' centroid ancestors (blue); the centroid tree has ' + levels + ' levels for ' + n + ' vertices.'
        : 'Click a vertex to mark it. The centroid tree of these ' + n + ' vertices has ' + levels + ' levels.';
}
function cdClick(ev) { const t = ev.target; if (!t.dataset || t.dataset.v === undefined) return; const v = +t.dataset.v; if (!cdMarked.includes(v)) { cdMarked.push(v); cdN.mark(v); } cdLast = v; cdDraw(); }
function cdInit() { document.getElementById('cdfig').addEventListener('click', cdClick); cdNew(); [3, 20].forEach(v => { cdMarked.push(v); cdN.mark(v); cdLast = v; }); cdDraw(); }
function cdGrowth() {
    growthChart(document.getElementById('cdgrowth'), { sizes: [1000, 4000, 16000],
        make: n => { const adj = Array.from({ length: n }, () => []); for (let v = 1; v < n; v++) { const p = Math.max(0, v - 1 - Math.floor(Math.random() * 3)); adj[p].push(v); adj[v].push(p); } return adj; },
        methods: [{ name: 'centroid decomposition', run: adj => pairsWithin(adj, Math.floor(adj.length / 20)), order: n => n * Math.log2(n) ** 2 },
                  { name: 'BFS from every vertex', run: adj => { const n = adj.length, k = Math.floor(n / 20), d = new Int32Array(n); let c = 0; for (let s = 0; s < n; s++) { d.fill(-1); d[s] = 0; const q = [s]; for (let i = 0; i < q.length; i++) { const x = q[i]; if (d[x] >= k) continue; for (const w of adj[x]) if (d[w] < 0) { d[w] = d[x] + 1; q.push(w); if (w > s) c++; } } } return c; }, order: n => n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <button onClick="cdNew()">New tree</button>
  <div id="cdfig"></div>
  <p id="cdnote"></p>
  <div id="cdgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1515/crll.1869.70.185">Sur les assemblages de lignes</a> - Jordan (1869), centroids of trees.</li>',
]
page('centroid-decomposition/index.html', 'Centroid Decomposition', body, 'cores/centroid-decomposition.js', demo_js, demo_html, 'cdInit(); cdGrowth();', further)

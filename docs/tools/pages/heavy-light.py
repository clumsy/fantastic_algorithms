import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Two villages lie at the ends of a river system with a hundred thousand
branches. How narrow is the narrowest stretch on the way from one to the
other? The answer could be hiding in any of thousands of stretches along
the way, and tomorrow some of them will have changed.</p>
<p>Heavy-light decomposition answers
queries and updates on paths of a tree, such as "the largest weight on
the path from $u$ to $v$" or "add $5$ to every vertex on this path", in
$O(\log^2 n)$ time each. Arrays have segment trees and Fenwick trees for
ranges; trees have paths, which do not line up in any one array.</p>
<p>The
decomposition cuts the tree into vertical chains such that every path
crosses only $O(\log n)$ of them, lays the chains out one after another in
an array, and so turns a path into $O(\log n)$ ranges.</p>
<p>Network
routing with link costs, queries on hierarchies, and many contest
problems on trees use it, as do link-cut trees internally in a dynamic
form. Sleator and Tarjan introduced the heavy and light edges in 1983
for their link-cut trees.</p>
<p>I like it because one rule, follow the bigger
subtree, bounds every path in the tree.</p>

<h3 id="heavy-and-light-edges">Heavy and Light Edges</h3>
<p>Root the tree. For each vertex, call the edge to the child with the
largest subtree <em>heavy</em> and the edges to its other children
<em>light</em>. Heavy edges form disjoint vertical chains, and every
vertex lies on exactly one chain, possibly alone. Going down a light edge
from $v$ to $c$, the subtree of $c$ is at most half the subtree of $v$:
otherwise $c$ would have the largest subtree and the edge would be heavy.
So with a million vertices you can go down at most $19$ light edges.
After each one, no more than half of what was there is left below you.
Subtree sizes start at $n$ and stay at least $1$, so a path from the root
contains at most $\log_2 n$ light edges, and any path between two vertices
at most $2 \log_2 n$. Each light edge on a path starts a new chain, so a
path crosses $O(\log n)$ chains.</p>
<img src="img/chains.svg" alt="a 22-vertex tree whose heavy chains are drawn thick, one colour each, with light edges dashed; vertices are numbered by their position in the array; a path between two vertices ringed in red crosses four chains, and the array below shows it as four ranges" style="display: block; width: 70%; margin: 2em auto;"/>

<h3 id="chains-in-an-array">Chains in an Array</h3>
<p>Number the vertices chain by chain: each chain occupies consecutive
positions, from its top vertex (its <em>head</em>) downwards, and a segment tree over
those positions holds the vertex values. To query the path from $u$ to
$v$: while $u$ and $v$ are on different chains, take the one whose chain
head is deeper, query the range from its head to it, and jump to the
parent of the head. When both are on the same chain, the range between
them finishes the path, and the shallower one is their lowest common
ancestor. That is $O(\log n)$ ranges, each an $O(\log n)$ segment tree
query or update. For values on edges instead of vertices, store each edge
at its lower endpoint and leave out the common ancestor. Numbering the
vertices by a depth-first search that visits the heavy child first keeps
the chains consecutive and also gives every subtree a consecutive range,
which adds subtree queries; the code here lays out whole chains first,
which is enough for paths.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>build(root) {
  sizes and parents by a traversal; heavy[v] <- the child with the largest subtree
  number vertices chain by chain: head[c] <- head[v] for the heavy child, c itself otherwise
}

query(u, v) {
  while head[u] != head[v] {
    if depth[head[u]] < depth[head[v]]: swap u, v
    combine segment_tree.query(pos[head[u]], pos[u])
    u <- parent[head[u]]
  }
  if depth[u] > depth[v]: swap u, v
  combine segment_tree.query(pos[u], pos[v])          # u is the lowest common ancestor
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Click two vertices of the random tree. The demo draws the heavy chains,
rings the path between the two, and lists the ranges of the array it
becomes, with the sum of the vertex weights (the small grey numbers)
along it. The growth chart answers $n$ random path queries on a deep
random tree with the decomposition and by walking each path.</p>
'''
demo_js = ESC + r'''

const HL_COL = ['blue', '#2a9d3a', '#d07a00', '#7b3fb5', '#00838f', '#8d5524', '#c2185b', '#455a64', 'red'];
let hlAdj = [], hlH = null, hlT = null, hlW = [], hlSel = [], hlX = [];
function hlNew() {
    const n = 34;
    hlAdj = Array.from({ length: n }, () => []);
    for (let v = 1; v < n; v++) { const p = Math.floor(Math.random() * v); hlAdj[p].push(v); hlAdj[v].push(p); }
    hlH = buildHLD(hlAdj, 0);
    hlW = Array.from({ length: n }, () => 1 + Math.floor(Math.random() * 9));
    hlT = new SegTree(n); hlW.forEach((w, v) => hlT.set(hlH.pos[v], w));
    // leaves left to right, parents centred over their children
    const kids = Array.from({ length: n }, () => []); for (let v = 1; v < n; v++) kids[hlH.parent[v]].push(v);
    let c = 0; hlX = new Array(n);
    const place = v => { if (!kids[v].length) { hlX[v] = c++; return; } kids[v].forEach(place); hlX[v] = (hlX[kids[v][0]] + hlX[kids[v][kids[v].length - 1]]) / 2; };
    place(0); hlX = hlX.map(x => x / Math.max(1, c - 1));
    hlSel = [];
    hlDraw();
}
function hlDraw() {
    const n = hlAdj.length, H = hlH, maxD = Math.max(...H.depth), heads = [...new Set(H.head)].sort((a, b) => H.pos[a] - H.pos[b]), col = {};
    heads.forEach((h, i) => col[h] = HL_COL[i % 8]);
    const X = v => 20 + hlX[v] * 440, Y = v => 18 + H.depth[v] * (230 / Math.max(1, maxD));
    let onPath = new Set(), ranges = [];
    if (hlSel.length === 2) {
        const pr = pathRanges(H, hlSel[0], hlSel[1]); ranges = pr.ranges;
        for (let v = 0; v < n; v++) if (ranges.some(([l, r]) => l <= H.pos[v] && H.pos[v] <= r)) onPath.add(v);
    }
    let svg = '<svg viewBox="0 0 480 330" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the tree; click two vertices">';
    for (let v = 1; v < n; v++) { const p = H.parent[v], hv = H.heavy[p] === v; svg += '<line x1="' + X(p) + '" y1="' + Y(p) + '" x2="' + X(v) + '" y2="' + Y(v) + '" stroke="' + (hv ? col[H.head[v]] : '#999999') + '" stroke-width="' + (hv ? 3 : 1) + '"' + (hv ? '' : ' stroke-dasharray="4,3"') + '/>'; }
    for (let v = 0; v < n; v++) {
        if (onPath.has(v)) svg += '<circle cx="' + X(v) + '" cy="' + Y(v) + '" r="11" fill="none" stroke="red" stroke-width="2" pointer-events="none"/>';
        svg += '<circle data-v="' + v + '" cx="' + X(v) + '" cy="' + Y(v) + '" r="7" fill="' + (hlSel.includes(v) ? 'red' : 'white') + '" stroke="' + col[H.head[v]] + '" stroke-width="1.5" style="cursor: pointer;"/>';
        svg += '<text x="' + (X(v) + 9) + '" y="' + (Y(v) - 6) + '" font-size="9" fill="gray" pointer-events="none">' + hlW[v] + '</text>';
    }
    const CW = 440 / n, AY = 280;
    for (let v = 0; v < n; v++) { const i = H.pos[v]; svg += '<rect x="' + (20 + i * CW) + '" y="' + AY + '" width="' + CW + '" height="14" fill="' + (onPath.has(v) ? '#dde6ff' : 'none') + '" stroke="' + col[H.head[v]] + '" stroke-width="0.8"/>'; }
    ranges.forEach(([l, r]) => svg += '<line x1="' + (21 + l * CW) + '" y1="' + (AY + 20) + '" x2="' + (19 + (r + 1) * CW) + '" y2="' + (AY + 20) + '" stroke="red" stroke-width="2.5"/>');
    svg += '<g transform="translate(20,' + (AY - 6) + ')">' + /*text 10 gray start the array, chain after chain*/'' + '</g>';
    document.getElementById('hlfig').innerHTML = svg + '</svg>';
    let note = 'Click a vertex, then another.';
    if (hlSel.length === 1) note = 'Now click a second vertex.';
    if (hlSel.length === 2) {
        const [s] = pathQuery(H, hlT, hlSel[0], hlSel[1]);
        note = 'The path has ' + onPath.size + ' vertices on ' + ranges.length + ' chain' + (ranges.length > 1 ? 's' : '') + ': ranges ' + ranges.map(([l, r]) => '[' + Math.min(l, r) + ', ' + Math.max(l, r) + ']').join(', ') + ' of the array; the weights add up to ' + s + '. Click again to start a new path.';
    }
    document.getElementById('hlnote').textContent = note;
}
function hlClick(ev) {
    const t = ev.target; if (!t.dataset || t.dataset.v === undefined) return;
    if (hlSel.length === 2) hlSel = [];
    hlSel.push(+t.dataset.v);
    hlDraw();
}
function hlInit() { document.getElementById('hlfig').addEventListener('click', hlClick); hlNew(); hlSel = [hlAdj.length - 1, Math.floor(hlAdj.length / 2)]; hlDraw(); }
function hlGrowth() {
    growthChart(document.getElementById('hlgrowth'), { sizes: [2000, 8000, 32000],
        make: n => { const adj = Array.from({ length: n }, () => []); for (let v = 1; v < n; v++) { const p = Math.max(0, v - 1 - Math.floor(Math.random() * 3)); adj[p].push(v); adj[v].push(p); } const H = buildHLD(adj, 0), T = new SegTree(n), w = Array.from({ length: n }, (_, v) => v % 7); w.forEach((x, v) => T.set(H.pos[v], x)); const Q = Array.from({ length: n }, () => [Math.floor(Math.random() * n), Math.floor(Math.random() * n)]); return { H, T, w, Q }; },
        methods: [{ name: 'heavy-light', run: d => d.Q.reduce((s, [u, v]) => s + pathQuery(d.H, d.T, u, v)[0], 0), order: n => n * Math.log2(n) ** 2 },
                  { name: 'walk the path', run: d => d.Q.reduce((s, [u, v]) => { const H = d.H; let t = 0; while (u !== v) { if (H.depth[u] < H.depth[v]) [u, v] = [v, u]; t += d.w[u]; u = H.parent[u]; } return s + t + d.w[u]; }, 0), order: n => n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <button onClick="hlNew()">New tree</button>
  <div id="hlfig"></div>
  <p id="hlnote"></p>
  <div id="hlgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0022-0000(83)90006-5">A Data Structure for Dynamic Trees</a> - Sleator and Tarjan (1983), where heavy and light edges come from.</li>',
]
page('heavy-light/index.html', 'Heavy-Light Decomposition', body, 'cores/heavy-light.js', demo_js, demo_html, 'hlInit(); hlGrowth();', further)

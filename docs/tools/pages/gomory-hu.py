import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A network has a hundred routers. For any two of them, how much cable
would have to break to cut one off from the other? There are $4{,}950$
pairs, and each looks like a maximum-flow problem of its own. In fact
$99$ of them are enough.</p>
<p>Their answers fit in a Gomory-Hu tree, which stores the minimum cut
between <em>every</em> pair of vertices of an undirected weighted
graph in a single tree. A graph with $n$ vertices has $n(n-1)/2$ pairs,
yet $n - 1$ maximum-flow computations are enough to build the tree, and
then any pair's minimum cut is the lightest edge on its tree path. Gomory
and Hu published it in 1961; Gusfield's 1990 version, used here, needs
no graph contraction. I'm fond of it because it says there are at most
$n - 1$ distinct minimum-cut values in any graph, which is not at all
obvious.</p>

<h3 id="cuts-and-flows">Cuts and Flows</h3>
<p>A cut between $s$ and $t$ splits the vertices into two sides, one
containing $s$ and the other $t$; its weight is the total weight of
the edges between the sides. By the max-flow min-cut theorem, the
lightest such cut weighs as much as the maximum flow from $s$ to $t$,
and the vertices still reachable from $s$ in the residual graph after
the flow form its $s$ side. Here is a graph of $6$ vertices with the
minimum cut between $2$ and $3$: the shaded side $\{0, 1, 2, 4\}$ is
separated from $\{3, 5\}$ by edges of weight $2 + 8 + 4 = 14$
(dashed):</p>
<img src="img/graph.svg" alt="a weighted graph of six vertices with the minimum cut between 2 and 3" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="the-tree">The Tree</h3>
<p>The Gomory-Hu tree on the same vertices has two properties. The
minimum cut between any $u$ and $v$ in the graph equals the smallest
edge weight on the tree path from $u$ to $v$. And removing that tree
edge splits the vertices into the two sides of such a cut.</p>
<p>Every edge on the path stands for a cut that separates $u$ from $v$,
so the minimum can't weigh more than the lightest of them. The tree
guarantees that it doesn't weigh less either. For $2$ and
$3$ the path is $2, 4, 3$ (red), its lightest edge is $4$-$3$ with
weight $14$, and removing it leaves $\{3, 5\}$ on one side:</p>
<img src="img/tree.svg" alt="the Gomory-Hu tree of the graph" style="display: block; width: 15%; margin: 2em auto;"/>
<p>The tree edges are generally not edges of the graph: $1$-$4$ has
weight $8$ in the graph but $17$ in the tree, the minimum cut between
$1$ and $4$.</p>

<h3 id="gusfield">Gusfield's Construction</h3>
<p>Start with every vertex hanging off vertex $0$. Then for $s = 1, 2,
\ldots, n - 1$, let $t$ be $s$'s current parent:</p>
<ul>
<li>Compute a minimum $s$-$t$ cut in the original graph and give the
tree edge $s$-$t$ its weight.</li>
<li>Every other vertex that hangs off $t$ and lies on $s$'s side of the
cut now hangs off $s$.</li>
<li>If $t$'s own parent lies on $s$'s side, $s$ takes $t$'s place: $s$
hangs off $t$'s old parent and $t$ hangs off $s$, and the two edges swap
weights.</li>
</ul>
<p>In the example, the first cut separates $1$ from $0$ with weight
$5$, and every other vertex is on $1$'s side, so they all move under
$1$. The cut for $3$ (weight $14$) moves $5$ under $3$, and the cut for $4$
(weight $17$) moves $2$ and $3$ under $4$. The
correctness proof rests on the fact that minimum cuts can be chosen not
to cross each other, so each new cut refines the tree without
invalidating earlier edges.</p>
<p>For $300$ vertices and about $1{,}500$ edges, building the tree with
the demo's max-flow code took $54$ milliseconds in Node, about the cost of
$300$ separate flow computations. That one tree answers all $44{,}850$
pairs.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>gomory_hu(G) {
  parent(v) <- 0 for all v
  for s in 1 .. n-1 {
    let t = parent(s)
    let (w, S) = <a href="../dinic/index.html">min_cut</a>(G, s, t)      # weight and the s side
    weight(s) <- w
    for v != s with v in S and parent(v) = t: parent(v) <- s
    if parent(t) in S {
      parent(s) <- parent(t); parent(t) <- s
      swap(weight(s), weight(t))
    }
  }
  return edges s - parent(s) with weight(s)
}

min_cut_value(u, v) = min weight on the tree path from u to v
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit the weighted edges (one "u v weight" triple per
line or comma-separated; vertices are numbered from $0$), build the
tree, and query the minimum cut between two vertices.</p>
'''
demo_js = ESC + r'''

let gh = null;
function ghBuild() {
    const E = []; let n = 0;
    document.getElementById('ghedges').value.split(/[\n,]+/).map(s => s.trim().split(/\s+/).map(Number)).forEach(p => {
        if (p.length === 3 && p.every(Number.isInteger) && p[0] >= 0 && p[1] >= 0 && p[2] > 0 && p[0] !== p[1]) { E.push(p); n = Math.max(n, p[0] + 1, p[1] + 1); }
    });
    if (n < 2 || n > 60) { document.getElementById('ghtree').innerHTML = '<p>need 2 to 60 vertices</p>'; gh = null; return; }
    const trace = [], tree = gomoryHu(n, E, trace);
    gh = { n, E, tree, trace };
    ghQuery();
}
function ghQuery() {
    if (!gh) return;
    const { n, tree, trace } = gh, u = parseInt(document.getElementById('ghu').value, 10), v = parseInt(document.getElementById('ghv').value, 10);
    const okq = u >= 0 && v >= 0 && u < n && v < n && u !== v;
    // tree path between u and v, and the lightest edge on it
    const adj = Array.from({ length: n }, () => []);
    for (let s = 1; s < n; s++) { adj[s].push(tree.parent[s]); adj[tree.parent[s]].push(s); }
    const prev = new Array(n).fill(-2), path = new Set(); let minEdge = -1;
    if (okq) {
        prev[u] = -1; const q = [u];
        for (let i = 0; i < q.length; i++) for (const w of adj[q[i]]) if (prev[w] === -2) { prev[w] = q[i]; q.push(w); }
        for (let x = v; prev[x] >= 0; x = prev[x]) { const s = tree.parent[x] === prev[x] ? x : prev[x]; path.add(s); if (minEdge < 0 || tree.weight[s] < tree.weight[minEdge]) minEdge = s; }
    }
    const depth = new Array(n).fill(0), kids = Array.from({ length: n }, () => []);
    for (let s = 1; s < n; s++) kids[tree.parent[s]].push(s);
    const pos = []; let col = 0, H = 0;
    const place = (x, d) => { H = Math.max(H, d); if (!kids[x].length) { pos[x] = [col++, d]; return; } kids[x].forEach(c => place(c, d + 1)); pos[x] = [(pos[kids[x][0]][0] + pos[kids[x][kids[x].length - 1]][0]) / 2, d]; };
    place(0, 0);
    const W = 660, dx = Math.min(56, (W - 20) / Math.max(1, col)), dy = 52, px = x => 10 + pos[x][0] * dx + dx / 2, py = x => 20 + pos[x][1] * dy;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (40 + H * dy) + '" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    for (let s = 1; s < n; s++) { const p = tree.parent[s], hl = path.has(s), c = hl ? 'red' : 'black';
        svg += '<line x1="' + px(s) + '" y1="' + py(s) + '" x2="' + px(p) + '" y2="' + py(p) + '" stroke="' + c + '" stroke-width="' + (s === minEdge ? 3 : hl ? 2 : 1) + '"/><text x="' + ((px(s) + px(p)) / 2 + 5) + '" y="' + ((py(s) + py(p)) / 2 + 4) + '" font-size="11" fill="' + c + '">' + tree.weight[s] + '</text>'; }
    for (let x = 0; x < n; x++) { const hl = okq && (x === u || x === v); svg += '<circle cx="' + px(x) + '" cy="' + py(x) + '" r="12" fill="white" stroke="' + (hl ? 'red' : 'black') + '" stroke-width="' + (hl ? 2 : 1) + '"/><text x="' + px(x) + '" y="' + (py(x) + 4) + '" text-anchor="middle" font-size="11">' + x + '</text>'; }
    let ans = '';
    if (okq && minEdge > 0) {
        const side = new Uint8Array(n); side[minEdge] = 1; const q = [minEdge];
        for (let i = 0; i < q.length; i++) for (const w of adj[q[i]]) if (!side[w] && !((q[i] === minEdge && w === tree.parent[minEdge]) || (w === minEdge && q[i] === tree.parent[minEdge]))) { side[w] = 1; q.push(w); }
        const A = [], B = []; for (let x = 0; x < n; x++) (side[x] ? A : B).push(x);
        ans = 'Minimum cut between ' + u + ' and ' + v + ': <b>' + tree.weight[minEdge] + '</b>, splitting {' + A.join(', ') + '} from {' + B.join(', ') + '}. Max flow computed directly: ' + maxFlow(n, gh.E, u, v).flow + '.';
    } else ans = 'Pick two different vertices below ' + n + '; if they are not connected the cut is 0.';
    document.getElementById('ghtree').innerHTML = svg + '</svg><p>' + ans + '</p><p>Flow computations: ' + trace.map(r => r.s + '–' + r.t + ': ' + r.flow).join(', ') + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="ghedges" rows="3" cols="60">0 1 3, 0 2 2, 1 2 5, 1 3 2, 1 4 8, 2 4 8, 3 4 8, 3 5 7, 4 5 4</textarea><br/>
  <button onClick="ghBuild()">Build tree</button>
  <label>u <input type="number" id="ghu" value="2" min="0" style="width: 4em;" oninput="ghQuery()" /></label>
  <label>v <input type="number" id="ghv" value="3" min="0" style="width: 4em;" oninput="ghQuery()" /></label>
  <div id="ghtree"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0109047">Multi-Terminal Network Flows</a> - Gomory and Hu (1961), the original paper.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/0219009">Very Simple Methods for All Pairs Network Flow Analysis</a> - Gusfield (1990), the construction without contractions used here.</li>',
 '<li><a href="../karger-min-cut/index.html">Karger\'s Min Cut</a> - the global minimum cut, by random contraction.</li>',
]
page('gomory-hu/index.html', 'Gomory-Hu Trees', body, 'cores/gomory-hu.js', demo_js, demo_html, 'ghBuild();', further)
